# 2023 CHARGED UP - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=yovTwDUIJI4)
- [Final 2](https://www.youtube.com/watch?v=PFW2Sc3shaA)
- [Playoff match 11 (not a final)](https://www.youtube.com/watch?v=rYPOzn_HNiA)
- [Playoff match 13 (not a final)](https://www.youtube.com/watch?v=JWSPWWlrX3M)

**Top 10 teams by EPA for this season:** [1323](robot-lists.md) · [2056](robot-lists.md) · [1678](robot-lists.md) · [6329](robot-lists.md) · [254](robot-lists.md) · [3005](robot-lists.md) · [5940](robot-lists.md) · [2046](robot-lists.md) · [2910](robot-lists.md) · [6036](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In CHARGED UP, two three-robot alliances place yellow CONES and purple CUBES onto 3 GRIDS of 9 nodes, earn LINKS for 3 filled nodes in a row, and balance on the CHARGE STATION at the end. No single robot shape won. Champions 1323 and 4414 used elevators, finalists 5460 and 125 used jointed arms, and 2910 and 1678 used one low telescoping arm that pivots. Most top robots handled both pieces with one wheeled claw or one set of wide rollers. The shapes changed little during the season, but the pace almost doubled: playoff alliances with a top robot went from about 13 pieces in early March to 25 at the Championship, and SUPERCHARGED NODES were added late so that full GRIDS could still score. The SUSTAINABILITY RP (6 LINKS) was near-universal among top teams (median 0.75) while the ACTIVATION RP (26 CHARGE STATION points) varied widely (median 0.49). The best robot reached about 84 EPA (21.1 AUTO + 51.7 TELEOP + 9.7 endgame) and the closest final was 209-208. Robots were limited to 125 lb, a 120 in. perimeter, a 54 in. start height, a 78 in. height in the match and a 48 in. extension.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 48 top robots, with public CAD where it was found.

![2023 CHARGED UP field](assets/field.png)

![CONE](assets/cone.png) ![CUBE](assets/cube.png)

![2023 CHARGED UP match timeline](assets/timeline.png)

_Compiled from the FIRST 2023 CHARGED UP game manual (local copy: [`official/2023FRCGameManual.pdf`](official/2023FRCGameManual.pdf)), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2023.csv`](data/statbotics_top20_2023.csv))._

## Game pieces and scoring

- **GAME PIECES:** **CONE** - a yellow rubber marker cone, 12 13/16 in. tall, 8 3/8 in. square base (1/4 in. foot pads), 1 lb 7 oz (Flaghouse 4158 / AndyMark am-4700_syc); **CUBE** - a purple PVC inflatable cube, 9.5 +/- 0.25 in. face-to-face, 2.5 oz (AndyMark am-4700_bpc). 27 CONES and 27 CUBES staged per match (plus up to 1 piece preloaded per robot).
- **Match structure:** 15 s AUTO + 2 min 15 s TELEOP (2:15); CONE/CUBE scoring assessed after AUTO and TELEOP; CHARGE STATION scoring at the end.
- **Grid (Table 6-1):** 3 GRIDS per alliance, each 3x3 (9 NODES: bottom / middle / top rows; a LINK = 3 adjacent NODES in a ROW with scored pieces); once all 27 NODES are full, extra pieces SUPERCHARGE NODES (3 points each).
- **Scoring (Table 6-2):**

| Action | AUTO | TELEOP |
|---|---|---|
| MOBILITY (bumpers completely leave the COMMUNITY during AUTO) | 3 | - |
| GAME PIECE on bottom ROW | 3 | 2 |
| GAME PIECE on middle ROW | 4 | 3 |
| GAME PIECE on top ROW | 6 | 5 |
| LINK (3 adjacent NODES in a ROW) | - | 5 |
| DOCKED, not ENGAGED (per robot, max 1 in AUTO) | 8 | 6 |
| DOCKED and ENGAGED (per robot, max 1 in AUTO) | 12 | 10 |
| PARK (bumpers inside COMMUNITY, not DOCKED) | - | 2 |
| SUPERCHARGED NODE (in a completed set of GRIDS) | - | 3 |
| SUSTAINABILITY BONUS: 6+ LINKS | - | 1 RP (5 LINKS if Coopertition Bonus achieved) |
| ACTIVATION BONUS: 26+ CHARGE STATION points in AUTO and/or ENDGAME | - | 1 RP |
| COOPERTITION BONUS: 3+ pieces on each alliance's CO-OP GRID | - | lowers SUSTAINABILITY threshold |
| Tie / Win | - | 1 / 2 RP |

- **Ranking points:** up to 4 RP per qualification match (SUSTAINABILITY, ACTIVATION, Tie, Win). No RPs in playoffs.

## Robot limits (Section 9, R103-R105)

| Limit | Value |
|---|---|
| ROBOT weight (R103) | 125 lbs, excluding bumpers, battery + Anderson connector (up to 12 in. of cable per leg) and event-provided location tags |
| Weight with bumpers | no combined robot+bumper weight rule in 2023 |
| STARTING CONFIGURATION perimeter (R104) | 120 in. FRAME PERIMETER |
| STARTING CONFIGURATION height (R104) | 54 in.; no overhang beyond the frame perimeter except bumpers/minor protrusions (R102) |
| In-match extension (R105 / G107) | no more than 48 in. beyond the FRAME PERIMETER (momentary and inconsequential extensions beyond 48 in. are an exception per G107) |
| In-match height (G106) | may not exceed 78 in. above the carpet |

## Bumper gap rules (R401, R409, R410)

- R401: bumpers must protect all outside corners of the FRAME PERIMETER - at least 6 in. of bumper on each side of each outside corner within 1/4 in. of the corner; any frame side shorter than 12 in. must be fully protected; round frames count as infinite corners (whole frame must be protected).
- R409: corner joints between bumpers must be filled with pool noodle material.
- R410: bumper backing - at least 1/2 in. at each end of each wood segment backed by the frame (<= 1/4 in. gap); any backing gap must not be greater than 1/4 in. deep or 8 in. wide.
- R402: bumper zone 1.5 in. to 7.5 in. above the floor; R408-B hard parts must not extend more than 1 in. beyond the frame perimeter.

## Extension beyond frame perimeter

- **Allowed at all times, in any horizontal direction, up to 48 in.** beyond the FRAME PERIMETER (R105, G107). 2023 has no one-direction-at-a-time limitation.
- Height may not exceed 78 in. above the carpet at any time (G106).
- STARTING CONFIGURATION may not overhang (R102).
- G107 violation: FOUL (TECH FOUL if the extension blocks an opponent's shot, scores a GAME PIECE, or is the first thing to contact a GAME PIECE exiting a NODE exit); G106 violation: FOUL.

## Holding game pieces

- **Start of AUTO:** each robot may be **preloaded with 1 GAME PIECE** fully supported by the robot (Section 6.3.1).
- **During AUTO and TELEOP (G403):** a robot completely outside its LOADING ZONE or COMMUNITY may not have CONTROL of more than **1 GAME PIECE** at a time (directly or transitively). Violation: FOUL per additional GAME PIECE; YELLOW CARD if egregious.
- CONTROL = fully supported by the robot, or the robot intentionally moves the piece to a desired location or preferred direction.
- G404: launching a GAME PIECE is only allowed inside the robot's own COMMUNITY (TECH FOUL per piece otherwise).

## Human Player

- HUMAN PLAYERS feed the FIELD with GAME PIECES through the SUBSTATIONS (SINGLE and DOUBLE SUBSTATION per alliance): pieces may only be introduced by a HUMAN PLAYER through a PORTAL during TELEOP (H504) - no pieces in AUTO. HUMAN PLAYERS push pieces to the robots through the PORTALs and control the shelves that move pieces out of the PORTAL to the edge of the DOUBLE SUBSTATION.
- HUMAN PLAYERS do not score points themselves in 2023; all scoring is by ROBOTS (GRID nodes, LINKS, CHARGE STATION). The SUBSTATION feed is the main supply of game pieces for robots to cycle.
- Shelves move pieces out of the PORTAL to make them accessible to robots; HUMAN PLAYERS may not extend into the SINGLE SUBSTATION PORTAL for more than a moment (H505).

## Championship (Einstein) scores

- 2023 Einstein Field (Houston): 8 alliances, 15 matches in `match-scores.md` (13 bracket + 2 finals).
- **Highest single match score:** **211 - 208** (total 419) in sf10m1: 125 NUTRONs / 5460 Strike Zone / 870 TEAM R. I. C. E. vs 3476 Code Orange / 1678 Citrus Circuits / 461 Westside Boiler Invasion.
- **Final:** 1323 MadTown Robotics / 4414 HighTide / 4096 Ctrl-Z beat 5460 Strike Zone / 125 NUTRONs / 870 TEAM R. I. C. E. **209 - 208** in Final 2 (Final 1: 213 - 141). Champions: 1323, 4414, 4096.
- Other high scores: 211 - 199 (sf4m1), 201 - 201 (sf12m1), 204 - 192 (sf8m1).

## Top teams (Statbotics 2023 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | AUTO EPA | TELEOP EPA | ENDGAME EPA |
|---|---|---|---|---|---|
| 1 | 1323 MadTown Robotics | 84.2 | 21.1 | 51.7 | 9.7 |
| 2 | 2056 OP Robotics | 83.7 | 19.3 | 52.9 | 8.1 |
| 3 | 1678 Citrus Circuits | 77.9 | 18.5 | 43.2 | 11.7 |
| 4 | 6329 The Bucks' Wrath | 77.3 | 17.4 | 46.1 | 10.3 |
| 5 | 254 The Cheesy Poofs | 77.2 | 18.6 | 46.2 | 9.3 |

- **Top AUTO EPA:** 1323 (21.1), 2468 (20.0), 5940 (19.7). **Top TELEOP EPA:** 2056 (52.9), 1323 (51.7), 3005 (46.8). **Top ENDGAME EPA:** 1678 (11.7), 3538 (10.6), 2046 (10.4).
- **How they compare to alliance scores:** the best robot (1323, 84.2 EPA = 21.1 AUTO + 51.7 TELEOP + 9.7 endgame) is about 40% of the top alliance score (211). Three top-20 robots (~75-84 EPA each) sum to ~230-250 vs Einstein scores of 150-211: the CHARGE STATION endgame is a shared alliance goal (DOCKED/ENGAGED + ACTIVATION), so alliance totals depend on all three robots balancing together.
- **RP review data (top-20):** SUSTAINABILITY RP `rp_1_epa` median 0.75, min 0.51, max 0.96 (near-universal); ACTIVATION RP `rp_2_epa` median 0.49, min 0.31 (3005), max 0.74 (1323), 0.67 at 1678 - varied widely even among top teams.

## Sources

- FIRST 2023 CHARGED UP Game Manual (local: [`official/2023FRCGameManual.pdf`](official/2023FRCGameManual.pdf)), Sections 5.1-5.8, 6.1-6.4, 7.2, 9.2-9.4.
- [match-scores.md](match-scores.md) (TBA event 2023cmptx / FRC Event Web 2023 CMPTX playoffs).
- Statbotics v3 [`data/statbotics_top20_2023.csv`](data/statbotics_top20_2023.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - world-finals (Einstein) alliances (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams with capability data.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection, safety (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2023FRCGameManual.pdf`](official/2023FRCGameManual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
