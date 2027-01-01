# 2009 Lunacy - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=PJF7PBifT1E)
- [Final 2](https://www.youtube.com/watch?v=9-uPAZp3zmw)
- [Semifinal 1, match 2](https://www.youtube.com/watch?v=_Ny4KMUtCIY)
- [Semifinal 2, match 2](https://www.youtube.com/watch?v=h3x-dmaW9cE)

**Top 10 teams by EPA for this season:** [67](robot-lists.md) · [2056](robot-lists.md) · [1114](robot-lists.md) · [968](robot-lists.md) · [217](robot-lists.md) · [111](robot-lists.md) · [399](robot-lists.md) · [71](robot-lists.md) · [103](robot-lists.md) · [1918](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In Lunacy every robot tows a TRAILER on a slippery fiberglass floor, and two three-robot alliances score by putting 9 in. balls into the TRAILERS of the other alliance, with human players allowed to throw balls in directly. The winning design was a power dumper: a tall hopper with wide powered rollers or belts that empty 10 or more balls in about 2 seconds from right next to the TRAILER. All three champions (111, 67 and 971) had one, while finalist 217 showed that a very fast turret shooter could nearly keep up. During the season several teams replaced shooters with dumpers, because almost all scoring happened from within about 24 in. The best robot averaged 46.3 EPA against a median Einstein alliance score of 86 and a best of 123; most balls are worth 2 points, but each SUPER CELL is worth 15 and may enter play only in the last 20 seconds. All robots used the same low-grip wheels, so traction control mattered more than motor power, inside a fixed 28 x 38 x 60 in., 120 lbs envelope with no extension. There is no RP data for 2009: teams were ranked by win-loss-tie points, then by a ranking score built mostly from the losing alliance's score, which rewarded close, high-scoring wins.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 98 top robots, with public CAD where it was found.

![2009 Lunacy field](assets/field.png)

![Starting layout: robots, trailers, human players and game pieces](assets/field-start.png)

![MOON ROCK](assets/moon-rock.png)

![EMPTY CELL](assets/empty-cell.png)

![SUPER CELL](assets/super-cell.png)

![PAYLOAD TRAILER, the moving goal](assets/trailer.png)

![2009 Lunacy match timeline](assets/timeline.png)

_Compiled from the FIRST 2009 Lunacy game manual (local copy: [`official/2009-game-manual.pdf`](official/2009-game-manual.pdf)), the [team updates](official/2009-team-updates.pdf), the official drawings, Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2009.csv`](data/statbotics_top20_2009.csv))._

## Game pieces and scoring

- **Game pieces:** all three are the same "Orbit Ball", 9 in. in diameter, an open weave of 1 in. wide fabric-covered strips. Only the color differs. The manual gives no weight.
  - **MOON ROCK** (orange and purple): 120 per MATCH, 20 per team.
  - **EMPTY CELL** (orange and blue): up to 4 per alliance, starting at the OUTPOST.
  - **SUPER CELL** (green and purple): up to 4 per alliance, 2 at each FUELING STATION.
- **Match structure:** 15 s AUTONOMOUS + 120 s TELEOPERATED (2:15). SUPER CELLS may enter play only in the last 20 s. There is no separate endgame task.
- **Scoring (G03-G08):** points come from the balls held in the opposing alliance's TRAILERS at the end of the MATCH.

| Action | AUTO | TELEOP |
|---|---|---|
| MOON ROCK in an opposing TRAILER | 2 | 2 |
| EMPTY CELL in an opposing TRAILER | 2 | 2 |
| SUPER CELL in an opposing TRAILER | - | 15 (last 20 s) |
| PENALTY, taken from the offender's own score | -10 | -10 |

- **No AUTO bonus:** a ball scores the same in either period. Robot and human player scores also count the same.
- **Unlocking a SUPER CELL (G22, G23):**
  - An EMPTY CELL must travel from the OUTPOST to one of the alliance's FUELING STATIONS, normally by robot.
  - In the last 20 s, each EMPTY CELL there can be exchanged for one SUPER CELL.
  - Using a SUPER CELL early, or without the exchange, costs two PENALTIES (20 points), though it can still score ([Team Update 16](official/2009-team-updates.pdf)).
- **No descoring (G25.1):** deliberately removing scored balls is a PENALTY and they still count. Covering any TRAILER is not allowed either (Team Update 1).
- **Catch-up rule (G14):** a team that won its last MATCH by more than 2x starts with one EMPTY or SUPER CELL fewer. More than 3x costs two.
- **The TRAILER, a moving goal (Section 6.4):**
  - Hexagonal base, 28 in. across the flats and 35 in. with bumpers.
  - Twelve upright pipes in a 25 in. circle form an open-top basket. Their tops rise from 34 in. at the back to 42 in. at the front, the hitch end.
  - A 4.2 in. post stands in the middle. It carries a pink and green vision target 59 to 83 in. above the floor.
  - It weighs 36 lbs (Team Update 3) and rolls on two of the same 6 in. low-grip wheels as the robots.
- **Floor and wheels:**
  - The CRATER is 324 x 648 in. of carpet, mostly covered by a 288 x 600 in. fiberglass surface, the REGOLITH. A carpet border is left around the edge.
  - **Only the kit ROVER WHEELS are allowed (R06)**, in any number, with unmodified tread. No other wheels, tracks or legs.
  - Friction on the fiberglass (Section 10.2.4.1): 0.06 static and 0.05 sliding in the rolling direction; 0.14 and 0.10 sideways. Team Update 6 calls these approximate.
  - At 0.06, a 120 lbs robot can push with only about 7 lbs (our arithmetic). Our reading: drive power is not the limit, so traction control, steering and keeping weight on driven wheels matter most.
  - Propellers for thrust were accepted if guarded with 1/4 in. mesh and a cowling (Team Update 11).
- **Other field heights:**
  - Alliance Station Wall: 78 in. tall.
  - Guardrail: 20 in. tall.
  - OUTPOST shield: 48 in. tall, with a 9.5 in. round port centered 37.25 in. above its lower edge (drawing GE-09014).
  - FUELING PORT, for returning balls to the human player: 48 in. wide x 19 in. tall, behind an angled pipe AIRLOCK.
- **Ranking (Section 9.3), no bonus ranking points:**
  - Win = 2 qualifying points, tie = 1, loss = 0. Teams rank on this total first.
  - Ties in rank are split by average "ranking points". Winners receive the losing alliance's score before penalties; losers receive their own final score.

## Robot limits (Section 8, R06, R08, R11, R16)

| Limit | Value |
|---|---|
| ROBOT weight (R11) | 120 lbs, excluding bumpers, battery, TRAILER and Trailer Hitch |
| Bumper weight (R08-E) | 18 lbs, including fasteners |
| Size at the start and during the MATCH, without bumpers (R11) | 28 x 38 in., 60 in. tall |
| Perimeter | 132 in. at most (from the 28 x 38 in. footprint) |
| In-match extension (R16) | none beyond the BUMPER PERIMETER |
| In-match height (R11) | 60 in. |
| Wheels (R06) | kit ROVER WHEELS only, any number |
| Trailer Hitch (R18) | required; kit parts, 7 in. spacer, center line 2-13/16 in. above the floor (+/- 0.25 in.) |

- A robot found over size or weight during a MATCH gets a PENALTY and a YELLOW CARD (G16).
- Wedges are banned (R17): any part from 0 to 7 in. high that pushes on opponents must be within 10 degrees of vertical.

## Bumper gap rules (R08)

- **Bumpers are required.** They must cover at least 2/3 of the BUMPER PERIMETER, so **up to 1/3 may be open** (R08-K). On a full-size robot that is 44 in. in total, and the gap at the Trailer Hitch counts toward it.
- Every outside corner must be protected (R08-I), with segments at least 6 in. long (R08-A). Team Update 8 asks for 6 in. of bumper on each side of each corner.
- **Largest intake opening:** 26 in. on the 38 in. side (Team Update 2 drawing), or 16 in. on the 28 in. side by the same arithmetic.
- Curved sides count as endless corners, so they must be fully covered, with a straight 6 in. segment at each end (Team Update 8).
- BUMPER ZONE: 1 to 7 in. above the floor. Bumpers may not move out of it (R08-P).
- Bumpers may stick out up to 3.5 in. per side, with hard parts no more than 1 in. (R08-N). The frame must support the full length of the plywood (R08-M).
- At the hitch, bumpers must be placed so that a swinging TRAILER touches bumper to bumper before its tongue hits the robot (R18-E).

## Extension beyond frame perimeter

- **Not allowed.** No part of the robot may pass outside the vertical projection of the BUMPER PERIMETER at any time (R16). Team Update 1 confirms this covers arms, mechanisms and hoods.
- Mechanisms may move after the start, but only within the same 28 x 38 x 60 in. envelope (R11, R16).
- What this means for design:
  - Intakes must sit inside the bumper opening, and balls must come in to them.
  - A robot can dump or shoot into a TRAILER, but cannot reach over it.
- Exceptions: bumpers and the Trailer Hitch.
- Robots may not cross over the Alliance Station Wall: PENALTY, and the robot may be disabled (G28).

## Holding game pieces

- **Start of AUTO:** up to **7 MOON ROCKS** preloaded per robot, fully supported by it (G11). The team's other 13 to 20 go to its human player.
- **MOON ROCKS:** the rules set no limit on how many a robot may hold. Storage is limited only by the robot envelope.
- **EMPTY CELLS (G24):** no more than **1** at a time, carried or pushed along the floor, not both. PENALTY otherwise.
- **SUPER CELLS:** no holding limit is stated. A robot can score any SUPER CELL that is in play (G23).
- The rules set no limit on where robots may shoot from.
- Robots must stay hitched to their TRAILER. Detaching on purpose is a disqualification; an accidental detachment disables the robot (G35).

## Human Player

- **Scoring:** yes, directly. The human players (PAYLOAD SPECIALISTS, one per team) can throw balls into opposing TRAILERS for the same points as a robot: 2 for a MOON ROCK or EMPTY CELL, 15 for a SUPER CELL (G20, G23, G24).
- **Supply:** each starts with 13 to 20 MOON ROCKS, depending on how many their robot preloads (G11). They may throw at any time, including AUTO (G40).
- **Positions:** each alliance has two FUELING STATIONS in the corners and one OUTPOST at midfield. Each opposing TRAILER starts right in front of one of them (G10 layout), so a robot that does not move off quickly is an easy target.
- **What each position can throw:**
  - FUELING STATION: MOON ROCKS, EMPTY CELLS and, in the last 20 s, SUPER CELLS, over the 78 in. wall. MOON ROCKS and SUPER CELLS may also go through the FUELING PORT.
  - OUTPOST: MOON ROCKS over or through the 48 in. shield. EMPTY CELLS only through its port.
- **Feeding the robots:** the OUTPOST human player hands EMPTY CELLS to a robot through the port. Robots bring them to a FUELING STATION to unlock SUPER CELLS.
- **Getting balls back:** robots may return MOON ROCKS and EMPTY CELLS through the FUELING PORT or the OUTPOST port only. Tongs are required to lift balls from the floor (G40).

## Championship (Einstein) scores

- One Championship, 6 Einstein matches in [match-scores.md](match-scores.md): 4 semifinal + 2 final. Division playoffs are not included.
- **Highest alliance score:** **123** by 971 Spartan Robotics / 111 WildStang / 67 The HOT Team (123 - 70, sf1m2). This was also the highest match total, 193.
- **Median alliance score:** 86. Winning scores ran from 88 to 123, losing scores from 66 to 84.
- **Margins:** 6 to 53 points. The closest match, sf1m1 (88 - 82), was decided by less than one SUPER CELL.
- **Final:** 111 WildStang / 67 The HOT Team / 971 Spartan Robotics beat 217 ThunderChickens / 68 Truck Town Thunder / 247 Da Bears **100 - 68** and **98 - 81**.
- **Champions:** 111 (captain), 67 (pick 1) and 971 (pick 2), from the Galileo Division, unbeaten in 4 Einstein matches.
- **Scale:** 100 points equals 50 MOON ROCKS, or 4 SUPER CELLS plus 20 MOON ROCKS.

## Top teams (Statbotics 2009 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 67 The HOT Team | 46.3 | 79-7-1 |
| 2 | 2056 OP Robotics | 45.4 | 37-5-1 |
| 3 | 1114 Simbotics | 43.6 | 29-9-0 |
| 4 | 968 RAWC (Robotics Alliance Of West Covina) | 42.4 | 12-2-0 |
| 5 | 217 ThunderChickens | 42.0 | 70-14-1 |

- **Total EPA only:** Statbotics has no AUTO, TELEOP or endgame split and no RP data for 2009.
- **How they compare to alliance scores:** the top three EPAs sum to 135, a little above the 123 Einstein record. The top 20 median is 38.4, while an average Einstein alliance member accounted for about 29 points (86 / 3).
- **EPA includes the human player:** match scores do not separate human from robot points, so a team's EPA covers both.
- **Reaching Einstein:** 5 of the top 20 EPA teams were on the four Einstein alliances:
  - 67 (rank 1) and 111 (rank 6), champions.
  - 217 (rank 5), finalist.
  - 1507 (rank 17) and 1218 (rank 20), semifinalists.

## Sources

- FIRST 2009 Lunacy Game Manual (local: [`official/2009-game-manual.pdf`](official/2009-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2009/2009-game-manual.pdf)), Sections 6.1-6.4, 7.1-7.3, 8.2, 8.3.1, 8.3.2, 9.3, 10.2.4.
- Team Updates 1-19 (local: [`official/2009-team-updates.pdf`](official/2009-team-updates.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2009/2009-team-updates.pdf)). Updates 16 (G23) and 17 (G20) change rules after the Section 7 revision in the manual copy.
- Drawings: [arena layout and markings](official/2009-layout-markings.zip) (FE-00030) and [game specific drawings](official/2009-game-specific-drawings.zip) (GE-09000 trailer, GE-09014 outpost shield).
- [match-scores.md](match-scores.md) (TBA event 2009cmp).
- Statbotics v3 [`data/statbotics_top20_2009.csv`](data/statbotics_top20_2009.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - division alliances (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, team updates and field drawings (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2009-game-manual.pdf`](official/2009-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
