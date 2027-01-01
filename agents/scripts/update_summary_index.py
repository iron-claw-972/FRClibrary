"""Set the game-summary link column in seasons/summary.md.

Usage:
    python agents/scripts/update_summary_index.py

For every season row in seasons/summary.md (newest first) it sets the third
column to [game-summary](<slug>/game-summary.md) when the season has a
game-summary.md, or "-" when it does not yet. Run after adding a season summary.
"""
from __future__ import annotations

import re

from lib import SEASONS_DIR


def main():
    p = SEASONS_DIR / "summary.md"
    t = p.read_text(encoding="utf-8")
    out = []
    changed = 0
    for ln in t.splitlines():
        m = re.match(r"^\| (\d{4}) \| ([^|]+) \| ([^|]*) \| (\S.*)$", ln)
        folders = sorted(SEASONS_DIR.glob(f"{m.group(1)}-*/")) if m else []
        if folders:
            slug = folders[0].name
            has = (SEASONS_DIR / slug / "game-summary.md").exists()
            new_link = f"[game-summary]({slug}/game-summary.md)" if has else "-"
            # keep the columns after the third as they are
            new = f"| {m.group(1)} | {m.group(2).strip()} | {new_link} | {m.group(4)}"
            if new != ln:
                changed += 1
            ln = new
        out.append(ln)
    p.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"updated seasons/summary.md rows: {changed}")


if __name__ == "__main__":
    main()
