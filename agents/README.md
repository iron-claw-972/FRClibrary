# Agents - FRC Library

Guidance for agents working on this library: what the files are, how they were built, and the conventions every new/changed file must follow.

## What this library is

- `seasons/<year>-<game>/` - one folder per FRC season (2005-2026), with world-finals (Einstein) alliances, Statbotics EPA top 20 + capability data, Einstein playoff scores, official materials (downloaded), a game summary, and source notes.
- `mechanisms/` - to be built: one folder per mechanism type.
- `seasons/summary.md` - the seasons index (newest year at the top). `README.md` is the home page with a Summary block linking the seasons and mechanisms summaries and `status.md`.
- `status.md` - what data goes in each folder and what is complete per year.

A template to fill per season lives in `agents/game-summary-template.md`. Reusable helper scripts (field/piece images, timeline chart, RP stats, human-player section, link and summary checks) live in `agents/scripts/` - see `agents/scripts/README.md`.

## File conventions

- All markdown files: docs referenced by path (e.g. an official PDF, a data CSV) must be **live links** to the local file and (if it exists) a web link, never bare code paths.
- Everything in **inches and pounds** - no feet, metres, cm, mm, kg, or "ft + in". Field and robot dimensions use total inches (e.g. "48 in.", "42 in.", "12 in.").
- Lists longer than 2 items must be bullets (or tables).
- Relative links are resolved from the file's own folder (the local viewer resolves relative links by path). From a season folder: `../summary.md`, `../../README.md`, `../../status.md`.
- Every robot in `robot-lists.md` links to its The Blue Alliance page for that season. After editing a list, run `python agents/scripts/link_robots.py`.
- Pick 2 in alliance tables is marked `(P2)` - it is tracked separately for defensive strategy analysis. Pick 1 is never marked.

## Game summary (`game-summary.md`)

