# 2014 AERIAL ASSIST - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=J9K9KIYQAQg)
- [Final 2](https://www.youtube.com/watch?v=rA0mE6HIMSc)
- [Final 3](https://www.youtube.com/watch?v=dzvnSapnzBA)
- [Semifinal 2, match 2](https://www.youtube.com/watch?v=xWPjs8zn9FI)

**Top 10 teams by EPA for this season:** [254](robot-lists.md) · [2056](robot-lists.md) · [27](robot-lists.md) · [469](robot-lists.md) · [2485](robot-lists.md) · [1625](robot-lists.md) · [1718](robot-lists.md) · [359](robot-lists.md) · [1114](robot-lists.md) · [148](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In AERIAL ASSIST two three-robot alliances each work a single 24 in. BALL down the field in TELEOP, passing it between robots for ASSISTS, throwing it over the TRUSS, CATCHING it and scoring it in a HIGH or LOW GOAL, so one perfect CYCLE is worth 60 points and 30 of those come from teamwork. Most top robots threw the BALL with a catapult (16 of the 19 launchers that could be identified) and picked it up with a roller arm that drops outside the BUMPERS. The champion and best robot, 254, was different: it had a wheeled launcher, a roller arm at each end and a three-BALL AUTO. The designs did not change much during the season, but passing got much faster, and the average playoff score of the top robots' alliances rose from 131 to 219. The best robot averaged 119.8 EPA, the median Einstein alliance score was 238 and the best was 361, and with a FOUL worth 20 points and a TECHNICAL FOUL worth 50, clean play mattered as much as an extra CYCLE. The robot must fit within 120 lbs, a 112 in. FRAME PERIMETER, a 60 in. height and a 20 in. extension. There is no RP data for 2014; teams were ranked by Qualification Score (2 per win, 1 per tie), then by total ASSIST points.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 29 top robots, with public CAD where it was found.

![2014 AERIAL ASSIST field](assets/field.png)

![AERIAL ASSIST BALLS, red and blue](assets/ball.png)

![2014 AERIAL ASSIST match timeline](assets/timeline.png)

_Compiled from the FIRST 2014 AERIAL ASSIST game manual (local copy: [`official/2014-game-manual.pdf`](official/2014-game-manual.pdf), final version including the team updates), the [team updates](official/2014-team-updates.pdf), the [Q&A](official/2014-q-and-a.pdf), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2014.csv`](data/statbotics_top20_2014.csv))._

## Game pieces and scoring

- **BALL:** exercise ball about 24 in. in diameter with a red or blue nylon cover (2.2.9). Weight is not given in the manual. The Q&A gives no diameter tolerance and tells teams to design for variation.
- **BALLS in play:** up to 3 per alliance at the start (one per robot). After the last starting BALL is SCORED, each alliance has **only 1 BALL** at a time (3.1.2).
- **Match structure:** 150 s = 10 s AUTO + 140 s TELEOP (3.1.1). There is no endgame period and no endgame task. Final scores are read 5 s after the timer reaches zero, or when everything stops moving.
- **Key field dimensions (2.2):**
  - FIELD: 296 x 648 in., split into three equal ZONES (red, white, blue).
  - HIGH GOALS: two per alliance, each 138 in. wide x 37 in. tall, bottom edge 82.75 in. above the carpet, above the opponent's ALLIANCE WALL.
  - LOW GOALS: two per alliance, in the corners. Side openings 29 in. wide x 28 in. tall, top opening 32.5 x 32.5 in., bottom edge 7 in. above the carpet.
  - TRUSS: spans the middle of the FIELD, bottom at 62 in., top at 74 in. A 60 in. robot drives under it with 2 in. to spare.
- **Scoring (Section 3.1.4, Table 3-2):**

| Action | AUTO | AUTO, HOT GOAL | TELEOP, 1 ASSIST | TELEOP, 2 ASSISTS | TELEOP, 3 ASSISTS |
|---|---|---|---|---|---|
| BALL in the LOW GOAL | 6 | 11 | 1 | 11 | 31 |
| BALL in the HIGH GOAL | 15 | 20 | 10 | 20 | 40 |
| Mobility: robot fully enters its own ZONE (per robot) | 5 | - | - | - | - |
| BALL over the TRUSS (once per CYCLE) | - | - | 10 | 10 | 10 |
| CATCH after a TRUSS score (once per CYCLE) | - | - | 10 | 10 | 10 |

- **What a TELEOP CYCLE is worth.** A CYCLE starts when a team member takes the BALL from the lit PEDESTAL and ends when it is SCORED in a GOAL:

| CYCLE | TRUSS | CATCH | GOAL | ASSIST bonus | Total |
|---|---|---|---|---|---|
| One robot, HIGH GOAL only | - | - | 10 | 0 | 10 |
| One robot, TRUSS and HIGH GOAL | 10 | - | 10 | 0 | 20 |
| Three ASSISTS, LOW GOAL | - | - | 1 | 30 | 31 |
| Three ASSISTS, TRUSS, HIGH GOAL | 10 | - | 10 | 30 | 50 |
| **Maximum: three ASSISTS, TRUSS, CATCH, HIGH GOAL** | 10 | 10 | 10 | 30 | **60** |

- **ASSIST rules:**
  - Each ASSIST needs a different robot in a different ZONE that POSSESSES the BALL. One robot alone never earns more than 1 ASSIST (+0).
  - 2 ASSISTS add 10 and 3 ASSISTS add 30, paid only when the BALL goes in a GOAL.
  - The order of ZONES does not matter, and a missed shot or a dropped BALL does not lose the ASSISTS (Q&A Q92, Q9, Q8).
- **TRUSS and CATCH rules:**
  - The BALL must cross above the TRUSS toward the alliance's own GOALS.
  - The CATCH must be made by a different robot before the BALL touches the carpet, the thrower or a HUMAN PLAYER.
- **Shooting position:** the robot that last touched the BALL must be entirely between the TRUSS and its GOALS. No scoring from the far half.
- **HOT GOAL (AUTO only):**
  - Each side's HIGH and LOW GOAL pair is HOT for 5 of the 10 s. The first side is random.
  - The signals are yellow lights around the HIGH GOAL and a reflective target above the LOW GOAL, 68 in. above the carpet.
  - A robot that can see the target, or wait 5 s, gains 5 points per BALL.
- **Best possible AUTO:** three BALLS in the HOT HIGH GOAL plus three Mobility bonuses = 75 points (3 x 20 + 3 x 5). AUTO is not a CYCLE, so there are no ASSIST or TRUSS points.
- **Leftover AUTO BALLS** score only the base GOAL value (1 or 10) in TELEOP and hold up the first CYCLE until all are SCORED. A missed AUTO shot therefore costs time as well as points.
- **Penalties (Table 3-1):** points go to the opponent. **FOUL = 20, TECHNICAL FOUL = 50.** One TECHNICAL FOUL is nearly a perfect CYCLE.
- **Penalty changes during the season (team updates):** the values stayed at 20 and 50, but the rules moved:
  - **January 10, G12 (possessing the opponent's BALL):** an extended violation added a second TECHNICAL FOUL, and a strategic one became a RED CARD.
  - **February 18, G21 (robot outside the FIELD):** small accidental reaches over the edge no longer draw a FOUL. A FOUL needs intent or reaching the SAFETY ZONE, which starts 8 in. outside the GUARDRAIL plane.
  - **March 4, G28 (contact inside the FRAME PERIMETER):** only the robot that starts the contact is penalized.
  - **March 4, G40 (people reaching in):** changed after many Week 1 penalties. Reaching over the SAFETY ZONE is allowed when no robot is in that section or the next one, but never past the GUARDRAIL.
  - **March 11, G26-1 (inside the opponent's LOW GOAL):** only attempts to impede scoring count, but the penalty is now always a TECHNICAL FOUL.
  - **March 18, G12:** an unintentional and inconsequential violation dropped from a TECHNICAL FOUL (50) to a FOUL (20).
  - **March 20, G27 (damaging opponents):** extended to damage caused without intent, including high-speed or repeated ramming. FOUL, or TECHNICAL FOUL if strategic.
- **Championship values:** FIRST kept the right to change scoring values, but the April 15 update confirmed no change.
- **Ranking (5.3.3, 5.3.4):** no bonus ranking points in 2014. Order of sorting:
  - Qualification Score: win = 2, tie = 1, loss = 0.
  - Total ASSIST points.
  - Total AUTO points.
  - Total TRUSS and CATCH points.
  - Total TELEOP GOAL and FOUL points.

## Robot limits (Section 4, R3-R5, R20, G22-G24)

| Limit | Value |
|---|---|
| ROBOT weight (R5) | 120 lbs, excluding bumpers and the battery with its Anderson connector half |
| Bumper weight (R20) | 20 lbs per set |
| FRAME PERIMETER (R3) | 112 in. total length of the sides |
| STARTING CONFIGURATION overhang (R4) | none beyond the FRAME PERIMETER except minor protrusions |
| Height, start and match (R3, G22) | 60 in. |
| Height in its own GOALIE ZONE (R3, G23) | no limit for one robot per alliance at a time, but everything above 60 in. must fit in one vertical cylinder 6 in. in diameter |
| In-match extension (R3, G24) | 20 in. beyond the FRAME PERIMETER |

- A BALL carried on the robot may stick up above 60 in. (Q&A).

## Bumper gap rules (R19, R21-R26)

- R19: bumpers must protect all outside corners with at least 8 in. of bumper on each side of each corner. **The middle of a side may be left open**, so a gap for a BALL intake is legal.
- R19: a side shorter than 8 in. must be fully covered; round frames must be fully covered.
- **Gap size, worked out from the rules:** an open side needs 16 in. of bumper. A 24 in. BALL then needs a side of about 40 in. to pass between the bumpers, or an intake that lifts it over them.
- R22: BUMPER ZONE is 2 to 10 in. above the floor.
- R23: bumpers may not move relative to the frame.
- R24: corner joints must be filled with pool noodle.
- R26: at least 1/2 in. at each end of each bumper must be backed by the frame; gaps behind the wood must be no more than 1/4 in. deep or no more than 8 in. wide.

## Extension beyond frame perimeter

- **Allowed up to 20 in.** beyond the FRAME PERIMETER (R3, G24), in any horizontal direction.
- **Height:** 60 in. everywhere, except for the goalie.
- **Goalie exception (G23):**
  - The robot must touch the carpet in its own GOALIE ZONE, the strip in front of the opponent's HIGH GOALS.
  - One robot per alliance at a time may go above 60 in., with no height cap.
  - All parts above 60 in. must fit together in one vertical 6 in. cylinder, so this is a pole and not a wall.
- **Blocking without a FOUL:** a blocker that is still when the BALL hits it is deflecting, which is legal. A blocker that is moving relative to the robot is launching, which is POSSESSION of the opponent's BALL under G12 (Q&A).
- STARTING CONFIGURATION may not overhang the FRAME PERIMETER (R4).
- **Violations:** FOUL for G22, G23 and G24; TECHNICAL FOUL if continuous or repeated.
- **Risk outside the frame:** a robot whose extended part damages an opponent inside its FRAME PERIMETER is penalized regardless of intent, unless the damaged robot caused it (G28, TECHNICAL FOUL).

## Holding game pieces

- **Start of AUTO (G5):** a robot starting in the white ZONE may be preloaded with **1 BALL** touching it.
- **Goalie start (G5):** a robot starting in its GOALIE ZONE has no preload. Its BALL is staged between the TRUSS and the ZONE LINE, or removed.
- **During AUTO (G15):** a robot from the white ZONE may not fully cross the TRUSS, and a goalie must stay in its GOALIE ZONE.
- **Own BALLS:** no limit on how many a robot holds (Q&A). In TELEOP CYCLES there is only 1 to hold.
- **What counts as POSSESSION (G12)**, both for ASSISTS and for penalties:
  - carrying or holding the BALL in or on the robot,
  - herding (repeated pushing or bumping),
  - launching with a moving mechanism,
  - trapping it against the FIELD or a robot.
- Bulldozing and a single deflection are not POSSESSION.
- **Opponent's BALLS (G12):** never allowed.
  - FOUL if unintentional and inconsequential.
  - TECHNICAL FOUL if consequential, and another if extended.
  - RED CARD for the alliance if strategic.
- **Stuck BALL (3.1.2):** once per match an alliance may declare its own BALL dead and start a new CYCLE. It keeps the TRUSS and CATCH points and loses the ASSISTS.

## Human Player

- **Scoring:** no. HUMAN PLAYERS do not score points themselves; a BALL thrown into a GOAL by a person does not count (3.1.4, Q&A Q78). They also cannot earn an ASSIST or a CATCH.
- **Starting each CYCLE:** the BALL is taken from the PEDESTAL only when it is lit in the alliance color (G35, TECHNICAL FOUL). Fast hand-offs save CYCLE time.
- **Feeding the robots:** the BALL must enter from the side of the FIELD, over the 20 in. tall GUARDRAIL (G37). It must first touch a robot or the carpet on the DRIVERS' end before crossing the TRUSS (G36). Both are TECHNICAL FOULS.
- **Returning BALLS:** a BALL that leaves the FIELD goes to the nearest HUMAN PLAYER of its alliance, and the points and ASSISTS already earned still apply. Robots may also pass the BALL to a HUMAN PLAYER, who may pass it back to a robot (G11, Q&A).
- **Main risk:** touching a robot, or a BALL that is still touching a robot, is a TECHNICAL FOUL (G41). The robot intake should accept a tossed or dropped BALL.

## Championship (Einstein) scores

- One Einstein field with 4 alliances, 7 matches in [match-scores.md](match-scores.md): 4 semifinal + 3 final.
- **Highest alliance score:** **361** by 254 The Cheesy Poofs / 469 Las Guerrillas / 2848 Rangers (361 - 236, final match 1).
- **Highest match total:** 597, the same match.
- **Median alliance score:** 238. The median winning score was 261, and the lowest winning score was 200.
- **Final:** 254 / 469 / 2848 beat 1678 Citrus Circuits / 1114 Simbotics / 1640 Sab-BOT-age 2 - 1: **361 - 236**, **153 - 240** and **280 - 250**.
- **Champions:** 254 The Cheesy Poofs (captain), 469 Las Guerrillas (pick 1), 2848 Rangers (pick 2) and 74 Team CHAOS (fourth team), with 4 wins and 1 loss on Einstein.
- **In CYCLE terms:** 238 points equals about four perfect 60-point CYCLES. This is only a scale: the scores here are not split into AUTO, CYCLE and FOUL points.

## Top teams (Statbotics 2014 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 254 The Cheesy Poofs | 119.8 | 70-7-0 |
| 2 | 2056 OP Robotics | 117.3 | 41-9-0 |
| 3 | 27 Team RUSH | 103.0 | 65-20-0 |
| 4 | 469 Las Guerrillas | 101.5 | 69-20-1 |
| 5 | 2485 W.A.R. Lords | 99.6 | 40-10-0 |

- **Only total EPA exists for 2014.** Statbotics has no AUTO, TELEOP or ENDGAME split and no RP data for this season.
- **How they compare to alliance scores:** the top three EPAs sum to 340, close to the 361 record. The champions paired the first and fourth ranked robots.
- **A flat field behind the top two:** EPA falls only from 103.0 (3rd) to 89.6 (20th). Interpretation: in a game with one shared BALL and an ASSIST bonus, good partners matter more than one dominant robot.
- **Reaching Einstein:** 7 of the top 20 EPA teams were on an Einstein alliance (254, 469, 1625, 1114, 2590, 1678, 67).

## Sources

- FIRST 2014 AERIAL ASSIST Game Manual (local: [`official/2014-game-manual.pdf`](official/2014-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2014/2014-game-manual.pdf)), Sections 2.2, 3.1, 3.2, 4.1, 4.6, 5.3, 6.1.
- Team updates (local: [`official/2014-team-updates.pdf`](official/2014-team-updates.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2014/2014-team-updates.pdf)).
- Q&A (local: [`official/2014-q-and-a.pdf`](official/2014-q-and-a.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2014/2014-q-and-a.pdf)).
- [match-scores.md](match-scores.md) (TBA event 2014cmp).
- Statbotics v3 [`data/statbotics_top20_2014.csv`](data/statbotics_top20_2014.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - Einstein field (Captain, Pick 1, Pick 2, fourth team) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, one-page summary (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2014-game-manual.pdf`](official/2014-game-manual.pdf)
- **One-page game description:** [`official/2014-one-page.pdf`](official/2014-one-page.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
