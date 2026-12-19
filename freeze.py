"""Export the site as plain files in dist/ for static hosting (no server needed).

Usage:  python freeze.py
Set SITE_URL first so the canonical link, sitemap and sharing image use the real address.
"""
import shutil
from pathlib import Path

import config
from app import app

DIST = Path(__file__).resolve().parent / "dist"


def main() -> None:
    if not config.SITE_URL:
        print("WARNING: SITE_URL is not set. Social previews and the sitemap will point to localhost.")
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    client = app.test_client()
    for path, name, status in (("/", "index.html", 200), ("/robots.txt", "robots.txt", 200),
                               ("/sitemap.xml", "sitemap.xml", 200), ("/not-found", "404.html", 404)):
        response = client.get(path)
        if response.status_code != status:
            raise SystemExit(f"{path} returned {response.status_code}, expected {status}")
        (DIST / name).write_bytes(response.data)
    shutil.copytree(Path(app.static_folder), DIST / "static")
    print(f"Exported to {DIST}")


if __name__ == "__main__":
    main()
