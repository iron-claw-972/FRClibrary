"""Download large official files from their web copies into the folder next to this repository.

Usage (from the library folder):
    python agents/scripts/fetch_large_files.py                                   # list every file and if you have it
    python agents/scripts/fetch_large_files.py --season 2026-rebuilt             # download one season
    python agents/scripts/fetch_large_files.py --file 2026-field-dwg-complete.pdf
    python agents/scripts/fetch_large_files.py --all                             # everything; large-files.md shows the size

Files go to ../FRClibrary-LargeFiles/seasons/<season>/, which is made if needed.
Files you already have are skipped. Names and web copies come from official-materials.md.
"""
from __future__ import annotations

import argparse
import shutil
import urllib.request

from lib import LARGE_DIR
from move_large_files import large_links


def fetch(url: str, dest) -> int:
    """Download to a .part file first, so a broken download never looks complete."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name(dest.name + ".part")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(part, "wb") as out:
            if "text/html" in r.headers.get("Content-Type", ""):
                raise OSError("the web copy is a web page, not a file")
            want = int(r.headers.get("Content-Length") or 0)
            shutil.copyfileobj(r, out, 1 << 20)
        size = part.stat().st_size
        if not size or (want and size != want):
            raise OSError(f"incomplete: got {size} of {want} bytes")
        part.replace(dest)
        return size
    finally:
        part.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", help="season folder name, such as 2026-rebuilt")
    ap.add_argument("--file", help="one file name")
    ap.add_argument("--all", action="store_true", help="download every large file")
    args = ap.parse_args()
    rows = [r for r in large_links()
            if (not args.season or r[0] == args.season) and (not args.file or r[1] == args.file)]
    if not rows:
        raise SystemExit("No large file matches. Run without options to see the list.")
    get, failed = bool(args.season or args.file or args.all), 0
    for slug, name, url, _ in rows:
        dest = LARGE_DIR / slug / name
        if dest.is_file():
            print(f"have     {slug}/{name}")
        elif not get:
            print(f"missing  {slug}/{name}")
        elif not url:
            failed += 1
            print(f"FAILED   {slug}/{name}: no web copy is listed")
        else:
            print(f"getting  {slug}/{name}", flush=True)
            try:
                print(f"         done, {fetch(url, dest) / 1e6:,.0f} MB")
            except OSError as e:
                failed += 1
                print(f"FAILED   {slug}/{name}: {e}")
    print(f"Folder: {LARGE_DIR}")
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
