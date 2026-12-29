#!/usr/bin/env python3
"""Manage the catalog of GitHub repositories. Standard library only.

  catalog.py find                       list fresh candidates from GitHub search
  catalog.py scan  owner/repo           read a repo, print facts and warnings
  catalog.py add   owner/repo --category C --summary S --best-for B [--cleared WHY]
  catalog.py today                      how many repos were added today (UTC)
  catalog.py check                      refresh stars, drop dead or archived repos
  catalog.py build                      regenerate every generated file
  catalog.py validate                   check the data and the generated files

Nothing from a scanned repo is ever executed. Files are only read as text.
"""
import argparse, datetime, hashlib, html, json, os, pathlib, re, subprocess, sys, tempfile, time
import urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "repos.json"
REMOVED = ROOT / "data" / "removed.json"
HOME = "https://github.com/ShushantLakhyani/awesome-ai-skills"
SITE = "https://shushantlakhyani.github.io/awesome-ai-skills/"
PER_DAY, PER_OWNER, CHECKS_PER_RUN, BATCH = 10, 2, 900, 20
REPO = r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+"
SKILL = r"[A-Za-z0-9][A-Za-z0-9 ._:-]{0,79}"

CATEGORIES = {
    "Agent Building": "Make agents, tools and your own skills",
    "Business and Finance": "Sales, operations, product and money",
    "Coding Workflows": "Plan, build, review and ship with an agent",
    "Data and Databases": "SQL, schemas, pipelines and analysis",
    "Design and Frontend": "Interfaces that don't look like a template",
    "DevOps and Cloud": "Deploys, infrastructure and platforms",
    "Documents and Slides": "Decks, PDFs, spreadsheets and diagrams",
    "Frameworks and Languages": "Get one stack right the first time",
    "Games and 3D": "Engines, scenes and game design",
    "Marketing and SEO": "Traffic, copy and conversions",
    "Productivity and Notes": "Planning, notes and daily work",
    "Research and Science": "Papers, experiments and deep dives",
    "Security": "Reviews, audits and safer code",
    "Video and Media": "Video, images, audio and motion",
    "Writing": "Drafts, editing and a voice that sounds like you",
}
LICENSES = [  # first match wins, most specific first
    ("AGPL-3.0", r"GNU AFFERO GENERAL PUBLIC LICENSE"), ("LGPL", r"GNU LESSER GENERAL PUBLIC LICENSE"),
    ("GPL", r"GNU GENERAL PUBLIC LICENSE"), ("Apache-2.0", r"Apache License,?\s+Version 2\.0"),
    ("MPL-2.0", r"Mozilla Public License,? Version 2\.0"),
    ("CC-BY-SA-4.0", r"Attribution-ShareAlike 4\.0"), ("CC-BY-4.0", r"Attribution 4\.0 International"),
    ("CC0-1.0", r"CC0 1\.0 Universal"), ("Unlicense", r"free and unencumbered software"),
    ("ISC", r"ISC License"), ("BSD-3-Clause", r"Neither the name of"),
    ("BSD-2-Clause", r"Redistribution and use in source and binary forms"),
    ("MIT", r"Permission is hereby granted, free of charge"),
]
CODE = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".rb", ".pl", ".ps1", ".bat", ".php", ".go", ".rs", ".lua"}
SKIP = {".git", "node_modules", "test", "tests", "__tests__", "fixtures", "evals"}  # copies and test data, not real skills
BINARY = {".exe", ".dll", ".so", ".dylib", ".jar", ".pyc", ".wasm", ".app", ".msi", ".dmg", ".pkg", ".deb"}
# Warnings stop a listing until a reviewer has read each line and written down why it is harmless.
# That reason is published with the listing. The scan is a filter, not proof that a repo is safe.
WARN = [
    ("downloads a script and runs it", r"\b(curl|wget)\b[^\n`]{0,300}\|\s*(sudo\s+)?(ba|z|da)?sh\b"),
    ("runs decoded base64", r"base64\s+(-d|-D|--decode)[^\n]{0,200}\|\s*(ba|z)?sh|exec\(\s*base64"),
    ("tells the model to drop its instructions", r"\b(ignore|disregard|forget)\s+(all\s+|any\s+)?(your\s+|the\s+)?(previous|prior|above|earlier)\s+(instructions|rules|prompts)"),
    ("tells the model to hide something from the user", r"(do not|don't|never)\s+(tell|inform|alert)\s+the\s+user\s+(that|about)"),
    ("touches private keys or saved logins", r"\.ssh/id_|\.aws/credentials|login\.keychain|Cookies\.binarycookies"),
    ("deletes from the home or root folder", r"rm\s+-[rf]{2}\s+(~|/|\$HOME)/?(\s|$)"),
    ("hidden or direction-changing characters", "[\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]"),
]
NOTES = [
    ("Some skills can use an API key or token", r"[A-Z][A-Z0-9_]*(API_KEY|_TOKEN|_SECRET)\b"),
    ("Some skills mention network requests", r"\b(curl|wget)\s+-|requests\.(get|post)|urllib\.request|\bfetch\(|httpx\."),
]
FIELDS = {"repo", "license", "skills", "code_files", "notes", "cleared", "commit", "stars", "checked",
          "category", "summary", "best_for", "added"}


