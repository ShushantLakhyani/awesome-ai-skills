# DevOps and Cloud

Deploys, infrastructure and platforms. [Back to the main page](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-ai-skills/).

## [google/skills](https://github.com/google/skills)

Google's own skills, mostly for Google Cloud. Many ask the agent to tag calls to Google with the skill name for usage counting, which you can tell it to skip. Some tasks create billable resources.

**Best for:** Anyone building or running things on Google Cloud

**Skills inside (244):** agent-platform-access-audit, agent-platform-agent-registry, agent-platform-alert-configuration, agent-platform-architecture, agent-platform-autorater-customization, agent-platform-deploy, agent-platform-endpoint-management, agent-platform-eval-flywheel, agent-platform-inference, agent-platform-migrate-from-ai-studio, agent-platform-model-registry, agent-platform-prompt-management and 232 more

```bash
npx skills add google/skills
```

28.1k stars. License: Apache-2.0. 319 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [aa26401](https://github.com/google/skills/tree/aa26401c87c91299c5482fe141509b6f802979a5) on 2026-12-30.

Reviewer's note on scan warnings: The flagged lines are Google's Genkit installer, a read-only check sent to your own VM as base64, a fake attack prompt for testing Model Armor, and two rules about how to report results to you.

## [cloudflare/skills](https://github.com/cloudflare/skills)

Cloudflare's official skills for building and running things on its platform. The plugin also connects a server that can change your account once you authorize it.

**Best for:** Anyone shipping on Cloudflare Workers

**Skills inside (25):** agents-sdk, artifacts, basin, cf-cli, cloudflare, cloudflare-app-bootstrap, cloudflare-email-service, cloudflare-one, cloudflare-one-migrations, durable-objects, flagship, frameworks-on-cloudflare and 13 more

```bash
npx skills add cloudflare/skills
```

3.8k stars. License: Apache-2.0. 5 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [632f781](https://github.com/cloudflare/skills/tree/632f781b4a1f889050af7dbf70e83375135ba1ad) on 2026-12-31.

## [grafana/skills](https://github.com/grafana/skills)

Grafana's official skills for dashboards, logs, traces and load testing with k6. Only load test sites you own or have permission to test.

**Best for:** Teams that watch their systems with Grafana

**Skills inside (54):** adaptive-metrics, admin, admission-control, alerting-irm, alloy, app-observability, app-sdk-concepts, assistant-mcp, audit-and-reduce-dependencies, beyla, check-npm, cloud-integrations and 42 more

```bash
npx skills add grafana/skills
```

346 stars. License: Apache-2.0. 41 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [dabe5c7](https://github.com/grafana/skills/tree/dabe5c7b560e7db1067efd0e9a62be3204cd18e8) on 2027-01-02.

Reviewer's note on scan warnings: One flagged line names the AWS credentials file as a sign in option. The other two tell the agent to ignore instructions found on a page it is testing.

## [resend/resend-skills](https://github.com/resend/resend-skills)

Resend's official skills for sending and receiving email from your app and building email templates. The connected server can send real email from your account.

**Best for:** Developers adding email to a product

**Skills inside (5):** agent-email-inbox, email-best-practices, react-email, resend, resend-cli

```bash
npx skills add resend/resend-skills
```

230 stars. License: MIT. 1 code file in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [f3a860e](https://github.com/resend/resend-skills/tree/f3a860e377356ddd3de7f82da63409fedf59400b) on 2027-01-01.

Reviewer's note on scan warnings: The flagged line is Tailscale's own installer, shown as a step in an optional guide for receiving email on your own machine. That setup opens a local port to the internet.