Contents, in order (template: `agents/game-summary-template.md`):
1. `# <year> <GAME> - Game Summary` then a 3-sentence prose narrative paragraph with no heading and no "Narrative summary" label. The narrative must cover the game briefly and review the RPs (see RP review below).
2. `## Quick links` - 4 Einstein finals videos, top-10 teams by EPA (each links to `robot-lists.md`), season pages (Robot lists, Match scores, Official materials, Source notes), and the up links (Seasons summary, Home, Status).
3. Field diagram image (`assets/field.png`, a crop of the manual's Figure 5-1 arena illustration) and scoring element images (`assets/coral.png`, `assets/algae.png` etc. from official images or the manual) right under the narrative/quick-links, before the detailed sections.
4. Match timeline bar chart (`assets/timeline.png`) showing AUTO, the scoring delay, TELEOP, and every phase within TELEOP (shifts, endgame, protective windows).
5. `## Game pieces and scoring` - pieces with dimensions and counts, match structure, a scoring table with AUTO/TELEOP columns, ranking points, coopertition.
6. `## Robot limits` - weight, perimeter, start height, in-match height/extension, bumper weight.
7. `## Bumper gap rules`
8. `## Extension beyond frame perimeter`
9. `## Holding game pieces`
10. `## Human Player` - focus on the critical scoring and feeding tasks only: first, can the human player score at all and how (e.g. 2026: HUMAN PLAYERS can score FUEL in their HUB; 2025: score ALGAE in their NET; 2024: AMPLIFY the SPEAKER with the AMP button and SPOTLIGHT with a HIGH NOTE; 2022/2023/2020/2021: no human scoring - they only feed the robot/field). Then how they feed the robots/field (OUTPOST, CORAL STATION, TERMINAL, AMP, SUBSTATION, LOADING BAY). Never use the manual's role line ("A HUMAN PLAYER is a SCORING ELEMENT manager") and drop role boilerplate, staging areas, clothing and generic reach/area rules.
11. `## Championship (Einstein) scores` - highest match scores and finals.
12. `## Top teams (Statbotics <year> EPA ...)` - top table, leaders by AUTO/TELEOP, and the comparison of EPA to alliance scores.
13. `## Sources` then `## Links` at the bottom (as last section).

### RP review (required in the narrative)

Use the RP fields in the top-20 data to judge how each RP mattered:
- Before 2016: Statbotics has only a total EPA - no AUTO/TELEOP/ENDGAME split and no RP data. Do not estimate them. Say "no RP data" in the narrative and describe how the season ranked teams from the manual instead.
- For 2016: `rp_1_epa` (defenses / BREACH), `rp_2_epa` (tower / CAPTURE).
- For 2017: `rp_1_epa` (four ROTORS), `rp_2_epa` (40 kPa pressure).
- For 2018: `rp_1_epa` (AUTO QUEST), `rp_2_epa` (FACE THE BOSS).
- For 2019: `rp_1_epa` (complete ROCKET), `rp_2_epa` (HAB Docking).
- For 2022: `rp_1_epa` (CARGO BONUS), `rp_2_epa` (HANGAR BONUS).
- For 2024: `rp_1_epa` (MELODY), `rp_2_epa` (ENSEMBLE).
- For 2025: `rp_1_epa` (AUTO), `rp_2_epa` (CORAL), `rp_3_epa` (BARGE).
- For 2026: `energized_rp`, `supercharged_rp`, `traversal_rp`.
State for each RP whether the top teams nearly all earn it, almost none try, or the values spread - and say how that changes the game. Example phrasings: "the CORAL RP was expected (median 0.77, up to 1.03), while BARGE varied even among top teams (0.10-0.80)". Use median/min/max of the top-20 values in the data file.

Endgame-and-RP rule of thumb: read the endgame component and the endgame RP (e.g. BARGE/TRAVERSAL) together - does everyone in the top teams get it? Do none of them try? Or somewhere in between.

## META designs (`meta.md`)

Follow the [season META analysis](season-meta-analysis.md) guide. The tables are built from `data/meta_robots_<year>.csv`; edit the CSV, not the tables.

When a season has `meta.md`, its game summary paragraph names the winning designs and how they changed, and may run past 3 sentences. The **In-depth META analysis** link goes directly under it.

## Top robots (`top-robots.md`)

Photos and CAD of the best robots, done for 2005-2026. 2020 and 2021 share the page in the 2020 folder, because there was no Einstein and 2021 repeated the game.

- **Which robots:** captain, Pick 1 and Pick 2 of the Einstein champion and finalist alliances, then down the EPA list until 5 robots have full CAD. For 2005-2019, continue with the other robots in `robot-lists.md` and stop there, even with fewer than 5.
- **Pictures:** at least 3 per robot for 2020 and later. For 2005-2019 use what can be found, and write "No working pictures found." when there are none. Look at each one to confirm the team number and season. Save it as `assets/robots/<team>-<n>.jpg` (1600 pixels at most), show it with `<img src="..." alt="..." width="300">`, link it to its source page, and add it to `assets/robots/credits.md`.
- **CAD:** Onshape, STEP, Parasolid or SolidWorks files of the complete robot. Check the preview image: a file without the drivetrain is not full CAD and goes under "Other CAD found". Say so when a login is needed.
- **Where to look:**
  - The Blue Alliance team page for the year (photos, CAD and videos)
  - Chief Delphi release and reveal threads
  - the [Spectrum 3847 CAD collection](https://docs.google.com/spreadsheets/d/1acT6PpdR5l3zVhPqrehgamPsnUbk6yg-2JC5FcwIbb4)
  - GrabCAD, team websites, and "Behind the Bumpers" videos
- **Do not link** `ccisdrobonauts.org` (118's old site). It now redirects to a gambling site.
- **Check:** run `python agents/scripts/check_robot_links.py`.

## Einstein finals videos

Four YouTube links at the top of each `game-summary.md`:

- **Which matches:** finals first. 2017-2019 had two championships, so use two finals from each. Fill up to 4 with late Einstein playoff matches and label them.
- **Where to look:** the The Blue Alliance page of each match (`/match/<event>_f1m1`). Its event playlist links are broken, and some of its videos are deleted.
- **Check:** open each video. It must play, and the title must match the year and match.

## Official materials

- Each document from the FIRST archived-games page is downloaded to `seasons/<year>/official/` and listed in `official-materials.md` in tables: Item | Local copy (`official/<file>`) | Web copy (original URL) | Status.
- **Large files:** `official/` may hold game manuals up to 50 MB, field drawings up to 25 MB, and other files up to 10 MB. Nothing bigger may stay there. After downloading, run `python agents/scripts/move_large_files.py`: it moves them to `../FRClibrary-LargeFiles/seasons/<season>/`, next to this repository, fixes the links and updates the [list of large files](../large-files.md). They are not in git, so always keep the web link. If you need a large file that is not on this computer, tell the user its size first, then run `python agents/scripts/fetch_large_files.py --file <name>`. The script sorts files by name; check the kind it prints with `--dry-run`. To change a limit, edit `LIMITS_MB` in that script and run it again; files move in either direction.
- Videos, Onshape CAD, FRC Event Web/TBA pages are linked online only. Dead FIRST links with a public mirror were recovered from the FIRST-South-Carolina/FIRST-archive GitHub mirror.

## Data sources and how they were collected

- **Alliances / Einstein brackets**: The Blue Alliance event pages (`thebluealliance.com/event/<key>`), 2014-2026. 2005-2013 division alliances come from Jim Zondag's Championship History spreadsheet (Chief Delphi), with the Einstein finals from TBA/FIRST Event Web.
- **Einstein match scores**: TBA event pages (playoff tables) for 2005-2019 and 2022-2026; for 2026 the FRC Event Web playoffs page was also parsed.
- **Statbotics EPA**: `v3/team_years.csv` from the `avgupta456/statbotics-csvs` GitHub repo (2005-2024). For 2025 the site data object `https://storage.googleapis.com/site_v1/team_years/2025` (zlib-compressed JSON) was used. For 2026 the Statbotics site table (`statbotics.popcornpenguins.com/teams`, year selector 2026) was read with browser automation because the CSV/API did not serve 2026. The API `api.statbotics.io` returned errors for 2025/2026 at collection time.
- **Game rules**: extracted text of the local game manual PDFs (`pypdf`/`pymupdf`), citing rule numbers and tables.
- **Field image / scoring element images**: rendered from the manual PDF Figure 5-1 page (crop of the figure region), or extracted from the official field-images zip in `official/`.
- **Timeline and field graphics**: `assets/timeline.png` generated with matplotlib from the manual's match timeline; field is a manual crop.

## Agent guidance for new seasons (filling game-summary.md)

1. Read the manual sections: 5.x arena pieces, 6.x match/scoring/human player, 7.x game rules (extension, holding), 8.1 robot construction limits (weight, perimeter, height, extension, bumper gaps).
2. Fill the table in `agents/game-summary-template.md`; quote values in total inches / pounds only.
3. Extract the field image from the manual Figure 5-1 (see field crop approach) and scoring element images (manual figure or official photos).
4. Build the timeline bar chart (AUTO, delay, TELEOP, phases within TELEOP, protective windows).
5. Compute top-20 EPA and the RP stats from `data/statbotics_top20_<year>.csv`; write the narrative and RP review.
6. Update `seasons/summary.md` (game summary column), `status.md`, and the season's `robot-lists.md` / `match-scores.md` pointers.
7. Run the link check (all local links resolve) and verify the RP review uses median/min/max.

## Checklist before finishing

- [ ] Game summary follows the template order; narrative has no heading and no "Narrative summary" words.
- [ ] No ft, cm, mm, m, kg anywhere in the summary (inches + lbs only).
- [ ] Field image, scoring element image(s), timeline bar chart embedded at top.
- [ ] Quick links at top (top-10 EPA teams link to robot-lists.md); Links section at the bottom.
- [ ] Human Player section focuses on scoring/feeding only (starts with whether/how they score) - no "A HUMAN PLAYER is a ... manager" role line, no role boilerplate.
- [ ] RP review in the narrative (expected vs varied among top teams).
- [ ] Every referenced document has a live local link (and web link when one exists).
- [ ] Lists longer than 2 items are bullets.
- [ ] No file over its size limit in `official/` (`move_large_files.py` run after downloads).
- [ ] seasons/summary.md ordered newest year first.
