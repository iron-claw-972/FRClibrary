"""Update the Human Player section of game-summary.md (focused on scoring/feeding).

Usage:
    python agents/scripts/update_human_player.py

The canonical text for each season lives in agents/scripts/hp-<year>.txt next to
this script (written from the manual: first whether/how the HUMAN PLAYER scores,
then how they feed the robots/field; only critical scoring and feeding tasks,
no role boilerplate or reach/area rules). Re-run after editing a hp-*.txt file.
"""
from __future__ import annotations

import re

from lib import SEASONS_DIR, seasons

HERE = __import__("pathlib").Path(__file__).parent


def main():
    for slug in seasons():
        year = slug.split("-")[0]
        src = HERE / f"hp-{year}.txt"
        gs = SEASONS_DIR / slug / "game-summary.md"
        if not (src.exists() and gs.exists()):
            continue
        t = gs.read_text(encoding="utf-8")
        body = src.read_text(encoding="utf-8").strip()
        m = re.search(r"^## Human Player\s*\n(.*?)(?=^## )", t, flags=re.M | re.S)
        if not m:
            print("no Human Player section in", gs)
            continue
        new = t[: m.start()] + "## Human Player\n\n" + body + "\n\n" + t[m.end():]
        gs.write_text(new, encoding="utf-8")
        print("updated", gs.name, slug, len(body.split()), "words")


if __name__ == "__main__":
    main()
