# 2006 Aim High - Game Summary

## Quick links

**Einstein finals videos:**

- [Final 1](https://www.youtube.com/watch?v=nFZVrdr52OM)
- [Final 2](https://www.youtube.com/watch?v=_r63p2XF1B8)
- [Semifinal 1, match 2](https://www.youtube.com/watch?v=_e6XNgQ5JBU)
- [Semifinal 2, match 3](https://www.youtube.com/watch?v=58mcTsEaBn8)

**Top 10 teams by EPA for this season:** [25](robot-lists.md) · [1114](robot-lists.md) · [233](robot-lists.md) · [987](robot-lists.md) · [703](robot-lists.md) · [469](robot-lists.md) · [1503](robot-lists.md) · [1625](robot-lists.md) · [111](robot-lists.md) · [1126](robot-lists.md)

**Season pages:** [Robot lists](robot-lists.md) · [Top robots: photos and CAD](top-robots.md) · [META designs](meta.md) · [Match scores](match-scores.md) · [Official materials](official-materials.md) · [Source notes](source-notes.md)

[Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)

In Aim High two three-robot alliances shoot 7 in. foam balls into a high center goal (3 points) or push them into low corner goals (1 point), take turns on offense and defense for two 40 s periods, then both score in a final 40 s that ends with robots on their platform (25 points for three). The best robots had a wheel shooter for the center goal, either on a turret that kept its aim while the robot was pushed (champion 217, finalist 25) or fixed on a robot that was very hard to move (1114, 254, finalist 968). Most picked up balls with floor rollers and kept them in an open hopper, while a few used a spiral tower to stop jams. Low dumpers such as 195 and 322 were simple and useful: 195 reached the finals by feeding its balls to 968. No big change in mechanisms is known during the season. The best robot averaged 50.7 EPA against a median Einstein alliance score of 69 and a best of 106. The goal is a 30 in. opening centered 102 in. up, and a robot may never be taller than 60 in., within 120 lbs plus 15 lbs of optional bumpers. There is no RP data for 2006: teams were ranked by wins (2 points) and ties (1 point), then by a Ranking Score taken mostly from the losing alliance's score, so close, high-scoring wins ranked best.

> ### [In-depth META analysis](meta.md)
>
> The winning designs, how they changed during the season, and the mechanism types of all 98 top robots, with public CAD where it was found.

![2006 Aim High field](assets/field.png)

![7 in. foam ball](assets/ball.png)

![2006 Aim High match timeline](assets/timeline.png)

_Compiled from the FIRST 2006 game manual (local copy: [`official/2006-game-manual.pdf`](official/2006-game-manual.pdf), Section 3 Rev B, Section 4 Rev F, Section 5 Rev F, Section 8 Rev A), Einstein playoff scores ([match-scores.md](match-scores.md)) and Statbotics v3 data ([`data/statbotics_top20_2006.csv`](data/statbotics_top20_2006.csv))._

## Game pieces and scoring

- **Ball:** 7 in. diameter foam basketball made by Poof-Slinky (3.3). The manual gives no weight. 80 per match, 40 for each alliance:
  - Up to 10 start in each robot.
  - The rest start in totes outside the alliance zone (G13).
- **Match structure:** 130 s (2:10), in four periods (4.2.2). There may be a short pause after AUTONOMOUS.
  - **AUTONOMOUS** (10 s): all goals are active for both alliances (G01).
  - **SECOND PERIOD** (40 s): the alliance that won AUTONOMOUS defends, and only the other alliance can score. A tie is settled at random (G02).
  - **THIRD PERIOD** (40 s): the roles swap (G03).
  - **FINAL PERIOD** (40 s): both alliances can score (G04).
- **Key field dimensions:**
  - Field: 648 x 312 in. The layout drawing shows 315 in. between the side rails.
  - Center goal: 30 in. diameter opening centered 102 in. above the floor, so it spans about 87 to 117 in. A lit 8 x 16 in. vision target above it shows when the goal is active.
  - Corner goals: two at each end, 44 in. wide x 10 in. tall. The bottom edge is about 6.5 in. above the floor, at the top of a 24 in. long ramp.
  - Platform: 12 in. high, 48 in. deep and 132 in. wide, with a 30-degree diamond-plate ramp and 24 in. tall side walls. It sits directly below the center goal.
- **Start position:** the three robots start at midfield, each in a 60 x 60 in. zone (G10).
- **Scoring (G06-G09)**, for goals at the far end from the alliance's own drivers:

| Action | AUTONOMOUS | SECOND / THIRD PERIOD | FINAL PERIOD |
|---|---|---|---|
| Ball in the center goal | 3 | 3, only on offense | 3 |
| Ball in a corner goal | 1 | 1, only on offense | 1 |
| Highest score at the end of AUTONOMOUS | 10 bonus | - | - |
| One robot on the platform at the end | - | - | 5 |
| Two robots on the platform at the end | - | - | 10 |
| Three or more robots on the platform at the end | - | - | 25 |

- **Platform details (G09):**
  - The points are the total for the platform, not per robot.
  - The ramp counts as part of the platform, but a robot touching the carpet does not count.
  - Points go to the alliance whose drivers are nearest the platform, whichever alliance the robot belongs to.
- **Scored balls change hands (G05):** a scored ball lands behind the opponent's wall, and only the opponent's HUMAN PLAYER can put it back in play.
- **Defense limit (G26):** in the SECOND and THIRD PERIODS the defending alliance may have only two working robots in its own half. The third, the BACKBOT, stays in the far half. Penalty: 5 points, plus 5 more every 5 seconds.
- **What the values mean (interpretation):** the AUTONOMOUS bonus is worth more than three center goals. The third robot on the platform adds 15 points, as much as five center goals.
- **Ranking (8.3.3-8.3.7):** no bonus ranking points for tasks.
  - Win = 2 Qualifying Points, tie = 1, loss = 0. These are sorted first.
  - Ranking Score (average Ranking Points per match) is the first tie-breaker. Winners get the lower of the two unpenalized scores; losers get their own final score.
  - Highest match score is the next tie-breaker.

## Robot limits (Section 5, R05-R10, R35; Section 4, G12, G16, G18)

| Limit | Value |
|---|---|
| Robot weight (R09) | 120 lbs, excluding bumpers and the 12 V battery with its cable half. All swappable mechanisms count together. |
| Bumper weight (R10, R35) | 15 lbs per set, on top of the 120 lbs. Bumpers are optional. |
| Weight with bumpers | 135 lbs at most, plus the battery |
| Starting size, without bumpers (R05, G12) | 28 x 38 x 60 in. tall |
| Starting perimeter | 132 in. at most (from the 28 x 38 in. footprint) |
| Starting size with bumpers on all sides (R35) | up to 35 x 45 in. (3.5 in. added per side) |
| In-match footprint (R08, G18) | 60 x 60 in. |
| In-match height (R08, G16) | 60 in. above the floor or the platform. Only the alliance flag may be higher, up to 72 in. (R13). |

- **Shooter (S02, S03):**
  - Exit speed is limited to about 472 in. per second (26.8 mph). The manual says a ball at that speed and a 30-degree angle travels about 420 in.
  - The shooter must be shielded and stay inside the 28 x 38 x 60 in. starting volume.
- **No wedges (R04):** below 8.5 in., any part that might push another robot must be within 10 degrees of vertical.
- **No flop-down robots (G17):** a robot must keep its starting vertical orientation.

## Bumper gap rules (R35, Figure 5-1)

![Optional bumper design](assets/bumpers.png)

- **Bumpers were optional but "strongly encouraged".** The rules below apply only if they are used.
- **Gaps are legal, with no size limit given.** R35 says balls must be collected "through gaps in bumpers or over bumpers", and Figure 5-1 shows a gap in the middle of one side. It sets no minimum bumper length and does not require covered corners.
- **What they add:**
  - Size: up to 3.5 in. per side outside the starting size. Only pool noodle and cloth may be more than 1 in. outside.
  - Weight: up to 15 lbs with fasteners, and no section heavier than 3 oz per inch (0.19 lbs per inch).
- **Bumper zone:** 2.5 to 8.5 in. above the floor. The 7 in. ball is pushed rather than pulled under.
- **Construction:** two stacked 2.5 in. pool noodles on 3/4 in. plywood 5 in. tall, covered in tough cloth and removable for weighing.
- **Contact (G22):** contact inside the bumper zone is generally legal, whether or not the robots have bumpers. Contact outside it is a 5-point penalty and may lead to disqualification.

## Extension beyond frame perimeter

- **Allowed in any direction**, as long as the whole robot stays within 60 x 60 in. and 60 in. tall (R08, G18). The rule limits overall size, not distance past the frame.
- From a full 28 x 38 in. start this leaves 32 in. of growth along the short side and 22 in. along the long side, counting both ends together.
- The robot must grow under its own power after the match starts (R08). At the start only bumpers may be outside 28 x 38 in. (R06, R35).
- **The shooter may not extend** outside the starting volume (S03).
- **Corner goals:** a robot may enter the opening only by accident, about 3 in. at most. Reaching in on purpose is a disqualification (G21).
- **Contact:** the robot that extends is responsible for contact its extension makes outside the bumper zone (G22).
- **Violations:**
  - Over 60 in. wide or long: disqualification (G18).
  - Over 60 in. tall: 5 points per occurrence, or per ball shot or blocked meanwhile if that is more (G16). Designs meant to exceed 60 in. are not allowed. Tipping briefly or climbing the platform is exempt.

## Holding game pieces

- **Start of AUTONOMOUS:** each robot may hold up to **10 balls**, all inside its starting volume and visible from outside (G13).
- **During the match:** the manual sets **no limit** on how many balls a robot may hold. Robots may pick balls up from the field (G28).
- **Shooting:** no rule limits where on the field a robot may shoot from. Only a robot may throw a ball into the center goal (G27).
- **After the match:** balls must be removable with the robot powered off (G30).

## Human Player

- **Scoring:** yes, but only in the corner goals. HUMAN PLAYERS may throw balls over the wall at a corner goal (G38), worth 1 point each when their alliance can score. The goals that count for them are at the far end of the 648 in. field.
- They may not score in the center goal, even by bouncing a ball off a robot. That is a 5-point penalty (G27).
- **Feeding the robots:** HUMAN PLAYERS are the only people who may put balls on the field. They can throw them to a robot or onto the floor for pickup (G38).
- Throws go over the 78 in. tall wall from behind a line 48 in. back from it (G33, G38). There is no feeding chute, so a robot needs an open top hopper to catch a throw, or a floor intake.
- They recover the balls the opponents have scored, from the center goal return and the two corner corrals, and throw them back in (G05, 3.4.2, 3.4.3).
- No balls may be entered during AUTONOMOUS. Each violation is a 5-point penalty (G36).

## Championship (Einstein) scores

- 2006 Einstein Field: 4 division champion alliances, 7 matches in [match-scores.md](match-scores.md) (5 semifinal + 2 final).
- **Highest alliance score:** **106** by 25 Raider Robotix / 968 RAWC / 195 CyberKnights (106 - 69, sf2m3).
- **Highest match total:** 192, in the last final (98 - 94, f1m2).
- **Median alliance score:** 69. The median winning score was 78 and the median losing score was 49. The lowest score was 4.
- **Final:** 296 Northern Knights / 217 ThunderChickens / 522 ROBO WIZARDS beat 25 Raider Robotix / 968 RAWC / 195 CyberKnights **63 - 26** and **98 - 94**.
- **Champions:** 296 (captain), 217 (pick 1), 522 (pick 2), from Archimedes. They won all 4 of their Einstein matches.

## Top teams (Statbotics 2006 EPA, top 20 in `robot-lists.md`)

| Rank | Team | EPA | Record |
|---|---|---|---|
| 1 | 25 Raider Robotix | 50.7 | 45-5-0 |
| 2 | 1114 Simbotics | 49.3 | 47-7-0 |
| 3 | 233 The Pink Team | 44.0 | 37-8-0 |
| 4 | 987 HIGHROLLERS | 43.1 | 37-7-0 |
| 5 | 703 Team Phoenix | 41.7 | 31-11-0 |

- **Only total EPA exists for 2006.** Statbotics has no split by match period and no RP data for this season.
- **How they compare to alliance scores:** the EPA of 25 (50.7) is about three quarters of the median Einstein alliance score (69). The top three sum to 143.9, well above the 106 record, so EPAs do not simply add up. A likely reason (interpretation) is that partners share the same balls, goals and 80 s of scoring time after AUTONOMOUS.
- **Reaching Einstein:** 5 of the top 20 EPA teams were on an Einstein alliance: 25, 1126, 217, 968 and 296.
- **The champions were not the EPA leaders:** 217 (30.0) ranked 16th, 296 (29.7) ranked 19th and 522 was outside the top 20. They beat 25 (1st) and 968 (17th) in the final.

## Sources

- FIRST 2006 Aim High Game Manual (local: [`official/2006-game-manual.pdf`](official/2006-game-manual.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2006/2006-game-manual.pdf)), Sections 3.2-3.4, 4.1-4.3, 5.3.1, 5.3.2, 5.3.4, 8.3-8.5.
- Field layout drawing, R3 (local: [`official/2006_FRC_Field_Layout_and_Marking_R3.pdf`](official/2006_FRC_Field_Layout_and_Marking_R3.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2006/2006_FRC_Field_Layout_and_Marking_R3.pdf)).
- Ball photo: item K54 in the Kit of Parts checklist (local: [`../../../FRClibrary-LargeFiles/seasons/2006-aim-high/KOP_CheckList_&_Photos-Rev_A.pdf`](../../../FRClibrary-LargeFiles/seasons/2006-aim-high/KOP_CheckList_%26_Photos-Rev_A.pdf); [web copy](https://firstfrc.blob.core.windows.net/frcarchive/2006/KOP_CheckList_%26_Photos-Rev_A.pdf)).
- [match-scores.md](match-scores.md) (TBA event 2006cmp).
- Statbotics v3 [`data/statbotics_top20_2006.csv`](data/statbotics_top20_2006.csv).

## Links

- **Teams, alliances and EPA:** [robot-lists.md](robot-lists.md) - division alliances (Captain, Pick 1, Pick 2) and the Statbotics top 20 EPA teams.
- **Einstein match scores:** [match-scores.md](match-scores.md)
- **Official materials:** [official-materials.md](official-materials.md) - manual, field drawing, kit of parts and one-page game description (local copies in `official/` + web links).
- **Source notes:** [source-notes.md](source-notes.md)
- **Game manual (local copy):** [`official/2006-game-manual.pdf`](official/2006-game-manual.pdf)
- **Up:** [Seasons summary](../summary.md) · [Home](../../README.md) · [Status](../../status.md)
