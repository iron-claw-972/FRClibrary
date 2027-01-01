"""Trim an official piece image (white margins only) to assets/<piece>.png.

Usage:
    python agents/scripts/trim_asset.py --season 2025-reefscape \
        --in official/coral.png --out assets/coral.png

The piece images come from official photos or manual figures. If the input is
already inside the library, it is copied and trimmed; large images are capped.
"""
from __future__ import annotations

import argparse

from lib import assets_dir, season_dir


def trim(slug: str, src: str, out_name: str, pad: int = 12, max_side: int = 900) -> None:
    from PIL import Image, ImageChops

    src_path = season_dir(slug) / src
    img = Image.open(src_path).convert("RGB")
    bg = Image.new("RGB", img.size, (255, 255, 255))
    bbox = ImageChops.difference(img, bg).convert("L").point(lambda p: 255 if p > 18 else 0).getbbox()
    if bbox:
        bbox = (max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(img.width, bbox[2] + pad), min(img.height, bbox[3] + pad))
        img = img.crop(bbox)
    if max(img.size) > max_side:
        img.thumbnail((max_side, max_side))
    out = assets_dir(slug) / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print("wrote", out, img.size)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", required=True)
    ap.add_argument("--in", dest="src", required=True, help="path relative to the season folder")
    ap.add_argument("--out", required=True, help="file name inside assets/, e.g. coral.png")
    args = ap.parse_args()
    trim(args.season, args.src, args.out)


if __name__ == "__main__":
    main()
