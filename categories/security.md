# Security

Reviews, audits and safer code. [Back to the main page](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-ai-skills/).

## [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)

Turns your agent into a security reviewer. Point it at a codebase or a single change and it reports weak spots with the evidence, then checks its own findings.

**Best for:** Teams checking their own code before release

**Skills inside (1):** security-audit

```bash
npx skills add cloudflare/security-audit-skill
```

91.4k stars. License: MIT. 40 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [ff8913c](https://github.com/cloudflare/security-audit-skill/tree/ff8913ca900023b4b50b7d0db54fb9c321d7d29f) on 2026-12-29.

## [trailofbits/skills](https://github.com/trailofbits/skills)

Trail of Bits skills for code audits and vulnerability hunting. Some plugins add hooks or probe live systems, so read each one first and only test what you are allowed to.

**Best for:** Developers and auditors who want a serious second pass on security

**Skills inside (98):** address-sanitizer, adjudicate-regression, aflpp, agentic-actions-auditor, algorand-vulnerability-scanner, atheris, audit-augmentation, audit-context-building, audit-prep-assistant, burpsuite-project-parser, c-review, cairo-vulnerability-scanner and 86 more

```bash
npx skills add trailofbits/skills
```

9.2k stars. License: CC-BY-SA-4.0. 121 code files in its skills, so read before you run. Its plugin version includes hooks, which run on their own. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [c8b8821](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5) on 2026-12-30.

Reviewer's note on scan warnings: The flagged lines are official tool installers, one install step inside a sandbox container that the skill discloses, and attack or detection examples used to teach auditors what to look for.
