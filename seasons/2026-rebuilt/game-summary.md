# 2026 REBUILT - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=EjF9we707DA)
- [Final 2](https://www.youtube.com/watch?v=nSzBX1nPtWE)
- [Final tiebreaker](https://www.youtube.com/watch?v=j8wz5vw5XfE)
- [Playoff match 13 (not a final)](https://www.youtube.com/watch?v=d_-IlaldHcU)

**Top 10 teams by EPA for this season:** [4414](robot-lists.md) · [254](robot-lists.md) · [1323](robot-lists.md) · [7769](robot-lists.md) · [1690](robot-lists.md) · [2056](robot-lists.md) · [27](robot-lists.md) · [2481](robot-lists.md) · [1114](robot-lists.md) · [125](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)


REBUILT is a full-field ball game: three-robot alliances gather hundreds of foam FUEL balls from the NEUTRAL ZONE, OUTPOST and DEPOT and shoot them into their HUB, while HUB activity alternates through four ALLIANCE SHIFTS based on which alliance scored more FUEL in AUTO, before a 30 s END GAME. Every FUEL in an active HUB is 1 point, so shooting volume decided the game, and top Einstein matches passed 700 points per alliance and 1,400 combined. By the Championship two designs had won out: the **big dumper**, which fills a large hopper and empties it through a full-width drum shooter, and the **rotary turret**, which shoots a steady stream while driving, fed by a spinning dye rotor or spindexer. The META shifted during the season as many teams rebuilt narrow shooters and turrets into dumpers, but the turrets of 4414 and 1323 beat the dumpers of 2910 and 2046 in the finals. The TOWER climb (LEVEL 1-3, 10/20/30 points, or 15 for LEVEL 1 in AUTO) barely mattered: the top robots climbed in about 2% of their official matches. The ENERGIZED RP was expected (median 0.75, all 20 teams 0.62-0.88) and SUPERCHARGED was comfortable (median 0.76), while TRAVERSAL was almost never achieved (median and min -0.34, best -0.28 at 9470), all within a 115 lb weight limit, 110 in. perimeter and a 30 in. height cap for the whole match.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 41 top robots, with public CAD where it was found.

![2026 REBUILT field](assets/field.png)

![FUEL](assets/fuel.png)

![2026 REBUILT match timeline](assets/timeline.png)


_Compiled from the FIRST 2026 REBUILT game manual (local copy: [`official/2026GameManual.pdf`](official/2026GameManual.pdf), Version TU22 / 166 pages), Einstein playoff scores (`match-scores.md`) and the TBA event page (2026cmptx). Statbotics EPA is not available for 2026 in the public archive at the time of writing (see below)._

## Game pieces and scoring

- **SCORING ELEMENT:** **FUEL** - a 5.91 in. diameter high-density foam ball, 0.448-0.500 lb, AndyMark am-5801. 504 FUEL staged per match: 24 in each DEPOT, 24 in each OUTPOST CHUTE, up to 8 preloaded per robot (48 total), 360-408 in the NEUTRAL ZONE.
- **Match structure (Table 6-2):** AUTO 20 s; TELEOP 2 min 20 s (2:20) = TRANSITION SHIFT 10 s + SHIFT 1-4 (25 s each) + END GAME 30 s. 3 s scoring delay after AUTO; assessment continues 5 s after TELEOP.
- **HUB (6.4.1, Table 6-3):** both HUBs are active in AUTO, TRANSITION SHIFT and END GAME. In the ALLIANCE SHIFTS the alliance that scored more FUEL in AUTO has its HUB **inactive** in SHIFT 1 while the opponent's is active, alternating through SHIFTS 1-4. A tie in AUTO FUEL is resolved by FMS.
- **Scoring (Table 6-4):**

| Action | AUTO | TELEOP |
|---|---|---|
| FUEL scored in an active HUB | 1 | 1 |
| FUEL scored in an inactive HUB | 0 | 0 |
| TOWER LEVEL 1 (max 2 robots in AUTO) | 15 | 10 |
| TOWER LEVEL 2 | - | 20 |
| TOWER LEVEL 3 | - | 30 |

- **TOWER criteria (6.5.2):** LEVEL 1 = no longer touching the carpet or TOWER BASE; LEVEL 2 = bumper covers completely above the LOW RUNG; LEVEL 3 = bumper covers completely above the MID RUNG. Must contact at least one RUNG and/or UPRIGHT (plus limited allowed contacts: TOWER WALL, support structure, FUEL, another robot). A robot may score TOWER points in AUTO at LEVEL 1 only (max 2 robots), and only one LEVEL in TELEOP; a robot that climbed in AUTO may climb again in TELEOP.
- **Ranking points (Table 6-5):**
  - **ENERGIZED RP** - FUEL scored in an active HUB at/above: 100 (Regional/District) / 240 (District Championship) / 360 (FIRST Championship).
  - **SUPERCHARGED RP** - FUEL scored in an active HUB at/above: 360 / 360 / 500.
  - **TRAVERSAL RP** - TOWER points scored at/above: 50 at all levels.
  - Win = 3 RP, Tie = 1 RP.
  - Thresholds may increase at DCMP/CMP via Team Updates (Table 6-5).

## Robot limits (Section 8, R103-R108, R408)

| Limit | Value |
|---|---|
| ROBOT weight (R103) | 115.0 lb, excluding bumpers, battery + Anderson connector, AprilTags |
| Weight with bumpers (R408) | 135.0 lb total |
| STARTING CONFIGURATION perimeter (R104) | 110.0 in ROBOT PERIMETER |
| STARTING CONFIGURATION height (R104) | 30 in; no overhang in STARTING CONFIGURATION (R102) |
| In-match horizontal extension (R105) | no more than 12 in beyond the vertical projection of the ROBOT PERIMETER |
| In-match horizontal extension directions (R106) | **one direction at a time** - not more than one side; the extension may not reach outside the projection of that side; round sections count as infinite sides |
| In-match vertical limit (R107) | total height may not exceed **30.0 in** at any time (measured as if resting on a flat floor) |
| Floor interaction (R108) | extensions may not interact with the carpet, BUMPS or TOWER BASE such that the bumpers are lifted out of the BUMPER ZONE |

## Bumper gap rules (R401, R406)

- R401: bumpers protect the entire ROBOT PERIMETER. **Gaps of less than 1.25 in between adjacent segments are permitted** as long as all corners are filled per R406.
- **A single gap larger than 1.25 in is permitted, as long as at least 5.0 in of ROBOT PERIMETER on each side of each corner is protected by bumper.** An arc has infinite corners and may therefore not have a gap larger than 1.25 in.
- R406: corner joints must be filled with uncompressed padding extending at least 2.25 in from the corner, with no gaps or voids.
- R403: bumpers must not extend more than 4.0 in from the robot perimeter; R404: hard parts limited to 1.25 in; R405: the BUMPER ZONE is **2.5 in to 5.75 in from the floor** (2026 value; 2024 was floor to 7.5 in).

## Extension beyond frame perimeter

- **Allowed, but tightly limited:**
  - horizontal extension up to **12 in.** beyond the robot perimeter (R105),
  - **in only one direction at a time** (R106 - not more than one side, and the extension may not reach outside the projection of that side),
  - **total height may never exceed 30.0 in** (R107) - no tall elevator like 2024/2025,
  - extensions may not touch the carpet, BUMPS or TOWER BASE in a way that lifts the bumpers (R108).
- STARTING CONFIGURATION may not overhang (R102).
- G413 exceptions: momentary or damage-only over-expansion; flex within 1.5 in of the perimeter. Violation: **MAJOR FOUL**; corrective action / re-inspection may be required.

## Holding game pieces

- **Start of AUTO:** up to **8 FUEL may be preloaded in each ROBOT** (48 total across both alliances), each fully supported by the robot (Section 6.3.4-C); un-preloaded FUEL go to the NEUTRAL ZONE.
- **Control limit:** "a ROBOT may CONTROL any number of SCORING ELEMENTS after the start of the MATCH" (Section 5.10) - there is **no 1-at-a-time or 1+1 control limit in 2026**.
- **AUTO (G403):** a robot may not completely cross the CENTER LINE (bumpers completely across) - MAJOR FOUL, plus an additional MAJOR FOUL per contact with an opponent robot.
- **Humans:** a HUMAN PLAYER (and a TECHNICIAN at the OUTPOST) feed the OUTPOST CHUTE and DEPOT; humans may hold FUEL (the "up to 2 FUEL" hands exception appears in the human rules), FUEL may only enter the field by a HUMAN PLAYER or through the OUTPOST.

## Human Player

- HUMAN PLAYERS can score FUEL in their HUB directly, in addition to delivering FUEL to robots (manual 6.1: "HUMAN PLAYERS can deliver FUEL to ROBOTS or score them in their HUB"). FUEL is worth 1 point in an active HUB, so human scoring counts when the HUB is active.
- They feed the FIELD through the OUTPOST (2 per FIELD, one at each end of the ALLIANCE WALL): 24 FUEL are staged in each OUTPOST CHUTE; the HUMAN PLAYER opens the CHUTE DOOR to let FUEL roll onto the FIELD, and can throw FUEL over the top of the ALLIANCE WALL from the OUTPOST AREA (G425-C). Robots can also push FUEL into the CORRAL at the base of the OUTPOST for the HUMAN PLAYER.
- Keep the CHUTE/CORRAL clear (G427): off-field FUEL may only be stored in them, and excess must be entered onto the FIELD immediately (holding up to 2 FUEL is the exception).
- The OUTPOST feed is the main robot resupply outside the NEUTRAL ZONE; in AUTO, DRIVE TEAM members must stay in their staged areas (G401) and robots may not interact with the HUMAN PLAYER's OUTPOST area until TELEOP.

## Championship (Einstein) scores

- 2026 Einstein Field (Houston): 8 alliances, 16 matches in `match-scores.md` (13 Einstein bracket matches + 3 finals).
- **Highest single match score:** **699 - 720** (total 1419) in Einstein 12; next 769 - 638 (1407) in Einstein 10 and 688 - 691 (1379) in Einstein 6.
- **Final:** 4065 / 4414 HighTide / 1323 MadTown Robotics beat 868 / 2046 / 2910 Jack in the Bot **712 - 406** in the tiebreaker (Final 1: 456 - 518 for 868's alliance; Final 2: 711 - 561 for 4065's). Champions: 4065, 4414, 1323.
- Other high scores: 842 - 484 (Einstein 4), 717 - 632 (Einstein 3), 831 - 513 (Einstein 9).

## Top teams (Statbotics 2026 EPA, top 20 in `robot-lists.md`)

_Source: Statbotics site (https://statbotics.popcornpenguins.com/teams, year selector 2026), read 2026-12-30; public CSV/API export not yet published (see `source-notes.md`)._

| Rank | Team | EPA | AUTO EPA | TELEOP EPA | ENDGAME EPA | Normalized EPA | Record | Winrate |
|---|---|---|---|---|---|---|---|---|
| 1 | 4414 HighTide | 356.9 | 75.1 | 195.9 | 86.0 | 1997 | 70-2-0 | 0.972 |
| 2 | 254 The Cheesy Poofs | 327.8 | 78.5 | 169.7 | 79.7 | 1950 | 65-6-0 | 0.915 |
| 3 | 1323 MadTown Robotics | 310.0 | 73.8 | 169.5 | 66.6 | 1921 | 69-4-0 | 0.945 |
| 4 | 7769 The CREW | 309.3 | 66.7 | 175.0 | 67.6 | 1920 | 70-5-0 | 0.933 |
| 5 | 1690 Orbit | 302.6 | 72.1 | 164.6 | 65.8 | 1909 | 16-4-0 | 0.800 |

- **Top AUTO EPA:** 2056 (83.9), 254 (78.5), 4414 (75.1), 5687 (74.0), 27 (74.0).
- **Top TELEOP EPA:** 4414 (195.9), 7769 (175.0), 254 (169.7), 1323 (169.5), 2056 (169.0).
- **How they compare to alliance scores:** 2026 EPA is larger than a single robot's raw match points (the top robot, 4414, is 356.9 EPA = 75.1 AUTO + 195.9 TELEOP + 86.0 endgame; a 1900-2000 Normalized EPA scale), so a top-20 robot is on the order of a strong alliance by itself and three top-20 robots sum to roughly 800-1000 against the highest Einstein alliance totals (~700-840 per alliance, up to 1,419 combined). AUTO is a large share of the 2026 score (75 of 357 = 21% for 4414, TELEOP 55%, ENDGAME 24%), and the RP columns show that Energized/ Supercharged RPs were usually met by the top teams while Traversal RP was rarely met (-0.34).

## Sources
- FIRST 2026 REBUILT Game Manual (local: [`official/2026GameManual.pdf`](official/2026GameManual.pdf); web: https://firstfrc.blob.core.windows.net/frc2026/Manual/2026GameManual.pdf), Sections 5.10, 6.3.4, 6.4, 6.5, 7.4, 8.1, 8.4.
- `match-scores.md` and `robot-lists.md` (TBA event 2026cmptx; 8 alliances + 16 Einstein matches).
- Statbotics 2026: top 20 from the Statbotics site (statbotics.popcornpenguins.com/teams, year 2026), read 2026-12-30; CSV/API export for 2026 pending.

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - world-finals (Einstein) alliances (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams with capability data.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection, safety (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2026GameManual.pdf`](official/2026GameManual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)