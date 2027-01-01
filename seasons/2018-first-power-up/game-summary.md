# 2018 FIRST POWER UP - Game Summary

## Quick links

**Einstein finals videos:**

- [Houston Final 1](https://www.youtube.com/watch?v=yKJkMu6d96Q)
- [Houston Final 2](https://www.youtube.com/watch?v=xpa-yBwHvbY)
- [Detroit Final 1](https://www.youtube.com/watch?v=IQTwmX5lpn0)
- [Detroit Final 2](https://www.youtube.com/watch?v=9VkN7UaHkrs)

**Top 10 teams by EPA for this season:** [254](robot-lists.md) · [2056](robot-lists.md) · [1678](robot-lists.md) · [2767](robot-lists.md) · [195](robot-lists.md) · [2590](robot-lists.md) · [610](robot-lists.md) · [1241](robot-lists.md) · [118](robot-lists.md) · [1323](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In FIRST POWER UP two three-robot alliances place POWER CUBES on their own SWITCH and a shared center SCALE to tip them and earn points for every second of OWNERSHIP, trade CUBES through the EXCHANGE for POWER UPS, and climb the SCALE in the last 30 seconds. One design clearly won: two arms with side wheels to grab the CUBE, a tall, fast elevator to raise it, and hooks on that same elevator to climb. At least 43 of the 56 top robots had an elevator, including champions 254, 148, 2767 and 27, and 40 of the 45 intakes that could be seen used side wheels on two arms. The best robots also lifted a partner, with forks (254, 2056) or a platform or bar (1678, 2767). The few low robots, such as 2976 and 4499, were third or fourth picks that worked the SWITCH and VAULT. During the season side wheels replaced some wide-roller intakes, partner lifts and three-CUBE AUTO modes spread, and the climb rate of the top robots rose from 42% in early March to 58% at the Championship. Only one alliance can own the SCALE at a time, so holding it decided matches (both finals were 2 - 0 sweeps). The AUTO QUEST RP was fairly even among top teams (median 0.53), while FACE THE BOSS varied and separated climbers from non-climbers (median 0.56). The best robot, 254, averaged 263 EPA (28.4 AUTO + 184.2 TELEOP + 47.4 endgame) and won every match, within 120 lb, a 33 x 28 x 55 in. start and a 16 in. extension.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 56 top robots, with public CAD where it was found.

![2018 FIRST POWER UP field](assets/field.png)

![POWER CUBE](assets/power-cube.png)

![2018 FIRST POWER UP match timeline](assets/timeline.png)

_Compiled from the FIRST 2018 FIRST POWER UP game manual (local copy: [`official/2018FRCGameSeasonManual.pdf`](official/2018FRCGameSeasonManual.pdf)), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2018.csv`](data/statbotics_top20_2018.csv))._

## Game pieces and scoring

- **POWER CUBE:** fabric-covered milk crate, 13 x 13 x 11 in. tall, about 3.25 lbs. 60 per MATCH:
  - 7 in each of the 4 PORTALS (robot preloads come from these).
  - 6 along each SWITCH.
  - 10 in each alliance's POWER CUBE pile.
- **Match structure:** 15 s AUTO + 135 s TELEOP (2:15), with the last 30 s called ENDGAME. The manual has no scoring delay.
- **Random sides:** the color of each SWITCH and SCALE side is drawn just before AUTO and sent to the robots, so AUTO routines need a version for each side.
- **Key field heights:**
  - SWITCH: PLATES 9 in. above the carpet when level, behind a fence 18.75 in. tall.
  - SCALE: PLATE edges 60 in. when level, 48-56 in. when owned, 64-72 in. when the opponent owns it. The PLATE walls add 3.5 in.
  - RUNG for climbing: 84 in. above the carpet, 13 in. long.
- **Scoring (Table 4-1):**

| Action | AUTO | TELEOP |
|---|---|---|
| AUTO-RUN (cross the AUTO LINE, per robot) | 5 | - |
| OWNERSHIP of the SCALE | 2 + 2 per second | 1 + 1 per second |
| OWNERSHIP of the alliance's own SWITCH | 2 + 2 per second | 1 + 1 per second |
| POWER CUBE in the VAULT | - | 5 |
| PARKING on the PLATFORM (per robot) | - | 5 |
| CLIMBING (per robot) | - | 30 |

- **POWER UPS (Table 4-2)**, each played once per MATCH:
  - **FORCE** (10 s): OWNERSHIP regardless of tilt - 1 CUBE = SWITCH, 2 = SCALE, 3 = both.
  - **BOOST** (10 s): doubles OWNERSHIP points - 1 CUBE = SWITCH, 2 = SCALE, 3 = both.
  - **LEVITATE** (3 CUBES): credits one extra climb (30 points).
- **Ranking points** (up to 4 per qualification MATCH, none in playoffs):
  - **AUTO QUEST** - three AUTO-RUNS and OWNERSHIP of the SWITCH at the end of AUTO.
  - **FACE THE BOSS** - three climbs, or two climbs plus LEVITATE.
  - Win = 2 RP, Tie = 1 RP.

## Robot limits (Section 8, R02-R05, R29)

| Limit | Value |
|---|---|
| ROBOT weight (R05) | 120 lbs, excluding bumpers and the battery with its Anderson connector half |
| Bumper weight (R29) | 20 lbs per set |
| STARTING CONFIGURATION size, without bumpers (R03) | 33 x 28 x 55 in. tall |
| STARTING CONFIGURATION perimeter | 122 in. at most (from the 33 x 28 in. footprint) |
| STARTING CONFIGURATION overhang (R02) | none beyond the FRAME PERIMETER except bumpers and minor protrusions |
| In-match extension (R04, G05) | 16 in. beyond the FRAME PERIMETER |
| In-match height | no limit |

## Bumper gap rules (R23, R24, R31, R32)

- R23: bumpers must protect all outside corners with at least 6 in. of bumper on each side of each corner, reaching within 1/4 in. of the corner. **The middle of a side may be left open**, so a gap for a CUBE intake is legal.
- R23: a frame side shorter than 6 in. must be fully covered; round frames must be fully covered.
- R24: BUMPER ZONE is from the floor to 7.5 in. above it.
- R31: corner joints must be filled with pool noodle.
- R32: at least 1/2 in. at each end of each wood segment must be backed by the frame; gaps behind the wood may be no more than 1/4 in. deep or 8 in. wide.

## Extension beyond frame perimeter

- **Allowed up to 16 in.** beyond the FRAME PERIMETER (R04, G05), in any direction, with no height cap.
- **Exception:** no extension limit for a robot fully inside its PLATFORM ZONE during ENDGAME. This allowed ramps and platforms that lift partners.
- STARTING CONFIGURATION may not overhang the FRAME PERIMETER (R02).
- Violation: FOUL; RED CARD if strategic, for example if the expansion scores a CUBE.

## Holding game pieces

- **Start of AUTO:** each robot may be preloaded with **1 POWER CUBE** (G01).
- **At any time (G22):** no more than **1 POWER CUBE** controlled at a time. FOUL per extra CUBE. Brief plowing through a pile is not control.
- **Launching (G09):** allowed only at close range: into the SCALE from the alliance's own NULL TERRITORY, into a SWITCH while touching its fence, or into the EXCHANGE from the EXCHANGE ZONE. TECH FOUL per CUBE otherwise.
- **Placed CUBES are safe (G24):** removing CUBES from a PLATE is a TECH FOUL per CUBE, so OWNERSHIP is won back only by adding more CUBES.

## Human Player

- **Scoring:** yes. HUMAN PLAYERS score 5 points for each POWER CUBE they place in the VAULT, up to 9 CUBES filling the three columns (45 points). Robots must first deliver those CUBES through the EXCHANGE.
- They also press the buttons that play FORCE, BOOST and LEVITATE. The timing matters: a well-timed FORCE or BOOST swings SCALE points for 10 s, and LEVITATE is worth a 30-point climb and can complete FACE THE BOSS.
- **Feeding the robots:** HUMAN PLAYERS feed CUBES through the PORTALS in the far corners and the RETURN above the EXCHANGE. Both openings are 14 in. square, 20 in. above the carpet.
- Feeding and handling CUBES is allowed only in TELEOP (A05, H13).

## Championship (Einstein) scores

- Two Championships, 34 matches in [match-scores.md](match-scores.md): 15 round robin + 2 finals at each of Houston and Detroit.
- **Highest alliance score:** **552** by 254 The Cheesy Poofs / 148 Robowranglers / 2976 The Spartabots (552 - 241, Houston sf1m6).
- **Highest match total:** 794, Detroit sf1m13 (465 - 329).
- **Median alliance score:** 351 in Houston and 352.5 in Detroit. The median winning score was about 420.
- **Houston final:** 254 The Cheesy Poofs / 148 Robowranglers / 2976 The Spartabots beat 4911 CyberKnights / 2910 Jack in the Bot (with 4499 The Highlanders, then 5006 Apophis) **379 - 209** and **392 - 146**. Champions: 254, 148, 2976, 3075, unbeaten in 7 Einstein matches.
- **Detroit final:** 2767 Stryke Force / 27 Team RUSH / 4027 Centre Punch beat 217 ThunderChickens / 3357 COMETS (with 4130 The Blue Devils, then 4967 That ONE Team) **431 - 229** and **469 - 322**. Champions: 2767, 27, 2708, 4027.

## Top teams (Statbotics 2018 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | AUTO EPA | TELEOP EPA | ENDGAME EPA |
|---|---|---|---|---|---|
| 1 | 254 The Cheesy Poofs | 262.9 | 28.4 | 184.2 | 47.4 |
| 2 | 2056 OP Robotics | 260.4 | 27.8 | 187.6 | 43.7 |
| 3 | 1678 Citrus Circuits | 257.2 | 29.3 | 177.8 | 48.3 |
| 4 | 2767 Stryke Force | 240.5 | 23.5 | 173.2 | 43.1 |
| 5 | 195 CyberKnights | 238.5 | 25.0 | 180.7 | 32.4 |

- **Top AUTO EPA:** 1678 (29.3), 254 (28.4), 1796 (28.2). **Top TELEOP EPA:** 2056 (187.6), 254 (184.2), 195 (180.7). **Top ENDGAME EPA:** 1678 (48.3), 254 (47.4), 2056 (43.7).
- **SCALE control:** 254 led the top 20 in TELEOP SCALE time, with a component of 70 seconds out of 135. The next best were 1114 (60) and 2056 (59).
- **How they compare to alliance scores:** EPAs do not add up in this game. The top three sum to 781, far above the 552 record, because three good robots cannot own the same SCALE three times. Use EPA here to rank robots, not to predict scores.
- **Reaching Einstein:** 12 of the top 20 EPA teams were on an Einstein alliance.
- **RP review data (top-20):**
  - AUTO QUEST (`rp_1_epa`): median 0.53, min 0.40 (217), max 0.71 (1678) - similar for all, since it needs all three robots to move.
  - FACE THE BOSS (`rp_2_epa`): median 0.56, min -0.04 (2910), max 1.07 (1678) - varied widely and tracked endgame EPA.
- **Reading RP values:** they are Statbotics estimates of one robot's added contribution, not probabilities, so they can be below 0 or above 1. The RP names come from the [Statbotics source](https://github.com/avgupta456/statbotics/blob/master/backend/src/breakdown.py).

## Sources

- FIRST 2018 FIRST POWER UP Game Manual (local: [`official/2018FRCGameSeasonManual.pdf`](official/2018FRCGameSeasonManual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frc2018/Manual/2018FRCGameSeasonManual.pdf)), Sections 3.1-3.8, 4.1-4.3, 7.1-7.6, 8.2, 8.5, 10.4, 10.11.
- [match-scores.md](match-scores.md) (TBA events 2018cmptx and 2018cmpmi).
- Statbotics v3 [`data/statbotics_top20_2018.csv`](data/statbotics_top20_2018.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - both Einstein fields (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams with capability data.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection, safety (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2018FRCGameSeasonManual.pdf`](official/2018FRCGameSeasonManual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
