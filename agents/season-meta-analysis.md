# Season META analysis

Run every command here from the library folder, the one that holds `seasons/` and `agents/`.

**Use when:** the user asks what the best designs of a past season were, which mechanism types top robots used, or wants the META page for a year.

**META** = Most Effective Technology Available: the few designs the best robots had **at the end of the season**.

**Deliverable:** two files in `seasons/<slug>/`:

- `meta.md` - types, counts, reasons, and one row for every robot
- `data/meta_robots_<year>.csv` - the same classification as data

Example to copy: [2026 REBUILT](../seasons/2026-rebuilt/meta.md). For a placing game see [2025 REEFSCAPE](../seasons/2025-reefscape/meta.md).

**Needs:** Python 3, web access, and the season's `robot-lists.md`.

## Rules

- **Sort by mechanism, not only by strategy.** A type says how the part is built and moves: `Telescoping hook with a winch`, not `Climbs`. This holds for every category: intake, indexer, lift, launcher and climber. Job labels such as `Cycler`, `Station` or `GEARS only` are not types. Put them in the notes.
- **Every task in the game needs a mechanism category:** picking up, moving pieces inside, scoring, and climbing or the endgame. If nearly all robots used the same mechanism, or nothing can be found, say so on the page.
- **Cover every robot in `robot-lists.md`.** If nothing can be found, keep the row and write `Not confirmed`.
- **At most 3 main types per category. Aim for 2.**
- **A one-off is `Non-standard: <what it is>`,** not a new type. Merge small variations into a main type and put the detail in the note.
- **"No climb" is a real choice.** Use it when the robot had no climber or almost never used it.
- **Classify the final robot.** Many teams rebuild. Reveal videos and early photos often show a robot that no longer existed by the Championship.
- **Do not guess silently.** End a value with ` ?` when it is a judgement.
- **Say if the META changed during the season, and how.** Always answer this, even when the answer is "no". Keep it short: the page is about the final robots.
- **Popular is not the same as best.** Report what most robots used and what won.
- Follow the library rules in [the agents README](README.md): inches and pounds, live links, `(P2)` marks, no personal paths.

## Steps

### 1. Choose the categories

- Start with Intake, Indexer, Outtake and Climb.
- Read the season's `game-summary.md`. Add a category only if it changed how robots were built. Drop one the game did not need.

| Kind of game | Categories to consider |
|---|---|
| Many balls | Hopper, turret or fixed aim |
| Placing pieces | Elevator or arm, floor or station intake |
| Stacking or balancing | Lift, drivetrain |
| Any climb | How it grabs, what lifts the robot, how it carries partners |

### 2. Learn how teams talked about it

- Search Chief Delphi for the year: META, archetypes, "best <mechanism>", season review, lessons learned.
- Prefer posts from after the Championship for the final META. Note where people disagree.
- Also read a few dated posts from before the season, the first events, and just before the Championship. They show how opinion moved.
- Write 2 or 3 draft types per category, using the names teams use.

### 3. Collect evidence for every robot

Use the strongest source available:

1. The team's CAD, tech binder, or build thread
2. A pit interview or design review from the Championship
3. Photos and match video from the last events
4. Fan descriptions, such as simulator notes

- The Blue Alliance page `/team/<number>/<year>` links photos, videos, CAD and threads.
- Put the pictures in labelled contact sheets, so many robots can be compared at once.
- For each robot, search its thread for "rebuild". Check dates on every picture and video.
- If it was rebuilt into a different design, record the first design too.
- Record links to public CAD. Label which robot it shows when there are two.
- Older photos are often dead links. Public Onshape previews, video stills and `assets/robots/` in the season folder are good substitutes.

**For 2013 and older,** few good photos remain. These work best on Chief Delphi:

- Championship division threads and predictions
- "Best designs" and "robots to see" threads
- Posts where a team lists its own robot's parts
- Threads about one mechanism, such as "roller claw" or "stinger"

