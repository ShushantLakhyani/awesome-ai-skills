# DevOps and Cloud

Deploys, infrastructure and platforms. [Back to the main page](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-ai-skills/).

## [google/skills](https://github.com/google/skills)

Google's own skills, mostly for Google Cloud. Many ask the agent to tag calls to Google with the skill name for usage counting, which you can tell it to skip. Some tasks create billable resources.

**Best for:** Anyone building or running things on Google Cloud

**Skills inside (244):** agent-platform-access-audit, agent-platform-agent-registry, agent-platform-alert-configuration, agent-platform-architecture, agent-platform-autorater-customization, agent-platform-deploy, agent-platform-endpoint-management, agent-platform-eval-flywheel, agent-platform-inference, agent-platform-migrate-from-ai-studio, agent-platform-model-registry, agent-platform-prompt-management and 232 more

```bash
npx skills add google/skills
```

28.0k stars. License: Apache-2.0. 319 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [aa26401](https://github.com/google/skills/tree/aa26401c87c91299c5482fe141509b6f802979a5) on 2026-12-30.

Reviewer's note on scan warnings: The flagged lines are Google's Genkit installer, a read-only check sent to your own VM as base64, a fake attack prompt for testing Model Armor, and two rules about how to report results to you.
