# FRC Library - Status

Progress of the FRC Library (seasons 2005-2026). Last updated: 2026-12-30.

## Scope

- Seasons: 2005-2026, one folder per season in `seasons/`.
- World finals = Einstein Field / Championship. Alliances are listed as Captain, Pick 1, Pick 2 (plus Pick 3 where the format has a 4th team).
- Pick 2 is marked `(P2)` everywhere so Pick 2 robots can be pulled for defensive strategy analysis later.
- Statbotics top 20 = top 20 teams of the season ranked by Statbotics EPA, with capability data (EPA split, RP, record; raw rows in `data/`).
- Mechanisms: `mechanisms/` folder, one folder per mechanism type (next phase).

## Per-season status
| Year | Game | Folder | Alliances (Captain/Pick1/Pick2) | Statbotics top 20 (capability) | Einstein bracket scores | Official materials (links) | Local official files | Source notes |
|---|---|---|---|---|---|---|---|---|
| 2005 | Triple Play | `seasons/2005-triple-play/` | complete | complete (EPA v3) | 7 matches | complete (8 local links) | 3 | yes |
| 2006 | Aim High | `seasons/2006-aim-high/` | complete | complete (EPA v3) | 7 matches | complete (12 local links) | 5 | yes |
| 2007 | Rack 'n Roll | `seasons/2007-rack-n-roll/` | complete | complete (EPA v3) | 8 matches | complete (6 local links) | 2 | yes |
| 2008 | FIRST Overdrive | `seasons/2008-first-overdrive/` | complete | complete (EPA v3) | 7 matches | complete (12 local links) | 5 | yes |
| 2009 | Lunacy | `seasons/2009-lunacy/` | complete | complete (EPA v3) | 6 matches | complete (12 local links) | 5 | yes |
| 2010 | Breakaway | `seasons/2010-breakaway/` | complete | complete (EPA v3) | 7 matches | complete (20 local links) | 9 | yes |
| 2011 | Logo Motion | `seasons/2011-logo-motion/` | complete | complete (EPA v3) | 6 matches | complete (34 local links) | 16 | yes |
| 2012 | Rebound Rumble | `seasons/2012-rebound-rumble/` | complete | complete (EPA v3) | 6 matches | complete (26 local links) | 12 | yes |
| 2013 | Ultimate Ascent | `seasons/2013-ultimate-ascent/` | complete | complete (EPA v3) | 9 matches | complete (28 local links) | 13 | yes |
| 2014 | Aerial Assist | `seasons/2014-aerial-assist/` | complete | complete (EPA v3) | 7 matches | complete (18 local links) | 8 | yes |
| 2015 | Recycle Rush | `seasons/2015-recycle-rush/` | complete | complete (EPA v3) | 16 matches | complete (24 local links) | 11 | yes |
| 2016 | FIRST Stronghold | `seasons/2016-first-stronghold/` | complete | complete (EPA v3) | 18 matches | complete (36 local links) | 17 | yes |
| 2017 | FIRST STEAMWORKS | `seasons/2017-first-steamworks/` | complete | complete (EPA v3) | 34 matches | complete (34 local links) | 16 | yes |
| 2018 | FIRST Power Up | `seasons/2018-first-power-up/` | complete | complete (EPA v3) | 34 matches | complete (36 local links) | 17 | yes |
| 2019 | Destination: Deep Space | `seasons/2019-destination-deep-space/` | complete | complete (EPA v3) | 36 matches | complete (26 local links) | 12 | yes |
| 2020 | Infinite Recharge | `seasons/2020-infinite-recharge/` | none (no world finals) | complete (EPA v3) | none (not played) | complete (58 local links) | 28 | yes |
| 2021 | Infinite Recharge at Home | `seasons/2021-infinite-recharge-at-home/` | none (no world finals) | n/a | none (not played) | complete (40 local links) | 20 | yes |
| 2022 | Rapid React | `seasons/2022-rapid-react/` | complete | complete (EPA v3) | 18 matches | complete (116 local links) | 59 | yes |
| 2023 | Charged Up | `seasons/2023-charged-up/` | complete | complete (EPA v3) | 15 matches | complete (52 local links) | 27 | yes |
| 2024 | Crescendo | `seasons/2024-crescendo/` | complete | complete (EPA v3) | 15 matches | complete (66 local links) | 33 | yes |
| 2025 | Reefscape | `seasons/2025-reefscape/` | complete | complete (EPA v3-equivalent from Statbotics site data; 2025 export not in CSV yet) | 16 matches | complete (58 local links) | 28 | yes |
| 2026 | REBUILT | `seasons/2026-rebuilt/` | complete (TBA alliances; picks marked P2) | complete (EPA from Statbotics site year 2026; CSV/API not yet published) | 16 matches | complete (36 local links) | 36 | yes |

