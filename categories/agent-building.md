# Agent Building

Make agents, tools and your own skills. [Back to the main page](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-ai-skills/).

## [huggingface/skills](https://github.com/huggingface/skills)

Hugging Face's official skills for models, datasets, training and deployment. Training jobs, hardware and cloud hosting can cost real money, so watch what gets launched.

**Best for:** People training or serving open models

**Skills inside (23):** hf-cli, hf-cloud-aws-context-discovery, hf-cloud-python-env-setup, hf-cloud-sagemaker-deployment-planner, hf-cloud-sagemaker-iam-preflight, hf-cloud-sagemaker-production-defaults, hf-cloud-serving-image-selection, hf-jobs, hf-mem, hf-sandbox, hf-share-trace, hf-space-artifact and 11 more

```bash
npx skills add huggingface/skills
```

11.6k stars. License: Apache-2.0. 30 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [a59341a](https://github.com/huggingface/skills/tree/a59341a672191f53d63157755606af3c3c3b2194) on 2026-12-31.

Reviewer's note on scan warnings: Two flagged lines are Hugging Face's own command line installer. The third lets the agent read local AWS config files, read only, to list profiles. Those files can hold secret keys.

## [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)

Checks your own skills for quality and safety problems and tests whether they actually help. Deeper tests send skill content to a model you choose and can cost money.

**Best for:** People who write skills and want proof they work

**Skills inside (9):** api-caller, calculator, create-custom-grader, receivables-aging, revenue-retention, shared-answer-key, skillevaluator, task-list, text-analyzer

```bash
npx skills add NVIDIA/SkillEvaluator
```

6.0k stars. License: Apache-2.0. 11 code files in its skills, so read before you run. Some skills can use an API key or token. Some skills mention network requests. Reviewed at [99f5f64](https://github.com/NVIDIA/SkillEvaluator/tree/99f5f645639ef0b42c697773fee16c6d5d4b5e23) on 2027-01-02.
