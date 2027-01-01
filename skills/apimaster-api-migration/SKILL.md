---
name: apimaster-api-migration
description: Migrate an existing OpenAI-compatible or Anthropic-compatible application to APIMaster. Map protocol and model differences, stage a controlled cutover, and design rollback without replaying paid jobs.
---

# Migrate a client without losing in-flight work

Start with a read-only inventory. Identify the SDK, protocol, base URL path, authentication variable names, exact model IDs, required features and deployment scope. Never request or print existing tokens. Confirm which workloads and data may move. Keep the original endpoint, credentials and configuration available for rollback.

## Map each call

| Existing call | APIMaster mapping | Compare before cutover |
| --- | --- | --- |
| OpenAI Chat Completions | [Chat API](https://apimaster.ai/docs/en/api/chat-completions) · `https://apimaster.ai/v1/chat/completions` | Tool arguments, streaming deltas, usage and finish reasons |
| OpenAI Responses | [Compatibility guide](https://apimaster.ai/docs/en/guides/openai-compatible-api) · `https://apimaster.ai/v1/responses` | Model support, output items, conversation state and storage assumptions |
| Anthropic Messages | [Messages guide](https://apimaster.ai/docs/en/guides/anthropic-api) · `https://apimaster.ai/v1/messages` | System prompt, content blocks, tool results and stop reasons |
| Media tasks | [Images](https://apimaster.ai/docs/en/api/images) or [videos](https://apimaster.ai/docs/en/api/videos) | Payload type, receipt identity, polling and download endpoints |

For clients that append the operation, set the OpenAI SDK base to `https://apimaster.ai/v1` and the Anthropic SDK base to `https://apimaster.ai`. Inspect the resolved request path using a mock before sending traffic. Check the [model list](https://apimaster.ai/docs/en/api/models). Model-name similarity does not establish feature compatibility.

## Example application boundary

For a Python application already using the OpenAI SDK, isolate the candidate client behind its own feature flag. Constructing this object sends no application request.

```python
import os
from openai import OpenAI

candidate = OpenAI(
    base_url="https://apimaster.ai/v1",
    api_key=os.environ["APIMASTER_API_KEY"],
    max_retries=0,
)
```

Preserve the old client separately. Test with sanitized, synthetic fixtures for a normal answer, a tool call, a fragmented stream, a rate limit and a timeout. Disable side effects when replaying tool fixtures. Compare shapes and application invariants, since generated wording can differ.

## Cut over and roll back

- Present a per-workload compatibility table, expected cost and unresolved gaps. Agree on canary scope, error and latency thresholds and spend limits. Require explicit approval for billable tests and live routing changes. Never mirror private traffic by default.
- Route only approved new requests. Keep an application-level record of origin, model, job ID and request identity. Poll existing tasks with their original service. An idempotency key cannot prevent a duplicate charge across providers.
- Stop the canary when a threshold is breached. Restore the original client for new work, drain outstanding tasks at their original origin and reconcile receipts before proposing retries. Report what changed, which calls passed and which remain unverified.
