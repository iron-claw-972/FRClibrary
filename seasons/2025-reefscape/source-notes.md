# Source Notes - 2025 Reefscape

## World-finals alliances
- Alliance selection: The Blue Alliance event pages (2025cmptx), Alliances tables.
- Championship winners/finalists: The Blue Alliance award rows on the same event pages.

## World-finals match scores
- Full playoff bracket: The Blue Alliance event page playoff tables (2025cmptx).

## Statbotics EPA / Elo
- Statbotics 2025 season data: the Statbotics site loads 2025 `team_years` from `https://storage.googleapis.com/site_v1/team_years/2025` (zlib-compressed JSON). Captured 2026-12-30. It contains 3,702 teams with EPA, AUTO/TELEOP/ENDGAME split, `rp_1`/`rp_2`/`rp_3` (2025 has three RPs: AUTO / CORAL / BARGE), record, and the REEFSCAPE breakdown components (coral L1-L4, processor/net algae, barge, auto leave).
- The public Statbotics CSV export (`v3/team_years.csv`, checked 2026-12-30) still ends at 2024 and the REST API `/team_years?year=2025` returns an error (HTTP 500 on the site's `/api/v3/site/team_years/2025`). The `data/` files for 2025 are built from the site data object in the same flat shape as the 2016-2024 v3 rows (`statbotics_top20_2025.csv` / `.json`), plus the component breakdown in the `comp_*` columns.
- The earlier top-10 read from the site table (which showed a different EPA scale, e.g. 4414 = 356.9) was replaced by the 2025 site data (EPA in REEFSCAPE points, e.g. 2056 = 120.1); the ranks differ accordingly.