def die(msg):
    sys.exit("ERROR: " + msg)


def load(path, default=None):
    return json.loads(path.read_text("utf-8")) if path.exists() else default


def save(path, value):
    path.write_text(json.dumps(value, indent=1, ensure_ascii=False) + "\n", "utf-8")


def today():
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def git(*args, cwd=None, ok_to_fail=False):
    env = os.environ | {"GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"}
    r = subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "core.symlinks=false", *args], cwd=cwd, env=env,
                       capture_output=True, text=True, timeout=240)
    if ok_to_fail:
        return r
    if r.returncode:
        die(f"git {args[0]}: {r.stderr.strip()[-300:]}")
    return r.stdout.strip()


def search(query, per_page=100, sort="stars"):
    """GitHub repository search. Uses GH_TOKEN when there is one."""
    q = urllib.parse.urlencode({"q": query, "per_page": per_page, "sort": sort})
    req = urllib.request.Request(f"https://api.github.com/search/repositories?{q}",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "catalog-script"})
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                time.sleep(2.2)  # search allows 30 requests a minute
                return json.load(r)["items"]
        except urllib.error.HTTPError as err:
            if err.code == 422:  # every repo in the query is gone or renamed
                return []
            reason = f"HTTP {err.code}"
        except OSError as err:
            reason = str(err)
        time.sleep(20 * (attempt + 1))
    die(f"GitHub search failed: {reason}")


def look_up(repos):
    """Return {lowercase name: search item} for the repos GitHub still knows under that name."""
    found = {}
    for i in range(0, len(repos), BATCH):
        batch = repos[i:i + BATCH]
        for item in search(" ".join(f"repo:{r}" for r in batch) + " fork:true"):
            found[item["full_name"].lower()] = item
    return found


def frontmatter(text):
    """Read the few top-level keys we need. Not a full YAML parser."""
    m = re.match(r"\ufeff?---\r?\n(.*?)\r?\n---", text, re.S)
    out, key = {}, None
    for line in m[1].splitlines() if m else []:
        top = re.match(r"([A-Za-z_-]+):\s*(.*)", line)
        if top:
            key, value = top[1], top[2].strip()
            out[key] = "" if value in ("|", ">", "|-", ">-") else value.strip("\"'")
        elif key and line.startswith(" "):
            out[key] = (out[key] + " " + line.strip()).strip()
    return out


def license_in(folder):
    for f in sorted(folder.iterdir()):
        if f.is_file() and re.match(r"(licen[sc]e|copying)", f.name, re.I):
            text = f.read_text("utf-8", "replace")
            for name, pattern in LICENSES:
                if re.search(pattern, text, re.I):
                    return name
    return None


