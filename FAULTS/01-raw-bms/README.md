# Raw BMS downloads

[Column key](../../README.md#screen-by-evidence) · [All topics](../README.md) · [Full atlas](../../README.md) · [Topic CSV](index.csv)

Select a timing label to download the original file. Sizes use decimal units. The sensor and actuator logs show changes in measured signals. None identifies a failed probe or switch by inspection.

### Before a signal change, voltage extreme or restart

| System and file | Raw BMS window | Repair cause | Signals and time coverage | Event and interpretation |
|---|:---:|:---:|---|---|
| **BYD HVS · home storage**<br>[S73 · C01](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431786#post4431786) · ZIP · 356 kB | [Pre-event](https://www.photovoltaikforum.com/core/file-download/525315/) | — | 96 cell voltages, pack current and voltage, state of charge (SOC) and temperature limits. 10,222 samples, median 5 s. | Four peaks on channel 58 are consistent with four overvoltage warnings after a provisional clock alignment. Compare the [history](https://www.photovoltaikforum.com/core/file-download/525434/) and [conversion](https://www.photovoltaikforum.com/core/file-download/525444/). |
| **BYD · four modules**<br>[S76 · C05](https://www.photovoltaikforum.com/thread/229480-byd-hvs-hvm-ladungs-balancing-sammelthread/?postID=4156686#post4156686) · ZIP · 307 kB | [Pre-event](https://www.photovoltaikforum.com/core/file-download/473787/) | — | 128 cell voltages, pack current and voltage, SOC and temperature limits. 5,905 samples, median 5 s. | Covers high and low voltage extremes on two different channels. No matching alarm or repair was verified. |
| **Industrial automated guided vehicle (AGV) · Case 2**<br>[S34 · Case 2 · CELL TEMP](https://zenodo.org/records/22731857) · CSV · 343.48 MB | [Pre-event](https://zenodo.org/records/22731857/files/AGV_Anomaly_Detection_Case2_Battery_Raw_Dataset.csv?download=1) | — | 2,907,136 rows. Two BMS IDs, eight voltage columns per ID, current, cell, MOS and IC temperatures, SOC and state of health. | Before paired temperature steps. Compare [Case 1 · 150 MB](https://zenodo.org/records/22731857/files/AGV_Anomaly_Detection_Case1_Battery_Raw_Dataset.csv?download=1) as a screening control. No probe IDs. |
| **BMW i3 · storage integration**<br>[S71 · Issue 3126](https://github.com/dalathegreat/Battery-Emulator/issues/3126#issuecomment-6313462727) · TXT · 4.63 MB | [Pre-event](https://github.com/user-attachments/files/33763238/can_log.txt) | — | CAN frames 0x1FA and 0x112. Contactor status, precharge, pack voltage and current before and after two restarts. | The first segment spans about 108 s. The operator changed a controller setting before the second restart. Both reset intervals have gaps. |
| **BYD Dolphin · pack integration**<br>[S72 · Issue 1043](https://github.com/dalathegreat/Battery-Emulator/issues/1043#issuecomment-2783028176) · TXT · 10.18 MB | [Pre-event](https://github.com/user-attachments/files/19631289/canlog.txt) | — | 11,139 CAN status frames at roughly 100 ms. Main feedback on 0x344 plus voltage and pack measurements. | Feedback falls at logger time 1116.227 s under a community Atto 3 mapping. The operator refreshed the logger. Mechanical position remains unknown. |

### Before repair

| System and file | Raw BMS window | Repair cause | Signals and time coverage | Event and interpretation |
|---|:---:|:---:|---|---|
| **Egyptian e-bike · 13S4P**<br>[S29](https://zenodo.org/records/24138446) · ZIP · 1.72 MB | [Pre-repair](https://zenodo.org/records/24138446/files/ebike-pack-dataset.zip?download=1) | Action | `raw/jk_001_before_repair.csv` has 1,305 rows. Use `cell08` for group 8. | All four cells in parallel group 8 were replaced. The measurements cannot isolate a single member. |
| **STABL · second-life storage**<br>[S30](https://zenodo.org/records/22281621) · [Study](https://arxiv.org/pdf/2609.04487#page=14) · ZIP · 19.52 MB | [Pre-repair](https://zenodo.org/records/22281621/files/martincornejo%2FBatteryRecursiveGPs.jl-v0.1.0.zip?download=1) | **Confirmed** | `yuasa/data/cycles/cell_voltages.csv` has 3,558 rows. Use `cell_voltage_1_6_1_1` and `cell_voltage_3_5_1_12`. Each channel measures a parallel pair. | Inspection located busbar contact faults at P1M6C1 and P3M5C12. Both connections were repaired. These are passive joints. |

### Incident time unknown

| System and file | Raw BMS window | Repair cause | Signals and time coverage | Event and interpretation |
|---|:---:|:---:|---|---|
| **AGV · accident**<br>[S34 · Accident AGV](https://zenodo.org/records/22731857) · CSV · 296.39 MB | **[Incident-linked](https://zenodo.org/records/22731857/files/Accident_AGV_Battery_Raw_Dataset.csv?download=1)** | — | 2,506,116 rows with eight voltage channels per BMS ID, current and temperatures. Separate BMS IDs 0 and 1 before sorting. | The accident time is missing. Both streams have time reversals, duplicate timestamps and gaps over 48 days. |