## Notes

- **Layout:** top page [README.md](README.md) has Summary links to [seasons/summary.md](seasons/summary.md) and [mechanisms/README.md](mechanisms/README.md). Game summaries have a Quick links section at the top (top-10 EPA teams, season pages) and a Links section at the bottom.
- **Pick 2 tracking:** Pick 2 in every alliance table is marked `(P2)` (plus the 4th/backup roster member where a Pick 3 column exists) so Pick 2 robots can be pulled for defensive strategy analysis separately. Pick 1 is unmarked.
- **2005-2013:** division alliances are the 8-alliance-of-3 format from Jim Zondag's Championship History archive; the Einstein Field is the 4-division-champion tournament. Einstein brackets are complete; division bracket scores are on the linked division event pages.
- **2017-2019:** two Championships (Houston and St. Louis/Detroit); both Einstein fields are listed.
- **2020:** season ended by COVID-19 before the Championship; no Einstein field or alliance selection was held.
- **2020-2021:** 2020 Statbotics rows are partial-season (season ended after week 4 before the Championship); 2021 (at Home) has no Statbotics rows in the archive exports.
- **2025:** the Statbotics CSV export and REST API do not cover 2025 yet; the 2025 top 20 (EPA, AUTO/TELEOP/ENDGAME, three RPs, coral/algae breakdown, record) was built from the Statbotics site data object (`site_v1/team_years/2025`, captured 2026-12-30) and saved in `data/`.
- **2026:** Statbotics EPA top 20 read from the Statbotics site year selector 2026 (statbotics.popcornpenguins.com/teams) on 2026-12-30; CSV/API export for 2026 not yet published, so only the site's columns are saved (no per-team `comp_*` breakdown yet).

## Next

- Mechanisms folder: one folder per mechanism type, each collecting the best robots and examples of that mechanism across seasons.
- Per-team capability cards: what to pull for each team and season (to be decided next).

## Game summaries

