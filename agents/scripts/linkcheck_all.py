"""Check every local markdown link and image in the library resolves.

Usage:
    python agents/scripts/linkcheck_all.py

Scans all *.md in the library and verifies relative links and images
(links to files inside the library) exist on disk; reports missing targets.
Links to large files that are not on this computer are counted, not reported as broken.
They live next to the repository; fetch_large_files.py downloads them. Exit code 1 when a link is broken.
"""
from __future__ import annotations

import os
import re
import sys
import urllib.parse

from lib import LARGE_DIR, LIB_ROOT

LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
IMG = re.compile(r'<img src="([^"]+)"')


def main():
    md = sorted(LIB_ROOT.rglob("*.md"))
    checked = absent = 0
    bad = []
    for f in md:
        if any(part in (".git", "node_modules") for part in f.parts):
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        for m in [*LINK.finditer(t), *IMG.finditer(t)]:
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part or "<" in path_part:
                continue
            dest = (f.parent / path_part).resolve()
            if not dest.exists():
                alt = (f.parent / urllib.parse.unquote(path_part)).resolve()
                if alt.exists():
                    dest = alt
            checked += 1
            if LARGE_DIR in dest.parents and not dest.exists():
                absent += 1
                continue
            if not dest.exists():
                try:
                    rel = f.relative_to(LIB_ROOT)
                except ValueError:
                    rel = f
                bad.append((str(rel), target))
    for rel, target in bad:
        print("BAD", rel, "->", target)
    print(f"checked {checked} links in {len(md)} markdown files, bad {len(bad)}")
    if absent:
        print(f"{absent} links go to large files not on this computer; see large-files.md")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
