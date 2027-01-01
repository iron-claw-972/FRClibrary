"""Print the numbers and ready-made Markdown blocks a game summary needs.

Usage:
    python agents/scripts/season_stats.py --season 2014-aerial-assist

Prints: Einstein score statistics from match-scores.md (count, median, highest
alliance score, highest match total, finals), the sum of the top three EPAs, how
many top-20 teams reached Einstein, and Markdown for Quick links and the top-5
table. "NULL" EPA columns (every season before 2016) are left out, not guessed.
"""
from __future__ import annotations

import argparse
import csv
import re
import statistics as st

from lib import data_dir, season_dir


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", required=True)
    slug = ap.parse_args().season
    year = slug[:4]
    field, rows = "", []
    for line in (season_dir(slug) / "match-scores.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            field = line[4:]
        cells = [c.strip().replace("*", "") for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) == 5 and cells[2].isdigit() and cells[4].isdigit():
            rows.append((field, cells[0], cells[1], int(cells[2]), cells[3], int(cells[4])))
    for f in dict.fromkeys(r[0] for r in rows):
        rs = [r for r in rows if r[0] == f]
        vals = [v for r in rs for v in (r[3], r[5])]
        print(f"## {f}: {len(rs)} matches, median alliance score {st.median(vals)}, min {min(vals)}, max {max(vals)}")
    sides = [(r[3], r[1], r[2], f"{r[3]} - {r[5]}", r[0]) for r in rows] + [(r[5], r[1], r[4], f"{r[5]} - {r[3]}", r[0]) for r in rows]
    if rows:
        print(f"All: {len(rows)} matches, median alliance score {st.median(s[0] for s in sides)}")
    print("\nHighest alliance scores:")
    for s in sorted(sides, reverse=True)[:4]:
        print("  ", s)
    print("Highest match totals:")
    for r in sorted(rows, key=lambda r: -(r[3] + r[5]))[:3]:
        print("  ", r[3] + r[5], r)
    print("Finals:")
    for r in rows:
        if re.match(r"(f\d|final)", r[1], re.I):
            print("  ", r)

    path = data_dir(slug) / f"statbotics_top20_{year}.csv"
    if not path.exists():
        return
    teams = sorted(csv.DictReader(path.open(encoding="utf-8")), key=lambda r: -(num(r["epa"]) or 0))
    einstein = (season_dir(slug) / "robot-lists.md").read_text(encoding="utf-8").split("## Statbotics top 20")[0]
    on = [t["team"] for t in teams if re.search(rf"\|\s*\[?{t['team']} ", einstein)]
    print(f"\nEPA: top-3 sum {sum(num(t['epa']) for t in teams[:3]):.1f}, top-20 median {st.median(num(t['epa']) for t in teams):.1f}")
    print(f"Top-20 teams found in the alliance tables of robot-lists.md: {len(on)} {on}")
    print("  (check which tables those are: 2005-2013 lists include division alliances)")
    cols = [("epa", "EPA"), ("auto_epa", "AUTO EPA"), ("teleop_epa", "TELEOP EPA"), ("endgame_epa", "ENDGAME EPA")]
    cols = [c for c in cols if num(teams[0].get(c[0])) is not None]
    print("\n--- Quick links ---\n\n## Quick links\n")
    print("**Top 10 teams by EPA for this season:** " + " · ".join(f"[{t['team']}](robot-lists.md)" for t in teams[:10]))
    print("\n**Season pages:** [Robot lists](robot-lists.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)")
    print("\n[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)")
    print("\n--- Top 5 table ---\n")
    print("| Rank | Team | " + " | ".join(c[1] for c in cols) + " | Record |\n|" + "---|" * (len(cols) + 3))
    for i, t in enumerate(teams[:5], 1):
        rec = f"{t.get('wins')}-{t.get('losses')}-{t.get('ties')}"
        print(f"| {i} | {t['team']} {t['name']} | " + " | ".join(f"{num(t[c[0]]):.1f}" for c in cols) + f" | {rec} |")


if __name__ == "__main__":
    main()
