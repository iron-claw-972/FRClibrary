"""Shared paths and helpers for the library scripts.

Every script resolves the library root from its own location
(<library>/agents/scripts/lib.py -> <library>), so the scripts
work from any checkout or working directory. Data and docs are read from and
written to the library folder only, except big files (see LIMITS_MB in
move_large_files.py). Those are kept in LARGE_DIR, a folder next to the library.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

LIB_ROOT = Path(__file__).resolve().parents[2]
SEASONS_DIR = LIB_ROOT / "seasons"
AGENTS_DIR = LIB_ROOT / "agents"
LARGE_NAME = "FRClibrary-LargeFiles"
LARGE_DIR = LIB_ROOT.parent / LARGE_NAME / "seasons"
LARGE_REL = f"../../../{LARGE_NAME}/seasons/"  # the same folder, as a link from a season page

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def season_dir(slug: str) -> Path:
    return SEASONS_DIR / slug


def assets_dir(slug: str) -> Path:
    return season_dir(slug) / "assets"


def official_dir(slug: str) -> Path:
    return season_dir(slug) / "official"


def data_dir(slug: str) -> Path:
    return season_dir(slug) / "data"


def seasons() -> list[str]:
    return sorted(p.name for p in SEASONS_DIR.iterdir() if p.is_dir())


def get_manual_text(slug: str) -> str:
    """Extract the text of the season's FIRST game manual PDF (cached)."""
    cache = data_dir(slug) / "manual.txt"
    if cache.exists():
        return cache.read_text(encoding="utf-8", errors="ignore")
    import pymupdf

    pdf = None
    for p in official_dir(slug).glob("*.pdf"):
        if "manual" in p.name.lower():
            pdf = p
            break
    if pdf is None:
        pdfs = sorted(official_dir(slug).glob("*.pdf"))
        if not pdfs:
            raise FileNotFoundError(f"no game manual PDF in {official_dir(slug)}")
        pdf = pdfs[0]
    doc = pymupdf.open(str(pdf))
    text = "\n".join(page.get_text() for page in doc)
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(text, encoding="utf-8")
    return text
