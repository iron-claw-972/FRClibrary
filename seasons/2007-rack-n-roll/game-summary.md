# 2007 Rack 'n Roll - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=00N_Hxgqw0U)
- [Final 2](https://www.youtube.com/watch?v=GKmA7cMDY-o)
- [Final 3](https://www.youtube.com/watch?v=dp6Fw1Db1uY)
- [Semifinal 1, match 3](https://www.youtube.com/watch?v=G-4pkufgz5U)

**Top 10 teams by EPA for this season:** [330](robot-lists.md) · [25](robot-lists.md) · [1114](robot-lists.md) · [148](robot-lists.md) · [254](robot-lists.md) · [365](robot-lists.md) · [233](robot-lists.md) · [854](robot-lists.md) · [968](robot-lists.md) · [836](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In Rack 'n Roll two three-robot alliances hang inflatable 32 in. tubes on the 24 legs of a loose, swinging center RACK, where each leg added to a row doubles its value (2 points for one leg, 256 for a full ring of eight), and then lift partner robots off the floor for up to 30 points each. The best robots hung tubes with an arm or elevator and a pinching or roller claw, reached all three rows (24, 58 and 92 in. high), and carried fold-out ramps or powered platforms for partners. Champion 190 did all of this with an elevator, a pinching claw and two air-powered lifts, while 997 won events with two lifting platforms and no tube scoring at all. No big change in mechanism types is known during the season, but several teams improved their grippers. The best robot averaged 65.1 EPA against a median Einstein alliance score of 49 and a best of 88, so two partners lifted 12 in. (60 points) were worth more than a typical Einstein score. Robots started within 28 x 38 in. in one of three classes (48 in. and 120 lbs, 60 in. and 110 lbs, or 72 in. and 100 lbs). There is no RP data for 2007: teams were ranked by 2 points per win and 1 per tie, then by average ranking points based mainly on the losing alliance's score.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 105 top robots, with public CAD where it was found.

![2007 Rack 'n Roll field](assets/field.png)

![The RACK with its three levels of SPIDER LEGS](assets/rack.png)

![RINGER](assets/ringer.png)

![KEEPER](assets/keeper.png)

![SPOILER](assets/spoiler.png)

![2007 Rack 'n Roll match timeline](assets/timeline.png)

_Compiled from the FIRST 2007 Rack 'n Roll game manual (local copy: [`official/2007-game-manual.pdf`](official/2007-game-manual.pdf), Section 6 Rev C, Sections 7 and 8 Rev G), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2007.csv`](data/statbotics_top20_2007.csv)). No separate team updates file is held for this season._

## Game pieces and scoring

- **All tubes:** inflated plastic rings, about 32 in. outer diameter, 13 in. inner diameter and 9.5 in. thick. The manual gives no weight. Each alliance has 23:
  - **RINGERS** (18, red or blue): 9 behind the alliance's own wall for the HUMAN PLAYERS, and 9 on the floor against the **opponent's** wall (G05).
  - **KEEPERS** (3, alliance color with a white band): one per robot, scored in AUTO only (G04, G12).
  - **SPOILERS** (2, black): start behind the alliance's own wall and cancel opposing RINGERS (G06, G16).
- **Match structure:** 15 s AUTO + 120 s TELEOP (2:15). The last 15 s of TELEOP is the END GAME (G01-G03). There may be a short pause after AUTO, with no set length.
- **Key field dimensions:**
  - Field: 320 x 648 in. The HOME ZONE at each end is 96 in. deep and 320 in. wide.
  - RACK: about 120 in. tall and 96 in. across its faces, at the field center.
  - Three SPIDERS, about 24, 58 and 92 in. above the floor, with 8 legs each.
  - SPIDER LEG: 60 in. long, 2 in. pipe, ending in a 10 in. diameter plate. The tube's 13 in. hole must pass over that plate.
  - Four lit vision targets, 8 x 16 in., with their tops about 120 in. high.
- **The target moves:** the RACK can shift about 12 in. in any direction and rotate, and each leg swings sideways. After robots are placed, it is moved to an unknown spot within 36 in. of field center (G07), so AUTO cannot rely on a fixed position.
- **Scoring (G53, G54, G56):** rows are counted at the end of the match, from legs of one color that are next to each other.

| Action | AUTO | TELEOP / end of match |
|---|---|---|
| Hang a KEEPER | makes the leg SCORED, safe from SPOILERS | not allowed (disqualification, G14) |
| Hang a RINGER | not available | makes the leg SCORED |
| SINGLETON (one leg, not in a row) | - | 2 |
| ROW of 2 legs | - | 4 |
| ROW of 3 legs (the most possible vertically) | - | 8 |
| ROW of 4 legs | - | 16 |
| ROW of 5 legs | - | 32 |
| ROW of 6 legs | - | 64 |
| ROW of 7 legs | - | 128 |
| ROW of 8 legs (full ring) | - | 256 |
| Robot in its HOME ZONE, lowest point 0-3.9 in. above the floor | - | 0 |
| Robot in its HOME ZONE, lowest point 4.0-11.9 in. above the floor | - | 15 |
| Robot in its HOME ZONE, lowest point 12.0 in. or more above the floor | - | 30 |

- **How rows add up:** a row's value replaces the single-leg points; there are no extra 2 points per tube. A leg can count in one horizontal and one vertical row. In the manual's example below, Blue scores 44 and Red 28.

![Manual example of row scoring](assets/row-scoring-example.png)

- **What a second tube does to a leg** (two tubes at most, G10, G57):
  - SPOILER over a RINGER: the leg counts for nobody.
  - SPOILER over a KEEPER: no effect (G13).
  - RINGER over a SPOILER: the leg counts for the RINGER's color (G19).
  - Two RINGERS of the same color: they cancel, so doubling up is no protection (G15).
  - RINGER over an opposing RINGER: the second one is ignored (G15).
- **Taking tubes off:** either alliance may remove a hanging SPOILER, which restores the leg (G18). Knocking off a RINGER or KEEPER is a 10-point penalty; doing it on purpose is a disqualification (G20).
- **Lift bonus conditions (G56):** the robot must be entirely in its HOME ZONE and touch no field element, including the carpet. It may not rest on a tube. Robots may climb onto or attach to partners (G35), so one robot can carry others on ramps or platforms.
- **Ranking points:** no bonus RPs existed. Qualification matches gave each team (9.3.4, 9.3.5):
  - Win = 2 qualifying points, Tie = 1, Loss = 0. This total ranked teams first.
  - Ranking points, averaged per match, broke ties. Winners got the loser's score before penalties; losers got their own final score.
  - A close, high-scoring win therefore helped a team's rank more than a shutout.

## Robot limits (Section 8, R07-R12, R37)

| Limit | Value |
|---|---|
| Class 1: start height and weight (R07) | 48 in. tall, 120 lbs |
| Class 2: start height and weight (R07) | 60 in. tall, 110 lbs |
| Class 3: start height and weight (R07) | 72 in. tall, 100 lbs |
| Starting footprint, all classes (R07) | 28 x 38 in. |
| Starting perimeter | 132 in. at most (from the 28 x 38 in. footprint) |
| Not counted in weight (R11) | 12 V battery with its connector half, STANDARD BUMPERS, FLAG |
| STANDARD BUMPER weight (R37) | 15 lbs in total |
| In-match size outside the HOME ZONE (R12) | 72 in. wide x 72 in. deep |
| In-match size entirely inside the HOME ZONE (R12) | no limit, but it must stay inside the zone |
| In-match height (R12) | no limit |

- The team picks its class at inspection and keeps it for the whole event (R09).
- All swappable mechanisms are weighed together (R10).
- The robot starts with its long dimension vertical and may tip over to horizontal after the start (G29).

## Bumper gap rules (R37, R05)

- **Bumpers were optional**, only "strongly encouraged". They did not have to surround the robot and could be in segments, so **an open side for a tube intake was legal, with no maximum gap**.
- STANDARD BUMPERS (outside the weight and size limits) must meet these rules:
  - Each segment at least 6 in. long and no heavier than 3 oz (0.19 lbs) per inch.
  - A stacked pair of 2.5 in. pool noodles on 3/4 in. plywood, 5 in. tall, covered in tough cloth.
  - No more than 3.5 in. beyond the starting footprint per side. Only noodle and cloth may pass 1 in.
  - No hard parts in the corners; noodle may wrap around them.
- BUMPER ZONE: 2.5 to 8.5 in. above the floor. Bumpers may drop below it only in the END GAME, in the robot's own HOME ZONE.
- Custom bumpers were allowed but counted in the robot's weight and size.
- No wedges: parts from 0 to 8.5 in. high that push on opponents must be within 10 degrees of vertical (R05). Lifting ramps deployed in the HOME ZONE are exempt (R06).

## Extension beyond frame perimeter

- **Allowed, with a total size cap:** outside its HOME ZONE the whole robot must fit within 72 x 72 in. (R12). From a 28 x 38 in. footprint that leaves 44 in. of growth in width and 34 in. in depth, shared between opposite sides.
- **No height limit** after the start, so the 92 in. legs could be reached from any class.
- **Exception:** no width or depth limit for a robot entirely inside its own HOME ZONE. This allowed large ramps and lifting platforms.
- The start must fit the class size (R07, R08). A preloaded KEEPER may stick out of it (G04).
- Robots may not reach over the Alliance Station wall (G32, 10-point penalty) or break the plane of the CHUTE (S03).
- Violation of R12 outside the HOME ZONE: penalty, and possible disabling or disqualification (G41-A). A team is also responsible for contact its extension makes above the BUMPER ZONE (G35).

## Holding game pieces

- **Start of AUTO:** each robot may be preloaded with **1 KEEPER** (G04).
- **After AUTO:** a KEEPER still held must be dropped at once (G14).
- **At any time (G09):** no more than **1 tube** in POSSESSION. 10-point penalty each time.
  - Carrying a tube, or pushing one on the floor with more than one point of contact, is POSSESSION.
  - Herding one tube is legal if the robot holds no other. Bumping tubes while driving is legal.
- **Where robots get tubes (G08):** the CHUTE, the floor, the RINGERS at the opponent's wall, or a SPOILER hanging on the RACK.
- **Defense (G36):** blocking legs is legal, but grabbing a tube an opponent holds is a 10-point penalty.
- **END GAME (G25):** robots must leave the opponent's HOME ZONE, so floor RINGERS left there are out of reach. Penalty: 10 points at the start, then 10 more at 5 s and at 10 s.

## Human Player

- **Scoring:** possible, but not the main route. In TELEOP a HUMAN PLAYER may throw a RINGER or SPOILER over the wall "onto the RACK" (G48). There are no separate points: the tube counts through the leg it hangs on.
- **Feeding the robots (G48):** HUMAN PLAYERS control 9 RINGERS and 2 SPOILERS per alliance, and only they may put tubes onto the field, in these ways:
  - Placing a tube in the CHUTE, where bungee cords hold it for a robot to grab.
  - Passing it through the CHUTE to the floor.
  - Throwing it over the top of the 78 in. wall to a robot or the field.
- **CHUTE size:** about 31 in. tall x 9 in. wide, one at each side of the wall. Tubes are held on edge. The manual text does not give its height above the floor.
- No tube may be handled or entered during AUTO (G46, G47: 10-point penalty). Robots cannot pass tubes back through the CHUTE (G23).

## Championship (Einstein) scores

- 2007 Einstein Field: 4 division champions, 8 matches in [match-scores.md](match-scores.md) (5 semifinals + 3 finals).
- **Highest alliance score:** **88** by 71 Team Hammond / 179 Children of the Swamp / 233 The Pink Team (88 - 74, sf2m2). That was also the highest match total, 162.
- **Median alliance score:** 49. The median winning score was 52. The lowest score was 0.
- **Final:** 190 Gompei and the H.E.R.D. / 987 HIGHROLLERS / 177 Bobcat Robotics beat 233 The Pink Team / 71 Team Hammond / 179 Children of the Swamp 2 - 1: **34 - 50**, **72 - 58** and **59 - 54**.
- **Champions:** 190 (captain), 987 (Pick 1), 177 (Pick 2), the eighth seed of the Newton Division.
- **What the scores suggest (interpretation):** no Einstein score came near the 128 points of a seven-leg row. The scores fit medium rows plus lifts, but the data does not split tube points from lift points.

## Top teams (Statbotics 2007 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 330 The Beach Bots | 65.1 | 43-6-0 |
| 2 | 25 Raider Robotix | 61.8 | 32-8-2 |
| 3 | 1114 Simbotics | 58.7 | 46-10-1 |
| 4 | 148 Robowranglers | 56.8 | 29-11-2 |
| 5 | 254 The Cheesy Poofs | 53.1 | 37-13-0 |

- **Data available:** total EPA only. There is no AUTO / TELEOP / ENDGAME split and no RP data for 2007.
- **How they compare to alliance scores:** the top three EPAs sum to 185.6, more than twice the best Einstein score of 88. Row values double with each leg and defense can break a row, so EPAs do not add up well here (interpretation). Use EPA to rank robots, not to predict scores.
- **Reaching Einstein:** only 2 of the top 20 EPA teams played on Einstein: 330 (semifinalist) and 233 (finalist). None of the three champions is in the top 20.

## Sources

- FIRST 2007 Rack 'n Roll Game Manual (local: [`official/2007-game-manual.pdf`](official/2007-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2007-game-manual.pdf)), Sections 6.1-6.4, 7.1-7.3, 8.2, 8.3.1, 8.3.2, 8.3.4 (R37), 9.3, 9.4.
- [match-scores.md](match-scores.md) (TBA event 2007cmp).
- Statbotics v3 [`data/statbotics_top20_2007.csv`](data/statbotics_top20_2007.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - division alliances (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual and Kit of Parts checklist (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2007-game-manual.pdf`](official/2007-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
