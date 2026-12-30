"""Offline package and command checks. No product key or network required."""
import json
import os
import runpy
from decimal import Decimal
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
skills = ROOT / "skills"
legacy = ROOT / "claude/apimaster"
canonical = skills / "apimaster"


def contents(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


assert contents(legacy) == contents(canonical), "legacy copy differs"
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
gemini = json.loads((ROOT / "gemini-extension.json").read_text())
entry, = market["plugins"]
assert (ROOT / entry["source"]).resolve() == ROOT
assert entry["name"] == plugin["name"] == gemini["name"]
assert plugin["version"] == gemini["version"]
assert entry["homepage"] == plugin["homepage"]
assert {p.parent.name for p in skills.glob("*/SKILL.md")} == {
    "apimaster", "apimaster-product-images", "apimaster-image-to-video",
    "apimaster-model-pricing", "apimaster-image-generation", "apimaster-image-editing",
    "apimaster-text-to-video", "apimaster-codex", "apimaster-claude-code",
    "apimaster-api-migration",
}
readme = (ROOT / "README.md").read_text()
for folder in skills.glob("*/SKILL.md"):
    slug = folder.parent.name
    assert f"(skills/{slug}/SKILL.md)" in readme
    assert folder.read_text().splitlines()[1] == "name: " + slug
for md in [ROOT / "README.md", *skills.rglob("*.md")]:
    text = md.read_text()
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if not link.startswith("https://"):
            assert (md.parent / link).is_file(), (md, link)
    for example in re.findall(r"```json\n(.*?)\n```", text, re.S):
        body = json.loads(example)
        if body["model"] == "seedance-2.5":
            assert body["duration"] == 5
            if md.parent.name == "apimaster-image-to-video":
                assert body["aspect_ratio"] == "adaptive"
                assert body["image_with_roles"][0]["role"] == "first_frame"
            else:
                assert md.parent.name == "apimaster-text-to-video"
                assert body["aspect_ratio"] == "16:9"
                assert "image_with_roles" not in body and body["prompt"]
        else:
            assert body["n"] == 1 and body["prompt"]

with tempfile.TemporaryDirectory() as tmp:
    calls = Path(tmp) / "calls"
    curl = Path(tmp) / "curl"
    curl.write_text("""#!/bin/sh
for arg do
 case "$arg" in
  https://*) echo "$arg" >> "$LOG" ;;
 esac
done
exit "$RC"
""")
    curl.chmod(0o700)
    for args, code, count, success in [
        ([], 0, 1, True), (["--paid"], 0, 3, True),
        (["--paid"], 1, 1, False), (["--typo"], 0, 0, False)
    ]:
        calls.write_text("")
        env = dict(PATH=tmp + os.pathsep + os.defpath, LOG=str(calls), RC=str(code),
                   APIMASTER_API_KEY="test-fixture")
        proc = subprocess.run(["bash", canonical / "scripts/smoke.sh", *args],
                              env=env, capture_output=True, text=True)
        assert (proc.returncode == 0) == success
        assert "test-fixture" not in proc.stdout + proc.stderr
        paths = calls.read_text().splitlines()
        assert len(paths) == count
        if count:
            assert paths[0] == "https://apimaster.ai/v1/models"
print("Compatibility, links, example payloads and four offline smoke cases passed")

quote = runpy.run_path(str(skills / "apimaster-model-pricing/scripts/quote.py"))["estimates"]


def rates(*items):
    return dict(success=True, items=list(items))


def media(rate, unit="image", tier="2K", **kwargs):
    return dict(status=1, media_pricing=dict(unit=unit, billing_prices={tier: rate}), **kwargs)


offers = rates(media(0.1), media(0.2), media(0.01, client_exclusive="other"),
               dict(media(0.005), status=0), media(0.02, tier="1K"))
assert quote(offers, "image", "2K", 6) == (Decimal("0.6"), Decimal("1.2"))
assert quote(rates(media(0.15, "second", "720P")), "second", "720P", 5) == (Decimal("0.75"),) * 2
text = rates(dict(status=1, user_price=1, actual_output_user_price=6),
             dict(status=1, user_price=3, actual_output_user_price=2))
assert quote(text, "tokens", inputs=1000000, outputs=1000000) == (5, 7)
for payload, args in [
    (offers, ("image", "4K", 1)), (offers, ("image", "2K", 0)),
    (offers, ("second", "2K", 1)), (offers, ("tokens", None, None, 10, 20)),
    (rates(media(None)), ("image", "2K", 2)),
    (rates(media("bad")), ("image", "2K", 2)),
    (rates(media(0.1, "second", "720P-input")), ("second", "720P-input", 5)),
    (dict(success=False), ("image", "2K", 2)),
    (text, ("tokens", None, None, -1, 2)),
]:
    try:
        quote(payload, *args)
    except ValueError:
        continue
    raise AssertionError(args)
print("Ten skills, text and still video payloads, paired prices and invalid inputs passed")
