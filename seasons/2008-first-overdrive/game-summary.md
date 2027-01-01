# 2008 FIRST Overdrive - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=2KyHOM5Rydc)
- [Final 2](https://www.youtube.com/watch?v=-Ujxk6FwZ-I)
- [Semifinal 1, match 3](https://www.youtube.com/watch?v=KI2yr46KYOg)
- [Semifinal 2, match 2](https://www.youtube.com/watch?v=lQvKI0NyCzE)

**Top 10 teams by EPA for this season:** [1114](robot-lists.md) · [2056](robot-lists.md) · [67](robot-lists.md) · [987](robot-lists.md) · [968](robot-lists.md) · [39](robot-lists.md) · [330](robot-lists.md) · [25](robot-lists.md) · [233](robot-lists.md) · [525](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In FIRST Overdrive two three-robot alliances race counter-clockwise around a divided TRACK, earning points for laps and for sending their two 40 in. TRACKBALLS under or, for four times the points, over a 78 in. high OVERPASS, with 12 more for each ball left on top at the end. The best robots grabbed the 7.3 lb ball with a powered roller claw on an arm or elevator, and the very best, champion 1114, added a rubber-powered rod that punched the ball over the bar. Champion 217 carried the ball over with a fast arm, while champion 148 had no ball mechanism at all: it was a small, low robot with steered wheels that ran laps and defended. No big change in mechanisms is known during the season. 1114 averaged 68.6 EPA against a median Einstein alliance score of 105 and a best of 140. Robots started within 28 x 38 x 60 in. and 120 lbs, with an 80 in. horizontal limit but no height limit. There is no RP data for 2008: teams were seeded by win-loss-tie points (2 for a win, 1 for a tie), then by the average of ranking points, which for a winner were the loser's score before penalties, so close, high-scoring wins ranked best.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 96 top robots, with public CAD where it was found.

![2008 FIRST Overdrive field](assets/field.png)

![TRACKBALLS](assets/trackball.png)

![2008 FIRST Overdrive match timeline](assets/timeline.png)

_Compiled from the 2008 FIRST Robotics Competition manual (local copy: [`official/2008-game-manual.pdf`](official/2008-game-manual.pdf), Section 7 Rev G and Section 8 Rev G), the [team updates](official/2008-team-updates.pdf), the [Q&A](official/2008-q-and-a.pdf), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2008.csv`](data/statbotics_top20_2008.csv))._

## Game pieces and scoring

- **TRACKBALL:** inflatable bladder in a fabric cover, about 40 in. in diameter and about 7.3 lbs (Section 6.3). There are 4 per MATCH, 2 red and 2 blue. All 4 start on the OVERPASS, one of each color on each side, in positions drawn at random before the MATCH (G20).
- **Match structure:** 15 s HYBRID PERIOD + 120 s TELEOPERATED PERIOD (2:15 total). There may be a short pause between them. The manual defines no separate endgame period.
- **HYBRID PERIOD:** this is the season's autonomous. Robots run on their own, but each may also react to up to 4 different commands signalled by a ROBOCOACH (G01).
- **Key field dimensions (Section 6.2):**
  - TRACK: 324 x 648 in., split lengthwise by a LANE DIVIDER 72 in. tall and about 324 in. long.
  - OVERPASS: 78 in. from the floor to the top of the pipes (approximate, per the Q&A). The pipes are 1.5 in. in diameter, and the two rails are 32 in. apart, center to center.
  - OVERPASS vertical supports: 100 in. tall.
  - Floor: a bump about 0.5 in. tall at the LANE DIVIDER base plates.
- **What the heights mean for a robot (our arithmetic):** the bottom of a TRACKBALL must clear 78 in., so its top reaches about 118 in. To drive under the OVERPASS, the robot must fit below about 76.5 in.
- **Direction:** all traffic is counter-clockwise. Backing across a line already CROSSED is a PENALTY (G22).
- **Scoring (Section 7.3.3, G04-G14):**

| Action | HYBRID (autonomous) | TELEOPERATED |
|---|---|---|
| ROBOT CROSSES a LANE MARKER | 4 | - |
| ROBOT CROSSES the opponent's FINISH LINE | 4 | - |
| ROBOT CROSSES its own FINISH LINE (one lap) | 4 | 2 |
| TRACKBALL off the OVERPASS at the end of HYBRID | 8 | - |
| TRACKBALL CROSSES its own FINISH LINE under the OVERPASS | 2 | 2 |
| TRACKBALL HURDLES its own FINISH LINE (over the OVERPASS) | 8 | 8 |
| TRACKBALL on the OVERPASS at the end of the MATCH | - | 12 |

- **Conditions on those points:**
  - A TRACKBALL must CROSS a LANE MARKER before its first CROSSING or HURDLE can score (G12). It must then CROSS the opponent's FINISH LINE before it can score again (G13). In practice each ball makes a full lap per score.
  - In TELEOPERATED a robot's lap counts only if it has CROSSED the opponent's FINISH LINE since its last lap, or since the start of the MATCH (G07, [Team Update 15](official/2008-team-updates.pdf)).
  - A HURDLE counts only once the ball touches the floor or another robot before touching the first robot again (Section 7.2).
  - A ball rolled under the OVERPASS must not be touching a robot of its own alliance as it CROSSES, unless an opponent also touches it (G10).
  - TRACKBALL points go to the ball's color, whoever moved it (G08). Knocking an opponent's ball forward off the OVERPASS can hand them a HURDLE.
- **End of the MATCH:** two balls on the OVERPASS are worth 24 points. The ball may sit anywhere on it, but must not touch a robot of its own alliance (G14). Since [Team Update 13](official/2008-team-updates.pdf), a ball still moving freely at 0:00 is scored where it comes to rest.
- **Penalties:** 10 points each, more than one HURDLE. Scores cannot go below 0 (G25).
- **Ranking (Section 9.3, no bonus ranking points):**
  - Win = 2 qualifying points, Tie = 1, Loss = 0.
  - Ties in the standings are broken by average ranking points: the winner gets the loser's score without penalties, and the loser gets its own final score.

## Robot limits (Section 8, R08-R17)

| Limit | Value |
|---|---|
| ROBOT weight (R11, R13) | 120 lbs, excluding bumpers, the 12 V battery with its connector half, and the FLAG |
| Bumper weight (R08) | 15 lbs per set, fasteners included; no segment section over 3 oz (0.19 lbs) per inch |
| STARTING CONFIGURATION size, without bumpers (R11) | 28 x 38 x 60 in. tall |
| STARTING CONFIGURATION perimeter | 132 in. at most (from the 28 x 38 in. footprint) |
| Bumpers beyond the starting size (R08) | 3.5 in. per side at most, so up to 35 x 45 in. with bumpers on all sides |
| In-match horizontal size (R16) | 80 in. at most between any two points, bumpers included |
| In-match height (R16) | no limit |
| FLAG (R17) | top of the FLAG 75 in. above the floor; holder top at 51 in., with the space above it clear |

- The robot must start with its long dimension vertical, but may tip over into a horizontal stance after the start (G18).
- Wedges are banned: parts from 0 to 8.5 in. above the floor that push on opponents must be within 10 degrees of vertical (R19).

## Bumper gap rules (R08)

- Bumpers are required, and must protect at least 2/3 of the robot perimeter inside the BUMPER ZONE. **Up to 1/3 of the perimeter may be left open.** On a full-size 132 in. perimeter that is 44 in., more than the 40 in. ball diameter.
- The rule does not say where the opening must be, and corners need not be covered (Q&A). Each bumper segment must be at least 6 in. long.
- BUMPER ZONE: from 2.5 to 8.5 in. above the floor. Bumpers may not move out of it.
- Construction: a stacked pair of 2.5 in. pool noodles on plywood 3/4 in. thick and 5 in. tall. Hard bumper parts may not extend into the corners.

## Extension beyond frame perimeter

- **Allowed after the start of the MATCH.** The limit is on total size, not on reach past the frame: no two points of the robot may be more than 80 in. apart horizontally (R16).
- **Example (our arithmetic):** a 38 in. long robot with bumpers front and back is 45 in. long, which leaves about 35 in. of straight reach in total.
- The TRACKBALL does not count toward the 80 in. (Q&A). Bumpers do.
- **No height limit** anywhere on the TRACK. [Team Update 1](official/2008-team-updates.pdf) removed the original height restriction in the opponent's HOME STRETCH.
- The robot must start inside 28 x 38 x 60 in.; only the bumpers and FLAG may be outside it in normal use.
- The robot may not reach over the Alliance Station Wall (G33), or grab or attach to any arena structure (G34).
- Violation of the 80 in. limit: may result in a YELLOW CARD (Q&A). Referees watched robots that could physically exceed it.
- A robot is responsible for contact made by parts outside its bumpers (G37).

## Holding game pieces

- **Start of the MATCH:** no preloads. All TRACKBALLS start on the OVERPASS (G20).
- **POSSESSION (G26):** **1 TRACKBALL** at a time, meaning carried or captured so that it moves with the robot.
- **HERDING (G27):** pushing one or more balls along the floor is allowed, but not while in POSSESSION of another ball. Accidental bulldozing is always allowed (G28).
- **Opponent's TRACKBALLS (G29):** a robot may never be in POSSESSION of one, not even briefly. Pushing it or knocking it off the OVERPASS is legal.
- **Violation:** a PENALTY (10 points) each time.
- **Protected HURDLES (G42):** opponents may not aggressively hit a robot, or its ball, while it is HURDLING. To count as HURDLING the robot must be in its own HOME STRETCH with the ball, and either moving toward the OVERPASS or raising the ball above the LANE DIVIDER.
- **Traffic (G40, G41):** a robot that blocks an opponent has 6 s to clear a lane after a "bump to pass", or it gets a PENALTY.

## Human Player

- **Scoring:** no. Humans do not score points in 2008, and no team member may touch a TRACKBALL during the MATCH (G50, PENALTY).
- **Feeding the robots:** none. There is no loading station; robots take TRACKBALLS from the OVERPASS and the floor.
- **ROBOCOACH signalling:** the human role this season is one ROBOCOACH per team, who can send signals to the robot from a corner ROBOCOACH STATION, for example with an infrared TV remote.
- Each robot may react to at most 4 different commands (G01), and each command must always trigger the same action ([Team Update 3](official/2008-team-updates.pdf)).
- This can help in HYBRID, for example by telling the robot where its ball was placed at random. Signalling may continue in TELEOPERATED (G02).

## Championship (Einstein) scores

- 2008 Einstein Field: 4 division champions, 7 matches in [match-scores.md](match-scores.md) (5 semifinals + 2 finals).
- **Highest alliance score:** **140** by 1114 Simbotics / 217 ThunderChickens / 148 Robowranglers (140 - 114, sf1m3). They also scored 136 in the second final.
- **Highest match total:** 254, in the same match.
- **Median alliance score:** 105. The median winning score was 114, and the lowest score was 54.
- **Semifinals:** the champions lost the first match to 968 RAWC / 233 The Pink Team / 60 Kingman (118 - 134), then won 114 - 82 and 140 - 114. In the other semifinal 67 / 16 / 348 beat 1124 UberBots / 1024 Kil-A-Bytes / 177 Bobcat Robotics 106 - 82 and 80 - 64.
- **Final:** 1114 / 217 / 148 beat 67 The HOT Team / 16 Bomb Squad / 348 Norwell Robotics **104 - 54** and **136 - 94**.
- **Champions:** 1114 Simbotics (captain), 217 ThunderChickens (pick 1), 148 Robowranglers (pick 2), from the Galileo Division.

## Top teams (Statbotics 2008 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 1114 Simbotics | 68.6 | 59-7-0 |
| 2 | 2056 OP Robotics | 49.5 | 38-4-0 |
| 3 | 67 The HOT Team | 47.6 | 37-12-0 |
| 4 | 987 HIGHROLLERS | 47.4 | 43-5-0 |
| 5 | 968 RAWC (Robotics Alliance Of West Covina) | 45.6 | 41-9-0 |

- **Only a total EPA exists for 2008.** Statbotics has no split by period and no ranking point values before 2016.
- **1114 stood alone:** 19 points above second place, while places 2 to 20 are within about 12 points of each other (49.5 to 37.3). The top-20 median is 43.2.
- **How they compare to alliance scores:** 1114's EPA is about 65% of the median Einstein alliance score (105), and about 56% of its own alliance's Einstein average (122.4). The top three EPAs sum to 165.7, above the 140 Einstein record. Our reading: with only two balls per alliance and one TRACK, strong robots compete for the same points.
- **Reaching Einstein:** 6 of the top 20 EPA teams were on an Einstein alliance: 1114, 67, 968, 233, 1024 and 1124.

## Sources

- 2008 FIRST Robotics Competition Manual (local: [`official/2008-game-manual.pdf`](official/2008-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2008-game-manual.pdf)), Sections 6.1-6.4, 7.1-7.3, 8.2-8.3, 9.3-9.5.
- 2008 Team Updates (local: [`official/2008-team-updates.pdf`](official/2008-team-updates.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2008-team-updates.pdf)), Updates 1, 3, 13 and 15.
- 2008 Q&A (local: [`official/2008-q-and-a.pdf`](official/2008-q-and-a.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2008-q-and-a.pdf)).
- [match-scores.md](match-scores.md) (TBA event 2008cmp).
- Statbotics v3 [`data/statbotics_top20_2008.csv`](data/statbotics_top20_2008.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - division alliances (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, updates, Q&A, KoP and inspection checklists (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2008-game-manual.pdf`](official/2008-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