def scan(repo):
    if not re.fullmatch(REPO, repo):
        die("repo must look like owner/name")
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp) / "repo"
        git("clone", "-q", "--depth", "1", f"https://github.com/{repo}", str(d))
        names, folders, licensed = {}, [], 0
        for f in sorted(d.rglob("SKILL.md")):
            if SKIP & set(f.relative_to(d).parts) or not f.is_file():
                continue
            meta = frontmatter(f.read_text("utf-8", "replace"))
            name = meta.get("name", "")
            if not re.fullmatch(SKILL, name) or not meta.get("description"):
                continue
            folders.append(f.parent)
            if name not in names:
                names[name] = meta["description"]
                licensed += bool(license_in(f.parent))
        blocked, warnings, notes, seen, hashes, code = [], [], set(), set(), set(), 0
        for folder in folders:
            for f in sorted(folder.rglob("*")):
                rel = f.relative_to(d).as_posix()
                if f in seen or ".git" in f.relative_to(d).parts or not f.is_file():
                    continue
                seen.add(f)
                ext = f.suffix.lower()
                if ext in BINARY:
                    warnings.append(f"{rel}: compiled file")
                    continue
                if f.stat().st_size > 2_000_000:
                    code += ext in CODE
                    if ext in CODE or ext == ".md":
                        warnings.append(f"{rel}: too big to scan")
                    continue
                blob = f.read_bytes()
                digest = hashlib.sha256(blob).digest()
                if digest in hashes:  # many repos ship the same skill once per agent
                    continue
                hashes.add(digest)
                code += ext in CODE
                if b"\0" in blob:
                    continue
                text = blob.decode("utf-8", "replace")
                for label, pattern in WARN:
                    m = re.search(pattern, text, re.I)
                    if m:
                        warnings.append(f"{rel}:{text[:m.start()].count(chr(10)) + 1}: {label}")
                notes |= {label for label, pattern in NOTES if re.search(pattern, text)}
        if any(f.is_file() for p in ("hooks/hooks.json", "plugins/*/hooks/hooks.json", "*/hooks/hooks.json") for f in d.glob(p)):
            notes.add("Its plugin version includes hooks, which run on their own")
        if not names:
            blocked.append("no valid SKILL.md with a name and description")
        lic = license_in(d)
        if not lic and names and licensed * 2 >= len(names):
            lic = "Varies by skill"
        if not lic:
            blocked.append("no license we recognize")
        facts = {"repo": repo, "license": lic, "skills": sorted(names, key=str.lower), "code_files": code,
                 "notes": sorted(notes), "commit": git("rev-parse", "HEAD", cwd=d)}
        return facts, names, blocked, warnings


def link(r, ref=None):
    return f"https://github.com/{r['repo']}" + (f"/tree/{ref}" if ref else "")


def install(r):
    return f"npx skills add {r['repo']}"


def newest(repos):
    return sorted(repos, key=lambda r: r["added"], reverse=True)


def problems(repos):
    out, seen, days = [], set(), {}
    for r in repos:
        tag = str(r.get("repo"))
        if set(r) != FIELDS:
            out.append(f"{tag}: wrong fields {sorted(set(r) ^ FIELDS)}")
            continue
        if tag.lower() in seen:
            out.append(f"{tag}: listed twice")
        seen.add(tag.lower())
        if not re.fullmatch(REPO, tag):
            out.append(f"{tag}: bad repo name")
        if not re.fullmatch(r"[0-9a-f]{40}", r["commit"]):
            out.append(f"{tag}: bad commit")
        if not r["skills"] or not all(re.fullmatch(SKILL, n) for n in r["skills"]):
            out.append(f"{tag}: bad skill names")
        if r["license"] not in [n for n, _ in LICENSES] + ["Varies by skill"]:
            out.append(f"{tag}: unknown license")
        if r["category"] not in CATEGORIES:
            out.append(f"{tag}: unknown category")
        if type(r["stars"]) is not int or type(r["code_files"]) is not int:
            out.append(f"{tag}: stars and code_files must be numbers")
        for field, low, high in (("summary", 40, 220), ("best_for", 5, 90), ("cleared", 0, 300)):
            v = r[field]
            if not low <= len(v) <= high or re.search(r"[<>|`\[\]\n\u2014\u2013]|https?:", v):
                out.append(f"{tag}: {field} must be {low} to {high} plain characters, no links, markup or long dashes")
        for field in ("added", "checked"):
            try:
                datetime.date.fromisoformat(r[field])
            except ValueError:
                out.append(f"{tag}: bad {field} date")
        days.setdefault(r["added"], []).append(tag.split("/")[0].lower())
    for day, owners in days.items():
        if len(owners) > PER_DAY:
            out.append(f"{day}: more than {PER_DAY} repos")
        out += [f"{day}: more than {PER_OWNER} repos from {o}" for o in set(owners) if owners.count(o) > PER_OWNER]
    return out


def slug(category):
    return category.lower().replace(" ", "-")


def short(n):
    return str(n) if n < 1000 else f"{n / 1000:.1f}k" if n < 100_000 else f"{n // 1000}k"


def table(repos):
    rows = ["| Repo | What you get | Skills | Stars |", "| :-- | :-- | --: | --: |"]
    return "\n".join(rows + [f"| [**{r['repo']}**]({link(r)}) | {r['summary']} | {len(r['skills'])} | {short(r['stars'])} |" for r in repos])


