---
name: apimaster-claude-code
description: Configure Claude Code CLI for APIMaster's Anthropic Messages endpoint, isolate credentials for a terminal session, resolve competing auth settings and roll back a provider change.
---

# Connect Claude Code

First distinguish changing the chat provider from installing a tool. To keep Claude Code on its existing provider and add media tools, follow [MCP setup](https://apimaster.ai/mcp/setup) and leave inference settings alone.

## Check effective settings

Inspect the installed CLI version, active workspace and which environment variable names are set. Look for conflicts in user, project and managed settings without printing tokens. Respect managed policy. Record the prior provider and model, and get permission before switching providers, editing files or sending any prompt. Keep secrets outside the repository.

For [Claude Code](https://apimaster.ai/docs/en/cli/claude-code), use the APIMaster origin without a version suffix. The client adds `/v1/messages`. Verify the exact model with the account's [model list](https://apimaster.ai/docs/en/api/models) before selecting it. A model list check does not prove generation access.

## Try an isolated terminal session

Obtain a dedicated [API key](https://apimaster.ai/docs/en/getting-started/api-key) through a secret manager. For a POSIX shell with tracing off, use the following only after the provider change is approved. Check the installed client's [environment settings](https://apimaster.ai/docs/en/guides/claude-code). Do not combine competing auth variables.

```bash
(
  set +x
  : "${APIMASTER_API_KEY:?Load the APIMaster key in this shell first}"
  unset ANTHROPIC_API_KEY CLAUDE_CODE_OAUTH_TOKEN
  export ANTHROPIC_BASE_URL=https://apimaster.ai
  export ANTHROPIC_AUTH_TOKEN="$APIMASTER_API_KEY"
  claude
)
```

On Windows, apply the same variable names only in a fresh PowerShell process and close it after testing. Avoid writing secrets to shell history, project settings or source control.

## Verify and roll back

Use a neutral test directory. Check the effective model and origin without exposing credentials. Only send a short non-sensitive test if the user accepts its cost. Do not start a paid probe for a setup-only request.

| Symptom | Next check |
| --- | --- |
| Login prompt or 401 | Inspect credential precedence and the selected account. Stop if another auth source overrides the requested provider. |
| 404 at `/v1/v1/messages` | Remove the duplicate version suffix in the Claude-specific base only. |
| 403 or model unavailable | Check model access and permissions before proposing a different model. |

Exiting the subshell restores its parent environment. For a persistent change, show a minimal settings diff first, preserve other keys, and keep a private backup. Verify in a fresh session and report only the model, host and test outcome.
