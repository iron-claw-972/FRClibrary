# 2012 Rebound Rumble - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=ShtF5-vPH1w)
- [Final 2](https://www.youtube.com/watch?v=Ln3n7L8bkxY)
- [Semifinal 1, match 1](https://www.youtube.com/watch?v=HPQ0kqwzyyA)
- [Semifinal 2, match 1](https://www.youtube.com/watch?v=RnwGnIF2-fc)

**Top 10 teams by EPA for this season:** [2056](robot-lists.md) · [987](robot-lists.md) · [67](robot-lists.md) · [1717](robot-lists.md) · [341](robot-lists.md) · [254](robot-lists.md) · [469](robot-lists.md) · [1114](robot-lists.md) · [118](robot-lists.md) · [1983](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In Rebound Rumble two three-robot alliances shoot foam basketballs into hoops 28, 61 and 98 in. high, with a 3-point bonus per basket in the 15 s Hybrid period, and finish by balancing on tipping bridges. No single shooter won: turrets (1114, 1717, 33), shooters on an arm (548, 330, 1323) and fixed towers (25, 254) all reached the top, and champion 16 used a catapult on a swerve drive. The META changed a lot during the season. A three-robot balance was worth 40 points in the playoffs but only 20 in qualification, and it went from rare in the first weeks to nearly required at the Championship, so wide frames and "stingers" (a leg that pushes the bridge level) spread fast. Champions 180, 25 and 16 mixed a wide, a long and a swerve robot. The best robot averaged 40.2 EPA against a median Einstein alliance score of 68 and a best of 104. Robots had to fit 28 x 38 in., 120 lbs and 60 in. tall at the start, with one 14 in. appendage. There is no RP data for 2012: teams were ranked by 2 points per win plus up to 2 Coopertition Points for a shared balance on the white bridge, which made cooperation worth as much as winning.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 97 top robots, with public CAD where it was found.

![2012 Rebound Rumble field](assets/field.png)

![Basketball](assets/basketball.png)

![Hoops and Fender](assets/hoops.png)

![2012 Rebound Rumble match timeline](assets/timeline.png)

_Compiled from the FIRST 2012 Rebound Rumble game manual (local copy: [`official/2012-game-manual.pdf`](official/2012-game-manual.pdf)), the [team updates](official/2012-team-updates.pdf), the [official Q&A](official/2012-q-and-a.pdf), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2012.csv`](data/statbotics_top20_2012.csv))._

## Game pieces and scoring

- **Basketball:** foam, 25 in. circumference (about 8 in. diameter), about 11.2 oz (0.70 lbs). 18 per MATCH (G01, G05, Q&A):
  - 2 preloaded in each of the 6 robots.
  - 2 on each of the 3 Bridges.
  - Basketballs that a robot does not preload go on the Coopertition Bridge.
- **Match structure (G06):** 15 s Hybrid + 120 s Teleop (135 s). The manual has no scoring delay and no named endgame. Final scores are assessed 5 s after the timer hits zero (G37).
- **Hybrid period:** this is the autonomous period.
  - Robots run without driver input, but one robot per alliance may be controlled through a Microsoft Kinect.
  - Robots may not touch the carpet on their own Alliance Station end (G16).
  - A basket counts as Hybrid only if the ball passes through the hoop before the period ends (Q&A, G39).
- **Where to score:** an alliance's Key and hoops are at the opponent's end. Baskets in the other alliance's hoops do not count for you (G38, Q&A).
- **Key field dimensions:**
  - Court: 324 x 648 in.
  - Hoop rims: bottom 28 in., two middle 61 in., top 98 in. above the carpet. Rim inner diameter is 18 in.
  - Hoop positions: bottom and top are centered; the middle hoops are 27-3/8 in. to either side.
  - Vision Target: 24 x 18 in. retro-reflective rectangle behind each hoop, with its lowest edge 2 in. above the rim.
  - Fender below the hoops: 38-3/4 in. deep, 101 in. wide, 8-1/4 in. tall at the front. Robots may not drive on it or push against its top (G10, Q&A).
  - Key: 101 in. wide, 48 in. deep. Its flat edge is 144 in. from the wall. Robots start in contact with it (G01).
  - Bridges: 48 in. wide, 88 in. long, 12 in. high when level. They tip toward either end of the Court.
  - Barriers between the Bridges: 4 in. tall, 6 in. wide.
- **Scoring (G38-G40):**

| Action | HYBRID | TELEOP |
|---|---|---|
| Basketball in the top Hoop | 6 | 3 |
| Basketball in a middle Hoop | 5 | 2 |
| Basketball in the bottom Hoop | 4 | 1 |

- **Alliance Bridge balance (G40)**, total for the alliance, assessed at the end of the MATCH:

| Robots balanced | Qualification | Elimination |
|---|---|---|
| 1 | 10 | 10 |
| 2 | 20 | 20 |
| 3 | 20 | 40 |

- **Balanced** means the Bridge is within 5° of horizontal and every robot touching it is fully supported by it (Section 2.2.5). A robot held up by another robot that is on the Bridge also counts (Q&A).
- **Playoff value:** the third robot adds 20 points in eliminations and nothing in qualification. A 40-point balance equals more than 13 top baskets in Teleop.
- **Championship values:** the manual allowed FIRST to change the Bridge points for the Championship, but the [April 17 team update](official/2012-team-updates.pdf) kept them the same.
- **Fitting three robots (our calculation):** three 28 in. sides are 84 in., just inside the 88 in. Bridge. Bumpers add about 6.5 in. per robot, for about 103.5 in. in total. Robots may hang over the edge if the Bridge fully supports their weight (Q&A).
- **Fouls (G42, G43):** a Foul gives the opponent 3 points and a Technical-Foul gives 9.
- **Protected areas (G28, G25):** touching an opponent that is in contact with its Key, Alley or Bridge is a Foul, no matter who starts the contact. Interfering with an opponent's balance is a Technical-Foul plus a Red Card, and the Bridge counts as fully balanced.
- **Ranking (Sections 5.3.3-5.3.6)**, qualification only:
  - Win = 2 Qualification Points, Tie = 1, Loss = 0.
  - **Coopertition Bridge (G41):** one robot from each alliance balanced on the white Bridge gives both alliances 2 Coopertition Points. If both are fully supported but the Bridge is not balanced, each alliance gets 1.
  - Coopertition Points add to the Qualification Score, so a loss with a full Coopertition balance ranks the same as a win without one. They are not match points.
  - Ties in the ranking are broken by total Hybrid Hoop points, then Bridge points, then Teleop Hoop points.
  - The Coopertition Bridge scores nothing in eliminations (Q&A).

## Robot limits (Section 4, R01-2, R02, R03, R28)

| Limit | Value |
|---|---|
| ROBOT weight (R03) | 120 lbs, excluding bumpers and the battery with its Anderson connector half |
| Bumper weight (R28) | 20 lbs per set |
| Horizontal size, without bumpers (R02) | 28 x 38 in. |
| Frame perimeter | 132 in. at most for a rectangle (from the 28 x 38 in. footprint) |
| Height at the start of the MATCH (R02, G01) | 60 in. |
| Overhang at the start (G01) | none; all appendages inside the Frame Perimeter |
| In-match height (G20) | 60 in. while touching the carpet or Key on the robot's own Alliance Station end; 84 in. elsewhere |
| In-match extension (R02, G21) | one appendage, up to 14 in. beyond one edge of the Frame Perimeter |

- Height is measured from the robot's own base, so standing on a Bridge does not use up height (Q&A).
- The top rim (98 in.) is above the 84 in. height limit, so the top Hoop needs a shot.

## Bumper gap rules (R27-R33)

- R27: bumpers are required at every exterior corner, with at least 8 in. of bumper on each side of the corner. **The rest of a side may be left open**, as Figures 4-1 and 4-3 show, so a gap for a ball intake is legal.
- **Largest opening (our calculation):** 12 in. on a 28 in. side or 22 in. on a 38 in. side. The 8 in. must be plywood-backed and does not include overlap from the adjacent bumper (Q&A).
- A U-shaped frame opening is allowed if the corners still carry the required bumpers (Figure 4-3, Q&A).
- R01-2, R29: the Bumper Zone is 2 to 10 in. above the floor.
- R28: bumpers use 3/4 in. plywood, 5 in. tall, with two stacked 2-1/2 in. pool noodles. The noodle may extend up to 2-1/2 in. past the plywood end, and that part may be beveled to guide balls (Q&A).
- R31: corner joints must be filled with pool noodle.
- R33: each bumper end must be attached to the frame. Gaps behind the plywood may be no more than 1/4 in., and no section longer than 8 in. may be unsupported.

## Extension beyond frame perimeter

- **Allowed, but limited:** one appendage at a time, up to 14 in. beyond a single edge of the Frame Perimeter (R02, G21).
- A robot may carry several extending devices, but only one may be out at a time.
- Everything outside the Frame Perimeter must be one connected piece. Very brief breaks while extending or retracting are not penalized.
- There is no height limit on the appendage itself, only the 60 or 84 in. robot height (Q&A).
- Appendages can handle balls or push a Bridge down, but robots may not grab, grasp, grapple or attach to a Bridge or any other Arena structure (G10).
- At the start all appendages must be inside the Frame Perimeter (G01).
- Violation: Foul; Technical-Foul if continuous or repeated.

## Holding game pieces

- **Start of Hybrid:** each robot may be preloaded with up to **2 Basketballs**, fully supported by the robot (G01, Q&A).
- **At any time (G22):** no more than **3 Basketballs** actively controlled. Foul per extra ball.
- Carrying, herding and trapping balls count as control. Bulldozing and deflecting do not.
- A ball stuck in the robot counts, so the manual advises a design that cannot hold a fourth ball.
- **Launching:** no rule limits where robots may shoot from. Balls may also be shot over the Barrier to the other end (Q&A).
- Balls may not be used to help or block the balancing of a Bridge (G14).

## Human Player

- **Scoring:** possible but unlikely. The Inbounder may throw Basketballs over the Inbound Station in the final 30 s (G32), and the Q&A confirms that any ball through a rim scores. The alliance's own hoops are at the far end of the 648 in. Court, so the throw is mainly a way to send balls down the field (our reading).
- **Feeding the robots:** during Teleop, Inbounders pass balls through the Inbound Slot at any time (G32). The slot is 13 in. tall and about 51 in. wide, with its lower edge 37 in. above the floor. Dropping a ball straight into a waiting robot is not prohibited (Q&A).
- **Where the balls come from:** balls scored in the hoops above the Alliance Station drop into its Corral. Those are the opponent's hoops, so each opponent basket gives your Inbounders a ball.
- Each Inbounder may hold 2 balls and must clear the Corral immediately (G31).
- Players may not touch Basketballs during Hybrid (G18).

## Championship (Einstein) scores

- One Championship, 6 Einstein matches in [match-scores.md](match-scores.md): 4 semifinals + 2 finals. All three series ended 2 - 0.
- **Highest alliance score:** **104** by 233 The Pink Team / 207 METALCRAFTERS / 987 HIGHROLLERS (104 - 56, sf2m1).
- **Highest match total:** 160, in the same match.
- **Median alliance score:** 68. The median winning score was 83, and the lowest score was 34.
- **Final:** 180 S.P.A.M. / 25 Raider Robotix / 16 Bomb Squad (Galileo) beat 233 The Pink Team / 987 HIGHROLLERS / 207 METALCRAFTERS (Curie) **89 - 45** and **73 - 65**. Champions: 180 (captain), 25, 16.
- **Read these scores with care:** the [Einstein Investigation Report](official/2012-einstein-report.pdf) found that robots stopped responding to their drivers in every Einstein match.
  - 8 of the 12 teams were affected: 25, 118, 180, 233, 987, 1114, 2056 and 4334.
  - 118 stopped 4 or 5 s into Hybrid and stayed stopped in all of its matches. 2056 lost the final 90 s of semifinal 2-2.
  - The first match of each semifinal was replayed, so the report counts 8 matches. The match list here has one score for each.
  - Causes differed by team. They included failed client authentication on the field's wireless network, robot code, wiring and power. The report also states that there was an intentional act of interference during the Einstein matches.
  - The scores therefore understate what some of these alliances could do (our reading), and they do not split baskets from Bridge points.

## Top teams (Statbotics 2012 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 2056 OP Robotics | 40.2 | 58-10-1 |
| 2 | 987 HIGHROLLERS | 38.8 | 48-3-0 |
| 3 | 67 The HOT Team | 37.0 | 77-12-0 |
| 4 | 1717 D'Penguineers | 36.9 | 39-5-1 |
| 5 | 341 Miss Daisy | 36.3 | 76-8-1 |

- **Data limits:** Statbotics has only a total EPA for 2012, with no split by period and no RP data.
- **How they compare to alliance scores:** the best EPA (40.2) is about 59% of the median Einstein alliance score. The top three sum to 116, above the 104 record on Einstein. The top-20 median is 31.2.
- **Champions:** 25 (30.0) and 180 (29.4) ranked 13th and 15th, and 16 was outside the top 20. The title did not need a top-10 robot.
- **Strongest pair:** 2056 (40.2) and 1114 (33.6) scored 56 and 61 in their semifinal, but both had robot failures in both matches.
- **Reaching Einstein:** 7 of the top 20 EPA teams played on the Einstein Field: 2056, 987, 1114, 118, 25, 548 and 180.

## Sources

- FIRST 2012 Rebound Rumble Game Manual (local: [`official/2012-game-manual.pdf`](official/2012-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2012/2012-game-manual.pdf)), Sections 1.6, 2.2, 3.1-3.3, 4.1, 5.3, 5.4.
- Team Updates (local: [`official/2012-team-updates.pdf`](official/2012-team-updates.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2012/2012-team-updates.pdf)).
- Official Q&A (local: [`official/2012-q-and-a.pdf`](official/2012-q-and-a.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2012/2012-q-and-a.pdf)).
- Einstein Investigation Report (local: [`official/2012-einstein-report.pdf`](official/2012-einstein-report.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2012/2012-einstein-report.pdf)).
- [match-scores.md](match-scores.md) (TBA event 2012cmp).
- Statbotics v3 [`data/statbotics_top20_2012.csv`](data/statbotics_top20_2012.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - the four division alliance tables (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection, Einstein report (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2012-game-manual.pdf`](official/2012-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
