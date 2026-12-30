---
name: apimaster-product-images
description: Plan or run a batch of product photos with the APIMaster Images API. Use for SKU lists, multi-product catalog shots and recovery of interrupted batches. For one supplied image without a batch, prefer the image editing workflow.
---

# Product photos by SKU

Turn the brief into one row per SKU and view. Preserve the user's source assets, model choice and budget. A request for sample code or a quote only needs a plan.

## Plan the batch

1. Record the SKU, view, input file (if any), required dimensions, background, output name and product features to preserve. For real products, use an approved photo when exact packaging, label text or geometry matters. Flag missing files and duplicate output names.
2. Check the [model's supported inputs](https://apimaster.ai/docs/en/api/images/gpt-image-2) and [current price](https://apimaster.ai/?model=gpt-image-2.5-flare) for the requested model, size and options. A starting price only establishes a lower bound. Multiply the applicable per-image price by the output count. If the route or price is unknown, mark the estimate unconfirmed.
3. Present the plan and cost before paid work. Stay within the authorized count and spend. For a new look, propose a single proof from that count before the rest. Keep customer images private and never upload them to a public host as a shortcut.

Example input — two approved source files, one square white-background shot each.

| SKU | Source | Preserve | Output |
| --- | --- | --- | --- |
| T01 | red-kettle.png | blue handle and spout | T01-front.png |
| T02 | green-kettle.png | copper lid | T02-front.png |

A proof for T01 leaves one output in the plan. Match the extension to the actual downloaded format.

## Create one job per row

Use the [Images API](https://apimaster.ai/docs/en/api/images) with the user's APIMaster key from a secret store or `APIMASTER_API_KEY`. Send the Bearer header only to the configured APIMaster API. Keep credentials, private inputs and signed result URLs out of reports.

- With a source file, use multipart `POST https://apimaster.ai/v1/images/edits/async`. Attach the file bytes in `image` with the model, prompt, supported size and `n=1`. Describe the change and the invariants. For T01, use “Replace the background with seamless white. Keep the blue handle, spout shape and printed logo intact. Center the kettle and retain a soft contact shadow.”
- For an original concept with no source, use JSON `POST https://apimaster.ai/v1/images/generations/async`. Example body for a new design only.

```json
{"model":"gpt-image-2.5-flare","prompt":"Square studio shot of a red ceramic kettle with a blue handle on white, soft contact shadow, no text.","size":"1024x1024","n":1}
```

Before sending, persist a fresh random `Idempotency-Key` per row, a fingerprint of the inputs and a local status. Disable automatic paid retries. Save the returned request and task IDs immediately. Check both object and array forms of `data`. Poll `GET /v1/tasks/{task_id}?model={model}` with bounded backoff. If the wait expires, leave the job resumable.

## Resume without duplicating a charge

Consult the [image receipt rules](https://apimaster.ai/docs/en/api/images/idempotency). With the same account and original key header, read `GET /v1/image-submissions/by-key`. For an accepted request, fetch `GET /v1/image-submissions/by-key/response` and follow the original task. A timeout, HTTP 404, missing result or uncertain receipt does not establish rejection. Keep those rows on hold. Only propose a new attempt after the receipt explicitly permits retry and replacement with final zero net charge, within the user's authorization.

Verify the downloaded file opens, check dimensions, SKU and requested features, and report each row separately. Example after an interruption — `T01 · saved · T01-front.png`, `T02 · pending · task_002 · resume polling`. Keep completed rows out of the next run.
