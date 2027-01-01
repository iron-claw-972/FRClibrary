"""Move the reusable helper scripts into the library's agents/scripts folder.

Usage:
    python agents/scripts/move_scripts_into_agents.py --from <dir>

One-off migration helper: copies the named script files from a staging/scratch
directory into agents/scripts/ (overwriting), then removes the originals.
Run it only if you still have scripts outside the library that should live
with the library. The canonical copies live in agents/scripts/.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent

NAMES = [
    "make_timeline.py",
    "extract_field.py",
    "trim_asset.py",
    "rp_stats.py",
    "verify_gs.py",
    "verify.py",
    "linkcheck_all.py",
    "update_human_player.py",
    "lib.py",
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="src", required=True, help="scratch directory holding the old scripts")
    ap.add_argument("--keep", action="store_true", help="copy instead of moving")
    args = ap.parse_args()
    src = Path(args.src)
    moved = 0
    for name in NAMES:
        p = src / name
        if p.exists():
            shutil.copy2(p, HERE / name)
            if not args.keep:
                p.unlink()
            moved += 1
            print("moved" if not args.keep else "copied", name)
    print(f"{moved} files -> {HERE}")


if __name__ == "__main__":
    main()
