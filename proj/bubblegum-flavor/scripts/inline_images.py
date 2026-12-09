"""Inline verified archival JPEG tiers from proj/bubblegum-flavor/img/ into pieces/bubblegum-flavor.html."""

import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
IMG_DIR = ROOT / "proj" / "bubblegum-flavor" / "img"
HTML_PATH = ROOT / "pieces" / "bubblegum-flavor.html"

# Use full-resolution tier for dense newsprint ads; thumb tier for all other plates
USE_FULL = {"1929-dubble-bubble-ad"}


def main() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")

    def repl(match: re.Match[str]) -> str:
        tag = match.group(0)
        slug_m = re.search(r'data-img-slug="([^"]+)"', tag)
        if not slug_m:
            return tag
        slug = slug_m.group(1)
        tier = "full" if slug in USE_FULL else "thumb"
        img_path = IMG_DIR / tier / f"{slug}.jpg"
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        uri = f"data:image/jpeg;base64,{b64}"
        return re.sub(r'src="[^"]*"', f'src="{uri}"', tag, count=1)

    updated, count = re.subn(r'<img\b[^>]*data-img-slug="[^"]+"[^>]*>', repl, html)
    HTML_PATH.write_text(updated, encoding="utf-8")
    size_mb = HTML_PATH.stat().st_size / 1e6
    print(f"Inlined {count} archival image(s) into {HTML_PATH.name} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    main()