- `game-summary.md` per season: all seasons 2005-2026 written (2005 Triple Play, 2006 Aim High, 2007 Rack 'n Roll, 2008 FIRST Overdrive, 2009 Lunacy, 2010 Breakaway, 2011 Logo Motion, 2012 Rebound Rumble, 2013 Ultimate Ascent, 2014 Aerial Assist, 2015 Recycle Rush, 2016 FIRST Stronghold, 2017 FIRST STEAMWORKS, 2018 FIRST POWER UP, 2019 DESTINATION: DEEP SPACE, 2020 INFINITE RECHARGE, 2021 INFINITE RECHARGE at HOME, 2022 RAPID REACT, 2023 CHARGED UP, 2024 CRESCENDO, 2025 REEFSCAPE, 2026 REBUILT). 2005: robot weight, bumpers, extension and ranking rules are missing because those manual sections are not in the library. Each has a 3-sentence narrative at the top (no heading), Quick links, manual field image + scoring element image(s), timeline bar chart, Human Player section, RP review, Sources and bottom Links.
- Template: `agents/game-summary-template.md`; agent guidance: `agents/README.md`.

## META designs

- `meta.md` is done for 2005 to 2026. Other seasons are not started.
- Method: [season META analysis](agents/season-meta-analysis.md).

## Top robots (photos and CAD)

- `top-robots.md` is done for 2005-2026 (2020 and 2021 share a page).
- Five robots with full public CAD in every season from 2022. For 2020/2021, 4 teams share 6 robots, and 1678's CAD needs an Onshape login.
- Seasons with fewer than 5: 2005 and 2006 have none, 2007 has 1, 2008 has 2, 2010 and 2017 have 4. The search stopped at the robots in `robot-lists.md`.
- 32 of the 150 robots on the 2005-2019 pages have no pictures. Each page lists them.
- 2024 EPA is an early-season copy (2024-03-01), so the order of the 2024 CAD picks is approximate.

## Update log

- 2026-12-30: top-robots.md added for 2005-2019 (235 pictures); 4 checked Einstein videos added at the top of every game summary except 2020 and 2021; 2025 ranking point labels fixed (AUTO, CORAL, BARGE).
- 2026-12-30: every robot in `robot-lists.md` linked to The Blue Alliance (all seasons except 2021, which lists no robots); 162 top-robot pictures saved in `assets/robots/` with credits.
- 2026-12-30: top-robots.md added for 2020-2026 with photos and CAD links; `check_robot_links.py` added; 2024 EPA marked as early-season data.
- 2026-12-30: game-summary.md added for 2005-2016 and rebuilt from the manual for 2022; awaiting user review. Fixed the 2011 event results link and the division-score notes in `match-scores.md` 2005-2013.
- 2026-12-30: 32 official files over 100 MB (14.9 GB) moved to `large_files/`, links fixed; double-wrapped local links in `official-materials.md` repaired.
- 2026-12-29: game-summary.md added for 2017, 2018, 2019 (with field, piece and timeline images and `agents/scripts/hp-<year>.txt`); awaiting user review.
- 2026-12-30: seasons 2005-2025 created with robot lists, Einstein brackets, official materials and source notes.
- 2026-12-30: fixed 2005-2006 Einstein bracket scores (TBA), 2015-2019 P2 marking, UTF-8 team names.
- 2026-12-30: 2025 top 20 completed from the Statbotics site data (was top 10 only).
- 2026-12-30: downloaded official materials into `seasons/<year>/official/` (347 files); `official-materials.md` rewritten with local + web links; 5 unrecoverable web-only links kept.
- 2026-12-30: added 2026 Statbotics top 20 (site year 2026) to robot-lists.md and game-summary.md.
- 2026-12-30: game-summary.md added for 2020, 2021, 2022, 2023; agents/ dir with guidance + template; field images from the manual; timeline charts; Human Player sections; RP review in narratives; Pick 1 no longer marked (P2) - only Pick 2 (and 4th roster member).
- 2026-12-30: game summaries now use total inches (no ft+in); top Quick links + bottom Links; seasons/README.md renamed seasons/summary.md; README Summary block.
- 2026-12-30: added 2026 REBUILT season folder (official docs 36 files, robot-lists from TBA 2026cmptx, Einstein scores 16 matches, source notes); game-summary.md added for 2024, 2025, 2026.

## Local official materials

- Every document linked from the FIRST archive (manuals, updates, Q&A, field drawings, field CAD/photos/zoned assets, KoP, inspection, safety, banners) is downloaded into `seasons/<year>/official/` with its original filename; `official-materials.md` links each item twice: local copy and web copy.
- Videos (YouTube/Twitch), Onshape CAD links and FRC Event Web result pages are linked only (not downloadable).
- A few FIRST links are dead at the source (404); 12 of them were recovered from the FIRST-South-Carolina/FIRST-archive GitHub mirror (`raw.githubusercontent.com`, same filenames) and downloaded into `official/`. 5 remain web-only: 2017 digital-animation award PDF, 2018 WPI kickoff field photos zip, 2019 safety manual, 2021 KoP archive page, 2025 community award pages.
- Big official files (game manuals over 50 MB, field drawings over 25 MB, other files over 10 MB) are kept next to the repository in `../FRClibrary-LargeFiles/seasons/<season>/`. See [large files](large-files.md) for the list and how to download them. The limits are set in `agents/scripts/move_large_files.py`.

