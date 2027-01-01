# 2010 Breakaway - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=mYBjMl03xtk)
- [Final 2](https://www.youtube.com/watch?v=23vbZUK0puA)
- [Semifinal 1, match 3](https://www.youtube.com/watch?v=4S3pg-CiaRM)
- [Semifinal 2, match 2](https://www.youtube.com/watch?v=DvwsJIoZGWs)

**Top 10 teams by EPA for this season:** [67](robot-lists.md) · [1114](robot-lists.md) · [469](robot-lists.md) · [254](robot-lists.md) · [2056](robot-lists.md) · [33](robot-lists.md) · [1918](robot-lists.md) · [1718](robot-lists.md) · [25](robot-lists.md) · [16](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In Breakaway two three-robot alliances kick soccer balls into the two floor-level GOALS at their own end of the field for 1 point each, on a field cut into three zones by two BUMPS, and finish by lifting robots on their TOWER for 2 points or hanging them from a partner for 3. The best all-round robots held the ball with two pinch rollers, kicked it with a spring or rubber kicker, and lifted themselves with an arm that grips a side post of the TOWER; champion 67 had all of these in a low body. Finalist 469 parked in the TUNNEL and opened a tall ramp that sent returned balls straight back to the goal, but champion 294 stopped that cycle in the final. Pinch rollers replaced single rollers and suction on some robots during the season. Scores were low, with a median Einstein alliance score of 14 and a best of 22 against a top EPA of 7.9. Robots could not carry a ball, had to cross a 13.5 in. BUMP or fit an 18 in. TUNNEL, and started within 28 x 38 x 60 in. and 120 lbs. There is no RP data for 2010: teams were seeded by seeding points, where a winner earned its own score plus 5 plus twice the loser's score and a loser earned the winner's score, so close, high-scoring wins ranked best.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 96 top robots, with public CAD where it was found.

![2010 Breakaway field](assets/field.png)

![Soccer BALL, with the 3 in. limit under the frame (Figure 8-5)](assets/soccer-ball.png)

![TOWER, PLATFORM, TUNNEL and BUMP](assets/tower.png)

![TRIDENT, the tool HUMAN PLAYERS use to return BALLS](assets/trident.png)

![2010 Breakaway match timeline](assets/timeline.png)

_Compiled from the FIRST 2010 Breakaway game manual (local copy: [`official/2010-game-manual.pdf`](official/2010-game-manual.pdf), Section 6 Rev D, Sections 7 and 8 Rev K, Section 9 Rev E), the [team updates](official/2010-team-updates.pdf), the official [Q&A](official/2010-q-and-a.pdf), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2010.csv`](data/statbotics_top20_2010.csv))._

## Game pieces and scoring

- **BALL:** standard Size 5 soccer ball, 27-28 in. around (about 8.6-8.9 in. diameter), 14-16 oz (0.88-1.0 lbs). 12 per MATCH, 6 placed by each alliance (G09):
  - 1 in its near ZONE (its own scoring end).
  - 2 in the MIDFIELD.
  - 3 in the far ZONE.
- **BALLS recirculate:** every scored BALL is sent back over the TOWER and drops into the MIDFIELD (6.2.8).
- **Match structure:** 15 s AUTONOMOUS + 120 s TELEOPERATED (2:15). The last 20 s is the FINALE. The manual has no scoring delay.
- **Field:** 324 x 648 in., split by the two BUMPS into the RED ZONE, MIDFIELD and BLUE ZONE.
- **Key field dimensions (Section 6.2):**
  - GOAL: two per alliance, in the corners of its own end wall. Opening 48 in. wide x 24 in. tall, behind a ramp 8 in. tall with a 2 in. lip. Chains hang down to 11 in. above the ramp.
  - VISION TARGET: 38 in. diameter, centered above each GOAL, center 56.5 in. above the floor (Team Update 3).
  - BUMP: 13.5 in. high and 12 in. wide at the top, with 45 degree sides in the [drawings](official/2010-game-elements.zip) (GE-10047). A base plate adds a step of about 0.5 in. in front of it. Team Update 2 gave the height as 13.25 in.
  - TUNNEL under the TOWER: 36 in. wide x 18 in. tall. FIRST measured only 17.5-17.9 in. of clear height over the carpet ([Q&A](official/2010-q-and-a.pdf), PDF page 15).
  - PLATFORM: 41 in. wide x 32 in. deep, about 21 in. above the floor.
  - TOWER top bars: 84 in. above the floor, 1.5 in. diameter steel pipe.
  - RETURN BARS (black tape, at the rear of the TOWER top) and the BALL RETURN may not be touched (G31).
- **Scoring (G04):** the values are the same in both periods.

| Action | AUTO | TELEOP |
|---|---|---|
| BALL through the GOAL counter | 1 | 1 |
| ELEVATED robot at the end of the MATCH (all of it above the PLATFORM plane and touching the TOWER) | - | 2 |
| SUSPENDED robot at the end of the MATCH (touching only an ELEVATED or SUSPENDED robot) | - | 3 |
| PENALTY, taken off the offending alliance's score | -1 | -1 |

- **Endgame value:**
  - Resting on the PLATFORM with nothing below its plane counts as ELEVATED (Q&A, PDF page 26).
  - By these definitions the most an alliance can earn is 8 points: one ELEVATED robot with two SUSPENDED from it.
  - Hanging points are counted once everything stops moving, or 10 s after time runs out (G05).
- **FINALE protection (G34, G35):** a robot may not touch the other alliance's TOWER, or an opponent that is touching that TOWER. Before the FINALE a hanging robot has no protection.
- **Defense limit (G29):** only one opposing robot may be in an alliance's scoring ZONE at a time.
- **AUTO limit (G28):** robots may not completely cross the CENTER LINE, which runs the length of the field, during AUTO.
- **Ranking points:** none. Qualification ranking used **seeding points** (9.3.3-9.3.9):
  - **Winner:** its own score after penalties, plus 5, plus a coopertition bonus of twice the loser's score before penalties.
  - **Loser:** the winner's score before penalties. No coopertition bonus.
  - **Tie:** each team gets its own score after penalties, plus twice that score as the bonus.
  - **Zero points:** SURROGATE matches, a robot that has not passed inspection, a no-show, or a RED CARD.
  - **Seeding order:** total seeding points, then total coopertition bonus, then total ELEVATED/SUSPENDED points, then random.
- **Worked examples (no penalties):**
  - 16 - 14: winners get 16 + 5 + 28 = 49, losers get 16.
  - 16 - 0: winners get 16 + 5 + 0 = 21, losers get 16.
  - 8 - 8: every team gets 8 + 16 = 24.
- **The 5-point win bonus was added mid-season** (Team Update 16, March 9, 2010). Before it, a shutout paid winners and losers the same. FIRST wrote that the aim was to reward high, close scores and to discourage winning by a wide margin.
- **Playoffs:** no seeding points. The first alliance to win two MATCHES advances (9.4.4), so margin stopped mattering.

## Robot limits (Section 8, R07, R10, R16)

| Limit | Value |
|---|---|
| ROBOT weight (R10) | 120 lbs, excluding bumpers and the battery with its connector half |
| Bumper weight (R07-G) | 20 lbs per set |
| NORMAL CONFIGURATION size, without bumpers (R10) | 28 x 38 x 60 in. tall |
| NORMAL CONFIGURATION perimeter | 132 in. at most (from the 28 x 38 in. footprint) |
| FINALE CONFIGURATION size (R10) | 84 in. diameter vertical cylinder, 90 in. tall |
| FRAME PERIMETER (R11) | fixed shape, may not articulate |
| Overhang in normal play (R16) | none beyond the FRAME PERIMETER, except as G30 allows |
| BALL depth into the robot (R19, G46) | 3 in. at most inside the FRAME PERIMETER |

- **Two ways through the field:** a robot can climb over the BUMPS, or stay low enough for the TUNNEL. With the measured clearance, a TUNNEL robot must stay under about 17.5 in. tall, just above the 16 in. top of the BUMPER ZONE.

## Bumper gap rules (R07)

- Bumpers are required and must wrap the entire FRAME PERIMETER (R07-A). **No gaps are allowed**, so an intake cannot sit in a bumper opening. The Q&A (PDF page 93) also refused a break for a camera.
- BUMPER ZONE: 10 to 16 in. above the floor. The BALL is under 9 in. tall, so **ball handling happens under the bumper**.
- A full bumper segment is needed on each side of every corner (R07-K), and joints and corners must be filled with soft material (R07-L).
- Each segment must be at least 6 in. long (R07-B), and the full length of its backing must be supported by the frame (R07-M).
- Soft parts may extend up to 3.5 in. beyond the FRAME PERIMETER, hard parts up to 1 in. (R07-N).
- Bumpers may leave the zone while the robot is driving over a BUMP or hanging on the TOWER (R07 note).

## Extension beyond frame perimeter

- **Mostly not allowed.** During the MATCH nothing may extend past the vertical projection of the FRAME PERIMETER, apart from the bumpers and these exceptions (G30):
  - **Handling a BALL:** mechanisms below the bumper may reach out to the BUMPER PERIMETER (at most 3.5 in.) for up to 2 s. Then every mechanism must stay inside for at least 2 s (Q&A, PDF page 39).
  - **Touching its own TOWER, at any time:** up to the FINALE CONFIGURATION, 84 in. diameter x 90 in. tall.
  - **During the FINALE:** up to the same limit, anywhere.
  - **Righting itself or a partner:** up to the same limit, without playing BALLS or opponents.
- The 90 in. cap clears the 84 in. TOWER bars by only 6 in.
- The robot must also stay inside the field borders (G22) and may not reach over the ALLIANCE WALL (G23).
- Violation of G30: PENALTY and a possible YELLOW CARD.

## Holding game pieces

- **Start of AUTO:** no preload. BALLS may not touch a robot at the start (G09).
- **One BALL at a time (G43):** a BALL is POSSESSED when it stays in about the same place relative to the robot as the robot moves or turns. PENALTY for more than one. A BALL trapped under a robot counts.
- **No CARRYING (G44):** a POSSESSED BALL must stay in contact with the floor. Two PENALTIES per carried BALL. This has consequences for the design:
  - Lifting a BALL to tee it up for a kicker is carrying. The lift during a kick is not (Q&A, PDF page 46).
  - Holding a BALL while crossing a BUMP is penalized if it leaves the surface (Q&A, PDF page 51).
  - A BALL that comes to rest on top of the robot counts as carried (Q&A, PDF page 45).
- **Shallow capture (G46, R19):** a BALL may go no more than 3 in. inside the FRAME PERIMETER, so it cannot be swallowed by the robot.
- **Above the bumper (G45):** no active mechanism may steer a BALL. A fixed deflector is legal, and it may be moved while no BALL touches it. A robot can therefore redirect BALLS falling from the BALL RETURN.
- **Herding:** the rules do not define or ban pushing several BALLS, as long as only one is POSSESSED (Q&A, PDF page 38).

## Human Player

- **Scoring:** no. HUMAN PLAYERS do not score points themselves. All points come from robots.
- They can save points: if BALLS jam in the GOAL, a HUMAN PLAYER may free them with the handle of the TRIDENT, and those freed before the counter stops still score (G17 note).
- **Feeding the field:** scored BALLS drop into the CORRAL behind each GOAL. HUMAN PLAYERS lift them with the 72 in. TRIDENT onto the BALL RETURN, about 110 in. above the floor, and they roll over the TOWER into the MIDFIELD. No other way is allowed (G16).
- **Time limit (G17):** 11 s to return a scored BALL, plus 4 s for each other BALL still waiting. Late BALLS cost 1 PENALTY, plus 1 more every 2 s. A fast scoring run therefore puts pressure on the HUMAN PLAYERS.
- They also return BALLS during AUTO (G49).

## Championship (Einstein) scores

- 2010 Einstein Field: 4 division champion alliances, 7 matches in [match-scores.md](match-scores.md) (5 semifinals + 2 finals).
- **Highest alliance score:** **22** by 2056 OP Robotics / 3138 Innovators Robotics / 1625 Winnovation (22 - 14, sf1m2).
- **Highest match total:** 36, in the same match.
- **Median alliance score:** 14. The median winning score was 16 and the median losing score 13.
- **Close matches:** the median margin was 3 points, about three BALLS or one SUSPENDED robot.
- **Final:** 294 Beach Cities Robotics / 67 The HOT Team / 177 Bobcat Robotics beat 1114 Simbotics / 469 Las Guerrillas / 2041 (RC)2 **16 - 14** and **16 - 13**.
- **Champions:** 294 (captain), 67 (pick 1), 177 (pick 2), from the Newton Division.

## Top teams (Statbotics 2010 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 67 The HOT Team | 7.9 | 66-11-3 |
| 2 | 1114 Simbotics | 7.9 | 66-3-2 |
| 3 | 469 Las Guerrillas | 7.2 | 56-16-5 |
| 4 | 254 The Cheesy Poofs | 7.0 | 43-7-2 |
| 5 | 2056 OP Robotics | 6.9 | 45-6-1 |

- **Only total EPA exists for 2010:** Statbotics has no AUTO, TELEOP or endgame split before 2016.
- **How they compare to alliance scores:**
  - The top EPA of 7.9 is more than half of the median Einstein alliance score of 14.
  - The top three EPAs sum to 22.9, close to the 22-point record.
  - 1114 and 469 sum to 15.1, and their alliance scored 13 to 19 on Einstein.
- **Reaching Einstein:** 6 of the top 20 EPA teams played on the Einstein Field (67, 1114, 469, 254, 2056 and 233), including all of the top five.
- **What it suggests (interpretation):** with a top-20 median EPA of 5.4, one strong scorer carried much of an alliance's score, and an 8-point triple hang would have about equaled the best robot's whole average match.

## Sources

- FIRST 2010 Breakaway Game Manual (local: [`official/2010-game-manual.pdf`](official/2010-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2010-game-manual.pdf)), Sections 6.2-6.3, 7.1-7.3, 8.2-8.3, 9.3-9.4, 9.6.
- 2010 Team Updates (local: [`official/2010-team-updates.pdf`](official/2010-team-updates.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2010-team-updates.pdf)), Updates 2, 3, 16 and 18.
- 2010 Q&A (local: [`official/2010-q-and-a.pdf`](official/2010-q-and-a.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2010-q-and-a.pdf)).
- Game Specific Drawings (local: [`official/2010-game-elements.zip`](official/2010-game-elements.zip); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2010-game-elements.zip)), sheet GE-10047.
- [match-scores.md](match-scores.md) (TBA event 2010cmp).
- Statbotics v3 [`data/statbotics_top20_2010.csv`](data/statbotics_top20_2010.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - the four division alliance tables (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, field drawings, KoP, inspection (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2010-game-manual.pdf`](official/2010-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
