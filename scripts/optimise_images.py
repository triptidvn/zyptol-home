"""Turn master images in design/masters into small responsive WebP files.

Usage:  python scripts/optimise_images.py
To replace an image, save the new master under the same file name and run this again.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
MASTERS, OUT = ROOT / "design/masters", ROOT / "static/images"
WIDTHS = (480, 800, 1200, 1600, 2160)

TARGETS = {
    "hero": "hero/hero", "hero_m": "hero/hero-mobile", "collection": "hero/collection",
    "p_floor": "products/natural-floor-cleaner", "p_toilet": "products/natural-toilet-cleaner",
    "p_dish": "products/natural-dishwash-liquid", "p_glass": "products/natural-glass-cleaner",
    "p_hand": "products/natural-hand-wash",
    "interior": "lifestyle/living-room", "kitchen": "lifestyle/kitchen", "bathroom": "lifestyle/bathroom",
    "botanical": "sustainability/botanical", "water": "sustainability/water",
    "pack": "partnerships/packaging", "pack_ad": "partnerships/ad-placement", "partner": "partnerships/brand-partners",
}


def main() -> None:
    manifest = {}
    for master, target in TARGETS.items():
        src = MASTERS / f"{master}.jpg"
        if not src.exists():
            raise SystemExit(f"Missing master image: {src}")
        im = Image.open(src).convert("RGB")
        dest = OUT / target
        dest.parent.mkdir(parents=True, exist_ok=True)
        for old in dest.parent.glob(f"{dest.name}-[0-9]*.webp"):
            old.unlink()
        widths = [w for w in WIDTHS if w < im.width] + [im.width]
        for w in widths:
            im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(
                dest.parent / f"{dest.name}-{w}.webp", quality=80, method=6)
        if target.startswith("products/"):  # small picture for the strip under the hero
            im.resize((160, 200), Image.LANCZOS).save(dest.parent / f"{dest.name}-thumb.webp", quality=80, method=6)
        manifest[target] = {"w": im.width, "h": im.height, "widths": widths}

    # Social sharing preview (1200 x 630)
    hero = Image.open(MASTERS / "hero.jpg").convert("RGB")
    og = hero.resize((1200, round(hero.height * 1200 / hero.width)), Image.LANCZOS)
    top = (og.height - 630) // 2
    og = og.crop((0, top, 1200, top + 630))
    logo = Image.open(OUT / "logo/zyptol-homes.png")
    logo = logo.resize((250, round(logo.height * 250 / logo.width)), Image.LANCZOS)
    og.paste(logo, (64, 70), logo)
    draw = ImageDraw.Draw(og)
    font = ImageFont.truetype(str(ROOT / "design/DMSans.ttf"), 58)
    font.set_variation_by_axes([40, 600])
    draw.multiline_text((64, 250), "Everyday cleaning.\nA more thoughtful\nchoice.", font=font, fill="#123a24", spacing=4)
    og.save(OUT / "og-image.jpg", quality=86)

    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(f"{len(manifest)} images optimised")


if __name__ == "__main__":
    main()
