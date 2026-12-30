---
name: apimaster-image-generation
description: Create a new image from text with APIMaster GPT Image 2, prepare an async generation request, or resume a text-to-image job. Use when there is no input photo or SKU batch.
---

# Generate a new image

Separate a prompt or code request from permission to spend. For an existing task or an interrupted submission, start at **Recover**. For a supplied photo that must influence the pixels, use the [image editing endpoint](https://apimaster.ai/docs/en/api/images/gpt-image-2) instead.

## Compose one proof

Capture subject, composition, intended crop, exact lettering, reserved space and exclusions. Choose a single aspect ratio based on delivery. For a paid run confirm the [model and rate](https://apimaster.ai/?model=gpt-image-2), count, supported resolution and spend limit. Preserve the user's model choice. An advertised starting rate may cover a different tier.

Example for a widescreen launch banner on a route accepting ratio and resolution separately. Use the [Images API](https://apimaster.ai/docs/en/api/images) with JSON at `POST https://apimaster.ai/v1/images/generations/async`.

```json
{
  "model": "gpt-image-2",
  "prompt": "Wide editorial photograph of an orange folding bicycle beside a pale concrete wall. Place the bike in the right half. Leave the left 40 percent empty for a headline. Soft side light, no lettering.",
  "size": "16:9",
  "resolution": "2k",
  "quality": "high",
  "n": 1
}
```

Avoid unrequested output options. Do not silently replace a rejected size with another ratio. For exact typography, consider generating the background and typesetting separately.

## Send once

Before each approved output, save a unique UUID as `Idempotency-Key` and retain a fingerprint of the exact JSON privately. Send the key in the request header. Read `APIMASTER_API_KEY` from a secure environment and use Bearer authentication only at the APIMaster origin. Disable automatic POST retries. Persist the submission, request and task IDs immediately.

## Recover

- With a task ID, poll `GET /v1/tasks/{task_id}?model=gpt-image-2` with bounded backoff. Match the model to the original job. Inspect object and array forms of `data`, nested task status and `result`. HTTP 200 alone is insufficient.
- With only the original key, follow the [receipt procedure](https://apimaster.ai/docs/en/api/images/idempotency) using `GET /v1/image-submissions/by-key` and, once accepted, `GET /v1/image-submissions/by-key/response` with the same account and key header. A timeout or missing receipt is unresolved. Do not start another job.
- Download a completed result privately without forwarding credentials to an external host. Check that it opens, inspect the actual dimensions and verify the reserved headline area. Report the saved path or resumable ID. A revision consumes a separate output.
