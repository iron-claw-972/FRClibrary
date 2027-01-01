"""Crop any figure from an official PDF to assets/<name>.png (field, game pieces).

Usage:
    python agents/scripts/crop_figure.py --season 2019-destination-deep-space --pdf 2019FRCGameSeasonManual.pdf --page 34 --list
    python agents/scripts/crop_figure.py --season ... --pdf ... --page 34 --rect 198,77,414,293 --out cargo.png

--list prints the page size and the rectangle of each embedded image (PDF points),
which is usually the figure itself. For vector drawings pick the rectangle by eye.
Pages are 1-based. White margins are trimmed. Works wherever the caption is.
"""
from __future__ import annotations

import argparse

from lib import assets_dir, official_dir


def main():
    import pymupdf
    from PIL import Image, ImageChops

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", required=True)
    ap.add_argument("--pdf", required=True, help="file name inside official/")
    ap.add_argument("--page", type=int, required=True)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--rect", help="x0,y0,x1,y1 in PDF points")
    ap.add_argument("--out", help="file name inside assets/")
    ap.add_argument("--dpi", type=int, default=200)
    args = ap.parse_args()
    page = pymupdf.open(str(official_dir(args.season) / args.pdf))[args.page - 1]
    if args.list or not (args.rect and args.out):
        print("page", [round(v) for v in page.rect])
        for info in page.get_image_info():
            print("image", [round(v) for v in info["bbox"]], f"{info['width']}x{info['height']} px")
        return
    pix = page.get_pixmap(dpi=args.dpi, clip=pymupdf.Rect([float(v) for v in args.rect.split(",")]))
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    diff = ImageChops.difference(img, Image.new("RGB", img.size, "white")).convert("L")
    box = diff.point(lambda p: 255 if p > 12 else 0).getbbox()
    if box:
        img = img.crop(box)
    out = assets_dir(args.season) / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
