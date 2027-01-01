---
name: apimaster-codex
description: Configure Codex CLI with an isolated APIMaster Responses provider, diagnose config.toml and model selection, or restore the previous Codex configuration without overwriting sign-in data.
---

# Use an APIMaster provider in Codex

Clarify whether the user wants to change inference, add the APIMaster skills, or [connect an MCP server](https://apimaster.ai/mcp/setup). Only the inference change needs this provider configuration. Confirm before changing the active provider or sending project context.

## Plan a reversible test

Inspect the installed Codex version and effective `CODEX_HOME`. Preserve the current `config.toml`, `auth.json`, profiles, managed restrictions and login. Never display their secrets. Prefer a fresh, private test directory for the CLI and an empty working folder. Keep the user's existing approval and sandbox requirements.

Choose a [model available to the account](https://apimaster.ai/docs/en/api/models) that supports Responses. Use the exact ID in place of the example placeholder. Set `APIMASTER_API_KEY` securely in the intended process environment using a dedicated [API key](https://apimaster.ai/docs/en/getting-started/api-key).

```toml
model = "REPLACE_WITH_VERIFIED_MODEL_ID"
model_provider = "apimaster"

[model_providers.apimaster]
name = "APIMaster"
base_url = "https://apimaster.ai/v1"
wire_api = "responses"
env_key = "APIMASTER_API_KEY"
```

Keep the top-level keys above any tables. Use one authentication scheme. Do not add a literal secret, command-backed auth or `requires_openai_auth` to this environment-key configuration. Check the installed version against the [Codex provider reference](https://developers.openai.com/codex/config-reference/).

## Verify without modifying the default profile

1. With permission, save the resolved TOML as `config.toml` inside the temporary home. Point only the test process at that directory. For a POSIX shell, `CODEX_HOME="$test_home" codex --version` checks the executable. It does not verify credentials or network access.
2. Validate TOML locally. Verify that the selected provider exists exactly once and resolves to `https://apimaster.ai/v1/responses` after the client appends the operation. For an unsupported setting, check [Codex setup](https://apimaster.ai/docs/en/cli/codex) for the user's client version.
3. Open Codex with the same temporary home only when approved. Confirm the active provider and model before sending any prompt. A paid test should use a short non-sensitive request outside the project.
4. On 401 check the environment visible to that process. On 404 check duplicated path segments, model availability and Responses support. Never redirect to another provider automatically.

Exit the test process to return to the original home. For [Codex Desktop](https://apimaster.ai/docs/en/agents/codex-desktop), verify its actual config location and environment separately. A GUI launched outside the shell may not inherit the key. Show a proposed persistent change and rollback path before writing.
