# 2022 RAPID REACT - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=EgPMnpp-PnQ)
- [Final 2](https://www.youtube.com/watch?v=dZ3mmfZ-oPM)
- [Final tiebreaker](https://www.youtube.com/watch?v=b56UKoQq8fg)
- [Round robin match 15 (not a final)](https://www.youtube.com/watch?v=1tNQC-mwDyk)

**Top 10 teams by EPA for this season:** [1678](robot-lists.md) · [1323](robot-lists.md) · [1690](robot-lists.md) · [254](robot-lists.md) · [27](robot-lists.md) · [67](robot-lists.md) · [2056](robot-lists.md) · [1577](robot-lists.md) · [1771](robot-lists.md) · [624](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In RAPID REACT, two three-robot alliances collect 9.5 in. balls (CARGO) of their own color, shoot them into a two-level HUB at the center of the field, and climb a set of four RUNGS in their HANGAR at the end. The winning robot picked CARGO up over its bumper, held two, shot into the UPPER HUB and climbed to the TRAVERSAL RUNG. Aiming was the main design choice: champion captain 1619 and also 1678 and 2910 turned the whole robot, while champion 254, 1690 and finalist 4414 used a turret. Most climbers were telescoping arms with a second set of hooks (1678, 6328), while 1619 and 67 used a rotating windmill and 254 and 1690 pushed off the truss to skip a bar. The META changed moderately. Robot shapes stayed the same, but TELEOP CARGO points per alliance more than doubled from early March to the Championship, and traversal climbs went from about 41% to 52% of robot appearances. The best robot averaged 69 EPA (16.2 AUTO + 40.6 TELEOP + 12.2 endgame), and the median Einstein alliance score was 135.5. The CARGO BONUS RP was expected from top teams (median 0.82) while the HANGAR BONUS RP varied (median 0.52). Robots were limited to 125 lb, a 52 in. height (66 in. in the HANGAR ZONE) and a 16 in. extension.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 36 top robots, with public CAD where it was found.

![2022 RAPID REACT field](assets/field.png)

![CARGO](assets/cargo.png)

![2022 RAPID REACT match timeline](assets/timeline.png)

_Compiled from the FIRST 2022 RAPID REACT game manual (local copy: [`official/2022FRCGameManual.pdf`](official/2022FRCGameManual.pdf)), the [team updates](official/TeamUpdates-combined.pdf) up to the last one (Update 21), the [official Q&A](official/FRC2022RapidReact-QandAExport.pdf), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2022.csv`](data/statbotics_top20_2022.csv))._

## Game pieces and scoring

- **CARGO:** oversized tennis ball with a fuzz surface, 9.5 in. diameter, 9.5 oz (0.59 lbs), inflated to 3.5 psi. 22 per MATCH, 11 red and 11 blue. Each alliance's 11 start as:
  - 3 for preloading, 1 per robot. Any not preloaded wait on the field by the opponent's ALLIANCE WALL.
  - 6 on the floor in a ring around the HUB, 153 in. from its center.
  - 1 on the floor in front of the TERMINAL nearest its own ALLIANCE AREA.
  - 1 inside that TERMINAL, for the HUMAN PLAYER.
- **Ownership by color:** each alliance scores its own color. Robots may still pick up, hold and shoot opponent CARGO (Q&A 53), with limits (see Holding game pieces).
- **CARGO comes back:** an agitator returns CARGO to the field about 7 s after it drops in the UPPER HUB and about 5 s after the LOWER HUB.
- **Match structure:** 15 s AUTO + 135 s TELEOP (2:15). CARGO still counts for up to 5 s after AUTO and 10 s after TELEOP. HANGAR points are judged when robots come to rest, at most 5 s after the end. The manual does not define an endgame period, but contact protection in the HANGAR ZONE starts at 30 s left.
- **Key field heights and openings:**
  - UPPER HUB: opening 104 in. above the carpet, 48 in. diameter.
  - LOWER HUB: opening 41 in. above the carpet, 60.125 in. diameter.
  - Fender at the base of the HUB: 22.5 in. tall, 46.125 in. wide. Its face is 3.875 in. from the LOWER HUB opening.
  - UPPER EXITS, where CARGO leaves the UPPER HUB: 66.375 in. above the carpet at the bottom.
  - Vision target ring on the UPPER HUB: tape strips 2 in. tall, bottom edge at 101.625 in.
- **RUNGS:** steel pipe, 1.66 in. outer diameter, 84 in. wide:

| RUNG | Height to top of RUNG | Horizontal spacing (center to center) |
|---|---|---|
| LOW | 48.75 in. | - |
| MID | 60.25 in. | 42 in. from LOW |
| HIGH | 75.625 in. | 24 in. from MID |
| TRAVERSAL | 91 in. | 24 in. from HIGH, 39 in. from the ALLIANCE WALL |

- The LOW RUNG height is from the field carpet. The others are from the HANGAR floor covering, which is about 0.375 in. higher.
- **Scoring (Table 6-1):**

| Action | AUTO | TELEOP |
|---|---|---|
| TAXI (bumpers completely leave the starting TARMAC, per robot) | 2 | - |
| CARGO in the LOWER HUB | 2 | 1 |
| CARGO in the UPPER HUB | 4 | 2 |
| LOW RUNG (per robot) | - | 4 |
| MID RUNG (per robot) | - | 6 |
| HIGH RUNG (per robot) | - | 10 |
| TRAVERSAL RUNG (per robot) | - | 15 |

- **HANGAR rule:** each robot scores one RUNG only, the lowest one it touches. It must be off the floor at the end.
- **Fouls:** FOUL = 4 points and TECH FOUL = 8 points to the opponent.
- **Ranking points** (up to 4 per qualification MATCH, none in playoffs):
  - **CARGO BONUS** - 20 or more CARGO of the alliance's color in the HUB, either level. A **QUINTET** (5 or more in AUTO) lowers this to 18.
  - **HANGAR BONUS** - at least 16 HANGAR points, so one TRAVERSAL climb (15) is not enough. HIGH + MID or TRAVERSAL + LOW does it.
  - Win = 2 RP, Tie = 1 RP.
  - The thresholds are the same at all events. No team update changed them.

## Robot limits (Section 9, R102-R105, R407, G106)

| Limit | Value |
|---|---|
| ROBOT weight (R103) | 125 lbs, excluding bumpers and the battery with its Anderson connector half |
| Bumper weight (R407) | 15 lbs per set |
| STARTING CONFIGURATION perimeter (R104) | 120 in. at most; no separate length or width limit |
| STARTING CONFIGURATION height (R104) | 52 in. |
| STARTING CONFIGURATION overhang (R102) | none beyond the FRAME PERIMETER except bumpers and minor protrusions |
| In-match extension (R105, G107) | 16 in. beyond the FRAME PERIMETER |
| In-match height (G106) | 52 in.; 66 in. while any part of the bumpers is in its own HANGAR ZONE |

- Height is measured as if the robot stood on a flat floor, so it limits the robot's own size and not how high it hangs.
- **What this means for climbing (interpretation):** a level robot at 66 in. can reach over the LOW and MID RUNGS from the floor, but not the HIGH (75.625 in.) or TRAVERSAL (91 in.). Those need a climb from RUNG to RUNG, or a tilted robot. No rule forbids going straight to a high RUNG (Q&A 14), but FIRST left the legality of tilting to the event's Head REFEREE (Q&A 7).
- G108: bumpers may not stay above the HIGH RUNG for more than about 3 s, or the robot loses its HANGAR points.

## Bumper gap rules (R401, R402, R408-R410)

- R401: bumpers must protect all outside corners with at least 6 in. of bumper on each side of each corner, reaching within 1/4 in. of the corner. **The middle of a side may be left open**, so a gap for a CARGO intake is legal.
- R401: a frame side shorter than 12 in. must be fully covered; round frames must be fully covered.
- **Gap size (calculated):** a side can be open for its length minus 12 in. A 28 in. side allows a 16 in. gap, wider than one 9.5 in. CARGO but not two side by side.
- R402: BUMPER ZONE is from the floor to 7.5 in. above it.
- R408, R409: hard bumper parts may stick out no more than 1 in. past the frame at corners, and corner joints must be filled with pool noodle.
- R410: at least 1/2 in. at each end of each wood segment must be backed by the frame; gaps behind the wood may be no more than 1/4 in. deep or 8 in. wide.
- G205: a robot with a bumper gap accepts the risk of contact damage inside that gap.

## Extension beyond frame perimeter

- **Allowed up to 16 in.** beyond the FRAME PERIMETER (R105, G107), anywhere on the field. There is no exception for the HANGAR.
- **Any number of sides at once:** a robot may extend 16 in. on every side at the same time (Q&A 42). This allowed over-the-bumper intakes together with climber arms.
- **Height cap:** 52 in., or 66 in. in the HANGAR ZONE (G106).
- STARTING CONFIGURATION may not overhang the FRAME PERIMETER (R102).
- Robots may never cross the PURPLE PLANE inside the TERMINAL (G109), or they are DISABLED.
- Violation of G106 or G107: FOUL; TECH FOUL if it blocks a shot, scores CARGO, or makes first contact with CARGO leaving an UPPER EXIT. If it helps the climb, the robot loses its HANGAR points.

## Holding game pieces

- **Start of AUTO:** each robot may be preloaded with **1 CARGO** of its own color (Section 6.1.1, H309).
- **At any time (G403):** no more than **2 CARGO** controlled at a time for more than about 3 s, counting both colors. FOUL per extra CARGO. YELLOW CARD if egregious, for example 5 at once.
- **Opponent CARGO:**
  - G404: a robot may not restrict access to more than 3 opponent CARGO, except in the last 30 s.
  - G401: a robot may not eject opponent CARGO from the field, except through the TERMINAL.
- **No catching (G405):** a robot may not repeatedly catch CARGO straight out of an UPPER EXIT. It must touch something else first.
- **AUTO (G210):** a robot across the CENTER LINE may not touch opponents or CARGO still in its starting place. TECH FOUL.
- **Protected spots:** opponents may not contact a robot whose bumpers touch its own LAUNCH PAD (G207), on the two HANGAR legs nearest the HUB. Contact with a robot on its MID, HIGH or TRAVERSAL RUNG, or in its HANGAR ZONE in the last 30 s, gives that robot 15 TRAVERSAL points (G208).

## Human Player

- **Scoring:** yes, but only in AUTO. HUMAN PLAYERS in the TERMINAL AREAS may throw their alliance's CARGO into the HUB for the normal AUTO points: 4 in the UPPER HUB, 2 in the LOWER HUB (Section 6.2, H404).
- Each alliance starts with 1 CARGO in its near TERMINAL for this throw. A made shot also counts toward the QUINTET and the CARGO BONUS.
- In TELEOP they may not throw over the TERMINAL. CARGO may enter only through the GUARD (H504, Q&A 74).
- **Feeding the robots:** in TELEOP, HUMAN PLAYERS push CARGO through the GUARD, a slot 9.75 in. tall and 50 in. above the carpet. It rolls down the CHUTE, whose field-side edge is 43 in. above the carpet. They may also feed their own robots during AUTO (H403).
- **Robots can return CARGO:** each TERMINAL has 5 floor openings, 17.25 in. wide and 12 in. tall, behind a 2.75 in. tall ramp.
- HUMAN PLAYERS may handle only their own alliance's CARGO (H505) and may not feed opponent robots (H506).

## Championship (Einstein) scores

- One Championship in Houston, 18 matches in [match-scores.md](match-scores.md): 15 round robin between the 6 division champions + 3 finals.
- **Highest alliance score:** **166** by 4099 The Falcons / 1577 Steampunk / 4414 HighTide (166 - 123, sf1m12).
- **Second highest:** 164 by 1619 Up-A-Creek Robotics / 6672 Fusion Corps / 254 The Cheesy Poofs (164 - 122, sf1m2).
- **Highest match total:** 292, sf1m6 (150 - 142).
- **Median alliance score:** 135.5, with a low of 96. The median winning score was 142.
- **Final:** 1619 Up-A-Creek Robotics / 254 The Cheesy Poofs / 3175 Knight Vision beat 1577 Steampunk / 4414 HighTide / 2539 Krypton Cougars two matches to one: **127 - 126**, 133 - 154, **142 - 108**.
- **Champions:** 1619 (captain), 254, 3175, 6672. They went 3 - 2 in the round robin, while the finalists went 4 - 1.

## Top teams (Statbotics 2022 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | AUTO EPA | TELEOP EPA | ENDGAME EPA |
|---|---|---|---|---|---|
| 1 | 1678 Citrus Circuits | 69.1 | 16.2 | 40.6 | 12.2 |
| 2 | 1323 MadTown Robotics | 65.3 | 15.4 | 37.1 | 12.8 |
| 3 | 1690 Orbit | 65.0 | 17.2 | 39.2 | 8.5 |
| 4 | 254 The Cheesy Poofs | 64.9 | 14.3 | 35.2 | 15.3 |
| 5 | 27 Team RUSH | 62.1 | 13.9 | 34.7 | 13.4 |

- **Top AUTO EPA:** 1690 (17.2), 2056 (17.0), 1678 (16.2). **Top TELEOP EPA:** 1678 (40.6), 1690 (39.2), 1323 (37.1). **Top ENDGAME EPA:** 254 (15.3), 67 (13.9), 27 (13.4).
- **UPPER HUB only:** 1678 is credited with about 3.5 UPPER HUB CARGO in AUTO and 20.4 in TELEOP per match. The LOWER HUB components of all 20 teams are about zero or negative.
- **Climbing:** endgame EPA in the top 20 ran from 5.4 (1771) to 15.3 (254), median 9.7. So the average top team was worth about one HIGH RUNG climb, and 254 about one TRAVERSAL.
- **How they compare to alliance scores:** the top three sum to 199, above the 166 record. Alliances share 11 CARGO of their color, so three top shooters cannot all score at their own rate (interpretation).
- **Reaching Einstein:** 8 of the top 20 EPA teams were on an Einstein alliance. The champion captain, 1619, was not in the top 20.
- **RP review data (top-20):**
  - CARGO BONUS (`rp_1_epa`): median 0.82, min 0.60 (971), max 1.00 (1771) - expected from top teams.
  - HANGAR BONUS (`rp_2_epa`): median 0.52, min 0.23 (1771), max 0.70 (1678) - varied, since it needs climbs from at least two robots. 1771 led the first RP and was last in the second.
- **Reading RP values:** they are Statbotics estimates of one robot's added contribution, not probabilities, so they can be below 0 or above 1. The RP names come from the [Statbotics source](https://github.com/avgupta456/statbotics/blob/master/backend/src/breakdown.py).

## Sources

- FIRST 2022 RAPID REACT Game Manual (local: [`official/2022FRCGameManual.pdf`](official/2022FRCGameManual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frc2022/Manual/2022FRCGameManual.pdf)), Sections 5.1-5.9, 6.1-6.5, 7.1-7.4, 8.3-8.5, 9.1, 9.4, 11.6.3, 11.9.
- FIRST 2022 Team Updates 01-21 (local: [`official/TeamUpdates-combined.pdf`](official/TeamUpdates-combined.pdf); [web copy](https://firstfrc.blob.core.windows.net/frc2022/Manual/TeamUpdates/TeamUpdates-combined.pdf)).
- FIRST 2022 Q&A, Q7, Q14, Q42, Q53, Q74 (local: [`official/FRC2022RapidReact-QandAExport.pdf`](official/FRC2022RapidReact-QandAExport.pdf); [web copy](https://firstfrc.blob.core.windows.net/frc2022/FRC2022RapidReact-QandAExport.pdf)).
- [match-scores.md](match-scores.md) (TBA event 2022cmptx).
- Statbotics v3 [`data/statbotics_top20_2022.csv`](data/statbotics_top20_2022.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - the Einstein field (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams with capability data.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection, safety (local copies + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2022FRCGameManual.pdf`](official/2022FRCGameManual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