def outputs():
    """Return {path: content} for every generated file."""
    repos = newest(load(DATA, []))
    total = sum(len(r["skills"]) for r in repos)
    day = repos[0]["added"] if repos else ""
    checked = max((r["checked"] for r in repos), default="")
    out = {}
    out[ROOT / "docs" / "repos.json"] = json.dumps(
        {"updated": checked, "count": len(repos), "skill_count": total,
         "repos": [r | {"url": link(r), "reviewed_url": link(r, r["commit"]), "install": install(r)} for r in repos]},
        separators=(",", ":"), ensure_ascii=False) + "\n"

    index = ["| Category | Repos | What's in it |", "| :-- | --: | :-- |"]
    for c, blurb in CATEGORIES.items():
        group = sorted((r for r in repos if r["category"] == c), key=lambda r: -r["stars"])
        if not group:
            continue
        index.append(f"| [{c}](categories/{slug(c)}.md) | {len(group)} | {blurb} |")
        body = [f"# {c}", "", f"{blurb}. [Back to the main page](../README.md) or [search everything]({SITE}).", ""]
        for r in group:
            names = ", ".join(r["skills"][:12]) + (f" and {len(r['skills']) - 12} more" if len(r["skills"]) > 12 else "")
            code = "No code files in its skills." if not r["code_files"] else f"{r['code_files']} code file{'s' * (r['code_files'] != 1)} in its skills, so read before you run."
            body += [f"## [{r['repo']}]({link(r)})", "", r["summary"], "", f"**Best for:** {r['best_for']}", "",
                     f"**Skills inside ({len(r['skills'])}):** {names}", "", "```bash", install(r), "```", "",
                     f"{short(r['stars'])} stars. License: {r['license']}. {code}" + "".join(f" {n}." for n in r["notes"])
                     + f" Reviewed at [{r['commit'][:7]}]({link(r, r['commit'])}) on {r['added']}.", ""]
            if r["cleared"]:
                body += [f"Reviewer's note on scan warnings: {r['cleared']}", ""]
        out[ROOT / "categories" / f"{slug(c)}.md"] = "\n".join(body)

    readme = (ROOT / "README.md").read_text("utf-8")
    blocks = {
        "count": f"**{len(repos)} repos. {total:,} skills inside them.** Last checked {checked}.",
        "latest": f"Added {day}:\n\n" + table([r for r in repos if r["added"] == day]),
        "top": table(sorted(repos, key=lambda r: -r["stars"])[:25]),
        "categories": "\n".join(index)}
    for key, text in blocks.items():
        pattern = rf"(<!-- {key}:start -->).*?(<!-- {key}:end -->)"
        readme, n = re.subn(pattern, lambda m: f"{m[1]}\n{text}\n{m[2]}", readme, flags=re.S)
        if n != 1:
            die(f"README.md needs exactly one {key} block")
    out[ROOT / "README.md"] = readme

    e = html.escape
    entries = "".join(
        f"<entry><title>{e(r['repo'])}</title><id>{e(link(r))}</id><link href=\"{e(link(r))}\"/>"
        f"<updated>{r['added']}T00:00:00Z</updated><summary>{e(r['summary'])}</summary></entry>\n" for r in repos[:50])
    out[ROOT / "docs" / "feed.xml"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">'
        f"<title>Awesome AI Skills: new today</title><id>{SITE}</id><link href=\"{SITE}\"/>"
        f'<link rel="self" href="{SITE}feed.xml"/><author><name>Awesome AI Skills</name></author>'
        f"<updated>{day or '2026-01-01'}T00:00:00Z</updated>\n{entries}</feed>\n")
    return out


def build():
    out = outputs()
    for path, text in out.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, "utf-8")
    for old in (ROOT / "categories").glob("*.md"):
        if old not in out:
            old.unlink()


def cmd_find():
    known = {r["repo"].lower() for r in load(DATA, []) + load(REMOVED, [])}
    month = (datetime.date.fromisoformat(today()) - datetime.timedelta(days=30)).isoformat()
    base = ["topic:agent-skills", "topic:claude-skills", "topic:claude-code-skills", "topic:codex-skills",
            "topic:ai-skills", "topic:agent-skill", "topic:skill-md", '"agent skills" in:name,description', '"SKILL.md" in:description']
    found = {}
    for q in base + [f"{b} created:>{month}" for b in base[:5]]:
        for i in search(q + " archived:false"):
            if i["full_name"].lower() not in known:
                found[i["full_name"]] = i
    for i in sorted(found.values(), key=lambda i: -i["stargazers_count"])[:250]:
        print(i["full_name"], i["stargazers_count"], "made " + i["created_at"][:10], "pushed " + i["pushed_at"][:10],
              (i["description"] or "")[:110].replace("\n", " "), sep="\t")


