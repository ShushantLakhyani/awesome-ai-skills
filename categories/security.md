# Security

Reviews, audits and safer code. [Back to the main page](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-ai-skills/).

## [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)

Turns your agent into a security reviewer. Point it at a codebase or a single change and it reports weak spots with the evidence, then checks its own findings.

**Best for:** Teams checking their own code before release

**Skills inside (1):** security-audit

```bash
npx skills add cloudflare/security-audit-skill
```

91.7k stars. License: MIT. 40 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [ff8913c](https://github.com/cloudflare/security-audit-skill/tree/ff8913ca900023b4b50b7d0db54fb9c321d7d29f) on 2026-12-29.

## [trailofbits/skills](https://github.com/trailofbits/skills)

Trail of Bits skills for code audits and vulnerability hunting. Some plugins add hooks or probe live systems, so read each one first and only test what you are allowed to.

**Best for:** Developers and auditors who want a serious second pass on security

**Skills inside (98):** address-sanitizer, adjudicate-regression, aflpp, agentic-actions-auditor, algorand-vulnerability-scanner, atheris, audit-augmentation, audit-context-building, audit-prep-assistant, burpsuite-project-parser, c-review, cairo-vulnerability-scanner and 86 more

```bash
npx skills add trailofbits/skills
```

9.3k stars. License: CC-BY-SA-4.0. 121 code files in its skills, so read before you run. Its plugin version includes hooks, which run on their own. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [c8b8821](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5) on 2026-12-30.

Reviewer's note on scan warnings: The flagged lines are official tool installers, one install step inside a sandbox container that the skill discloses, and attack or detection examples used to teach auditors what to look for.

## [ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills)

Technique notes for capture the flag challenges across web, crypto, reverse engineering and forensics. Use them only on challenges and systems you are allowed to test.

**Best for:** People practicing security through competitions

**Skills inside (12):** ctf-ai-ml, ctf-crypto, ctf-forensics, ctf-malware, ctf-misc, ctf-osint, ctf-pwn, ctf-reverse, ctf-similar-search, ctf-web, ctf-writeup, solve-challenge

```bash
npx skills add ljagiello/ctf-skills
```

4.0k stars. License: MIT. 8 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [0e29246](https://github.com/ljagiello/ctf-skills/tree/0e29246660da8f9b804a26d32b29b8f63ceaf55f) on 2027-01-01.

Reviewer's note on scan warnings: The flagged lines are sample attack strings aimed at practice targets, shown as study material. None of them tells your own agent to do anything.
