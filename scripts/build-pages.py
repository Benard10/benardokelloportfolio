"""Stage tracked public files for GitHub Pages without private local material."""
import html
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_site"
PAGES_URL = "https://benard10.github.io/benardokelloportfolio/"
VERCEL_URL = "https://benardokelloportfolio.vercel.app/"
PUBLIC_FILES = ("index.html", "styles.css", "app.js", "init.js",
                "robots.txt", "sitemap.xml", "site.webmanifest")

if OUTPUT.exists():
    raise SystemExit("_site already exists. Use a fresh checkout or a new output directory.")
OUTPUT.mkdir()

for name in PUBLIC_FILES:
    shutil.copy2(ROOT / name, OUTPUT / name)

tracked_assets = subprocess.check_output(
    ["git", "ls-files", "-z", "--", "assets/"], cwd=ROOT
).decode().split("\0")
for name in filter(None, tracked_assets):
    relative = Path(name)
    if relative.suffix.lower() == ".pdf":
        continue
    source = ROOT / relative
    destination = OUTPUT / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)

for name in ("index.html", "robots.txt", "sitemap.xml"):
    path = OUTPUT / name
    content = path.read_text(encoding="utf-8").replace(VERCEL_URL, PAGES_URL)
    if name == "index.html":
        config = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
        policy = next(item["value"] for item in config["headers"][0]["headers"]
                      if item["key"] == "Content-Security-Policy")
        # frame-ancestors is supported only as an HTTP response header.
        policy = "; ".join(part.strip() for part in policy.split(";")
                           if not part.strip().startswith("frame-ancestors"))
        metadata = (
            '<meta http-equiv="Content-Security-Policy" content="'
            + html.escape(policy, quote=True) + '">\n  '
            + '<meta name="referrer" content="strict-origin-when-cross-origin">'
        )
        content = content.replace('<meta charset="utf-8">',
                                  '<meta charset="utf-8">\n  ' + metadata, 1)
    path.write_text(content, encoding="utf-8")

manifest_path = OUTPUT / "site.webmanifest"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
for key in ("id", "start_url", "scope"):
    manifest[key] = "./"
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
(OUTPUT / ".nojekyll").touch()
assert not list(OUTPUT.rglob("*.pdf"))
assert not (OUTPUT / "SECURITY.md").exists()
print(f"Prepared {len(list(OUTPUT.rglob('*')))} public files and directories for {PAGES_URL}")
