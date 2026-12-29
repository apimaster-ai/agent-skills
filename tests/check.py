"""Offline package and command checks. No product key or network required."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
skills = ROOT / "skills"
legacy = ROOT / "claude/apimaster"
canonical = skills / "apimaster"


def contents(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


assert contents(legacy) == contents(canonical), "legacy copy differs"
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
gemini = json.loads((ROOT / "gemini-extension.json").read_text())
entry, = market["plugins"]
assert (ROOT / entry["source"]).resolve() == ROOT
assert entry["name"] == plugin["name"] == gemini["name"]
assert plugin["version"] == gemini["version"]
assert entry["homepage"] == plugin["homepage"]
assert {p.parent.name for p in skills.glob("*/SKILL.md")} >= {
    "apimaster", "apimaster-product-images", "apimaster-image-to-video"
}
for md in [ROOT / "README.md", *skills.rglob("*.md")]:
    text = md.read_text()
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if not link.startswith("https://"):
            assert (md.parent / link).is_file(), (md, link)
    for example in re.findall(r"```json\n(.*?)\n```", text, re.S):
        body = json.loads(example)
        if body["model"] == "seedance-2.5":
            assert body["aspect_ratio"] == "adaptive"
            assert body["image_with_roles"][0]["role"] == "first_frame"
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
