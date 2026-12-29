# Add a repo

**The easy way:** [fill in this form](https://github.com/ShushantLakhyani/awesome-ai-skills/issues/new?template=submit-repo.yml). The daily run looks at suggestions first. If the repo passes, it's listed and your issue closes on its own.

**What gets in:** a public GitHub repo with at least one real `SKILL.md`, a license, and a job it does well.

**What doesn't:** lists of links with no skills inside, copies of somebody else's work, wrappers around a one-line prompt, and anything built to harm, deceive or spam people. Payment never gets a repo listed.

Suggesting your own work is fine. Just say it's yours.

## Prefer a pull request?

You need Python 3.10 or newer and git. A `GH_TOKEN` in your environment helps with GitHub's rate limits, but it's optional.

```bash
python3 scripts/catalog.py add OWNER/REPO --category "Design and Frontend" --summary "What you get, in plain words and at least 40 characters." --best-for "who should grab it"
```

```bash
python3 scripts/catalog.py validate
```

Don't edit the lists by hand. They're built from `data/repos.json`. Write the summary yourself instead of copying the author's.

By contributing, you agree that your contribution is under this repo's [MIT License](LICENSE). Be kind to people here. Harassment, spam and personal attacks get removed.