Check which team a post is about. A team number can appear in a post about another robot.

**Be gentle with websites:**

- Chief Delphi: one request at a time, a few seconds apart.
- YouTube: do not load video or search pages with a script. It blocks the connection. Public still images are fine.
- If a site shows a CAPTCHA, stop using it and say so. Do not try to get past it.

### 4. Count climbs from match data

```text
python agents/scripts/climb_record.py --year <year> <team> <team> ...
```

- **Leave out off-season events** with `--until <MM-DD>`, a date just after the Championship. They have different rules.
- Run it for the season, and again with `--from` for the Championship only.
- Compare early and late events with `--from` and `--until` to see whether climbing changed.
- Match pages also show other scoring counts, such as ALGAE in the NET or TRAPS. Compare these early and late too. They show a strategy change better than opinions do.
- `--list-events` shows event codes and dates.
- It reads the "Robot 1 Endgame" rows of match pages. If it counts 0 matches for a year, those rows are different or missing. Say so and use video instead.
- A full season for 40 robots is a few thousand pages and takes several minutes. Run it in the background.
- **2018 and 2019** list results by driver station, not by robot. Match the station order to the team order, and check a few matches against video.
- **2016 and 2017** do not say which robot scored what. Per-robot numbers are estimates. Say so on the page.
- **2015 and older** have only total scores. Compare average alliance scores early, late and at the Championship. Use forum posts for the rest.

### 5. Settle the types and classify

- Place the well-documented robots first. If they do not fit, change the types before going on.
- A type with one robot is non-standard.
- Two types that always appear together are one design. Say so.

### 6. Describe how the META changed

Add a short section named **How the META changed during the season**. It has:

- One clear sentence first: it changed a lot, a little, or not at all
- A small table: before the season, first events, before the Championship, Championship
- One line per category: what changed, or that it did not
- The rebuilt robots, first design to final design (built from the `first_design` column)
- Why teams switched, with a link

Do not claim a change from one team's rebuild. Look for several robots or posts that agree.

### 7. Write the page

- Copy the 2026 page and CSV and replace the content. Keep the marker comments.
- The CSV columns are explained at the top of [`meta_tables.py`](scripts/meta_tables.py). Then run:

```text
python agents/scripts/meta_tables.py <season>/data/meta_robots_<year>.csv <season>/meta.md
```

- It builds the count, rebuild and robot tables. CAD links in `top-robots.md` are added to the robot table by themselves. Put any other CAD in the `cad` column.
- The rebuild table shows the first two categories. To show others, add `<!-- shift-columns: Outtake, Indexer -->` to the page.
- It stops if a robot is missing or a category has more than 3 main types.
- Put the answer first: the complete winning designs, not just parts.
- Explain **why** each choice won or lost, with a link.
- List the gaps honestly.

### 8. Update the season pages

- `game-summary.md`:
  - Update the summary paragraph: name the winning designs, say how the META shifted, and correct anything the analysis disproved.
  - Put a prominent **In-depth META analysis** link directly under that paragraph. Copy the 2026 page.
- `robot-lists.md`: add a link to `meta.md`
- The META column in `seasons/summary.md`
- `status.md`

## Verification gate

- [ ] `meta_tables.py ... --check` prints OK
- [ ] The page says whether and how the META changed during the season
- [ ] The game summary paragraph agrees with the META page, with the link right under it
- [ ] Rebuilt robots are classified by their final version
- [ ] Every task in the game has a mechanism category, or the page says why not. Climb says how the robot climbs, not only if it climbs
- [ ] Every value without a `?` has evidence linked in its row
- [ ] Numbers in the text match the tables
- [ ] Library link check passes: `python agents/scripts/linkcheck_all.py`

## Using the result

- When you list options for a new robot, start with META pages from similar games.
- They do not replace your own search for past robots that did the same job.
- A past META fits its own game. Check why it won before copying it.
