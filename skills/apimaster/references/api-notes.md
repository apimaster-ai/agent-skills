# Endpoint notes

Use the submitting account. Keep the account key private and retain a separate, random `Idempotency-Key` for each logical media submission. Store that key before sending. Record the request ID, task ID and model. Limit retries to safe reads until the original receipt is understood.

| Intent | Request |
| --- | --- |
| List available IDs | `GET /v1/models` |
| Generate an image from text | `POST /v1/images/generations/async` |
| Edit an uploaded image | `POST /v1/images/edits/async` with multipart files |
| Poll an async image | `GET /v1/tasks/{task_id}?model={model}` |
| Read the original image receipt | `GET /v1/image-submissions/by-key` with the original idempotency header |
| Retrieve its response | `GET /v1/image-submissions/by-key/response` with the original header |
| Submit a video | `POST /v1/videos/generations` |
| Recover a video receipt | `GET /v1/video-submissions/by-key` with the original header |
| Poll or download a video | `GET /v1/videos/{task_id}` or `GET /v1/videos/{task_id}/content` |

An HTTP success alone does not prove generation finished. Check the business status. In async image responses, inspect both object and array forms of `data`. A task ID can precede acceptance. Keep polling bounded and preserve pending jobs for later inspection.

For Seedance 2.5 first-frame generation, use adaptive framing. Distinguish first frames from reference images. Consult the [model-specific examples](https://apimaster.ai/docs/en/api/videos/seedance-2.5) before choosing parameters.

After a timeout or unknown result, read the [image](https://apimaster.ai/docs/en/api/images/idempotency) or [video](https://apimaster.ai/docs/en/api/videos/seedance-idempotency) receipt. Missing records, transient errors and incomplete billing evidence do not authorize new paid attempts. Escalate unresolved issues with a redacted request ID. Never include keys, signed asset URLs or private content in a public issue.
