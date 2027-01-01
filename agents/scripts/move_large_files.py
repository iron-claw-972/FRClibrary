"""Keep files over the size limit outside the repository and fix every link to them.

Usage:
    python agents/scripts/move_large_files.py              # move files and rebuild the index
    python agents/scripts/move_large_files.py --dry-run

The limit depends on the kind of file, see LIMITS_MB: game manuals 50 MB, field
drawings 25 MB, everything else 10 MB. kind() sorts files by name.

Works in both directions, so a limit can be changed later: files over their limit
move from seasons/<slug>/official/ to ../FRClibrary-LargeFiles/seasons/<slug>/, and
files at or under it move back. Links in the season's .md files are rewritten, and
large-files.md (the list of files with their web copies) is rebuilt.
To download files you do not have, use fetch_large_files.py.
1 MB = 1,000,000 bytes. Run it after downloading official materials.
"""
from __future__ import annotations

import argparse
import re
import shutil
import urllib.parse

from lib import LARGE_DIR, LARGE_NAME, LARGE_REL, LIB_ROOT, SEASONS_DIR, official_dir, seasons

LIST_FILE = LIB_ROOT / "large-files.md"
MANUAL, DRAWING, OTHER = "Game manual", "Field drawing", "Other"
LIMITS_MB = {MANUAL: 50, DRAWING: 25, OTHER: 10}


def kind(name: str) -> str:
    """Sort a file by name. The FIRST "Field Manual" is for field crews, so it is not a game manual."""
    n = name.lower()
    if n.endswith(".pdf"):
        if "manual" in n and not re.search(r"field[-_ ]?manual", n):
            return MANUAL
        if re.search(r"draw|dwg|layout|fieldcomponents|teamversions|^te-\d|^file_08", n):
            return DRAWING
    elif re.search(r"fielddrawing", n):
        return DRAWING
    return OTHER


def too_big(f) -> bool:
    return f.stat().st_size > LIMITS_MB[kind(f.name)] * 1_000_000


def relink(slug: str, name: str, to_large: bool) -> int:
    small, large = "official/", f"{LARGE_REL}{slug}/"
    old, new = (small, large) if to_large else (large, small)
    count = 0
    for md in (SEASONS_DIR / slug).glob("*.md"):
        text = md.read_bytes().decode("utf-8")
        for n in {name, urllib.parse.quote(name)}:
            # (?<![\w/]) keeps web addresses that contain "official/" untouched
            text, k = re.subn(r"(?<![\w/])" + re.escape(old + n) + r"(?=[`)\]])", lambda _: new + n, text)
            count += k
        md.write_bytes(text.encode("utf-8"))
    return count


def large_links():
    """Every large file the season pages link to: (season, file name, web address or "", label on the page)."""
    out = []
    for slug in sorted(seasons(), reverse=True):
        page = SEASONS_DIR / slug / "official-materials.md"
        if not page.is_file():
            continue
        for line in page.read_text(encoding="utf-8").splitlines():
            m = re.search(r"\]\(" + re.escape(f"{LARGE_REL}{slug}/") + r"([^)]+)\)", line)
            if m:
                web = re.search(r"\]\((https?://[^)]+)\)", line)
                label = line.split("|")[1].strip() if line.startswith("|") else re.match(r"[-* ]*\[?([^\]]*)", line).group(1)
                row = (slug, urllib.parse.unquote(m.group(1)), web.group(1) if web else "", label)
                if row[:2] not in [r[:2] for r in out]:
                    out.append(row)
    return out


def write_list() -> None:
    """Rebuild large-files.md. Files that are not on this computer keep their listed size."""
    old = {}
    if LIST_FILE.is_file():
        for m in re.finditer(r"^\| (\S+) \| (.+?) \| ([\d,]+) \|", LIST_FILE.read_text(encoding="utf-8"), re.M):
            old[m.group(1), m.group(2)] = int(m.group(3).replace(",", ""))
    rows, total = [], 0
    for slug, name, url, label in large_links():
        f = LARGE_DIR / slug / name
        mb = round(f.stat().st_size / 1e6) if f.is_file() else old.get((slug, name), 0)
        total += mb
        rows.append(f"| {slug} | {name} | {f'{mb:,}' if mb else '-'} | {kind(name)} | {label} | {f'[web]({url})' if url else '-'} |")
    listed = {(slug, name) for slug, name, *_ in large_links()}
    for f in sorted(LARGE_DIR.glob("*/*")):
        if f.is_file() and (f.parent.name, f.name) not in listed:
            print(f"note: no season page links to {f.parent.name}/{f.name}, so it is not in the list")
    text = "\n".join([
        "# Large files",
        "",
        "This is the index of every file in the `FRClibrary-LargeFiles` folder. They are official FIRST files that are too big to keep in this repository.",
        "",
        "| Kind of file | Kept in the repository up to |",
        "|---|---|",
        *[f"| {k} | {v} MB |" for k, v in LIMITS_MB.items()],
        "",
        "Bigger files are kept in a folder next to the repository:",
        "",
        "```text",
        "<any folder>/",
        "  FRClibrary/                          this repository",
        f"  {LARGE_NAME}/seasons/<season>/   the large files",
        "```",
        "",
        "You only need them to open full field CAD, large drawing sets, photos, videos, logos or Q&A archives. Everything else works without them.",
        "",
        "## Get a file",
        "",
        "Run these from the library folder. The script makes the folder if it is missing and skips files you already have.",
        "",
        "```text",
        "python agents/scripts/fetch_large_files.py                          list every file and if you have it",
        "python agents/scripts/fetch_large_files.py --season 2026-rebuilt    download one season",
        "python agents/scripts/fetch_large_files.py --file <file name>       download one file",
        f"python agents/scripts/fetch_large_files.py --all                    download all {total / 1000:.1f} GB",
        "```",
        "",
        f"To do it by hand, open the web copy below and save it as `{LARGE_NAME}/seasons/<season>/<file name>`. Use the exact file name in the table, so the links in the season pages work.",
        "",
        "## Index",
        "",
        "Built by `agents/scripts/move_large_files.py`. Do not edit it by hand.",
        "",
        f"{len(rows)} files, {total / 1000:.1f} GB.",
        "",
        "| Season | File | MB | Kind | What it is | Web copy |",
        "|---|---|---|---|---|---|",
        *rows,
        "",
    ])
    LIST_FILE.write_text(text, encoding="utf-8", newline="\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    moved = links = 0
    for slug in seasons():
        jobs = [(f, True) for f in official_dir(slug).glob("*") if f.is_file() and too_big(f)]
        jobs += [(f, False) for f in (LARGE_DIR / slug).glob("*") if f.is_file() and not too_big(f)]
        for f, to_large in jobs:
            dest = (LARGE_DIR / slug if to_large else official_dir(slug)) / f.name
            print(f"{'->' if to_large else '<-'} {slug}/{f.name} ({f.stat().st_size / 1e6:,.1f} MB, {kind(f.name)})")
            moved += 1
            if args.dry_run:
                continue
            if dest.exists():
                raise SystemExit(f"already exists, not overwriting: {dest}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(f, dest)
            n = relink(slug, f.name, to_large)
            links += n
            if not n:
                print("   note: no links to this file")
    if not args.dry_run:
        write_list()
    print(f"{moved} files {'would move' if args.dry_run else 'moved'}, {links} link texts/targets updated")


if __name__ == "__main__":
    main()
