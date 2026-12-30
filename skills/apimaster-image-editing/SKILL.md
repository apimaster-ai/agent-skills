---
name: apimaster-image-editing
description: Edit an existing photo with APIMaster using one or more uploaded reference images. Use for background replacement, localized changes, retouching, composition or fixing a missing multipart attachment.
---

# Edit a supplied image

Start from the actual source. If the user refers to an absent image, request it. For many SKUs use a separate batch plan. For interrupted edits, recover the existing receipt before any new upload.

## Define the edit

1. Confirm the user may send the files to APIMaster. Inspect dimensions, orientation, transparency and text. Preserve the originals and avoid public staging URLs.
2. Identify the region to change and the invariants. Example — replace the wall behind a green glass lamp with matte ivory. Keep the copper switch, cable position, label, highlights and camera angle. Do not add text.
3. Check the [edit model](https://apimaster.ai/?model=gpt-image-2), [supported inputs](https://apimaster.ai/docs/en/api/images/gpt-image-2) and applicable cost before asking for paid execution. Use a mask only if the selected model and operation document it. For exact unchanged pixels, plan a local composite with the original outside the requested region.

## Construct the multipart request

Use `POST https://apimaster.ai/v1/images/edits/async`. A text prompt mentioning a filename sends no pixels. Let the HTTP library supply the multipart boundary. Example form parts for a route supporting this profile:

| Field | Value |
| --- | --- |
| `model` | `gpt-image-2` |
| `image` | Binary source file, e.g. `lamp.png` with `image/png` |
| `prompt` | Replace only the wall with matte ivory. Preserve the lamp, label, reflections and framing. |
| `size` | `1:1` |
| `resolution` | `2k` |
| `n` | `1` |

Use repeated `image[]` parts for multiple references in the documented order. Describe which image supplies the geometry and which supplies the style. Verify file count, media type and nonzero byte lengths before upload. `n` counts outputs.

## Avoid a second charge

For an approved edit, save a unique UUID and private fingerprint of the fields and ordered source files before the first POST. Send the UUID as `Idempotency-Key`. Use `APIMASTER_API_KEY` only for authenticated requests to APIMaster. Disable automatic submission retries.

Save the task ID. Poll `GET /v1/tasks/{task_id}?model={original_model}` with a time limit. If the response was lost, use the original key header with [image recovery](https://apimaster.ai/docs/en/api/images/idempotency) at `GET /v1/image-submissions/by-key` and `GET /v1/image-submissions/by-key/response`. Never assume an empty receipt proves failure.

Save the result under a new name. Compare the source and result at matching scale, especially edges, lettering and shadows. Report drift and propose a correction before spending again. Follow the [Images API](https://apimaster.ai/docs/en/api/images) for format-specific downloads.
