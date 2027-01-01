# Large files

This is the index of every file in the `FRClibrary-LargeFiles` folder. They are official FIRST files that are too big to keep in this repository.

| Kind of file | Kept in the repository up to |
|---|---|
| Game manual | 50 MB |
| Field drawing | 25 MB |
| Other | 10 MB |

Bigger files are kept in a folder next to the repository:

```text
<any folder>/
  FRClibrary/                          this repository
  FRClibrary-LargeFiles/seasons/<season>/   the large files
```

You only need them to open full field CAD, large drawing sets, photos, videos, logos or Q&A archives. Everything else works without them.

## Get a file

Run these from the library folder. The script makes the folder if it is missing and skips files you already have.

```text
python agents/scripts/fetch_large_files.py                          list every file and if you have it
python agents/scripts/fetch_large_files.py --season 2026-rebuilt    download one season
python agents/scripts/fetch_large_files.py --file <file name>       download one file
python agents/scripts/fetch_large_files.py --all                    download all 16.5 GB
```

To do it by hand, open the web copy below and save it as `FRClibrary-LargeFiles/seasons/<season>/<file name>`. Use the exact file name in the table, so the links in the season pages work.

## Index

Built by `agents/scripts/move_large_files.py`. Do not edit it by hand.

71 files, 16.5 GB.

