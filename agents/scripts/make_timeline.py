"""Build an optional timeline bar chart (assets/timeline.png) for a season.

Usage (run from the repo root or anywhere):
    python agents/scripts/make_timeline.py --season 2026-rebuilt \
        --title "2026 REBUILT match timeline" --subtitle "..." \
        --total 160 --segments "AUTO 20s:0:20:#3b6fb6" "TRANSITION 10s:20:10:#7a9cc6" ...

Each --segments value is LABEL:START_SECONDS:DURATION_SECONDS:#COLOR.
The chart shows the match phases (AUTO, scoring delay, TELEOP, shifts, endgame,
protective windows) as adjacent bars with second boundaries underneath.
"""
from __future__ import annotations

import argparse

from lib import assets_dir

# Default segment layouts for the seasons whose timelines were built so far.
DEFAULTS = {
    "2024-crescendo": dict(
        title="2024 CRESCENDO match timeline",
        subtitle="AUTO 15s + 3s scoring delay + TELEOP 2:15 (135s). HIGH NOTES may enter the field only in the last 20s (G430); STAGE protection applies in the last 20s (G424).",
        total=153,
        segments=[("AUTO 15s", 0, 15, "#3b6fb6"), ("3s", 15, 3, "#9aa7b8"), ("TELEOP 135s", 18, 135, "#d9772b"), ("LAST 20s", 133, 20, "#7b3fa0")],
    ),
    "2025-reefscape": dict(
        title="2025 REEFSCAPE match timeline",
        subtitle="AUTO 15s + 3s scoring delay + TELEOP 2:15 (135s). CAGE protection applies in the last 20s (G428).",
        total=153,
        segments=[("AUTO 15s", 0, 15, "#3b6fb6"), ("3s", 15, 3, "#9aa7b8"), ("TELEOP 135s", 18, 135, "#d9772b"), ("LAST 20s", 133, 20, "#7b3fa0")],
    ),
    "2026-rebuilt": dict(
        title="2026 REBUILT match timeline",
        subtitle="AUTO 20s + TELEOP 2:20 (140s) = 10s TRANSITION SHIFT + four 25s ALLIANCE SHIFTS + 30s END GAME. HUBs active in AUTO, TRANSITION SHIFT and END GAME; one HUB active per ALLIANCE SHIFT.",
        total=160,
        segments=[("AUTO 20s", 0, 20, "#3b6fb6"), ("TRANSITION 10s", 20, 10, "#7a9cc6"), ("SHIFT 1 25s", 30, 25, "#d9772b"), ("SHIFT 2 25s", 55, 25, "#e08e4a"), ("SHIFT 3 25s", 80, 25, "#d9772b"), ("SHIFT 4 25s", 105, 25, "#e08e4a"), ("END GAME 30s", 130, 30, "#7b3fa0")],
    ),
    "2020-infinite-recharge": dict(
        title="2020 INFINITE RECHARGE match timeline",
        subtitle="AUTO 15s + 3s scoring delay + TELEOP 2:15 (135s): TELEOP includes the ENDGAME (last 30s, HANG/PARK). ROBOTS may ACTIVATE SHIELD GENERATOR stages during TELEOP.",
        total=153,
        segments=[("AUTO 15s", 0, 15, "#3b6fb6"), ("3s", 15, 3, "#9aa7b8"), ("TELEOP 135s", 18, 105, "#d9772b"), ("ENDGAME 30s", 123, 30, "#7b3fa0")],
    ),
    "2022-rapid-react": dict(
        title="2022 RAPID REACT match timeline",
        subtitle="AUTO 15s + 3s scoring delay + TELEOP 2:15 (135s): TELEOP includes CARGO scoring in the HUB and the HANGAR climb (LOW/MID/HIGH/TRAVERSAL RUNGS, scored at the end of the MATCH).",
        total=153,
        segments=[("AUTO 15s", 0, 15, "#3b6fb6"), ("3s", 15, 3, "#9aa7b8"), ("TELEOP 135s", 18, 105, "#d9772b"), ("HANGAR / end", 123, 30, "#7b3fa0")],
    ),
    "2023-charged-up": dict(
        title="2023 CHARGED UP match timeline",
        subtitle="AUTO 15s + 3s scoring delay + TELEOP 2:15 (135s): TELEOP includes GRID scoring, LINKS and the CHARGE STATION endgame (DOCKED/ENGAGED, PARK in the last part of the MATCH).",
        total=153,
        segments=[("AUTO 15s", 0, 15, "#3b6fb6"), ("3s", 15, 3, "#9aa7b8"), ("TELEOP 135s", 18, 105, "#d9772b"), ("CHARGE STATION / end", 123, 30, "#7b3fa0")],
    ),
}


def parse_segment(spec: str):
    label, start, dur, color = spec.rsplit(":", 3)
    return (label, float(start), float(dur), color)


def timeline(slug, title, subtitle, total, segments):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    fig, ax = plt.subplots(figsize=(13.5, 2.6), dpi=140)
    for label, start, dur, color in segments:
        y0 = 0.42
        ax.add_patch(Rectangle((start, y0), dur, 0.38, facecolor=color, edgecolor="white", linewidth=1.2))
        frac = dur / total
        fs = 9.5 if frac > 0.10 else (7.5 if frac > 0.04 else 6.5)
        ax.text(start + dur / 2, y0 + 0.19, label, ha="center", va="center", fontsize=fs, color="white", fontweight="bold")
    bounds = sorted({s[1] for s in segments} | {s[1] + s[2] for s in segments})
    for b in bounds:
        ax.text(b, 0.36, f"{b:.0f}s", ha="center", va="top", fontsize=8.5, color="#333")
    ax.set_xlim(-4, total + 4)
    ax.set_ylim(0.05, 1.0)
    ax.set_yticks([])
    ax.set_xticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.suptitle(title, x=0.01, ha="left", fontsize=11, fontweight="bold", y=0.985)
    fig.text(0.01, 0.03, subtitle, ha="left", va="bottom", fontsize=8.2, color="#333")
    fig.tight_layout(rect=[0, 0.05, 1, 0.93], pad=0.3)
    out = assets_dir(slug) / "timeline.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    print("wrote", out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--season", required=True, help="season folder, e.g. 2026-rebuilt")
    ap.add_argument("--title")
    ap.add_argument("--subtitle")
    ap.add_argument("--total", type=float)
    ap.add_argument("--segments", nargs="+", help="LABEL:START:DURATION:#COLOR ...")
    args = ap.parse_args()
    d = DEFAULTS.get(args.season, {})
    title = args.title or d.get("title")
    subtitle = args.subtitle or d.get("subtitle")
    total = args.total if args.total else d.get("total")
    segments = [parse_segment(s) for s in args.segments] if args.segments else d.get("segments")
    if not (title and subtitle and total and segments):
        ap.error(f"no defaults for {args.season}; pass --title, --subtitle, --total and --segments")
    timeline(args.season, title, subtitle, total, segments)


if __name__ == "__main__":
    main()
