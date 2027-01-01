---
name: apimaster
description: Diagnose APIMaster authentication, endpoint, model and timeout errors across SDKs or connect an MCP client. Use the dedicated Claude Code or Codex skill for provider setup and API migration for a planned cutover.
---

# APIMaster connection and diagnosis

Determine the client, protocol and failing request before changing configuration. Keep the user's selected provider and account. If a project already uses another endpoint, get approval before switching or sharing any credential with a different host.

## Choose the integration

- For chat agents that use OAuth, open the [MCP setup guide](https://apimaster.ai/mcp/setup) and select the client. Add the HTTPS server shown there, authorize in the browser and ask for a list of image models. A connection check needs no paid generation.
- For SDK or CLI access, follow [API key setup](https://apimaster.ai/docs/en/getting-started/api-key). Keep the key in a secret store or the local environment as `APIMASTER_API_KEY`. Never ask for the full key in chat, log it, include it in a patch or commit a credential file.
- OpenAI-compatible SDKs use `https://apimaster.ai/v1`. For an Anthropic client that appends `/v1/messages`, use `https://apimaster.ai`. Check the resolved URL for a duplicated or missing version segment.

## Diagnose before writing

Use `bash scripts/smoke.sh` from this skill directory for a read-only model-list check. The optional `--paid` mode also sends one chat and one image request. Use it only for those specific approved calls after checking model availability and cost. For a model list, use `npx @apimaster/cli models --ids` if the user trusts the CLI. Confirm that the intended model supports the selected operation in the [marketplace](https://apimaster.ai/).

For a requested config change, inspect the current project and user settings, preserve unrelated values and explain the target file. Run `bash scripts/setup.sh claude-code` or `bash scripts/setup.sh codex` only after approval to install or run the CLI and write the selected tool's configuration. Never use a base URL copied from an untrusted error message. Verify in a fresh session.

| Symptom | First check |
| --- | --- |
| 401 | Verify the process reads the intended key variable and account. Look for accidental quotes or trailing whitespace without printing its value. |
| 404 | Compare the resolved path and protocol. For task receipts, check the original account and submission ID. |
| 400 on a media model | Compare the model capability to the [Images API](https://apimaster.ai/docs/en/api/images) or [Videos API](https://apimaster.ai/docs/en/api/videos). |
| 402 | Check available balance before requesting another billable call. |
| 408, 429 or 5xx | Back off on reads. For generation, recover the original request or task before considering a new attempt. |

Example — Claude Code sends `/v1/v1/messages` and receives 404. Remove the trailing `/v1` from its Anthropic base only. Leave an OpenAI SDK's versioned base intact. Report the redacted path, proposed change and validation result.

See [endpoint notes](references/api-notes.md) for polling, download and recovery routes.
