# 2005 Triple Play - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=3fIsIN2fSvw)
- [Final 2](https://www.youtube.com/watch?v=CP6tf4OUvIc)
- [Semifinal 2, match 2](https://www.youtube.com/watch?v=7OtrRgpLatM)
- [Semifinal 2, match 3](https://www.youtube.com/watch?v=uIrtCeoUJVE)

**Top 10 teams by EPA for this season:** [74](robot-lists.md) · [233](robot-lists.md) · [254](robot-lists.md) · [56](robot-lists.md) · [330](robot-lists.md) · [68](robot-lists.md) · [118](robot-lists.md) · [852](robot-lists.md) · [980](robot-lists.md) · [245](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In Triple Play two three-robot alliances place 8.5 lbs pyramid-shaped TETRAS in and on nine GOALS, score 10 points for each ROW of three GOALS they OWN (as in tic-tac-toe), and score 10 more if all three robots finish in their END ZONE. The best robots used a quick, simple jointed arm and a light gripper: champion 330 had a single joint, an arm made of PVC pipe and a gripper with no moving parts, champion 67 used a four-bar linkage arm and a simple claw, and finalist 254 had a three-joint arm. Elevators were the other common choice (finalist 56, 217, 111), and a few robots carried several TETRAS at once, such as 71 with six. No big change in mechanisms is known during the season. The best robot averaged 28.8 EPA against a median Einstein alliance score of 60.5 and a best of 79, and four of the seven Einstein matches were decided by 7 points or less, which is less than one ROW. Robots started inside 28 x 38 x 60 in. and had to set a 30 in. TETRA over GOALS 63 in. and 84 in. tall. There is no RP data for 2005: Statbotics has none before 2016, and the way the season ranked teams is not in the local documents.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 101 top robots, with public CAD where it was found.

![2005 Triple Play field](assets/field.png)

![2005 Triple Play field, top view](assets/field-plan.png)

![TETRA](assets/tetra.png)

![VISION TETRA](assets/vision-tetra.png)

![2005 Triple Play match timeline](assets/timeline.png)

_Compiled from two sections of the FIRST 2005 manual, The Game rev C (local copy: [`official/2005-game-manual.pdf`](official/2005-game-manual.pdf)) and The Arena rev B ([`official/2005-arena.pdf`](official/2005-arena.pdf)), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2005.csv`](data/statbotics_top20_2005.csv)). The robot and tournament sections of the manual are not in the library, so some limits below are marked "not in the local documents"._

## Game pieces and scoring

- **TETRA:** a tetrahedron of 30 in. PVC pipes, about 1.6 in. outside diameter, about 28 in. tall and 8.5 lbs. There are 40 per alliance, colored red or blue.
- **VISION TETRA:** the same shape with an 8 in. tall green band on three sides, about 12.5 lbs. There are 2 per alliance, placed at randomly drawn spots from a set of 8 after the robots are set (G05).
- **Hanging TETRAS (G09):** one hangs inside each of the 4 corner GOALS. It enters play only if a robot knocks it down in AUTO; otherwise it is removed.
- **Match structure:** 15 s AUTO + 120 s TELEOP (2:15). There may be a very short pause between them while bonus TETRAS are awarded. No separate endgame period is defined.
- **Key field sizes:**
  - Playing field: 648 x 324 in., with a guardrail 20 in. high.
  - Eight outer GOALS: tetrahedral pipe frames with 72 in. edges, top about 63 in. above the floor.
  - CENTER GOAL: 48 in. edges on a 43 in. base, top 84 in. above the floor.
  - END ZONE: from the alliance wall to a tape line about 72 in. away.
  - LOADING ZONES: triangles with 36 in. sides at the guardrail. The field figure shows 4 per alliance, 2 "automated" on one side and 2 "manual" on the other.
- **Scoring (C01-C03):** everything is counted at the end of the match, so there are no separate AUTO points.

| Action | AUTO | TELEOP (counted at the end of the match) |
|---|---|---|
| TETRA CONTAINED in a GOAL | - | 1 |
| TETRA STACKED on a GOAL | - | 3 |
| ROW of three GOALS OWNED by the alliance (8 possible) | - | 10 |
| All three robots in their END ZONE | - | 10 |
| VISION TETRA STACKED on a side GOAL | 1 bonus TETRA on the nearest corner GOAL in the END ZONE | 3, as a normal TETRA |
| VISION TETRA STACKED on the CENTER GOAL | 2 bonus TETRAS, one on each corner GOAL in the END ZONE | 3, as a normal TETRA |

- **OWNING a GOAL:** the last TETRA STACKED on top sets the owner. With none STACKED, the highest CONTAINED TETRA decides, then the majority.
- **What counts as STACKED:** all four corners must sit within 6 in. of the GOAL or TETRA below, and no robot of the same alliance may touch it. SIDE-STACKED TETRAS (tipped to a different orientation) do not count (Team Update 21).
- **Endgame value:** the END ZONE bonus is worth as much as one ROW, or a little more than three STACKED TETRAS. It needs all three robots; two earn nothing.
- **Penalties are large for this score scale:** most are 10 points. Interfering with an opponent that is loading costs 30 points (G15).
- **Ranking points:** not in the local documents. The two manual sections do not say how teams were ranked.

## Robot limits (G01, G04)

| Limit | Value |
|---|---|
| ROBOT weight | not in the local documents |
| Bumper weight | not in the local documents |
| Starting size (G01) | 28 x 38 x 60 in. tall; mechanisms holding a preloaded TETRA must also fit (G04) |
| Starting perimeter | 132 in. at most (calculated from 28 x 38 in.) |
| In-match extension | no numeric limit in the local documents |
| In-match height | no numeric limit in the local documents |

- **Starting position (G02):** in front of the alliance wall, with no part of the robot inside the volume of a GOAL.
- **Release without power (4.3.4):** TETRAS must be removable from the gripper after the match without turning the robot on.

## Bumper gap rules

- Not in the local documents. The word "bumper" does not appear in the game or arena sections, so whether bumpers were optional, and any gap rule, cannot be confirmed here.
- **Contact to design for (G25):** pushing low, blocking, and using an arm to stop an opponent from placing a TETRA are normal play. Pushing high to tip a robot and ramming at high speed are not allowed.

## Extension beyond frame perimeter

- **Allowed after the start.** The size limit in G01 applies only at the beginning of the match. No numeric limit for later is given in the local documents.
- **GOALS (G20):** robots may push on them but may not grab, lift or tip them, or reach under the part that rests on the carpet. A tipped GOAL is OWNED by the opponent for the rest of the match.
- **LOADING ZONES (G12):** long arms, tethers or tapes that keep touching a LOADING ZONE while the robot drives elsewhere are not allowed.
- **Reach needed (interpretation):** a TETRA goes on point-up, with its open base passing over the top of the GOAL. The base must therefore clear 63 in. on the outer GOALS and 84 in. on the CENTER GOAL, and more on top of a stack.

## Holding game pieces

- **Start of AUTO (G04):** only **1 TETRA per alliance** may be preloaded, on one robot, fully supported by it. The holding mechanism must fit the starting size.
- **Loading (G17):** **1 TETRA per visit** to a LOADING ZONE. The robot must leave and re-enter before it takes another. Penalty: 10 points.
- **Carrying:** no limit on how many TETRAS a robot may hold is given in the local documents.
- **Automated LOADING ZONE (G14):** the robot takes a TETRA from the loading station itself, at any time including AUTO (G11). Touching it before entering the zone costs 10 points and the TETRA does not score.
- **Placing (G23):** TETRAS may be dropped straight down onto a GOAL but never thrown. Throwing means disqualification.
- **Removing (G18):** robots may remove CONTAINED TETRAS. Removing an opponent's STACKED TETRA gives the opponent its 3 points and the GOAL for the rest of the match.

## Human Player

- **Scoring:** no. HUMAN PLAYERS do not score points themselves, and they may not throw TETRAS (G23). Robots do all the scoring, apart from bonus TETRAS placed by field attendants.
- **Feeding the robots (G13):** each HUMAN PLAYER may hand-load a TETRA onto their own team's robot in a manual LOADING ZONE, only after AUTO.
- **Loading sequence:** the robot runs only while its HUMAN PLAYER stands on a pressure pad (G08), so loading takes these steps:
  - The robot enters the LOADING ZONE, and the HUMAN PLAYER steps off the pad, which disables it.
  - The HUMAN PLAYER places the TETRA on or in the robot, standing fully in the 48 in. square loading box (G27) and without touching the robot (S07).
  - The HUMAN PLAYER returns to the pad, and the robot runs again.
- **Design effect (interpretation):** the gripper must accept and hold an 8.5 lbs TETRA while the robot is disabled, across a 20 in. guardrail. A fast pickup from the automated side avoids this dead time.
- **Penalties:** 10 points for loading a robot outside the zone or setting a TETRA on the carpet inside the field (G13), and 30 points for leaving the pad during AUTO (G29).

## Championship (Einstein) scores

- One Championship, 7 Einstein matches in [match-scores.md](match-scores.md): 5 semifinals + 2 finals. Division playoff scores are not listed there.
- **Highest alliance score:** **79** by 245 Adambots / 217 ThunderChickens / 766 M-A Bears (79 - 36, sf2m1). They still lost that semifinal 2 - 1.
- **Highest match total:** 137, sf2m3 (62 - 75).
- **Median alliance score:** 60.5. The median winning score was 68, and the lowest alliance score was 36.
- **Close matches:** four of the seven were won by 7 points or less (2, 3, 3 and 7). The largest margin was 43.
- **Final:** 330 The Beach Bots / 67 The HOT Team / 503 Frog Force beat 56 R.O.B.B.E. / 254 The Cheesy Poofs / 64 Gila Monsters **57 - 55** and **73 - 56**. Champions: 330 (captain), 67, 503, from the Newton Division.

## Top teams (Statbotics 2005 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 74 Team CHAOS | 28.8 | 24-13-0 |
| 2 | 233 The Pink Team | 27.5 | 34-9-0 |
| 3 | 254 The Cheesy Poofs | 26.1 | 29-7-0 |
| 4 | 56 R.O.B.B.E. | 25.5 | 42-9-0 |
| 5 | 330 The Beach Bots | 25.3 | 14-1-1 |

- Statbotics has only a total EPA for 2005, with no split by match phase.
- **How they compare to alliance scores:** the top three EPAs sum to 82.4, just above the best Einstein score of 79. The top-20 median of 22.8 is a little over a third of the median Einstein alliance score.
- **Close at the top:** first and twentieth are only 7.9 points apart (28.8 to 20.9), less than one ROW.
- **Reaching Einstein:** 6 of the top 20 EPA teams were on an Einstein alliance: 254, 56, 330, 245, 67 and 33. The top two, 74 and 233, both lost in their division semifinals.

## Sources

- FIRST 2005 manual, Section 4 The Game rev C (local: [`official/2005-game-manual.pdf`](official/2005-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2005-game-manual.pdf)), Sections 4.1-4.3. It includes rule changes up to Team Update 21.
- FIRST 2005 manual, Section 3 The Arena rev B (local: [`official/2005-arena.pdf`](official/2005-arena.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2005-arena.pdf)), Sections 3.1-3.4.
- Robot Power Distribution Diagram (local: [`official/2005_ROBOT_POWER_DISTRIBUTION.pdf`](official/2005_ROBOT_POWER_DISTRIBUTION.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2006/2005_ROBOT_POWER_DISTRIBUTION.pdf)). Checked for robot limits; it shows wiring only.
- [match-scores.md](match-scores.md) (TBA event 2005cmp).
- Statbotics v3 [`data/statbotics_top20_2005.csv`](data/statbotics_top20_2005.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - the four division alliance tables (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - game and arena sections, power diagram, game animation (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2005-game-manual.pdf`](official/2005-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
