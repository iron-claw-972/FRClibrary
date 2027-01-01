# Source Notes - 2026 REBUILT

## World-finals alliances
- Alliance selection: The Blue Alliance event page for 2026cmptx (Alliances table), collected 2026-12-30.
- Championship winners/finalists: The Blue Alliance award rows on the same event page (winners 1323, 1538, 4065, 4414; finalists 868, 2046, 2910, 4206).
- The TBA page reached on 2026-12-30 shows blank seeds in the alliances table; picks are in order Captain / Pick 1 / Pick 2 / Pick 3.

## World-finals match scores
- Full Einstein bracket: FRC Event Web 2026 CMPTX playoffs page (https://frc-events.firstinspires.org/2026/CMPTX/playoffs), cross-checked with The Blue Alliance 2026cmptx (16 matches; finals 456-518, 711-561, 712-406).

## Statbotics EPA / Elo
- 2026 Statbotics EPA: read from the Statbotics site (https://statbotics.popcornpenguins.com/teams, year selector 2026) on 2026-12-30; the team list is served from `data-statbotics.popcornpenguins.com` (the 2026 `live/team_years` bundle was fetched by the page, not by direct URL - direct guesses of the 2026 bundle URL returned 404). Columns on the site for 2026: EPA Rank, Normalized EPA, EPA, Auto EPA, Teleop EPA, Endgame EPA, Energized RP, Supercharged RP, Traversal RP, Record, Winrate (negative RP values mean the RP was rarely met).
- The public Statbotics CSV export (`v3/team_years.csv`) and REST API `/team_years?year=2026` still do not serve 2026 (API 500; CSV ends 2025). Top-20 rows saved in [`data/statbotics_top20_2026.csv`](data/statbotics_top20_2026.csv) / `.json` from the site table; the extra per-team breakdown (`comp_*`) is pending the 2026 export.
- The `storage.googleapis.com/site_v1/team_years/2026` object contains no 2026 EPA.

## Season note
- 2026 REBUILT: official documents (manual, team updates, Q&A, field drawings/CAD, KitBot, KoP checklists, inspection, AprilTags, photos) are in `official/` (36 files, ~1.7 GB); videos, Onshape CAD and event pages are linked in `official-materials.md`.
## Update log
- 2026-12-30: 2026 Statbotics top 20 (site year 2026) added to robot-lists.md and game-summary.md.
