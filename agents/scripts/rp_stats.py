"""Report the Statbotics top-20 EPA table and the ranking-point (RP) review stats.

Usage:
    python agents/scripts/rp_stats.py --season 2024-crescendo
    python agents/scripts/rp_stats.py --season 2026-rebuilt --file data/statbotics_top20_2026.csv

Reads the season's data/statbotics_top20_<year>.csv and prints:
- the top-5 EPA rows (team, EPA, AUTO, TELEOP, ENDGAME),
- top-3 by AUTO / TELEOP / ENDGAME component,
- for every RP column present (rp_1_epa, rp_2_epa, rp_3_epa, energized_rp, ...):
  median, min, max and the teams at the ends, i.e. whether the RP is expected
  (near-universal), rare, or varies widely even among the top teams.

The narrative paragraph must quote these numbers for the RP review, e.g.
"the CORAL RP was expected (median 0.77, up to 1.03) while BARGE varied even
among the top teams (0.10-0.80)".
"""
from __future__ import annotations

import argparse
import csv
import statistics

from lib import data_dir, season_dir


def fnum(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", required=True, help="season folder, e.g. 2024-crescendo")
    ap.add_argument("--file", help="CSV path relative to the season folder (default: data/statbotics_top20_<year>.csv)")
    args = ap.parse_args()

    year = args.season.split("-")[0]
    path = season_dir(args.season) / (args.file or f"data/statbotics_top20_{year}.csv")
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    if not rows:
        raise SystemExit(f"no rows in {path}")
    for r in rows:
        r["epa"] = fnum(r.get("epa")) or fnum(r.get("epa_mean")) or 0.0

    rows.sort(key=lambda r: -r["epa"])
    cols = [c for c in rows[0].keys() if c.endswith("_epa") and c not in ("epa", "unitless_epa", "norm_epa", "epa_sd", "epa_conf")]

    print(f"{path}  ({len(rows)} teams)")
    print("\nTop 5 by EPA:")
    for i, r in enumerate(rows[:5], 1):
        print(f"  {i}. {r.get('team'):>5} {r.get('name','')[:26]:26s} EPA {r['epa']:6.1f}")
    for c in cols:
        vals = [(fnum(r.get(c)) or 0.0, r.get("team")) for r in rows]
        vals.sort(reverse=True)
        print(f"\nTop 3 by {c}:" + "  " + ", ".join(f"{t} {v:.1f}" for v, t in vals[:3]))

    rp_cols = [c for c in rows[0].keys() if "rp" in c.lower() and not c.endswith(("_sd", "_mean", "_prev", "_pre")) and not c.startswith("comp_")]
    print("\nRP review (top 20):")
    for c in rp_cols:
        vals = [(fnum(r.get(c)), r.get("team")) for r in rows]
        vals = [(v, t) for v, t in vals if v is not None]
        if not vals:
            continue
        vs = [v for v, _ in vals]
        med = statistics.median(vs)
        lo, hi = min(vals), max(vals)
        print(f"  {c:18s} median {med:5.2f}  min {lo[0]:5.2f} ({lo[1]})  max {hi[0]:5.2f} ({hi[1]})")
        if med >= 0.65:
            shape = "expected - most top teams earn it"
        elif med <= 0.15:
            shape = "rare - almost no top team earns it"
        else:
            shape = "varied even among top teams"
        spread = hi[0] - lo[0]
        print(f"    -> {shape}; spread min-max {spread:.2f}")


if __name__ == "__main__":
    main()
