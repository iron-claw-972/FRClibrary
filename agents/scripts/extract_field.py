"""Extract the arena illustration (manual Figure 5-1 / arena figure) as assets/field.png.

Usage:
    python agents/scripts/extract_field.py --season 2026-rebuilt --page 18 \
        --caption "Figure 5-1"

Pages are 1-based PDF page numbers. The crop runs from the figure caption down to
the next body-text block on the page, then trims white margins and saves PNG.
Field images from the manual are the preferred source over drawn diagrams.
"""
from __future__ import annotations

import argparse

from lib import assets_dir, official_dir


def extract(slug: str, page_no: int, caption_key: str = "Figure 5-1", dpi: int = 170, pdf: str | None = None) -> None:
    import pymupdf
    from PIL import Image, ImageChops

    if pdf is None:
        cands = sorted(official_dir(slug).glob("*.pdf"))
        pdf_path = next((p for p in cands if "manual" in p.name.lower()), cands[0] if cands else None)
    else:
        pdf_path = official_dir(slug) / pdf
    if pdf_path is None:
        raise FileNotFoundError(f"no PDF in {official_dir(slug)}")
    doc = pymupdf.open(str(pdf_path))
    pg = doc[page_no - 1]
    H = pg.rect.height
    cap = None
    for r in pg.search_for(caption_key):
        if r.y0 > H * 0.1:
            cap = r
            break
    blocks = [b for b in pg.get_text("blocks") if b[4].strip()]
    bottom = H * 0.6
    for b in sorted(blocks, key=lambda b: b[1]):
        if cap and b[1] > cap.y1 + 20 and len(b[4].strip()) > 40:
            bottom = b[1] - 6
            break
    top = (cap.y0 - 14) if cap else H * 0.12
    clip = pymupdf.Rect(pg.rect.x0 + 20, top, pg.rect.x1 - 20, bottom)
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(dpi / 72, dpi / 72), clip=clip)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    bg = Image.new("RGB", img.size, (255, 255, 255))
    bbox = ImageChops.difference(img, bg).convert("L").point(lambda p: 255 if p > 10 else 0).getbbox()
    if bbox:
        pad = 6
        bbox = (max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(img.width, bbox[2] + pad), min(img.height, bbox[3] + pad))
        img = img.crop(bbox)
    out = assets_dir(slug) / "field.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=90)
    print("wrote", out, img.size)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", required=True)
    ap.add_argument("--page", type=int, required=True, help="1-based page number of the field figure")
    ap.add_argument("--caption", default="Figure 5-1")
    ap.add_argument("--dpi", type=int, default=170)
    ap.add_argument("--pdf", help="manual file name inside official/ (default: the manual PDF)")
    args = ap.parse_args()
    extract(args.season, args.page, args.caption, args.dpi, args.pdf)


if __name__ == "__main__":
    main()
