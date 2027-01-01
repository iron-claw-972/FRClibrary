# 2017 FIRST STEAMWORKS - Game Summary

## Quick links

**Einstein finals videos:**

- [Houston Final 1](https://www.youtube.com/watch?v=yNEHZ9j86lU)
- [Houston Final 2](https://www.youtube.com/watch?v=dBcAwU8I48E)
- [St. Louis Final 1](https://www.youtube.com/watch?v=CL1lSdTkTUk)
- [St. Louis Final 2](https://www.youtube.com/watch?v=3P_c9DqyRzg)

**Top 10 teams by EPA for this season:** [1986](robot-lists.md) · [254](robot-lists.md) · [2056](robot-lists.md) · [118](robot-lists.md) · [987](robot-lists.md) · [1678](robot-lists.md) · [195](robot-lists.md) · [1114](robot-lists.md) · [973](robot-lists.md) · [33](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In FIRST STEAMWORKS two three-robot alliances carry GEARS to human PILOTS on an AIRSHIP to start up to four ROTORS, shoot FUEL balls into a BOILER to build pressure, and climb a ROPE for 50 points per robot in the last 30 seconds. Two designs won together: a wide fixed shooter under a big hopper (254, 2767, and 973 judging from photos), and a small fast robot with a slot or floor pickup for one GEAR (1011, 2928, 862). Most GEAR holders were a front slot that catches the GEAR from the LOADING STATION; floor pickups with a roller and a tipping tray were added by many teams during the season. Turrets (118, 971) worked too, but took space from the hopper. The climber was a powered drum that winds up the ROPE. FUEL hardly mattered in early March. Once strong alliances all started four ROTORS, it became the tie breaker, and average playoff FUEL points rose from 7 to 25 per alliance. The top robot, 1986, averaged 167 EPA (43.4 AUTO + 64.7 TELEOP + 59.0 endgame) against a median Einstein alliance score of 472 and a best of 561. Robots had to stay inside a fixed volume for the whole MATCH (36 x 40 x 24 in. or 30 x 32 x 36 in., bumpers included) at 120 lbs. The 40 kPa RP was expected from the FUEL shooters (median 0.74, up to 1.53 for 2056) but near zero for GEAR robots, while the four-ROTOR RP was rare (median 0.09, up to 0.60 for 610) because it needed 12 GEARS from the whole alliance.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 58 top robots, with public CAD where it was found.

![2017 FIRST STEAMWORKS field](assets/field.png)

![FUEL](assets/fuel.png)

![GEAR](assets/gear.png)

![2017 FIRST STEAMWORKS match timeline](assets/timeline.png)

_Compiled from the FIRST 2017 FIRST STEAMWORKS game manual (local copy: [`official/2017FRCGameSeasonManual.pdf`](official/2017FRCGameSeasonManual.pdf)), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2017.csv`](data/statbotics_top20_2017.csv))._

## Game pieces and scoring

- **FUEL:** 5 in. diameter perforated polyethylene ball, 2.6 oz (0.16 lbs). About 600 per MATCH: up to 10 preloaded per robot, 20 in each of the 2 LOADING LANES, and about 100 in each of the 5 HOPPERS, which a robot opens by pushing a wall panel.
- **GEAR:** 11 in. diameter x 2 in. thick, 10 teeth, polypropylene, 18.4 oz (1.15 lbs). 44 per MATCH: 1 per robot, 18 in each LOADING LANE, and 1 reserve GEAR in each AIRSHIP.
- **Match structure:** 15 s AUTO + 135 s TELEOP (2:15). The manual has no scoring delay: only FUEL counted by the BOILER sensors at T=0 scores, and each GOAL processes about 5 FUEL per second.
- **Key field heights:**
  - High Efficiency GOAL: 21.5 in. diameter opening, 97 in. above the carpet.
  - Low Efficiency GOAL: 25 in. wide x 8.75 in. tall, bottom edge 18 in. above the carpet.
  - LIFT peg for GEARS: 13 in. above the carpet, 10.5 in. long.
  - TOUCHPAD at the top of the climb: 58 in. above the carpet.
- **Scoring (Table 4-1):**

| Action | AUTO | TELEOP |
|---|---|---|
| AUTO mobility (cross the BASE LINE, per robot) | 5 | - |
| FUEL in the High Efficiency GOAL | 1 point + 1 kPa per 1 FUEL | 1 point + 1 kPa per 3 FUEL |
| FUEL in the Low Efficiency GOAL | 1 point + 1 kPa per 3 FUEL | 1 point + 1 kPa per 9 FUEL |
| Each ROTOR turning (counted once) | 60 | 40 |
| Ready for Takeoff (TOUCHPAD pressed at T=0, per robot) | - | 50 |
| 40 kPa reached | - | 1 RP in quals; 20 points in playoffs |
| All 4 ROTORS turning | - | 1 RP in quals; 100 points in playoffs |

- **GEARS needed per ROTOR:** the ROTORS start in order and need 1, 2, 4 and 6 GEARS placed by the PILOT (13 in total). The reserve GEAR covers one, so robots must deliver 12.
- **Ranking points** (up to 4 per qualification MATCH):
  - **Pressure RP** - 40 kPa or more.
  - **ROTOR RP** - all four ROTORS engaged.
  - Win = 2 RP, Tie = 1 RP.
- The 40 kPa threshold and the pre-installed GEARS did not change for the Championship (team updates).
- **Penalties:** FOUL = 5 points, TECH FOUL = 25 points to the opponent.

## Robot limits (Section 8, R02-R04, R28)

| Limit | Value |
|---|---|
| ROBOT weight (R04) | 120 lbs, excluding bumpers and the battery with its Anderson connector half |
| Bumper weight (R28) | 20 lbs per set |
| Maximum size at all times, **including bumpers** (R03, G04) | Volume A: 36 x 40 x 24 in. tall, or Volume B: 30 x 32 x 36 in. tall |
| STARTING CONFIGURATION perimeter | no separate frame perimeter limit; set by the volume |
| STARTING CONFIGURATION overhang (R02) | none beyond the FRAME PERIMETER except bumpers and minor protrusions |
| In-match height (G04) | 24 in. or 36 in. depending on the volume, measured as if on a flat floor (so climbing is allowed) |

## Bumper gap rules (R22, R23, R30, R31)

- R22: bumpers must protect all outside corners with at least 6 in. of bumper on each side of each corner. **The middle of a side may be left open**, so a gap for a GEAR or FUEL intake is legal.
- R22: a frame side shorter than 6 in. must be fully covered; round frames must be fully covered.
- R23: BUMPER ZONE is from the floor to 7 in. above it.
- R30: corner joints must be filled with pool noodle.
- R31: at least 1/2 in. at each end of each wood segment must be backed by the frame; gaps behind the wood may be no more than 1/4 in. deep or 8 in. wide.

## Extension beyond frame perimeter

- **Allowed only inside the inspected volume (R03, G04).** There is no separate extension distance: anything that reaches past the FRAME PERIMETER must still fit in the 36 x 40 x 24 in. or 30 x 32 x 36 in. box, bumpers included.
- A robot may not switch between volumes without being re-inspected.
- STARTING CONFIGURATION may not overhang the FRAME PERIMETER (R02).
- Violation: FOUL; RED CARD if strategic, for example if the expansion triggers a TOUCHPAD.

## Holding game pieces

- **Start of AUTO:** up to **10 FUEL and 1 GEAR** preloaded per robot (G01).
- **GEARS (G27):** no more than **1 GEAR** controlled at a time; herding and trapping count as control. FOUL; TECH FOUL and YELLOW CARD if strategic.
- **FUEL:** no limit on how much a robot may hold.
- **Where to shoot (G23):** FUEL may only be launched from the robot's own LAUNCHPAD. GEARS may never be launched (G24) and may only reach the PILOT by a LIFT (G26).

## Human Player

- **Scoring:** HUMAN PLAYERS do not score FUEL or GEARS directly, but the PILOTS are essential to scoring. A PILOT on the AIRSHIP raises each GEAR on the LIFT, installs it, and turns the CRANK 3 full rotations to start ROTORS 2, 3 and 4 (H14). No ROTOR points are possible without them.
- PILOTS also release the ROPES in the last 30 seconds (H11), which makes the climb possible. They may use the reserve GEAR only after AUTO (A05).
- **Feeding the robots:** HUMAN PLAYERS feed GEARS and FUEL through the Return LOADING STATION and FUEL through the Overflow LOADING STATION. The openings are 25 in. above the carpet and 7.5 in. tall.
- Feeding is allowed only in TELEOP (H08).
- FUEL scored in the BOILER returns to the HUMAN PLAYERS in bins, so it can be fed again.

## Championship (Einstein) scores

- Two Championships, 34 matches in [match-scores.md](match-scores.md): 15 round robin + 2 finals at each of Houston and St. Louis.
- **Highest alliance score:** **561** by 987 HIGHROLLERS / 2122 Team Tators / 4910 East Cobb Robotics (561 - 512, Houston sf1m4).
- **Highest match total:** 1089, the last St. Louis final (543 - 546).
- **Median alliance score:** 469.5 in Houston and 477.5 in St. Louis.
- **Houston final:** 973 Greybots / 1011 CRUSH / 2928 Viking Robotics beat 118 Robonauts / 1678 Citrus Circuits / 4188 Columbus Space Program **539 - 472** and **495 - 469**. Champions: 973, 1011, 2928, 5499.
- **St. Louis final:** 2767 Stryke Force / 254 The Cheesy Poofs / 1676 The Pascack PI-oneers beat 1986 Team Titanium / 3310 Black Hawk Robotics / 3719 STEM Whalers **494 - 478** and **546 - 543**. Champions: 2767, 254, 862, 1676.
- The two champion alliances were due to meet at the 2017 Festival of Champions; that result is not in this library.

## Top teams (Statbotics 2017 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | AUTO EPA | TELEOP EPA | ENDGAME EPA |
|---|---|---|---|---|---|
| 1 | 1986 Team Titanium | 167.1 | 43.4 | 64.7 | 59.0 |
| 2 | 254 The Cheesy Poofs | 159.7 | 34.8 | 72.7 | 52.1 |
| 3 | 2056 OP Robotics | 151.7 | 33.4 | 70.6 | 47.7 |
| 4 | 118 Robonauts | 146.5 | 31.9 | 67.3 | 47.3 |
| 5 | 987 HIGHROLLERS | 146.5 | 24.2 | 61.9 | 60.5 |

- **Top AUTO EPA:** 1986 (43.4), 2122 (34.8), 254 (34.8). **Top TELEOP EPA:** 254 (72.7), 2056 (70.6), 118 (67.3). **Top ENDGAME EPA:** 987 (60.5), 1885 (59.6), 1986 (59.0).
- **Fuel or gears:** the best shooters nearly made or passed 40 kPa alone (kPa component: 1986 49.2, 2056 47.8, 195 45.7). The best gear robots contributed about 5 to 6 GEARS per MATCH (610 5.8, 1885 5.2).
- **How they compare to alliance scores:** the top three EPAs add up to 478, close to the median Einstein score of 472. Both RP goals pay up to 120 extra points in playoffs, so qualification-based EPA is not directly comparable to an Einstein score.
- **Reaching Einstein:** 10 of the top 20 EPA teams were on an Einstein alliance.
- **RP review data (top-20):**
  - ROTOR RP (`rp_1_epa`): median 0.09, min -0.24 (125), max 0.60 (610) - rare.
  - Pressure RP (`rp_2_epa`): median 0.74, min -0.26 (1885), max 1.53 (2056) - expected from shooters, absent for gear robots.
- **Reading RP values:** they are Statbotics estimates of one robot's added contribution, not probabilities, so they can be below 0 or above 1. The RP names come from the [Statbotics source](https://github.com/avgupta456/statbotics/blob/master/backend/src/breakdown.py).

## Sources

- FIRST 2017 FIRST STEAMWORKS Game Manual (local: [`official/2017FRCGameSeasonManual.pdf`](official/2017FRCGameSeasonManual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frc2017/Manual/2017FRCGameSeasonManual.pdf)), Sections 3.4-3.12, 4.1-4.5, 7.1-7.7, 8.2, 8.5, 10.4, 10.11.
- Team updates (local: [`official/TeamUpdates-combined.pdf`](official/TeamUpdates-combined.pdf)).
- [match-scores.md](match-scores.md) (TBA events 2017cmptx and 2017cmpmo).
- Statbotics v3 [`data/statbotics_top20_2017.csv`](data/statbotics_top20_2017.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - both Einstein fields (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams with capability data.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection, safety (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2017FRCGameSeasonManual.pdf`](official/2017FRCGameSeasonManual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
