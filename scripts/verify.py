"""Verify the static migration preserves every deployed byte and script policy."""
import base64
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
expected = {"index.html", "photos/index.html", "manifest.webmanifest", "sw.js", "icon.png", "icon-192.png", "icon-512.png"}
output = root / "public"
actual = {str(f.relative_to(output)) for f in output.rglob("*") if f.is_file()}
assert actual == expected, (actual, expected)
config = json.loads((root / "vercel.json").read_text())
headers = {h["key"]: h["value"] for h in config["headers"][0]["headers"]}
csp = headers["Content-Security-Policy"]
assert "'unsafe-inline'" not in csp.split("script-src ")[1].split(";")[0]
for name in expected:
    assert (root / name).read_bytes() == (output / name).read_bytes(), name
for name in ("index.html", "photos/index.html"):
    html = (output / name).read_text()
    assert '<meta name="robots" content="noindex">' in html
    assert "https://claude.ai/artifact/2EsBDVj34RXt9ZrP1BPatD#" in html
    for script in re.findall(r"<script>(.*?)</script>", html, re.S):
        digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        assert "'sha256-" + digest + "'" in csp
manifest = json.loads((output / "manifest.webmanifest").read_text())
assert manifest["start_url"] == "./?app=1" and manifest["scope"] == "./"
for icon in manifest["icons"]:
    assert (output / icon["src"]).is_file()
assert headers["Cache-Control"] == "public, max-age=0, must-revalidate"
print("PASS: exact asset inventory, byte preservation, SEO, Hub/photo targets, PWA assets, CSP hashes and cache policy")
