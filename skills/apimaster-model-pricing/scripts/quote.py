"""Read public APIMaster prices. No dependencies, credentials or billable requests."""
import argparse
import json
import re
from datetime import datetime, timezone
from decimal import Decimal
from urllib.parse import urlencode
from urllib.request import build_opener, HTTPRedirectHandler


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def price(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, Decimal)):
        return None
    number = Decimal(str(value))
    return number if number.is_finite() and number > 0 else None


def estimates(payload, unit, variant=None, count=None, inputs=None, outputs=None):
    if not isinstance(payload, dict) or payload.get("success") is not True or not isinstance(payload.get("items"), list):
        raise ValueError("Invalid marketplace response")
    if unit == "tokens":
        if variant is not None or count is not None or inputs is None or outputs is None or min(inputs, outputs) < 0 or inputs + outputs == 0:
            raise ValueError("Supply non-negative input and output token counts with a positive total")
    elif unit not in ("image", "second") or not variant or count is None or count <= 0 or inputs is not None or outputs is not None:
        raise ValueError("Supply the exact variant and a positive image or second count")
    elif unit == "second" and variant.lower().endswith("-input"):
        raise ValueError("Use the video quote endpoint for input media")
    totals = []
    for item in payload["items"]:
        if not isinstance(item, dict) or item.get("status") != 1 or item.get("client_exclusive"):
            continue
        media = item.get("media_pricing")
        if unit == "tokens":
            if media is not None or item.get("official_audio_rates"):
                continue
            inp = price(item.get("user_price"))
            out = price(item.get("actual_output_user_price"))
            if inp is not None and out is not None:
                totals.append((inp * inputs + out * outputs) / 1_000_000)
        elif isinstance(media, dict) and media.get("unit") == unit and not media.get("billing_token_prices"):
            rates = media.get("billing_prices")
            rate = price(rates.get(variant)) if isinstance(rates, dict) else None
            if rate is not None:
                totals.append(rate * count)
    if not totals:
        raise ValueError("No matching public price. Check model, unit and variant on the model card.")
    return min(totals), max(totals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model")
    parser.add_argument("unit", choices=("image", "second", "tokens"))
    parser.add_argument("--variant")
    parser.add_argument("--count", type=int)
    parser.add_argument("--input-tokens", type=int)
    parser.add_argument("--output-tokens", type=int)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]{0,127}", args.model):
        parser.error("Expected a public model ID")
    if args.model.endswith(("-intl", "-nsfw")):
        parser.error("Use the applicable model-specific quote for this model")
    query = urlencode({"model": args.model})
    try:
        url = "https://apimaster.ai/api/marketplace-data?" + query
        with build_opener(NoRedirect()).open(url, timeout=15) as res:
            payload = json.load(res, parse_float=Decimal)
        low, high = estimates(payload, args.unit, args.variant, args.count,
                              args.input_tokens, args.output_tokens)
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error("Estimate unavailable: " + str(exc))
    print(json.dumps({
        "checked_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "model": args.model, "unit": args.unit, "variant": args.variant,
        "count": args.count, "input_tokens": args.input_tokens,
        "output_tokens": args.output_tokens,
        "estimated_usd_min": format(low, ".12g"),
        "estimated_usd_max": format(high, ".12g"),
        "card": "https://apimaster.ai/?" + query
    }, indent=2))


if __name__ == "__main__":
    main()