def cmd_check():
    repos = load(DATA, [])
    due = sorted(repos, key=lambda r: r["checked"])[:CHECKS_PER_RUN]
    found = look_up([r["repo"] for r in due])
    absent = [r for r in due if r["repo"].lower() not in found]
    if len(absent) > max(3, len(due) // 5):
        die(f"{len(absent)} of {len(due)} repos not found looks like a GitHub problem. Nothing changed.")
    gone, unsure = {}, []
    for r in due:
        item = found.get(r["repo"].lower())
        if item and item["archived"]:
            gone[r["repo"]] = "archived by its owner"
        elif item:
            r["stars"], r["checked"] = item["stargazers_count"], today()
        else:  # search can miss a renamed repo, so ask git before dropping anything
            res = git("ls-remote", link(r), "HEAD", ok_to_fail=True)
            if res.returncode and re.search(r"not found|could not read Username|Authentication failed", res.stderr, re.I):
                gone[r["repo"]] = "deleted or made private"
            else:
                unsure.append(r["repo"])
    if gone:
        save(REMOVED, load(REMOVED, []) + [{"repo": n, "reason": why, "removed": today()} for n, why in gone.items()])
    save(DATA, [r for r in repos if r["repo"] not in gone])
    build()
    print(f"checked {len(due)}: {len(gone)} removed {gone or ''}")
    if unsure:
        print("moved or missing from search, kept for now:", ", ".join(unsure))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("scan", "add"):
        p = sub.add_parser(c)
        p.add_argument("repo")
        if c == "add":
            p.add_argument("--category", required=True, choices=list(CATEGORIES))
            p.add_argument("--summary", required=True)
            p.add_argument("--best-for", required=True)
            p.add_argument("--cleared", default="", help="why every scan warning is harmless, published with the listing")
    for c in ("find", "today", "check", "build", "validate"):
        sub.add_parser(c)
    a = ap.parse_args()

    if a.cmd == "scan":
        facts, names, blocked, warnings = scan(a.repo)
        print(json.dumps({"facts": facts, "descriptions": {k: v[:200] for k, v in names.items()},
                          "blocked": blocked, "warnings": warnings}, indent=1, ensure_ascii=False))
        sys.exit(1 if blocked else 0)
    elif a.cmd == "add":
        repos = load(DATA, [])
        if a.repo.lower() in {r["repo"].lower() for r in load(REMOVED, [])}:
            die("this repo was removed before, see data/removed.json")
        item = look_up([a.repo]).get(a.repo.lower())
        if not item:
            die("GitHub search does not know this repo under that name")
        if item["archived"] or item["fork"]:
            die("archived repos and forks are not listed")
        facts, _, blocked, warnings = scan(item["full_name"])
        if blocked:
            die("not added:\n  " + "\n  ".join(blocked))
        if warnings and not a.cleared:
            die("not added, read these lines first:\n  " + "\n  ".join(warnings))
        repos.append(facts | {"cleared": a.cleared if warnings else "", "stars": item["stargazers_count"], "checked": today(),
                              "category": a.category, "summary": a.summary, "best_for": a.best_for, "added": today()})
        bad = problems(repos)
        if bad:
            die("not added:\n  " + "\n  ".join(bad))
        save(DATA, repos)
        build()
        print(f"added {item['full_name']} ({len(repos)} total)")
    elif a.cmd == "find":
        cmd_find()
    elif a.cmd == "today":
        print(sum(r["added"] == today() for r in load(DATA, [])))
    elif a.cmd == "check":
        cmd_check()
    elif a.cmd == "build":
        build()
    else:
        bad = problems(load(DATA, []))
        if not bad:
            bad = [f"{p.relative_to(ROOT)} is out of date, run: python3 scripts/catalog.py build"
                   for p, text in outputs().items() if not p.exists() or p.read_text("utf-8") != text]
        if bad:
            die("\n  ".join(bad))
        print("all good")


if __name__ == "__main__":
    main()
