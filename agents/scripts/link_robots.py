"""Link every robot in seasons/*/robot-lists.md to its The Blue Alliance page.

A robot is a "<number> <name>" cell in a Captain, Pick or Team column. The link
goes to that team's page for the season: thebluealliance.com/team/<number>/<year>.
Cells that are already linked are left alone, so the script can be run again.

Usage: python agents/scripts/link_robots.py [--check]
--check changes nothing and exits 1 when a robot has no link.
"""
import argparse
import re
import sys

from lib import SEASONS_DIR

TBA = "https://www.thebluealliance.com/team"
ROBOT = re.compile(r"^(\s*)((\d+)[A-Z]?(?: .*?)?)((?: \(P2\))?\s*)$")


def link_page(text, year):
    """Return (new text, robots linked now, robot cells that could not be read)."""
    out, cols, new, odd = [], [], 0, []
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            cols = []
        elif i + 1 < len(lines) and re.match(r"\|[-:| ]+\|\s*$", lines[i + 1]):
            heads = [c.strip() for c in line.split("|")]
            cols = [n for n, h in enumerate(heads) if h in ("Team", "Captain") or h.startswith("Pick ")]
        elif not re.match(r"\|[-:| ]+\|\s*$", line):
            cells = line.split("|")
            for n in cols:
                cell = cells[n] if n < len(cells) else ""
                if not cell.strip(" -") or f"]({TBA}/" in cell:
                    continue
                m = ROBOT.match(cell)
                if m:
                    cells[n] = f"{m[1]}[{m[2]}]({TBA}/{m[3]}/{year}){m[4]}"
                    new += 1
                else:
                    odd.append(cell.strip())
            line = "|".join(cells)
        out.append(line)
    return "\n".join(out), new, odd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    total, bad = 0, 0
    for page in sorted(SEASONS_DIR.glob("*/robot-lists.md")):
        raw = page.read_bytes().decode("utf-8")
        new_text, new, odd = link_page(raw, page.parent.name[:4])
        if new and not a.check:
            page.write_bytes(new_text.encode("utf-8"))
        total += new
        bad += len(odd) + (new if a.check else 0)
        print(f"{page.parent.name}: {new} {'not linked' if a.check else 'linked'}" + (f", could not read {odd}" if odd else ""))
    print(f"total {total}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
