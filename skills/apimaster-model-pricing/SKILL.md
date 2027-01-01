---
name: apimaster-model-pricing
description: Look up current APIMaster model prices and estimate a budget for images, text-only video or uncached text tokens. Compare exact model IDs and variants without sending prompts or starting paid jobs.
---

# Estimate the cost of a workload

Capture the exact model ID, expected workload, client, currency and unit. Distinguish an estimate from an invoice. To explain an actual charge, use the original account receipt and its final net amount. Never request a billing token in chat.

## Check public rates

Run the bundled Python 3 script from this skill directory. It only uses an anonymous GET to the public [model marketplace](https://apimaster.ai/). It sends no prompts, credentials or input files. Each example is a separate estimate.

```bash
python3 scripts/quote.py gpt-image-2 image --variant 2K --count 6
python3 scripts/quote.py seedance-2.5 second --variant 720P --count 5
python3 scripts/quote.py claude-sonnet-4-6 tokens --input-tokens 8000 --output-tokens 1200
```

- **Image** — count finished images. Check the [image model](https://apimaster.ai/?model=gpt-image-2) for the exact tier, quality and editing support. A displayed standard image rate may not cover reference or quality surcharges.
- **Second** — count total output seconds for text-only video. Three five-second clips use 15 seconds. For reference video, special billing or actual video tokens, use the [Seedance quote and billing rules](https://apimaster.ai/docs/en/api/videos/seedance-billing) for the requested inputs.
- **Tokens** — use only for a text model confirmed to have standard USD-per-million input and output prices. Count the full uncached prompt including history and tools. Multiply each input/output volume by its paired rate, add the amounts and divide by one million. Treat cache, long-context and audio tiers separately.

## Compare equivalent options

Report the UTC check time, exact ID, linked model card, workload and estimated USD range. The script excludes inactive and client-restricted prices. Its range is indicative. Individual accounts may have different availability, routing or discounts. Never combine the cheapest input price from one offer with another offer's output price.

A missing variant or empty response means the estimate is unavailable. Do not substitute a lower resolution, another model or a zero. Use the [account model list](https://apimaster.ai/docs/en/api/models) to confirm access separately. For a target budget, divide it by the conservative per-unit estimate and round the count down. Stop at the quote unless the user requests execution.
