# Agents - scripts

Reusable helper scripts for working on the FRC Library. Every script
resolves the library root from its own location (`agents/scripts/lib.py` ->
the library folder), so they run from anywhere and only read/write the
library folder.

Run them with any Python on PATH (needs `pymupdf`, `Pillow`, `matplotlib`):

| Script | What it does |
|---|---|
| `lib.py` | Shared paths (`LIB_ROOT`, `SEASONS_DIR`, `season_dir(slug)`, `assets_dir`, `official_dir`, `data_dir`, `seasons()`) and `get_manual_text(slug)` (extracts the game manual PDF text to `data/manual.txt`). |
| `extract_field.py` | Crops the manual arena figure (`Figure 5-1`) to `seasons/<slug>/assets/field.png`. `--season 2026-rebuilt --page 18 --caption "Figure 5-1"`. Pages are 1-based. |
| `trim_asset.py` | Trims white margins of an official piece image and saves `assets/<piece>.png` (e.g. coral, algae, fuel, cone, cube, note, high-note, cargo, power-cell). |
| `make_timeline.py` | Builds the match timeline bar chart `assets/timeline.png` (AUTO, scoring delay, TELEOP, shifts, endgame, protective windows). Has defaults for 2020-2026; pass `--title --subtitle --total --segments` for other seasons. |
| `move_large_files.py` | Moves files over their size limit (game manuals 50 MB, field drawings 25 MB, other files 10 MB; set in `LIMITS_MB`) from `official/` to `../FRClibrary-LargeFiles/seasons/<season>/`, next to the repository, moves them back if a limit is raised, fixes the links, and rebuilds `large-files.md`. Run after every download. |
| `fetch_large_files.py` | Downloads large files you do not have into the folder next to the repository. Without options it only lists them. `--season`, `--file` or `--all`. |
| `crop_figure.py` | Crops any figure from an official PDF to `assets/<name>.png`. `--list` shows the image rectangles on a page. Use it when the caption is below the figure or for game pieces. |
| `season_stats.py` | Prints Einstein score statistics, finals, top-3 EPA sum, and ready-made Quick links and top-5 table. |
| `rp_stats.py` | Prints the Statbotics top-5 EPA, top-3 by AUTO/TELEOP/ENDGAME, and the RP review stats (median/min/max + shape) from `data/statbotics_top20_<year>.csv` - use these numbers in the narrative. |
| `verify_gs.py` | Checks every `game-summary.md`: template order, narrative + RP review, no ft/cm/mm/kg, images embedded, Human Player section focused on scoring/feeding, Quick links. Exit 1 on problems. |
| `verify.py` | Checks every season folder: four season pages, `(P2)` markers, score-row shape, `data/` and `official/` present, local `official/` links resolve. |
| `linkcheck_all.py` | Verifies every relative link and image in every `.md` in the library resolves (URL-decodes names). |
| `link_robots.py` | Links every robot in `robot-lists.md` to its The Blue Alliance page for the season. Safe to run again; `--check` only reports missing links. |
| `meta_tables.py` | Builds the count and robot tables of a season `meta.md` from `data/meta_robots_<year>.csv`. `--check` only tests that the page is up to date. |
| `climb_record.py` | Counts how often each robot climbed, from The Blue Alliance match pages. `--year <year> <teams>`. |
| `md_viewer.py` | Shows the library in a browser. Uses `md_viewer.html`. Start it with `restart_web_browser.bat` on Windows or `start_browser.command` on a Mac (not tested on a Mac). |
| `check_robot_links.py` | Checks every web link in `top-robots.md`: 3 or more local, credited pictures per robot (2005-2019 may have fewer, but must say when there are none), web pages load, Onshape documents open without a login. Lists GrabCAD links to open by hand. `--season <slug>` for one season. |
| `update_human_player.py` | Writes the `## Human Player` section for every season from the canonical `hp-<year>.txt` files kept next to it. For a single season edit the `hp-<year>.txt` file and re-run it. |
| `update_summary_index.py` | Sets the game-summary column in `seasons/summary.md` from which seasons have a `game-summary.md`. |
| `move_scripts_into_agents.py` | One-off migration helper: moves/copies the canonical scripts from a scratch dir into `agents/scripts/`. |

## Human Player sections

The `hp-<year>.txt` files hold the Human Player text for each season. Rules for
writing it:

- First line: can the HUMAN PLAYER score at all, and how. 2026: `HUMAN PLAYERS
  can score FUEL in their HUB`; 2025: `score ALGAE in their NET` (ALGAE passed
  through the opponent's PROCESSOR); 2024: `press the AMP button to AMPLIFY the
  SPEAKER` and `SPOTLIGHT` with a HIGH NOTE in the last 20 s; 2020-2023: no
  human scoring - they only feed the robots/field.
- Then: how they feed the robots/field (OUTPOST 2026, CORAL STATION + PROCESSOR
  ALGAE feed 2025, SOURCE 2024, SUBSTATIONS 2023, TERMINALS 2022, LOADING BAY
  2020/2021).
- Keep only critical scoring/feeding tasks. No `A HUMAN PLAYER is a SCORING
  ELEMENT manager` role line, no staging areas, clothing, or generic reach/area
  rules.

## Recipe when writing a new game summary

1. `python agents/scripts/rp_stats.py --season <slug>` - take the RP numbers.
2. Read the manual `data/manual.txt` (via `lib.get_manual_text`) for scoring,
   limits, holding, human player.
3. Write `seasons/<slug>/game-summary.md` from `agents/game-summary-template.md`.
4. Images: `python agents/scripts/extract_field.py --season <slug> --page <n>`;
   `python agents/scripts/trim_asset.py --season <slug> --in official/<img> --out assets/<piece>.png`;
   `python agents/scripts/make_timeline.py --season <slug> --title ... --subtitle ... --total ... --segments ...`.
5. Run `python agents/scripts/verify_gs.py` and `python agents/scripts/linkcheck_all.py`.