| Season | File | MB | Kind | What it is | Web copy |
|---|---|---|---|---|---|
| 2026-rebuilt | field-manual.pdf | 37 | Other | Field Manual | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/field-manual.pdf) |
| 2026-rebuilt | 2026-field-dimension-dwgs.pdf | 30 | Field drawing | Field Dimension Drawings | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/2026-field-dimension-dwgs.pdf) |
| 2026-rebuilt | 2026-field-dwg-complete.pdf | 302 | Field drawing | Full Drawing Package | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/2026-field-dwg-complete.pdf) |
| 2026-rebuilt | 2026-field-dwg-game-specific.pdf | 193 | Field drawing | REBUILT specific drawings | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/2026-field-dwg-game-specific.pdf) |
| 2026-rebuilt | 2026-field-images.zip | 1,316 | Other | Field Photo Album | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/2026-field-images.zip) |
| 2026-rebuilt | frc-voucher-catalog-2026.pdf | 46 | Other | Virtual Kit Voucher Book | [web](https://firstfrc.blob.core.windows.net/frc2026/frc-voucher-catalog-2026.pdf) |
| 2026-rebuilt | KB-2026-rev.step | 50 | Other | STEP File | [web](https://firstfrc.blob.core.windows.net/frc2026/KitBot/KB-2026-rev.step) |
| 2026-rebuilt | 2026-field-dwg-evergreen.pdf | 91 | Field drawing | Evergreen Elements | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/2026-field-dwg-evergreen.pdf) |
| 2026-rebuilt | FE-2026-rev-rebuilt-playing-field.step | 36 | Other | STEP | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/FE-2026-rev-rebuilt-playing-field.step) |
| 2026-rebuilt | team-practice-elements.step | 27 | Other | STEP | [web](https://firstfrc.blob.core.windows.net/frc2026/FieldAssets/team-practice-elements.step) |
| 2026-rebuilt | rebuilt-logos.zip | 32 | Other | Game Logos | [web](https://firstfrc.blob.core.windows.net/frc2026/rebuilt-logos.zip) |
| 2025-reefscape | KitBotCADandDrawings.zip | 204 | Other | KitBot CAD and Drawings Zip | [web](https://firstfrc.blob.core.windows.net/frc2025/KitBot/KitBotCADandDrawings.zip) |
| 2025-reefscape | 2025PlayingFieldImages.zip | 62 | Other | Field Photo Album | [web](https://firstfrc.blob.core.windows.net/frc2025/FieldAssets/2025PlayingFieldImages.zip) |
| 2025-reefscape | FRC_Voucher_Catalog_2025.pdf | 22 | Other | Virtual Kit Voucher Book | [web](https://firstfrc.blob.core.windows.net/frc2025/KOP/FRC_Voucher_Catalog_2025.pdf) |
| 2025-reefscape | 2025Field-Solidworks.zip | 66 | Other | SOLIDWORKS | [web](https://firstfrc.blob.core.windows.net/frc2025/FieldAssets/2025Field-Solidworks.zip) |
| 2025-reefscape | 2025TeamElements.zip | 34 | Other | Team Elements | [web](https://firstfrc.blob.core.windows.net/frc2025/FieldAssets/2025TeamElements.zip) |
| 2025-reefscape | Reefscape_Logos.zip | 60 | Other | Game Logos | [web](https://firstfrc.blob.core.windows.net/frc2025/Reefscape_Logos.zip) |
| 2024-crescendo | KitBot CAD and Drawings.zip | 66 | Other | KitBot CAD and Drawings Zip | [web](https://firstfrc.blob.core.windows.net/frc2024/KitBot/KitBot%20CAD%20and%20Drawings.zip) |
| 2024-crescendo | 2024CRESCENDO-PlayingFieldImages.zip | 305 | Other | Field Photo Album | [web](https://firstfrc.blob.core.windows.net/frc2024/FieldAssets/2024CRESCENDO-PlayingFieldImages.zip) |
| 2024-crescendo | AllianceSelectionAnimation.mp4 | 74 | Other | Alliance Selection Animation Video | [web](https://firstfrc.blob.core.windows.net/frc2022/AllianceSelectionAnimation.mp4) |
| 2024-crescendo | FRC_Voucher_Catalog_2024.pdf | 37 | Other | Virtual Kit Voucher Book | [web](https://firstfrc.blob.core.windows.net/frc2024/KOP/FRC_Voucher_Catalog_2024.pdf) |
| 2024-crescendo | CRESCENDO2024Field-SOLIDWORKS.zip | 227 | Other | SOLIDWORKS | [web](https://firstfrc.blob.core.windows.net/frc2024/FieldAssets/CRESCENDO2024Field-SOLIDWORKS.zip) |
| 2024-crescendo | CRESCENDO2024Field-STEP.zip | 19 | Other | STEP | [web](https://firstfrc.blob.core.windows.net/frc2024/FieldAssets/CRESCENDO2024Field-STEP.zip) |
| 2024-crescendo | 2024TeamVersion-CAD-Dwgs-ReadMes.zip | 38 | Other | Team Elements | [web](https://firstfrc.blob.core.windows.net/frc2024/FieldAssets/2024TeamVersion-CAD-Dwgs-ReadMes.zip) |
| 2024-crescendo | FIRST_IN_SHOW_CRESCENDO_FRC_Logos.zip | 30 | Other | Game Logos | [web](https://firstfrc.blob.core.windows.net/frc2024/FIRST_IN_SHOW_CRESCENDO_FRC_Logos.zip) |
| 2023-charged-up | 2023FieldDrawings.zip | 38 | Field drawing | Drawing package | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/2023FieldDrawings.zip) |
| 2023-charged-up | AllianceSelectionAnimation.mp4 | 74 | Other | Alliance Selection Animation Video | [web](https://firstfrc.blob.core.windows.net/frc2022/AllianceSelectionAnimation.mp4) |
| 2023-charged-up | CHARGEDUP2023Field-SOLIDWORKS.zip | 119 | Other | SOLIDWORKS | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/CHARGEDUP2023Field-SOLIDWORKS.zip) |
| 2023-charged-up | 2023TeamVersion-CAD-Dwgs-ReadMe.zip | 70 | Other | Team Elements | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/TeamVersions/2023TeamVersion-CAD-Dwgs-ReadMe.zip) |
| 2023-charged-up | WPIPlayingFieldImages.zip | 292 | Other | Photo Album | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/WPIPlayingFieldImages.zip) |
| 2023-charged-up | 2023VisionSampleImages.zip | 50 | Other | Vision Sample Images | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/2023VisionSampleImages.zip) |
| 2023-charged-up | xRC_Win_x64_v10.0a.zip | 112 | Other | Windows | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/xRC_Win_x64_v10.0a.zip) |
| 2023-charged-up | xRC_OSX_v10.0a.zip | 166 | Other | OSX | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/xRC_OSX_v10.0a.zip) |
| 2023-charged-up | xRC_Linux_v10.0a.zip | 202 | Other | Linux | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/xRC_Linux_v10.0a.zip) |
| 2023-charged-up | xRC_Linux_Server_v10.0a.zip | 116 | Other | Linux Server | [web](https://firstfrc.blob.core.windows.net/frc2023/FieldAssets/xRC_Linux_Server_v10.0a.zip) |
| 2023-charged-up | firstenergize-frc-chargedup-logos-guidelines-pdp.zip | 108 | Other | Game Logos | [web](https://firstfrc.blob.core.windows.net/frc2023/firstenergize-frc-chargedup-logos-guidelines-pdp.zip) |
| 2023-charged-up | FRC_2023_CNC_Router_Field_REV_Robotics_1.0.zip | 108 | Other | CNC files | [web](https://www.revrobotics.com/content/cad/FRC_2023_CNC_Router_Field_REV_Robotics_1.0.zip) |
| 2022-rapid-react | TE-22100.pdf | 29 | Field drawing | Drawing Packet (TE-22100) | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/TE-22100.pdf) |
| 2022-rapid-react | WPIPlayingFieldImages.zip | 351 | Other | Field Photo Album | [web](http://firstfrc.blob.core.windows.net/frc2022/FieldAssets/WPIPlayingFieldImages.zip) |
| 2022-rapid-react | AllianceSelectionAnimation.mp4 | 74 | Other | Alliance Selection Animation Video | [web](https://firstfrc.blob.core.windows.net/frc2022/AllianceSelectionAnimation.mp4) |
| 2022-rapid-react | RAPIDREACT2022Field-SOLIDWORKS.zip | 374 | Other | FIRST Official Model (SOLIDWORKS) | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/RAPIDREACT2022Field-SOLIDWORKS.zip) |
| 2022-rapid-react | RAPIDREACT2022Field-STEP.zip | 16 | Other | FIRST Official Model (STEP) | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/RAPIDREACT2022Field-STEP.zip) |
| 2022-rapid-react | FRCRapidReact2022-InventorandSTEP.zip | 124 | Other | Autodesk Inventor | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/FRCRapidReact2022-InventorandSTEP.zip) |
| 2022-rapid-react | Assembly1_Complex.zip | 223 | Other | complex | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/Assembly1_Complex.zip) |
| 2022-rapid-react | Assembly1_Simple.zip | 165 | Other | simple | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/Assembly1_Simple.zip) |
| 2022-rapid-react | Assembly2_Complex.zip | 15 | Other | complex | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/Assembly2_Complex.zip) |
| 2022-rapid-react | Assembly2_Simple.zip | 14 | Other | simple | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/Assembly2_Simple.zip) |
| 2022-rapid-react | Assembly3_Complex.zip | 11 | Other | complex | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/Assembly3_Complex.zip) |
| 2022-rapid-react | RapidReact_OculusQuest_AutomationDirect.zip | 113 | Other | Quest download | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/RapidReact_OculusQuest_AutomationDirect.zip) |
| 2022-rapid-react | RapidReact_SteamVR_AutomationDirect.zip | 213 | Other | SteamVR download | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/RapidReact_SteamVR_AutomationDirect.zip) |
| 2022-rapid-react | xRC_Linux_v7.0a.zip | 119 | Other | Linux | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/xRC_Linux_v7.0a.zip) |
| 2022-rapid-react | xRC_OSX_v7.0a.zip | 108 | Other | OSX | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/xRC_OSX_v7.0a.zip) |
| 2022-rapid-react | xRC_Win_x64_v7.0a.zip | 144 | Other | Windows | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/xRC_Win_x64_v7.0a.zip) |
| 2022-rapid-react | 2022VisionSampleImages.zip | 11 | Other | Vision Sample Images | [web](https://firstfrc.blob.core.windows.net/frc2022/FieldAssets/2022VisionSampleImages.zip) |
| 2022-rapid-react | 2022-game-logos.zip | 21 | Other | Game Logos | [web](https://firstfrc.blob.core.windows.net/frc2022/2022-game-logos.zip) |
| 2021-infinite-recharge-at-home | AllianceSelectionAnimation.mp4 | 74 | Other | Alliance Selection Animation Video | [web](https://firstfrc.blob.core.windows.net/frc2022/AllianceSelectionAnimation.mp4) |
| 2020-infinite-recharge | NASAFieldImages.zip | 5,161 | Other | NASA Field Images | [web](https://firstfrc.blob.core.windows.net/frc2020/PlayingField/NASAFieldImages.zip) |
| 2020-infinite-recharge | WPILibFieldImages.zip | 1,029 | Other | WPI Field Images | [web](https://firstfrc.blob.core.windows.net/frc2020/PlayingField/WPILibFieldImages.zip) |
| 2020-infinite-recharge | ADC_FRC2020_InfiniteRecharge_VR.zip | 231 | Other | AutomationDirect.com VR Experience | [web](https://firstfrc.blob.core.windows.net/frc2020/PlayingField/ADC_FRC2020_InfiniteRecharge_VR.zip) |
| 2020-infinite-recharge | FRC2020_AD-VR_SourceFiles.zip | 1,154 | Other | source files | [web](https://firstfrc.blob.core.windows.net/frc2020/PlayingField/FRC2020_AD-VR_SourceFiles.zip) |
| 2020-infinite-recharge | FRC-SimInsights.zip | 187 | Other | SimInsights Model | [web](https://firstfrc.blob.core.windows.net/frc2020/PlayingField/FRC-SimInsights.zip) |
| 2019-destination-deep-space | 2019_QA_Full_Archive.pdf | 18 | Other | Q&A | [web](https://firstfrc.blob.core.windows.net/frc2019/2019_QA_Full_Archive.pdf) |
| 2018-first-power-up | 2018_QA_Full_Archive.pdf | 16 | Other | Q&A | [web](https://firstfrc.blob.core.windows.net/frc2018/2018_QA_Full_Archive.pdf) |
| 2018-first-power-up | 2018FIRSTPOWERUP-SolidWorksModels.zip | 126 | Other | CAD Models, including all artwork | [web](https://firstfrc.blob.core.windows.net/frc2018/Drawings/2018FIRSTPOWERUP-SolidWorksModels.zip) |
| 2018-first-power-up | 2018FIRSTPOWERUP-360PhotosVideos.zip | 1,227 | Other | 360° Images | [web](https://firstfrc.blob.core.windows.net/frc2018/2018FIRSTPOWERUP-360PhotosVideos.zip) |
| 2017-first-steamworks | 2017_QA_Full_Archive.pdf | 25 | Other | Q&A | [web](https://firstfrc.blob.core.windows.net/frc2017/2017_QA_Full_Archive.pdf) |
| 2017-first-steamworks | 2017FieldComponents.pdf | 44 | Field drawing | Field Components | [web](https://firstfrc.blob.core.windows.net/frc2017/Drawings/2017FieldComponents.pdf) |
| 2016-first-stronghold | file_08.pdf | 117 | Field drawing | Field Components | [web](https://firstfrc.blob.core.windows.net/frc2016manuals/2016FieldComponents) |
| 2016-first-stronghold | Backgrounds_Stronghold_001.png | 11 | Other | Red Alliance | [web](https://firstfrc.blob.core.windows.net/frc2020/Backgrounds%2FStronghold_001.png) |
| 2014-aerial-assist | 2014-game-specific-field-drawings.pdf | 27 | Field drawing | Game Specific Drawings | [web](https://firstfrc.blob.core.windows.net/frcarchive/2014/2014-game-specific-field-drawings.pdf) |
| 2006-aim-high | KOP_CheckList_&_Photos-Rev_A.pdf | 37 | Other | Kit of Parts Checklist & Photo Album | [web](https://firstfrc.blob.core.windows.net/frcarchive/2006/KOP_CheckList_%26_Photos-Rev_A.pdf) |
