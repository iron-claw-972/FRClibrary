# 2016 FIRST STRONGHOLD - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=9Q7u98qN-3o)
- [Final 2](https://www.youtube.com/watch?v=AjnQ-GF-LxI)
- [Final 3](https://www.youtube.com/watch?v=i1repWTe0j0)
- [Semifinal 1, match 3](https://www.youtube.com/watch?v=capgCTHS9sM)

**Top 10 teams by EPA for this season:** [2056](robot-lists.md) · [195](robot-lists.md) · [971](robot-lists.md) · [148](robot-lists.md) · [254](robot-lists.md) · [1678](robot-lists.md) · [118](robot-lists.md) · [1241](robot-lists.md) · [230](robot-lists.md) · [5172](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In FIRST STRONGHOLD two three-robot alliances drive over or through the five DEFENSES in front of the opponent's TOWER, carry 10 in. BOULDERS across one at a time to score in its GOALS, and SCALE or CHALLENGE the TOWER at the end. The best robots shot into the high GOAL, 85 in. up, and the most common winning shooter was one fast wheel under a curved hood (2056, 2481, 254, 1678). Catapults (148, 118, 195) were a strong second, and champion 330 used a puncher on a long arm. Most robots picked up BOULDERS with a roller arm that swings over the BUMPER, and at least 29 of the 42 top robots look low enough for the LOW BAR. Climbers varied: a hook on an arm or post with a winch, scissor lifts (195), tape measures (1986) and a grappling hook (118). Early events were won by crossing DEFENSES. By the Championship, high GOALS per playoff alliance had grown from 2.8 to 11.4 in TELEOP, and SCALE points had almost tripled. The best robot, 2056, averaged 70.2 EPA (19.0 AUTO + 38.3 TELEOP + 13.0 endgame) against a median Einstein alliance score of 212.5 and a best of 255, where playoff scores could include 45 bonus points for a BREACH and a CAPTURE. Limits were 120 lbs, a 120 in. FRAME PERIMETER, 54 in. of height and a 15 in. extension. Both RPs varied among the top teams: BREACH was the steadier one (median 0.58, 0.29-0.73), while CAPTURE needed all three robots at the TOWER (median 0.39, from 0.07 to 0.66 for 2056).

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 42 top robots, with public CAD where it was found.

![2016 FIRST STRONGHOLD field](assets/field.png)

![BOULDER](assets/boulder.png)

![2016 FIRST STRONGHOLD match timeline](assets/timeline.png)

_Compiled from the FIRST 2016 FIRST STRONGHOLD game manual (local copy: [`official/FRC-2016-game-manual.pdf`](official/FRC-2016-game-manual.pdf), final version with team updates), the [team updates](official/2016TeamUpdatesComplete.pdf), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2016.csv`](data/statbotics_top20_2016.csv))._

## Game pieces and scoring

- **BOULDER:** gray coated foam ball, 10 in. nominal diameter. The Q&A (Q706) warns that real ones vary. The manual gives no weight. 18 per MATCH:
  - 6 on the MIDLINE, 45.5 in. apart.
  - 3 in each CASTLE.
  - 3 per alliance, preloaded in the robots or handed to the HUMAN PLAYERS.
- **Match structure:** 15 s AUTO + 135 s TELEOP (2:15). There is no scoring delay. The last 20 s have special height and contact rules (G17, G28).
- **Field:** 319 x 649 in. Each OUTER WORKS is 86 in. from the MIDLINE.
- **TOWER heights and openings:**
  - High GOALS (3): 16 in. wide x 24 in. tall, bottom edge 85 in. above the carpet.
  - Low GOALS (2): 16 in. wide x 24 in. tall, bottom edge 6 in. above the carpet, level with the top of the BATTER.
  - RUNGS (3, one per TOWER face): 1.5 in. steel tube, top 76 in. above the carpet, about 20.5 in. wide, 5.25 in. out from the face.
  - BATTER: ramps at 6-8 degrees around the TOWER base, 48 in. deep in front of the low GOALS.
- **Scoring (Table 3-1):**

| Action | AUTO | TELEOP |
|---|---|---|
| REACH a DEFENSE | 2 | - |
| CROSS an undamaged DEFENSE | 10 | 5 |
| BOULDER in a low GOAL | 5 | 2 |
| BOULDER in a high GOAL | 10 | 5 |
| CHALLENGE the TOWER (per robot, end of MATCH) | - | 5 |
| SCALE the TOWER (per robot, end of MATCH) | - | 15 |

| Bonus | Qualification | Playoff |
|---|---|---|
| BREACH | 1 RP | 20 points |
| CAPTURE | 1 RP | 25 points |

- **CROSSING:** a robot must start fully in the NEUTRAL ZONE and end fully in the opponent's COURTYARD. Each DEFENSE has STRENGTH 2, so it pays for two CROSSINGS and is then DAMAGED. In AUTO only one REACH or CROSS per robot counts.
- **SCALE** means touching a RUNG that no other robot is using, with all bumpers above the low GOALS (about 30 in. up: 6 + 24 in.). **CHALLENGE** means being fully supported by the TOWER, which includes its BATTER.
- **Ranking points** (up to 4 per qualification MATCH, none in playoffs):
  - **BREACH** - damage 4 of the 5 DEFENSES.
  - **CAPTURE** - bring the TOWER to STRENGTH 0 or less, and have all three robots SCALE or CHALLENGE their own face of it.
  - Win = 2 RP, Tie = 1 RP.
- **TOWER STRENGTH by event level** (each BOULDER scored takes off 1):
  - Regionals and district events: **8**.
  - District Championships: **8**, unchanged (Team Update 19).
  - FIRST Championship: **10** (Team Update 21, 04/19/2016).
- **Fouls:** FOUL = 5 points to the opponent. TECH FOUL = 5 points plus 1 STRENGTH back on the opponent's TOWER, the one the offending alliance is attacking. This can undo a CAPTURE.

### DEFENSES

Each side has the Low Bar plus one DEFENSE from each of the four categories. In qualification and playoff MATCHES the audience picks the DEFENSE from one category for both sides, and each alliance picks from the other three to protect its own TOWER (Section 5.5.10). A robot therefore meets a different set each MATCH.

All DEFENSES sit on a PLATFORM 50 in. wide, 24 in. deep and 3 in. tall, with 12 in. ramps at 13.5 degrees. Heights below are above the PLATFORM.

| Category | DEFENSE | Dimensions | What the robot must do |
|---|---|---|---|
| Fixed | Low Bar | opening 16 in. tall x 46.5 in. wide, with hanging flaps | fit under it; going over is illegal (G45) |
| A | Portcullis | opening 44 in. wide x 62 in. tall (54 in. at the sides); 5 in. gap under the door | lift the door, about 5 lbs |
| A | Cheval de Frise | four tilting plates, 12 x 24 in. each; high edge 9.625 in. | push plates down, about 1 lb each |
| B | Moat | two rails 2.5 in. high, channel 20 in. deep in the driving direction | drive over |
| B | Ramparts | two opposite ramps, each 24 in. wide x 22 in. deep, 8 degrees | drive over while each side tilts differently |
| C | Drawbridge | opening 42 in. wide x 65.75 in. tall; door 37 in. tall | pull the door down toward the NEUTRAL ZONE, 2-5 lbs |
| C | Sally Port | opening 42 in. wide; door top 25 in. up | pull the door open toward the NEUTRAL ZONE, about 1.5 lbs |
| D | Rock Wall | block 4.625 in. tall x 5.25 in. deep | climb over |
| D | Rough Terrain | 31 steel blocks, tubing sizes 1-3 in., spaced 1.5 in. | drive over |

The manual's figures round a few of these: Portcullis 60 in. tall, Drawbridge 64 in. tall and Low Bar 46 in. wide. Design to the smaller number.

## Robot limits (Section 4, R3-R5, R20, G17-G18)

| Limit | Value |
|---|---|
| ROBOT weight (R5) | 120 lbs, excluding bumpers and the battery with its Anderson connector half |
| Bumper weight (R20) | 20 lbs per set |
| FRAME PERIMETER (R3) | 120 in. total |
| STARTING CONFIGURATION height (R3) | 54 in. |
| STARTING CONFIGURATION overhang (R4) | none beyond the FRAME PERIMETER except bumpers and minor protrusions |
| In-match extension (R3, G18) | 15 in. beyond the FRAME PERIMETER |
| In-match height (G17) | 54 in.; no limit in the last 20 s when fully inside the opponent's COURTYARD |

- A robot that uses the Low Bar must also fold to under 16 in. while crossing. This is a design choice, not a rule: a BREACH needs only 4 of the 5 DEFENSES.
- Height is measured as if the robot stood on a flat floor, so tilting on a DEFENSE is not a violation (G17).

## Bumper gap rules (R19, R21, R22, R24, R26)

- R19: bumpers must protect all outside corners with at least 8 in. of bumper on each side of each corner. **The middle of a side may be left open**, so a gap for a BOULDER intake is legal.
- R19: a frame side shorter than 8 in. must be fully covered. A round frame counts as all corners.
- R22: BUMPER ZONE is 4 to 12 in. above the floor. Bumpers may not articulate (R23).
- R21: hard bumper parts may extend no more than 1 in. beyond the FRAME PERIMETER.
- R24: corner joints must be filled with pool noodle.
- R26: at least 1/2 in. at each end of each bumper must be backed by the frame; gaps behind the wood may be no more than 1/4 in. deep or 8 in. wide.

## Extension beyond frame perimeter

- **Allowed up to 15 in.** beyond the FRAME PERIMETER (R3, G18), in any direction, for the whole MATCH.
- **No exception for SCALING.** The limit still applies on the TOWER, but it is measured in the plane of the robot's own frame, so it tilts with the robot (Q504, Q691).
- Upward reach is limited by the 54 in. height rule until the last 20 s (G17). A climber can go up to the 76 in. RUNG only then.
- STARTING CONFIGURATION may not overhang the FRAME PERIMETER (R4).
- Violation: FOUL; DISABLED if repeated (G18).

## Holding game pieces

- **Start of AUTO:** each robot may be preloaded with **1 BOULDER** (Section 3.2).
- **At any time (G38):** no more than **1 BOULDER** controlled at a time. FOUL per extra BOULDER. Herding and trapping count as control; accidental bulldozing does not.
- **Crossing with BOULDERS:** one BOULDER per CROSSING (G41). The robot must carry or push it through the OUTER WORKS and finish the CROSSING itself (G40). TECH FOUL per BOULDER otherwise.
- **Launching (G39):** allowed only while touching the opponent's TOWER or the carpet in the opponent's COURTYARD, and no other carpet. TECH FOUL per BOULDER.
- **In AUTO (G13):** robots may not cross the MIDLINE. One robot per alliance, the "spy bot", may start in the opponent's COURTYARD and shoot its preload (G7, Q&A), but driving out is not a CROSSING.

**Defending robots** face strict limits:
- Only one robot may defend inside its own COURTYARD (G26).
- It may not interfere with a robot that is in the OUTER WORKS (G43).
- Touching an opponent there in the last 20 s gives that opponent a free SCALE (G28).

## Human Player

- **Scoring:** no. HUMAN PLAYERS do not score points themselves - all scoring is by ROBOTS.
- **Feeding the robots:** HUMAN PLAYERS (or DRIVERS) put BOULDERS into their own SECRET PASSAGE, a protected lane 53.5 in. wide, in TELEOP only (G33). They use two kinds of opening:
  - BRATTICE: 10.5 in. square hole, bottom edge 56 in. above the carpet, for a robot that catches from above.
  - EMBRASURES: two 12 x 12 in. holes at floor level, for a floor intake.
- **Where BOULDERS come from:** a scored BOULDER drops into the CORRAL behind the TOWER, so it goes to the defending alliance, which can feed it back to its own robots.
- **Limit:** no more than 6 BOULDERS may stay in a CASTLE during TELEOP; extras must be put on the field at once (G34). Starving the opponent of BOULDERS is therefore limited.
- **Spy:** one DRIVER or HUMAN PLAYER may start in the SPY BOX beside the opponent's CASTLE (G9) and signal to the drivers.

## Championship (Einstein) scores

- One Championship with 8 Subdivision champions, 18 matches in [match-scores.md](match-scores.md): 10 quarterfinals + 5 semifinals + 3 finals. All were played at TOWER STRENGTH 10.
- **Highest alliance score:** **255** by 195 CyberKnights / 1197 TorBots / 987 HIGHROLLERS (255 - 229, qf2m2).
- **Highest match total:** 484, the same match.
- **Median alliance score:** 212.5. The median winning score was 225, and the lowest winning score was 190.
- **Close matches:** 9 of the 18 finished within 10 points (one was a tie), about two TELEOP CROSSINGS.
- **Final:** 120 Youth Tech Academy Red Dragons / 2481 Roboteers / 330 The Beach Bots against 1690 Orbit / 2056 OP Robotics / 1405 Finney Falcons went to three matches: **205 - 197**, **215 - 225** and **225 - 225**. The tied third match went to the 330 alliance. Table 5-3 breaks ties first on fewest foul points, then on BREACH and CAPTURE points; the season files do not record which one decided it.
- **Champions:** 330 The Beach Bots (captain), 2481 Roboteers, 120 Youth Tech Academy Red Dragons, 1086 Blue Cheese.

## Top teams (Statbotics 2016 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | AUTO EPA | TELEOP EPA | ENDGAME EPA |
|---|---|---|---|---|---|
| 1 | 2056 OP Robotics | 70.2 | 19.0 | 38.3 | 13.0 |
| 2 | 195 CyberKnights | 69.4 | 20.2 | 38.0 | 11.1 |
| 3 | 971 Spartan Robotics | 67.6 | 23.4 | 35.4 | 8.9 |
| 4 | 148 Robowranglers | 67.2 | 14.4 | 40.1 | 12.7 |
| 5 | 254 The Cheesy Poofs | 67.0 | 16.8 | 42.0 | 8.2 |

- **Top AUTO EPA:** 971 (23.4), 1678 (20.4), 195 (20.2). **Top TELEOP EPA:** 230 (43.3), 254 (42.0), 148 (40.1). **Top ENDGAME EPA:** 2056 (13.0), 148 (12.7), 67 (12.3).
- **What the top 20 did per match** (medians of the EPA components; labels matched to the Statbotics source by checking that they add up to the AUTO, TELEOP and ENDGAME values):
  - AUTO: 9.4 CROSSING points, close to a sure CROSSING, and 0.8 high GOALS.
  - TELEOP: 5.5 high GOALS, 9.6 CROSSING points and almost no low GOALS.
  - ENDGAME: 4.6 SCALE points, from about 0 (230, 4334) to 11.6 (148). SCALING was far from universal even here.
- **How they compare to alliance scores:** the top three EPAs sum to 207, just under the Einstein median of 212.5. Einstein scores also include up to 45 bonus points, so three elite robots would be expected to score above that sum in playoffs.
- **Reaching Einstein:** 10 of the top 20 EPA teams were on an Einstein alliance.
- **RP review data (top-20):**
  - BREACH (`rp_1_epa`): median 0.58, min 0.29 (5172), max 0.73 (2056) - a solid contribution from most top teams.
  - CAPTURE (`rp_2_epa`): median 0.39, min 0.07 (5172), max 0.66 (2056) - varied widely, since it depends on 8 BOULDERS and on both partners reaching the TOWER.
- **Reading RP values:** they are Statbotics estimates of one robot's added contribution, not probabilities, so they can be below 0 or above 1. The RP names (defenses, tower) come from the [Statbotics source](https://github.com/avgupta456/statbotics/blob/master/backend/src/breakdown.py).

## Sources

- FIRST 2016 FIRST STRONGHOLD Game Manual (local: [`official/FRC-2016-game-manual.pdf`](official/FRC-2016-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frc2016manuals/GameManual/FRC-2016-game-manual.pdf)), Sections 2.1-2.3, 3.1-3.4, 4.2, 4.7, 5.3-5.6.
- Team Updates 19 and 21 for TOWER STRENGTH (local: [`official/2016TeamUpdatesComplete.pdf`](official/2016TeamUpdatesComplete.pdf); [web copy](https://firstfrc.blob.core.windows.net/frc2016manuals/TeamUpdates/2016TeamUpdatesComplete.pdf)).
- Official Q&A (local: [`official/frcqnada-2016-04-18.pdf`](official/frcqnada-2016-04-18.pdf)), Q504, Q691, Q706.
- [match-scores.md](match-scores.md) (TBA event 2016cmp).
- Statbotics v3 [`data/statbotics_top20_2016.csv`](data/statbotics_top20_2016.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - the Einstein field (Captain, Pick 1, Pick 2, Pick 3) and the Statbotics top 20 EPA teams with capability data.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection, safety (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/FRC-2016-game-manual.pdf`](official/FRC-2016-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
