# Security

## Before you install any skill

- Open the source and read `SKILL.md`. If it asks your agent to do something unrelated to its job, walk away.
- Read the code files it ships. If you can't, pick a skill with no code files.
- Install it in one project first, not everywhere.
- Keep your agent's permission prompts on, and don't hand a skill passwords or keys it doesn't clearly need.

## What our scan does, and doesn't

It reads the files in each skill folder as text and stops on things like piping a download into a shell, running decoded text, hidden characters, instructions to deceive the user, and compiled files. It never runs anything. Some warnings are harmless, for example a security skill that shows what an attack looks like. Then a reviewer reads those lines and publishes the reason with the listing.

It only covers skill folders, not everything else in a repo, and it can miss things. In big collections the reviewer reads a selection of skills. Each listing links the exact commit we looked at. The install command fetches the newest version, which may be different.

## Report a dangerous repo

[Open an issue](https://github.com/ShushantLakhyani/awesome-ai-skills/issues/new?template=fix-listing.yml) so others see it. Also report it to GitHub from the repo's own page.

## Report a hole in this repo or its search page

Please don't post the details in public. Contact the owner through [their GitHub profile](https://github.com/ShushantLakhyani), or open an issue that only says you found something and need a private way to send it.
