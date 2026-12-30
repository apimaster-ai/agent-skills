# APIMaster Agent Skills

Choose one of ten [APIMaster](https://apimaster.ai/) workflows. Start with a quote or a configuration check before authorizing generation.

| Skill | Example request | Guide |
| --- | --- | --- |
| [apimaster](skills/apimaster/SKILL.md) | “Claude Code returns 404 but my SDK works. Compare the paths without making a paid request.” | [API key setup](https://apimaster.ai/docs/en/getting-started/api-key) |
| [apimaster-product-images](skills/apimaster-product-images/SKILL.md) | “Plan a white-background shot for each SKU. Preserve the printed labels and quote the batch before generating.” | [Images API](https://apimaster.ai/docs/en/api/images) |
| [apimaster-image-to-video](skills/apimaster-image-to-video/SKILL.md) | “Animate this cup photo for five seconds. Keep the logo still. Recover the previous job if one already exists.” | [Videos API](https://apimaster.ai/docs/en/api/videos) |
| [apimaster-image-generation](skills/apimaster-image-generation/SKILL.md) | “Draft a widescreen bicycle banner with space on the left for copy.” | [Image generation](https://apimaster.ai/docs/en/api/images/gpt-image-2) |
| [apimaster-image-editing](skills/apimaster-image-editing/SKILL.md) | “Replace the wall in this photo and preserve the lamp and lettering.” | [Image edits](https://apimaster.ai/docs/en/api/images) |
| [apimaster-text-to-video](skills/apimaster-text-to-video/SKILL.md) | “Plan a five-second paper boat clip from a written brief.” | [Seedance](https://apimaster.ai/docs/en/api/videos/seedance-2.5) |
| [apimaster-model-pricing](skills/apimaster-model-pricing/SKILL.md) | “Estimate the cost of six 2K images without generating them.” | [Public prices](https://apimaster.ai/) |
| [apimaster-claude-code](skills/apimaster-claude-code/SKILL.md) | “Try Claude Code in a single shell without changing my settings.” | [Claude Code](https://apimaster.ai/docs/en/cli/claude-code) |
| [apimaster-codex](skills/apimaster-codex/SKILL.md) | “Prepare an isolated Codex Responses provider and keep my existing login.” | [Codex](https://apimaster.ai/docs/en/cli/codex) |
| [apimaster-api-migration](skills/apimaster-api-migration/SKILL.md) | “Plan a reversible SDK migration and keep outstanding jobs on their original service.” | [API compatibility](https://apimaster.ai/docs/en/guides/openai-compatible-api) |

## Install

Choose one installation method. All ten skills are free to install. Media generation uses a paid APIMaster account. Installing the bundle does not change your provider settings or run the setup scripts.

The examples below use the [official APIMaster repository](https://github.com/apimaster-ai/agent-skills). If you are installing from a fork, replace `apimaster-ai/agent-skills` with its GitHub owner and repository name in each command. To check the public distribution fork before installation, run `npx skills add lisaluoyf/agent-skills --list`. You should see all ten skills in the table above.

### Claude Code

In a Claude Code session, add the public marketplace and install its plugin.

```text
/plugin marketplace add apimaster-ai/agent-skills
/plugin install apimaster@apimaster-skills
```

### Codex

Use the same marketplace in the Codex CLI.

```bash
codex plugin marketplace add apimaster-ai/agent-skills
codex plugin add apimaster@apimaster-skills
```

### Gemini CLI

```bash
gemini extensions install https://github.com/apimaster-ai/agent-skills
```

### Individual skills

List the ten skills, then install only the one you need. For example, to install the product photo workflow, run the second command.

```bash
npx skills add apimaster-ai/agent-skills --list
npx skills add apimaster-ai/agent-skills --skill apimaster-product-images
```

For a manual project installation, copy the selected folder from `skills/` into `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Preserve the folder name and any included scripts and references. The previous `claude/apimaster/` directory is a compatibility copy. Install the setup skill from one location only. Existing projects using [codex/AGENTS.md](codex/AGENTS.md) can keep their project instructions.

If your client supports OAuth, the [MCP installation guide](https://apimaster.ai/mcp/setup) covers Claude, Cursor, Codex and ChatGPT. Check the connector's media capabilities before attempting reference-image workflows.

## Estimate a workload

From a checkout, use Python 3 to read anonymous public rates. The calculator sends only the model ID. It never starts a generation.

```bash
python3 skills/apimaster-model-pricing/scripts/quote.py gpt-image-2 image --variant 2K --count 6
```

## Check a connection

Provide `APIMASTER_API_KEY` through your environment or secret manager. Never paste a key into a public issue. From the repository root, run the read-only model list check.

```bash
bash skills/apimaster/scripts/smoke.sh
```

The optional `--paid` flag adds one chat and one image call. Check the [model prices](https://apimaster.ai/) first. The setup script runs the APIMaster CLI via npx and writes the selected tool's configuration. Review changes before running it.

## Maintenance

Edit the setup skill in `skills/apimaster/` and keep its compatibility copy in sync. Run `python3 tests/check.py` for offline checks. The fixtures use no credentials or network.

## License

[MIT](LICENSE)
