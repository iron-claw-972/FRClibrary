# FRC Library

A reference library of every *FIRST* Robotics Competition (FRC) season from 2005 to 2026. Use it to see how each game was played, which robots won, and how those robots were built.

It is made for teams planning a new robot, and for AI agents helping them.

## What you can find

| Question | Where to look |
|---|---|
| How did the game work, and how was it scored? | `game-summary.md` |
| Which mechanisms won, and why? | `meta.md` |
| What did the best robots look like? Is there CAD? | `top-robots.md` |
| Who was on each Championship alliance? Who were the top 20 teams? | `robot-lists.md` |
| What were the Einstein match scores? | `match-scores.md` |
| Where are the game manual, field drawings and team updates? | `official-materials.md` |
| Where did the numbers come from? | `source-notes.md` |

Each season has its own folder in `seasons/` with these pages. The library covers 1,408 robot entries in its META pages and has 397 robot photos.

## Start here

- **[Seasons summary](seasons/summary.md)** - a table of every season, with links to its game, top robots and META designs.
- **Looking for ideas for a new robot?** Find two or three seasons with a similar game, then read their META pages.

Go straight to a season:

[2026 REBUILT](seasons/2026-rebuilt/game-summary.md) ·
[2025 Reefscape](seasons/2025-reefscape/game-summary.md) ·
[2024 Crescendo](seasons/2024-crescendo/game-summary.md) ·
[2023 Charged Up](seasons/2023-charged-up/game-summary.md) ·
[2022 Rapid React](seasons/2022-rapid-react/game-summary.md) ·
[2021 Infinite Recharge at Home](seasons/2021-infinite-recharge-at-home/game-summary.md) ·
[2020 Infinite Recharge](seasons/2020-infinite-recharge/game-summary.md) ·
[2019 Destination: Deep Space](seasons/2019-destination-deep-space/game-summary.md) ·
[2018 FIRST Power Up](seasons/2018-first-power-up/game-summary.md) ·
[2017 FIRST STEAMWORKS](seasons/2017-first-steamworks/game-summary.md) ·
[2016 FIRST Stronghold](seasons/2016-first-stronghold/game-summary.md) ·
[2015 Recycle Rush](seasons/2015-recycle-rush/game-summary.md) ·
[2014 Aerial Assist](seasons/2014-aerial-assist/game-summary.md) ·
[2013 Ultimate Ascent](seasons/2013-ultimate-ascent/game-summary.md) ·
[2012 Rebound Rumble](seasons/2012-rebound-rumble/game-summary.md) ·
[2011 Logo Motion](seasons/2011-logo-motion/game-summary.md) ·
[2010 Breakaway](seasons/2010-breakaway/game-summary.md) ·
[2009 Lunacy](seasons/2009-lunacy/game-summary.md) ·
[2008 FIRST Overdrive](seasons/2008-first-overdrive/game-summary.md) ·
[2007 Rack 'n Roll](seasons/2007-rack-n-roll/game-summary.md) ·
[2006 Aim High](seasons/2006-aim-high/game-summary.md) ·
[2005 Triple Play](seasons/2005-triple-play/game-summary.md)

## Open it in a browser

The pages are Markdown files, so they can be read on GitHub. To read them on your own computer:

- **Windows:** double-click `restart_web_browser.bat`
- **Mac:** open `start_browser.command` (not tested on a Mac yet)

Both need Python 3 and internet access.

## Large files

Files that are too big for this repository are kept in a separate folder next to it, named `FRClibrary-LargeFiles`. You only need them for things like full field CAD and photo packages.

**[Large files index](large-files.md)** lists every one and shows how to download it. Local links to these files do not work on GitHub, so use the web copy there.

## Words used in the library

| Word | Meaning |
|---|---|
| **META** | Most Effective Technology Available: the few designs the best robots had at the end of the season |
| **Einstein** | The final playoff matches of the Championship |
| **EPA** | Expected Points Added: how many points a team adds to its alliance, estimated by Statbotics |
| **RP** | Ranking points, which set a team's rank in qualification matches |
| **(P2)** | The second pick of an alliance, or its 4th robot. These often played defense |

## Good to know

- **Older seasons have gaps.** Photos and details are hard to find for 2013 and earlier. META pages say `Not confirmed` when there was no good evidence, and mark judgments with a `?`.
- **2020 and 2021 had no Championship.** 2021 has no META page and shares the 2020 robot page.
- **Units are inches and pounds.**
- **The [mechanisms](mechanisms/README.md) section is not written yet.** It will collect the best examples of each mechanism across seasons.

## Folders

| Path | What it holds |
|---|---|
| [`seasons/`](seasons/summary.md) | One folder per season: the pages above, plus `official/` (documents), `assets/` (pictures) and `data/` (tables) |
| [`mechanisms/`](mechanisms/README.md) | Planned: one folder per mechanism type |
| [`agents/`](agents/README.md) | Rules, guides and [scripts](agents/scripts/README.md) for working on the library |
| [`large-files.md`](large-files.md) | Index of files kept outside the repository |
| [`status.md`](status.md) | What is complete for every season |

## Add or change something

1. Read the [library rules](agents/README.md). AI agents should start there too.
2. Use the guide for the page: [game summary template](agents/game-summary-template.md) or [season META analysis](agents/season-meta-analysis.md).
3. After adding official files, run `python agents/scripts/move_large_files.py`. It moves files that are too big and updates the index.
4. Check your work from the library folder:

```text
python agents/scripts/linkcheck_all.py
python agents/scripts/verify.py
python agents/scripts/verify_gs.py
```

Most scripts need only Python 3. The ones that make pictures or read PDFs also need `pymupdf`, `Pillow` and `matplotlib`.

## Sources and credits

- **Main sources:** [The Blue Alliance](https://www.thebluealliance.com), [Statbotics](https://www.statbotics.io), [Chief Delphi](https://www.chiefdelphi.com) and the official *FIRST* season pages. Each season lists its own sources.
- **Official documents** belong to *FIRST*. **Robot photos and CAD** belong to the teams and people who made them. Photo credits are in each season's `assets/robots/credits.md`.
- This is not an official *FIRST* project.

## License

The text, tables and scripts written for this library are under the [MIT License](LICENSE).

The license does **not** cover material made by others:

- Official *FIRST* documents, drawings, CAD, logos and videos, in `official/` and the large files folder
- Pictures taken from *FIRST* documents, in `assets/`
- Robot photos and CAD made by teams and other people
- Match and team data from The Blue Alliance and Statbotics

Those belong to their owners. Check their terms before you reuse them.
