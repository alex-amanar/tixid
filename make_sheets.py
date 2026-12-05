"""Build 2x2 contact sheets (one per prompt id) from generated/ for quick review.

Usage: C:\_play\thenoise\.venv\Scripts\python.exe make_sheets.py
Reads generated/<id>/v*.png (sorted), writes eval/sheets/<id>.png.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
GEN = ROOT / "generated"
OUT = ROOT / "eval" / "sheets"
TILE = 512
GUTTER = 12
CAPTION = 44


def font():
    for name in ("arial.ttf", "arialbd.ttf"):
        try:
            return ImageFont.truetype(f"C:/Windows/Fonts/{name}", 30)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    f = font()
    for pdir in sorted(GEN.iterdir()):
        if not pdir.is_dir():
            continue
        tiles = sorted(pdir.glob("v*.png"))
        if not tiles:
            continue
        sheet = Image.new("RGB", (2 * TILE + 3 * GUTTER, 2 * (TILE + CAPTION) + 3 * GUTTER), (24, 24, 24))
        draw = ImageDraw.Draw(sheet)
        for i, tile in enumerate(tiles[:4]):
            img = Image.open(tile).convert("RGB").resize((TILE, TILE))
            x = GUTTER + (i % 2) * (TILE + GUTTER)
            y = GUTTER + (i // 2) * (TILE + CAPTION + GUTTER)
            sheet.paste(img, (x, y))
            draw.text((x + 8, y + TILE + 6), f"{pdir.name} v{i + 1}", fill=(240, 240, 240), font=f)
        sheet.save(OUT / f"{pdir.name}.png")
        print(f"sheet {pdir.name}: {len(tiles)} tiles")


if __name__ == "__main__":
    main()
