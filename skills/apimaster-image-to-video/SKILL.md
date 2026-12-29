---
name: apimaster-image-to-video
description: Animate a still image with APIMaster Seedance 2.5, set first or last frames, or recover a submitted image-to-video task. Use for product motion clips, frame constraints and interrupted video downloads.
---

# Animate a still with Seedance 2.5

Start with the user's goal. A first frame controls the opening composition. A style reference guides the look. For a recovery request skip creation entirely.

## Prepare a shot

- Confirm permission to process the image, the source dimensions, intended motion, duration, audio and delivery format. Use an approved asset or a direct HTTPS file the user has authorized for this job. Keep private photos and signed URLs out of logs. Do not publish a local file to obtain a URL.
- Check [Seedance 2.5 input requirements](https://apimaster.ai/docs/en/api/videos/seedance-2.5) and the current account capabilities. Follow the documented material approval process when required. Stop if the required approval or access is missing.
- Use the [model card](https://apimaster.ai/?model=seedance-2.5) and [video billing guide](https://apimaster.ai/docs/en/api/videos/seedance-billing) to estimate the authorized output. For a still alone choose the matching rate without video input. For a five-second clip multiply that rate by five. Confirm cost and scope before paid generation.

## Example for a vertical product photo

Keep the opening frame and label still while steam moves. The following is a request template. Replace the example URL with the authorized source. For frame inputs, use the source composition and adaptive ratio. Check the resulting dimensions before promising an exact export crop.

```json
{
  "model": "seedance-2.5",
  "prompt": "Start on the supplied frame. Lock the camera and preserve the cup and logo. A thin curl of steam rises slowly. No cuts or new objects.",
  "image_with_roles": [
    {"role": "first_frame", "url": "https://example.com/cup.png"}
  ],
  "duration": 5,
  "resolution": "720p",
  "aspect_ratio": "adaptive",
  "generate_audio": false
}
```

For a specified end frame add one `last_frame` beside the first. Use `reference_image` for visual guidance only. Avoid duplicating frames in alias fields. If the active connector only supports text-to-video, disclose that limitation and obtain approval for API access before changing tools.

## Submit and recover

Use the [Video API](https://apimaster.ai/docs/en/api/videos) with `APIMASTER_API_KEY` from the user's secure environment. Keep the key out of chat, files and logs. Send the Bearer header only to APIMaster.

1. Persist a fresh random `Idempotency-Key` and a request fingerprint before the first `POST https://apimaster.ai/v1/videos/generations`. Send that key in the header. Save the submission ID, request ID and task ID. Disable automatic POST retries.
2. For an existing task, use `GET /v1/videos/{task_id}` with bounded backoff. On completion download `GET /v1/videos/{task_id}/content`. Check that the file decodes and verify duration, orientation, first frame, motion and audio. Retry an interrupted download using the same job.
3. For a lost response, look up `GET /v1/video-submissions/by-key` with the same account and original key header. Follow the [recovery rules](https://apimaster.ai/docs/en/api/videos/seedance-idempotency). A preallocated ID, lookup 404, timeout or unknown acceptance is insufficient evidence to resubmit. If unresolved, retain the original identity and report the support reference. Do not create a replacement automatically.
4. Report the file or resumable task, verification and billing state. Example — `cup-01 · task_123 · processing · next action: poll the same ID`. Report final cost only from a confirmed billing record.
