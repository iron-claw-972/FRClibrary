"""Check the structure of every season folder.

Usage:
    python agents/scripts/verify.py

For each seasons/<year>-<game>/:
- robot-lists.md, match-scores.md, official-materials.md, source-notes.md exist
  and are not near-empty;
- robot-lists.md marks Pick 2 with "(P2)" (no Pick 1 markers);
- match-scores.md score rows are well formed (5 cells, numeric scores);
- data/ has the Statbotics top-20 CSV (every season except 2021, which has no
  Statbotics data) and official/ has downloaded materials;
- every local link in official-materials.md resolves (links to large
  files are skipped when the file is not on this computer; see large-files.md);
- no file in official/ is over its size limit in move_large_files.py.
"""
from __future__ import annotations

import re
import sys
import urllib.parse

from lib import LARGE_NAME, LIB_ROOT, SEASONS_DIR, seasons
from move_large_files import LIMITS_MB, kind, too_big


def main():
    problems = []
    count = 0
    for d in seasons():
        p = SEASONS_DIR / d
        if not p.is_dir():
            continue
        count += 1
        for f in ("robot-lists.md", "match-scores.md", "official-materials.md", "source-notes.md"):
            fp = p / f
            if not fp.exists():
                problems.append(f"{d}: missing {f}")
            elif fp.stat().st_size < 200:
                problems.append(f"{d}: tiny {f} ({fp.stat().st_size} bytes)")
        rl = p / "robot-lists.md"
        if rl.exists():
            txt = rl.read_text(encoding="utf-8")
            if "(P2)" not in txt and not d.startswith(("2020", "2021")):
                problems.append(f"{d}: no (P2) markers")
            if "(P2) (P2)" in txt:
                problems.append(f"{d}: duplicate (P2)")
        ms = p / "match-scores.md"
        if ms.exists():
            for ln in ms.read_text(encoding="utf-8").splitlines():
                if re.match(r"^\| (sf|f|qf|ef|Finals|f\d)", ln):
                    cells = [c.strip() for c in ln.strip("|").split("|")]
                    # strip markdown bold/links from the score cells
                    nums = [re.sub(r"[^0-9]", "", c) for c in cells]
                    if len(cells) != 5 or not all(nums[i].isdigit() for i in (2, 4)):
                        problems.append(f"{d}: bad score row {ln[:80]}")
                        break
        data = p / "data"
        if not d.startswith("2021"):
            if not data.is_dir() or not any(data.iterdir()):
                problems.append(f"{d}: empty data/")
        off = p / "official"
        if not off.is_dir() or not any(off.iterdir()):
            problems.append(f"{d}: empty official/")
        else:
            for f in off.iterdir():
                if too_big(f):
                    problems.append(f"{d}: {f.name} is over {LIMITS_MB[kind(f.name)]} MB - run move_large_files.py")
        om = p / "official-materials.md"
        if om.exists():
            t = om.read_text(encoding="utf-8")
            bad = 0
            for m in re.finditer(r"\]\(((?:official|\.\./\.\./\.\./FRClibrary-LargeFiles)/[^)]+)\)", t):
                rel = urllib.parse.unquote(m.group(1))
                target = p / rel
                if LARGE_NAME in rel and not target.exists():
                    continue
                if not target.exists() or target.stat().st_size == 0:
                    bad += 1
            if bad:
                problems.append(f"{d}: {bad} broken local official/ links")
    print("seasons:", count)
    print("problems:", len(problems))
    for x in problems[:40]:
        print(" -", x)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
