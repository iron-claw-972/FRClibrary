# 2013 ULTIMATE ASCENT - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=YaqrB73lLvY)
- [Final 2](https://www.youtube.com/watch?v=GjoCwNSqRlg)
- [Final 3](https://www.youtube.com/watch?v=-lgVvI9ZOys)
- [Semifinal 2, match 3](https://www.youtube.com/watch?v=mHwoD2VlggU)

**Top 10 teams by EPA for this season:** [1114](robot-lists.md) · [987](robot-lists.md) · [2056](robot-lists.md) · [469](robot-lists.md) · [1986](robot-lists.md) · [118](robot-lists.md) · [254](robot-lists.md) · [2169](robot-lists.md) · [67](robot-lists.md) · [1538](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In ULTIMATE ASCENT two three-robot alliances shoot 11 in. DISCS into LOW, MIDDLE and HIGH GOALS, drop colored DISCS into a 5-point goal on top of their PYRAMID, and climb that PYRAMID for 10, 20 or 30 points per robot by the end of the match. The biggest difference between top robots was the DISC pickup: powered rollers that sweep DISCS off the carpet (2056, 987, 254, 33), a flat scoop (1986, 2175), or only a slot filled at the FEEDER STATION (610, 1114, 868). Floor pickup was strongest by EPA (12 of the top 20), because it allowed five or seven DISCS in AUTO. Shooters were spinning wheels with a straight or a curved track, and both worked well. Most climbers were simple hooks for the lowest bar; the few robots that reached the top for 30 points, at least 11 of 96, went up a corner (1114, 67, 1640) or a flat face (254, 1986). Champions 1241, 1477 and 610 mixed floor pickup with very fast station cycling, and hung for only 10 points each. Full-court shooters were a big threat in the middle of the season, until teams added tall blockers, and the average playoff score of these robots' alliances doubled from 88 to 176. The best robot, 1114, had an EPA of 94.6 against a median Einstein alliance score of 193.5 and a best of 233. Robots had to fit within 120 lbs, a 112 in. frame, a 54 in. diameter cylinder, 4 DISCS at a time, and 60 in. of height away from their own scoring end (84 in. there). There is no RP data because the season had no bonus ranking points: teams were seeded by 2 points per win and 1 per tie, and ties in the ranking were broken first by AUTO points and then by CLIMB points.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 96 top robots, with public CAD where it was found.

![2013 ULTIMATE ASCENT field](assets/field.png)

![Red, White and Blue DISCS](assets/discs.png)

![LOW, MIDDLE and HIGH GOALS](assets/goals.png)

![PYRAMID levels and climb points](assets/pyramid-levels.png)

![2013 ULTIMATE ASCENT match timeline](assets/timeline.png)

_Compiled from the FIRST 2013 ULTIMATE ASCENT game manual (local copy: [`official/2013-game-manual.pdf`](official/2013-game-manual.pdf), with updates through 2013-04-02), the [team updates](official/2013-team-updates.pdf), the [Q&A](official/2013-q-and-a.pdf), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2013.csv`](data/statbotics_top20_2013.csv))._

## Game pieces and scoring

- **DISC:** plastic flying disc, 11 in. diameter x 1.4 in. tall, about 0.4 lbs (2.2.10, corrected on 2013-01-08). 130 per MATCH:
  - 118 White: 45 in each ALLIANCE STATION, at least 10 on the FIELD, and up to 3 preloaded per robot.
  - 6 Red and 6 Blue, all starting in the ALLIANCE STATION of that color.
- **Match structure:** 15 s AUTO + 120 s TELEOP (2:15). There is no scoring delay between them. Final scores are assessed 5 s after the end, or when everything stops moving if that is sooner.
- **Field direction:** an alliance's GOALS and PYRAMID are at the far end, opposite its drivers. The FIELD is 648 x 324 in.
- **Goal openings (2.2.3):**

| GOAL | Opening (W x H) | Bottom edge above carpet |
|---|---|---|
| LOW (1 per alliance, in a corner) | 29 x 24 in. | 19 in. |
| MIDDLE (2 per alliance) | 54 x 21 in. | 88.625 in. |
| HIGH (1 per alliance, center) | 54 x 12 in. | 104.125 in. |
| PYRAMID GOAL (on top of the PYRAMID) | 23.625 in. square basket, 2.75 in. deep | above the 90 in. rung; its center post tops out at 120 in. |

- **Scoring (Table 3-2, Figure 3-4):**

| Action | AUTO | TELEOP |
|---|---|---|
| DISC in LOW GOAL | 2 | 1 |
| DISC in MIDDLE GOAL | 4 | 2 |
| DISC in HIGH GOAL | 6 | 3 |
| DISC in own PYRAMID GOAL (own color only, not White) | - | 5 |
| CLIMB to Level 1 (per robot) | - | 10 |
| CLIMB to Level 2 (per robot) | - | 20 |
| CLIMB to Level 3 (per robot) | - | 30 |

- **DISC colors:** any color counts normally in the LOW, MIDDLE and HIGH GOALS (Q&A Q17). A DISC that falls out of a GOAL no longer counts (Q&A Q71).
- **PYRAMID (2.2.5):** 1.5 in. diameter steel tube, 94 in. wide at the base, sides at 68 degrees. The rungs separate the Levels:
  - **Level 1:** from the floor to the 30 in. rung.
  - **Level 2:** from the 30 in. rung to the 60 in. rung.
  - **Level 3:** above the 60 in. rung. The top rung is at 90 in.
  - Q&A Q113 points out that the CAD model puts the top rung at 83.18 in. FIRST answered that the field drawings govern.
- **How a CLIMB counts (3.1.5.2):**
  - The Level is set by the **lowest point of the robot**, so a 30-point climb needs the whole robot above 60 in.
  - The robot must contact Levels in order (0, 1, 2, 3) and never more than 2 Levels at once. The floor is Level 0.
  - A rejected climb must start again from the floor.
  - Climb values stayed the same at the Championship (team update 2013-04-23).
- **Penalties (Table 3-1):** FOUL = 3 points and TECHNICAL FOUL = 20 points to the opponent.
- **Defense limits:** touching an opponent that is on its PYRAMID or in its LOADING ZONE is a FOUL (G30). If this affects a climb, that robot is credited with Level 3. Shooting the length of the field from the protected LOADING ZONE was allowed (Q&A Q234).
- **Ranking points:** no bonus RPs existed. Qualification Points and seeding (5.3.3, 5.3.4):
  - Win = 2, Tie = 1, Loss = 0.
  - Tie-breakers, in order: total AUTO GOAL points, total CLIMB points, total TELEOP GOAL plus FOUL points.

## Robot limits (Section 4.1, R03-R05, R23, G22, G23)

| Limit | Value |
|---|---|
| ROBOT weight (R05) | 120 lbs, excluding bumpers and the battery with its Anderson connector half |
| Bumper weight (R23) | 20 lbs per set |
| FRAME PERIMETER length (R03) | 112 in. at most |
| STARTING CONFIGURATION overhang (R04) | none beyond the FRAME PERIMETER except minor protrusions |
| Maximum height, any time (R03) | 84 in. |
| In-match height, touching own AUTO ZONE carpet or own PYRAMID (G22) | 84 in. |
| In-match height, anywhere else (G22) | 60 in. |
| In-match horizontal size (R03, G23) | must fit a 54 in. diameter vertical cylinder, bumpers included (Q&A Q44) |

- A robot's own AUTO ZONE is the end of the field with its GOALS and PYRAMID. The zone line is 108 in. from the CENTER LINE.
- Height is measured on the robot itself, from its lowest to its highest point when standing normally (Q&A on G22).
- DISCS held by the robot do not count toward the size limits (Q&A Q524, Q623).
- Each robot needs at least 2 attachment points for the belay rope used to lower it after a climb (R10).

## Bumper gap rules (R22, R24, R25, R27, R29)

- R22: bumpers are required and must protect all outside corners with at least 8 in. of bumper on each side of each corner. **The middle of a side may be left open**, so a gap for a floor intake is legal.
- R22: on a frame side shorter than 8 in., the bumper must continue around the next corner (team update 2013-01-15). A round frame must be fully covered (Q&A on R22).
- R25: BUMPER ZONE is from 2 to 10 in. above the floor.
- R26: bumpers may not move relative to the frame.
- R27: corner joints must be filled with pool noodle.
- R29: at least 1 in. at each end of each bumper must be backed by the frame; gaps behind the wood may be no more than 1/4 in. deep, and no unsupported section may be longer than 8 in.

## Extension beyond frame perimeter

- **Allowed, with no fixed distance.** The robot may extend past its frame in any direction after the start, as long as all of it, bumpers included, stays inside a 54 in. diameter vertical cylinder (G23). The cylinder moves with the robot.
- **On the PYRAMID (G23-1, added 2013-01-15):** the 54 in. cylinder applies relative to the robot, so it may tilt with it. No part may reach more than 54 in. out from the base of the PYRAMID.
- **Height:** 60 in., or 84 in. in the robot's own AUTO ZONE or on its own PYRAMID (G22).
- STARTING CONFIGURATION may not overhang the FRAME PERIMETER (R04).
- Violation: FOUL; TECHNICAL FOUL if continuous or repeated.

## Holding game pieces

- **Start of AUTO (G05, G06):** each robot starts touching its PYRAMID and may preload White DISCS only:
  - **3 DISCS** if it touches any carpet outside its AUTO ZONE.
  - **2 DISCS** if it is fully inside its AUTO ZONE.
- **At any time (G24):** no more than **4 DISCS** controlled at once. FOUL per extra DISC. Carrying, herding and trapping count as control; accidental bulldozing and deflecting do not.
- **During AUTO:** robots may pick up DISCS from the floor. Two are under each PYRAMID, two are 78 in. from each ALLIANCE WALL, and at least two are on the CENTER LINE. A robot may not fully cross the CENTER LINE (G19).
- **Shooting:** no rule limits where a DISC may be scored from (Q&A Q110).
- DISCS may not be used to help or block a climb (G16), and putting a DISC in the opponent's PYRAMID GOAL is a TECHNICAL FOUL per DISC (G17).

## Human Player

- **Scoring:** yes, in the last 30 seconds only. The human player, called the FEEDER, may throw the alliance's colored DISCS over the FEEDER STATIONS (G35). Each alliance has 6.
- Thrown colored DISCS that land in the alliance's own LOW, MIDDLE or HIGH GOAL count for the normal 1, 2 or 3 points (Q&A Q532). In the PYRAMID GOAL each is worth 5, so 6 DISCS could give up to 30 points. The throw is long, because the PYRAMID and GOALS are at the far end of the field.
- White DISCS may not be thrown. The original rule allowed it, but the team update of 2013-02-19 limited throws to Red and Blue DISCS for safety.
- **Feeding the robots:** FEEDERS pass DISCS of any color through FEEDER SLOTS during TELEOP, never in AUTO. Each alliance starts with 45 White and 6 colored DISCS in its station.
- **Feeder openings:** each alliance has 3 FEEDER STATIONS (a pair in front of its LOADING ZONE and a single one in the other corner). Each has three slots, 12 in. wide x 3 in. high, with bottom edges 22, 42 and 62 in. above the carpet. Slides at 30 degrees lead into the slots.

## Championship (Einstein) scores

- One Championship, 9 Einstein matches in [match-scores.md](match-scores.md): two semifinals and the final, all three going to 3 matches.
- **Highest alliance score:** **233** by 1678 Citrus Circuits / 148 Robowranglers / 862 Lightning Robotics (233 - 201, sf1m1). They still lost that semifinal.
- **Highest match total:** 434, the same match.
- **Median alliance score:** 193.5, with a range of 127 to 233. The median winning score was 200.
- **Final:** 1241 THEORY6 / 1477 Texas Torque / 610 Crescent Coyotes beat 33 Killer Bees / 469 Las Guerrillas / 1519 Mechanical Mayhem 2 - 1: **184 - 200**, **210 - 195** and **191 - 164**.
- **Champions:** 1241 (captain), 1477, 610, the fifth-seeded alliance of the Galileo Division. They lost the first match of both Einstein rounds.

## Top teams (Statbotics 2013 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 1114 Simbotics | 94.6 | 60-6-1 |
| 2 | 987 HIGHROLLERS | 91.0 | 40-9-0 |
| 3 | 2056 OP Robotics | 90.8 | 61-6-0 |
| 4 | 469 Las Guerrillas | 85.2 | 84-11-0 |
| 5 | 1986 Team Titanium | 81.6 | 57-6-0 |

- **No split:** Statbotics has only a total EPA before 2016, so DISC scoring and climbing cannot be separated.
- **How they compare to alliance scores:** the top EPA of 94.6 is about half of the median Einstein alliance score. The top three sum to 276.5, above the 233 Einstein record. The top-20 median is 74.0.
- **Reaching Einstein:** only 3 of the top 20 EPA teams were on the Einstein field: 469 (4th), 33 (11th) and 3476 (18th). None of the champions was in the top 20, so three balanced robots beat alliances with higher-rated single robots (our reading).
- **What a climb was worth (our reading):** a Level 3 climb equals 10 HIGH GOAL DISCS in TELEOP, or 5 in AUTO. Three preloaded DISCS in the HIGH GOAL in AUTO are worth 18 points, almost a Level 2 climb.

## Sources

- FIRST 2013 ULTIMATE ASCENT Game Manual (local: [`official/2013-game-manual.pdf`](official/2013-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2013/2013-game-manual.pdf)), Sections 2.2, 3.1, 3.2, 4.1.1, 4.1.2, 4.1.6, 5.3, 5.4.
- Team updates (local: [`official/2013-team-updates.pdf`](official/2013-team-updates.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2013/2013-team-updates.pdf)).
- Q&A (local: [`official/2013-q-and-a.pdf`](official/2013-q-and-a.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2013/2013-q-and-a.pdf)).
- [match-scores.md](match-scores.md) (TBA event 2013cmp).
- Statbotics v3 [`data/statbotics_top20_2013.csv`](data/statbotics_top20_2013.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - the four division brackets (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2013-game-manual.pdf`](official/2013-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
