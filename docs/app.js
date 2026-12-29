"use strict";
const $ = (id) => document.getElementById(id);
const el = (tag, cls, text) => {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  if (text) node.textContent = text;
  return node;
};
const PAGE = 60;
let repos = [];
let shown = PAGE;

const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
const short = (n) => (n < 1000 ? String(n) : n < 100000 ? `${(n / 1000).toFixed(1)}k` : `${Math.floor(n / 1000)}k`);

// Skills whose name matches the search come first, so you can see why a repo showed up.
function inside(r, words) {
  const hit = (name) => words.some((w) => name.toLowerCase().includes(w));
  const hits = words.length ? r.skills.filter(hit) : [];
  const names = [...hits, ...r.skills.filter((n) => !hits.includes(n))].slice(0, 6);
  const p = el("p", "inside", `${plural(r.skills.length, "skill")}: `);
  names.forEach((n, i) => p.append(i ? ", " : "", hits.includes(n) ? el("b", "", n) : n));
  if (r.skills.length > names.length) p.append(` and ${r.skills.length - names.length} more`);
  return p;
}

function card(r, words) {
  const li = el("li");
  const h = el("h2");
  const a = el("a", "", r.repo);
  a.href = r.url;
  h.append(a);
  const row = el("div", "cmd");
  const cmd = el("code", "", r.install);
  cmd.tabIndex = 0;
  const copy = el("button", "", "Copy");
  copy.type = "button";
  copy.setAttribute("aria-label", `Copy install command for ${r.repo}`);
  copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(r.install);
      copy.textContent = "Copied";
    } catch {
      getSelection().selectAllChildren(cmd);
      copy.textContent = "Selected";
    }
    setTimeout(() => { copy.textContent = "Copy"; }, 1500);
  });
  row.append(cmd, copy);
  const code = r.code_files ? plural(r.code_files, "code file") : "No code files";
  li.append(h, el("p", "", r.summary), el("p", "meta", `Best for: ${r.best_for}`), inside(r, words),
    el("p", "meta", [`${short(r.stars)} stars`, r.category, r.license, code].join(" · ")));
  if (r.notes.length) li.append(el("p", "meta", r.notes.join(". ") + "."));
  if (r.cleared) li.append(el("p", "warn", `Scan warnings, reviewed: ${r.cleared}`));
  li.append(row);
  return li;
}

function render() {
  const query = $("q").value.trim();
  const words = query.toLowerCase().split(/\s+/).filter(Boolean);
  const cat = $("cat").value;
  const found = repos.filter((r) =>
    (!cat || r.category === cat) && (!$("nocode").checked || !r.code_files) && words.every((w) => r.text.includes(w)));
  const sorts = {
    stars: (a, b) => b.stars - a.stars,
    new: (a, b) => b.added.localeCompare(a.added),
    skills: (a, b) => b.skills.length - a.skills.length,
  };
  found.sort(sorts[$("sort").value]);
  $("list").replaceChildren(...found.slice(0, shown).map((r) => card(r, words)));
  $("status").textContent = found.length
    ? `${found.length} of ${plural(repos.length, "repo")}`
    : "Nothing matches yet. Try a shorter word, or clear the filters.";
  if (found.length > shown) {
    const li = el("li");
    const more = el("button", "", "Show more");
    more.type = "button";
    more.addEventListener("click", () => { shown += PAGE; render(); });
    li.append(more);
    $("list").append(li);
  }
  const params = new URLSearchParams();
  if (query) params.set("q", query);
  if (cat) params.set("category", cat);
  history.replaceState(null, "", params.size ? `?${params}` : location.pathname);
}

async function start() {
  try {
    const res = await fetch("repos.json");
    if (!res.ok) throw new Error(res.status);
    repos = (await res.json()).repos;
  } catch {
    $("status").textContent = "The list didn't load. Refresh the page to try again.";
    return;
  }
  for (const r of repos) r.text = [r.repo, r.summary, r.best_for, r.category, ...r.skills].join(" ").toLowerCase();
  for (const c of [...new Set(repos.map((r) => r.category))].sort()) $("cat").append(new Option(c, c));
  const params = new URLSearchParams(location.search);
  $("q").value = params.get("q") || "";
  $("cat").value = params.get("category") || "";
  if ($("cat").selectedIndex < 0) $("cat").value = "";
  for (const id of ["q", "cat", "sort", "nocode"]) $(id).addEventListener("input", () => { shown = PAGE; render(); });
  render();
}
start();
