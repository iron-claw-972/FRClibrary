"""Check every game-summary.md against the library conventions.

Usage:
    python agents/scripts/verify_gs.py
    python agents/scripts/verify_gs.py --season 2014-aerial-assist

For every seasons/*/game-summary.md the script checks:
- required sections are present and in template order (see agents/README.md):
  Quick links, narrative, field image, scoring elements, timeline, Game pieces
  and scoring, Robot limits, Bumper gap rules, Extension beyond frame perimeter,
  Holding game pieces, Human Player, Championship (Einstein) scores, Top teams,
  Sources, Links (Links must be the last section);
- the narrative paragraph exists right after Quick links, has no heading and no
  "Narrative summary" words, and mentions the RP review (RP + median/varied/expected);
- no imperial/metric leftovers: no ft, feet, cm, mm, kg, m (metres);
- assets/field.png, assets/timeline.png and at least one piece image exist and
  are embedded;
- Human Player section exists and is about scoring/feeding, not just role text;
- Quick links block contains top-10 team links to robot-lists.md and links to the
  season pages and up links.
Exit code 1 when a problem is found.
"""
from __future__ import annotations

import argparse
import re
import sys

from lib import SEASONS_DIR, seasons

REQUIRED = [
    "## Quick links",
    "## Game pieces and scoring",
    "## Robot limits",
    "## Bumper gap rules",
    "## Extension beyond frame perimeter",
    "## Holding game pieces",
    "## Human Player",
    "## Championship (Einstein) scores",
    "## Top teams",
    "## Sources",
    "## Links",
]

BAD_UNITS = [(r"\bft\b", "ft"), (r"\bfeet\b", "feet"), (r"\bcm\b", "cm"), (r"\bmm\b", "mm"), (r"\bkg\b", "kg"), (r"\bmetres?\b", "metre"), (r"\bmeters?\b", "meter")]
NARR_BANNED = [(r"Narrative summary", "Narrative summary label"), (r"\*\*Narrative", "narrative heading")]


def check(slug: str) -> list[str]:
    p = SEASONS_DIR / slug / "game-summary.md"
    t = p.read_text(encoding="utf-8")
    problems: list[str] = []
    if not t.startswith("# "):
        problems.append("missing H1 title")
    for sec in REQUIRED:
        if sec not in t:
            problems.append(f"missing section {sec}")
    lines = t.splitlines()
    for i, line in enumerate(lines):
        for pat, label in BAD_UNITS:
            if re.search(pat, line, flags=re.I):
                problems.append(f"unit leftover ({label}): {line[:90]}")
        for pat, label in NARR_BANNED:
            if re.search(pat, line):
                problems.append(f"{label}: {line[:90]}")
    # section order
    idx = {sec: (t.find(sec) if sec in t else 10**9) for sec in REQUIRED}
    ordered = all(idx[REQUIRED[i]] <= idx[REQUIRED[i + 1]] for i in range(len(REQUIRED) - 1))
    if not ordered:
        problems.append("sections out of template order")
    # Links must be the last '## ' section
    heads = [i for i, l in enumerate(lines) if l.startswith("## ")]
    if "## Links" in t and lines[max(heads)] != "## Links":
        problems.append("Links is not the last section")
    # narrative right after Quick links, before the first image
    img_idx = next((i for i, l in enumerate(lines) if l.startswith("![")), None)
    quick = next((i for i, l in enumerate(lines) if l == "## Quick links"), None)
    if quick is not None and img_idx is not None:
        narr = " ".join(x for x in lines[quick + 1:img_idx] if x.strip() and not x.startswith(("[", "**", "_", "#", ">")) and "Season pages" not in x and "Seasons summary" not in x)
        if len(narr.split()) < 60:
            problems.append("narrative paragraph missing/too short after Quick links")
        if not ("RP" in narr and any(w in narr for w in ("median", "varied", "expected", "never", "rare"))):
            if slug == "2021-infinite-recharge-at-home":
                if not ("no Statbotics" in narr or "no RP review" in narr):
                    problems.append("2021 narrative should state there is no RP review (no Statbotics data)")
            elif int(slug[:4]) < 2016:
                if "no RP data" not in narr:
                    problems.append("narrative should say Statbotics has no RP data before 2016 (\"no RP data\")")
            else:
                problems.append("narrative has no RP review (median/varied/expected/never)")
    else:
        problems.append("no image/narrative block found")
    # images
    for name in ("assets/field.png", "assets/timeline.png"):
        if name not in t:
            problems.append(f"image {name} not embedded")
        if not (SEASONS_DIR / slug / name).exists():
            problems.append(f"image file missing {name}")
    if not any(re.search(r"assets/[a-z0-9-]+\.png", t.replace("assets/field.png", "").replace("assets/timeline.png", "")) for _ in [0]):
        problems.append("no scoring element image embedded")
    # human player section content
    m = re.search(r"## Human Player\n(.*?)(?=\n## )", t, flags=re.S)
    if not m:
        problems.append("missing Human Player section")
    else:
        hp = m.group(1)
        low = hp.lower()
        if "scoring element manager" in low or "game piece manager" in low or "power cell manager" in low or "cargo manager" in low:
            problems.append("Human Player section uses the manual's 'a ... manager' role line")
        if not any(w in low for w in ("score", "feed")):
            problems.append("Human Player section does not say how they score/feed")
        if len(hp.split()) > 260:
            problems.append("Human Player section is too long (keep to scoring/feeding)")
    # quick links
    qm = re.search(r"## Quick links\n(.*?)(?=\n## |\n!\[)", t, flags=re.S)
    if qm:
        q = qm.group(1)
        if len(re.findall(r"\[[0-9a-z]+\]\(robot-lists\.md\)", q)) < 2 and slug != "2021-infinite-recharge-at-home":
            problems.append("Quick links: top teams not linked to robot-lists.md")
        for page in ("robot-lists.md", "match-scores.md", "official-materials.md", "source-notes.md", "../summary.md", "../../README.md", "../../status.md"):
            if page not in q:
                problems.append(f"Quick links: missing {page}")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--season", help="check only this season folder")
    only = ap.parse_args().season
    total = 0
    bad = 0
    for slug in [only] if only else sorted(seasons()):
        if not (SEASONS_DIR / slug / "game-summary.md").exists():
            continue
        probs = check(slug)
        total += 1
        if probs:
            bad += 1
            print("==", slug)
            for pr in probs:
                print("  -", pr)
        else:
            print("ok", slug)
    print(f"\nchecked {total} game summaries, {bad} with problems")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
