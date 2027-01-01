<!-- TEMPLATE: replace <...> placeholders; links are written as plain text here so the template itself does not contain dead links. In a real season file use live relative links. -->

# <year> <GAME> - Game Summary

<3-sentence narrative: what the game is, the score scale vs the top robots/EPA, what it demands and the key limits (total inches, lbs). End with the RP review, e.g. "AUTO was expected while BARGE varied even among top teams".>

<When meta.md exists: name the winning designs and how they changed in the paragraph, then put a prominent "In-depth META analysis" link to meta.md directly under it.>

## Quick links

**Einstein finals videos:** <4 bullets, each a match name linked to a YouTube video that plays; finals first, then label other Einstein matches>

**Top 10 teams by EPA for this season:** `<team>` · ...

**Season pages:** Robot lists (robot-lists.md) · Match scores (match-scores.md) · Official materials (official-materials.md) · Source notes (source-notes.md)

Seasons summary (../summary.md) · Home (../../README.md) · Status (../../status.md)

FIELD IMAGE: assets/field.png (crop of manual Figure 5-1)  <!-- crop of the manual Figure 5-1 -->

PIECE IMAGE: assets/<piece>.png

TIMELINE: assets/timeline.png (matplotlib bar chart)  <!-- matplotlib bar chart -->

_Compiled from the FIRST <year> <GAME> game manual (local copy: [`official/<year>GameManual.pdf`](official/<year>GameManual.pdf), <V#>), Einstein playoff scores (match-scores.md) and Statbotics <year> data (data/statbotics_top20_<year>.csv)._

## Game pieces and scoring

- **SCORING ELEMENTS:** <name — shape, diameter/length in in., count staged, weight in lbs>
- **Match structure:** <AUTO duration>s AUTO + <TELEOP>s TELEOP; scoring delay; phase breakdown
- **Scoring (Table 6-x):**

| Action | AUTO | TELEOP |
|---|---|---|
| <action> | <pts> | <pts> |

- **Ranking points:**
  - **<RP1>** - <threshold at Regional/District, DCMP, CMP>
  - **<RP2>** - ...
  - Win = <n> RP, Tie = <n> RP.

## Robot limits (Section 8, R103-R10x)

| Limit | Value |
|---|---|
| ROBOT weight (R103) | <n> lbs, excluding <...> |
| Weight with bumpers (R40x) | <n> lbs |
| STARTING CONFIGURATION perimeter (R104) | <n> in. |
| STARTING CONFIGURATION height (R104) | <n> in.; no overhang (R102) |
| In-match extension (R10x) | no more than <n> in. beyond <...> |
| In-match height (G4xx) | <n> in. |

## Bumper gap rules (R401, R40x)

- R401: bumpers protect the entire PERIMETER. **Gaps of less than <n> in. between adjacent segments are permitted** ... (and any larger-gap rule)
- <corner fill / bumper zone / support rules>

## Extension beyond frame perimeter

- **Allowed, but limited:** <n> in. beyond the perimeter (R10x), <direction limits>, <height cap>.
- STARTING CONFIGURATION may not overhang (R102).
- Violations: <penalty>.

## Holding game pieces

- **Start of AUTO:** <n> <piece> may be preloaded per ROBOT (<total> total); ...
- **During AUTO (G40x):** ...
- **During TELEOP (G40x):** <control limit>.

## Human Player

- **Scoring by the HUMAN PLAYER:** <yes/no - if yes, how they score and the points/RP that depend on it, e.g. "HUMAN PLAYERS can score FUEL in their HUB (1 point in an active HUB)"; if no, say "HUMAN PLAYERS do not score points themselves - all scoring is by ROBOTS">
- **Feeding the robots / field:** <what they put on the field for the robots and through what: OUTPOST, CORAL STATION, TERMINAL, AMP, SUBSTATION, LOADING BAY; any limit that matters for feeding (e.g. no auto feeding)>
- Keep only the critical scoring and feeding tasks - no role boilerplate ("a SCORING ELEMENT manager"), staging areas, clothing, or general reach/area rules.

## Championship (Einstein) scores

- <year> Einstein Field: <alliances>, <matches> in `match-scores.md` (<n> bracket + <n> finals).
- **Highest single match score:** <red> - <blue> (total <t>) in <match> ...
- **Final:** <champions> beat <finalists> <score> ... Champions: ...

## Top teams (Statbotics <year> EPA, top 20 in robot-lists.md)

| Rank | Team | EPA | AUTO EPA | TELEOP EPA | ENDGAME EPA |
|---|---|---|---|---|---|
| 1 | ... | ... | ... | ... | ... |

- **Top AUTO EPA:** ...
- **Top TELEOP EPA:** ...
- **How they compare to alliance scores:** ...
- **RP review data (top-20):** <rp> median/min/max ...

## Sources

- FIRST <year> <GAME> Game Manual (local: [`official/<year>GameManual.pdf`](official/<year>GameManual.pdf); web: <url>), Sections ...
- `match-scores.md` -> match-scores.md ...
- Statbotics <year> ...

## Links

- **Teams, alliances and EPA:** robot-lists.md ...
- **Einstein match scores:** match-scores.md
- **Official materials:** official-materials.md ...
- **Source notes:** source-notes.md
- **Game manual (local copy):** official/<year>GameManual.pdf · web copy `<url>`
- **Up:** Seasons summary (../summary.md) · Home (../../README.md) · Status (../../status.md)
