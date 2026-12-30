---
name: apimaster-text-to-video
description: Plan a shot or create a Seedance video on APIMaster from a text prompt alone. Estimate duration-based cost, poll a render, or resume an interrupted text-to-video download.
---

# Produce a clip from a brief

If an image or existing clip must guide the shot, use the matching reference workflow and billing tier. If the user has a previous task, skip creation.

## Translate the brief into one continuous shot

Choose the subject, initial framing, motion, final state, duration, camera movement and sound. Keep the number of actions plausible. For a five-second clip, devote the first second to establishing the subject, three seconds to one motion, and the last second to settling.

Check the [Seedance parameters](https://apimaster.ai/docs/en/api/videos/seedance-2.5) and [active price](https://apimaster.ai/?model=seedance-2.5). For a per-second text-only quote, multiply the rate for the exact resolution without video input by output seconds and clip count. Follow the [billing rules](https://apimaster.ai/docs/en/api/videos/seedance-billing) for any other unit. State estimated cost and get authorization before generation.

```json
{
  "model": "seedance-2.5",
  "prompt": "One continuous shot from a stationary camera at water level. A folded blue paper boat rests at the left edge of a shallow pool, drifts slowly to the center and comes to rest. Natural ripples, overcast light, no titles.",
  "duration": 5,
  "resolution": "720p",
  "aspect_ratio": "16:9",
  "generate_audio": false
}
```

## Submit or resume

1. Save a new UUID and a fingerprint of the approved body before sending it. Use `POST https://apimaster.ai/v1/videos/generations` once, with JSON and the UUID in `Idempotency-Key`. Use a key from `APIMASTER_API_KEY` only at the APIMaster origin. Disable automatic POST retries.
2. Record submission, request and task IDs. When acceptance is unclear, use the same account and key header at `GET /v1/video-submissions/by-key`. Follow the [receipt's next action](https://apimaster.ai/docs/en/api/videos/seedance-idempotency). A preallocated task ID, timeout or 404 alone is insufficient reason to generate again.
3. Once the task is ready, poll `GET /v1/videos/{task_id}` with bounded backoff. On completion fetch `GET /v1/videos/{task_id}/content`. Resume a failed download from the same job. Never forward a Bearer token across hosts.
4. Check playback, duration, dimensions, audio and the requested start and end poses. Report the saved file or pending task, then check final billing using the [Video API](https://apimaster.ai/docs/en/api/videos). Keep estimates separate from settled charges.
