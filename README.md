<div align="center">
  <p align="center">
    <img src="assets/batfa.png" alt="Battery Failure Atlas logo" width="430" />
  </p>
  <h1>Battery Failure Atlas</h1>
  <p>Curated by <a href="https://github.com/FrankSuperG">Feng Guo</a> · <a href="#research-collaboration">Research collaboration</a></p>
</div>

<p align="center">
  <a href="https://github.com/FrankSuperG/battery-failure-atlas/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/FrankSuperG/battery-failure-atlas" /></a>
  <a href="https://doi.org/10.5281/zenodo.25757644"><img alt="DOI 10.5281/zenodo.25757644" src="https://zenodo.org/badge/DOI/10.5281/zenodo.25757644.svg" /></a>
  <a href="https://github.com/FrankSuperG/battery-failure-atlas/actions/workflows/check.yml"><img alt="Check atlas" src="https://github.com/FrankSuperG/battery-failure-atlas/actions/workflows/check.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="Code license MIT" src="https://img.shields.io/badge/code-MIT-blue" /></a>
  <a href="https://creativecommons.org/licenses/by/4.0/"><img alt="Catalog license CC BY 4.0" src="https://img.shields.io/badge/catalog-CC--BY--4.0-blue" /></a>
  <img alt="70 sources" src="https://img.shields.io/badge/sources-70-2f855a" />
  <img alt="106 findings" src="https://img.shields.io/badge/findings-106-2b6cb0" />
</p>

**Battery Failure Atlas (BatFA)** is a searchable index of **battery failure data and diagnostic case studies**. Researchers and engineers can find raw battery management system (BMS) logs, compare field failures with controlled experiments, and check which diagnoses were supported by inspection or repair. Each entry links to the original source.

**Start with the evidence you need.** [Raw BMS and CAN recordings](#raw-bms-downloads) · [Gateway and controller logs](#gateway-and-controller-logs) · [Fault mechanisms](#how-battery-faults-appear-in-the-data) · [Timing and repair evidence](#screen-by-evidence)

## What This Atlas Provides

Version 1.0 covers **106 findings from 70 sources**. Of these, 94 describe field operation, service or system integration in vehicles, stationary storage, industrial equipment, medical devices and aerospace systems. The other 12 cover controlled laboratory tests.

| Browse by fault | Examples | Topic guide and CSV |
|---|---|---|
| [Cells, modules and connections](#cells-modules-and-connections) | Internal shorts, self-discharge, voltage imbalance, loose terminals, busbar faults and thermal runaway | [51 findings](FAULTS/04-cells-and-connections/) |
| [Sensors and measurement circuits](#sensors-and-measurement-circuits) | False imbalance alarms, thermistor faults, voltage acquisition errors and lost communication | [23 findings](FAULTS/02-sensors/) |
| [Actuators and switching](#actuators-and-switching) | Stuck contactors, damaged coils, blocked precharge, power loss and heater control faults | [19 findings](FAULTS/03-actuators/) |
| [Charging station faults](#charging-station-faults) | Interrupted charging, connector temperatures and protection events | [1 finding](FAULTS/05-charging/) |
| [Laboratory failure tests](#laboratory-failure-tests) | Penetration, soft shorts, overcharge, heating, propagation, venting and particle ejection | [12 findings](FAULTS/06-lab-tests/) |

**Looking for data to analyze?** Start with [8 downloadable BMS and CAN recordings](FAULTS/01-raw-bms/). Five include samples before a signal change, voltage extreme or restart. Two document operation before repair. One is linked to an accident whose time is unknown. The [download table](#raw-bms-downloads) lists signals, file sizes and time coverage. Five additional [gateway and controller files](#gateway-and-controller-logs) cover system-level alarms and switching problems. For studies of repair and diagnosis, browse [33 community cases](data/community.csv) or [13 findings with a failed cell position](data/indexed-field-failures.csv). These selections overlap.

[Full catalog](data/catalog.csv) · [Filter by timing and repair evidence](data/evidence-filter.csv) · [How to read the tables](#screen-by-evidence) · [Offline search](#faq)

## How Battery Faults Appear in the Data

**Why did the inverter report low battery voltage?** A cell can lose voltage under load, a connection can add resistance, a measurement can be wrong, or a switch can interrupt the power path. The diagram shows where these explanations differ and which observations help distinguish them.

![A cell stack feeds an inverter through a joint, fuse and contactor. Voltage taps feed the BMS, which commands the contactor. Compare terminal measurements, sensing channels and switching feedback.](assets/fault-paths.svg)

The diagram shows one cell voltage tap pair and a simplified switching circuit. The three classes describe the part of the system under study. A fault code alone cannot establish the failed component. The charging station data have mixed causes. Laboratory tests are grouped separately by experimental trigger.

- **Cells and connections** · Compare the [loose busbar joint in C28](#repairs-and-connection-faults) with the [voltage spread in C20](#cell-labels-and-fleet-data). Only the first has a reported physical finding and recovery.
- **Sensors and measurement** · [C21 and C31](#voltage-acquisition-and-false-imbalance) show disagreement between devices. At different locations or update times both readings can be valid.
- **Actuators and switching** · [C24 and C26](#contactor-feedback-and-precharge-logs) separate repeated commands from a reported switch state. Neither measures contact motion directly.

## Choose a Dataset

| Research goal | Start with | Why |
|---|---|---|
| Compare voltage peaks with alarms | [BYD HVS · C01](#raw-bms-downloads) | Check four channel 58 peaks against a separate warning log. Clock alignment is provisional. |
| Separate a sensing fault from cell imbalance | [U22 and CMU12](#voltage-acquisition-and-false-imbalance) | Compare the BMS indication with circuit inputs, outputs or a direct meter reading. |
| Compare inverter and battery alarms | [Seplos and Dyness](#gateway-and-controller-logs) | Inspect both readings before and during the same alarm, then follow the reported changes. |
| Decode contactor operation | [BMW i3 and BYD Dolphin](#contactor-feedback-and-precharge-logs) | One capture spans a restart with gaps. The other shows adjacent frames across a feedback change. |
| Study faults identified during maintenance | [E-bike and STABL](#repairs-and-connection-faults) | Compare a parallel group replacement with two inspected busbar repairs. |
| Train with position labels | [Xie and DeFault](#cell-labels-and-fleet-data) | Xie uses device and position keys. DeFault supplies short windows with column labels. |
| Investigate thermal propagation | [Field precursors](#overvoltage-imbalance-and-thermal-precursors) and [laboratory tests](#heating-venting-and-propagation) | Compare operating histories with known experimental triggers. |

## Screen by Evidence

Two columns help you decide whether a record fits your study. **Raw BMS window** tells you when recording took place. **Repair cause** tells you what inspection and repair established. Click a timing label to download the file from its provider. Gateway exports, controller messages and service readings appear in the evidence columns even when the raw BMS column shows a dash.

| System | Raw BMS window | Repair cause | What you can establish |
|---|---|---|---|
| [Seplos storage · C21](#gateway-and-controller-logs) | — | Action | The gateway recorded an inverter alarm and battery monitor readings. Multiple changes preceded reported recovery. |
| [Automated guided vehicle (AGV) accident](#raw-bms-downloads) · 296 MB | **[Incident-linked](https://zenodo.org/records/22731857/files/Accident_AGV_Battery_Raw_Dataset.csv?download=1)** | — | The filename links this log to an accident. The deposit gives no incident time or initiating cell. |
| [STABL storage](#repairs-and-connection-faults) · 19.5 MB | [Pre-repair](https://zenodo.org/records/22281621/files/martincornejo%2FBatteryRecursiveGPs.jl-v0.1.0.zip?download=1) | **Confirmed** | Field inspection traced two anomalies to busbar contacts. Both were fixed. The recording already shows the anomalies. |
| [BMW i3 · C04](#repairs-and-connection-faults) | — | **Owner** | Blown high-voltage fuse. The short CAN logs start during the symptom. |
| [i-MiEV · C12](#repairs-and-connection-faults) | — | **Owner** | Loose nut at terminal 53. The owner reported recovery and provided spot readings. |

- **Raw BMS window** gives the timing of a downloadable recording. **Pre-event** (5) includes samples before a signal change, extreme or restart. **Pre-repair** (2) may already show the fault. **Incident-linked** (1) has no verified incident time.
- **Repair cause** distinguishes **Confirmed** (1 documented inspection and targeted repair), **Owner** (4 self-reported physical findings with recovery) and **Action** (28 interventions that do not isolate the cause by repair alone). A bench diagnosis can still identify a component.
- **—** means the required evidence was not verified. **N/A** marks controlled tests. Counts refer to findings. A single system may have several findings.

**Timing matters for prediction.** The AGV log cannot establish a warning time. The STABL study identifies two faulty busbar contacts, and both anomalies are already visible in the recording. No case in this release combines a verified pre-failure trace with a repair-confirmed cause on the same system.

**How to read the index.** S-numbers identify sources. C01–C33 identify community cases. Other keys identify reports, vehicles or tests. Follow the links in the first column to the original evidence. A *listed* series has a public description but its contents were not checked. A *plot* or *summary* means no corresponding numeric trace was verified. Owner repairs are self-reported.

## Raw BMS downloads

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

## Gateway and controller logs

These five files complement the eight BMS downloads. The gateway exports show measurements before an **inverter alarm**. They combine devices with potentially different update times. The control logs start during a reported problem. None establishes a physical failure time.

> **Data handling.** The first C21 CSV and the C22 workbook contain device serial numbers at the source. Keep originals local. Omit identifiers from extracts and check the provider’s terms before sharing any data.

| System and case | Direct downloads | What to look for |
|---|---|---|
| [Seplos · C21](#voltage-acquisition-and-false-imbalance) | [16:30 CSV · 28 kB](https://community.victronenergy.com/uploads/short-url/qz6u0BpHIROuLrIbXtDta0UOexp.csv) · [22:22 CSV · 51 kB](https://community.victronenergy.com/uploads/short-url/dLPK5han2ly3c2gxQgLuqp9k4nl.csv) | Compare the VE.Bus voltage with Battery Monitor 512 on line 10 of the earlier file. The first inverter alarm appears on line 14. |
| [Dyness · C22](#voltage-acquisition-and-false-imbalance) | [Workbook ZIP · 302 kB](https://community.victronenergy.com/uploads/short-url/6F77EQbC1viXGOOT77zs3Bv1L7e.zip) | Compare worksheet rows 165–166. The inverter alarm and ripple warning appear together while the battery monitor reports no low-voltage alarm. |
| [MEB · C24](#contactor-feedback-and-precharge-logs) | [Controller TXT · 14 kB](https://github.com/user-attachments/files/21822363/log_00-00-29.txt) | Count start and disable messages. The log starts during repeated precharge attempts. |
| [FoxESS EP11 · C25](#temperature-current-and-communication) | [CAN TXT · 12 kB](https://github.com/user-attachments/files/26032906/canlog_00-26-51.txt) | Inspect RX0 frames with ID `1872` alongside the driver change. The alarm time is unknown. |

[Browse all checked community files](data/community-files.csv) · [Reproduce these observations](METHODS.md#gateway-and-controller-recordings)

## Sensors and measurement circuits

[Voltage and imbalance](#voltage-acquisition-and-false-imbalance) · [Temperature, current and communication](#temperature-current-and-communication)

### Voltage acquisition and false imbalance

A high or low BMS value can arise between the cell terminals and the recorded signal. The strongest component evidence here comes from comparing actual cell voltages with the inputs and outputs of the sensing circuit.

| System and source | Raw BMS window | Repair cause | Evidence available | What was localized |
|---|:---:|:---:|---|---|
| **Seplos · AC transfer**<br>[S91 · C21](https://community.victronenergy.com/t/multiplus-ii-shutdown-on-low-battery-with-fully-charged-seplos-lifepo/49681/75)<br>[Logs and initial report](https://community.victronenergy.com/t/multiplus-ii-shutdown-on-low-battery-with-fully-charged-seplos-lifepo/49681/1) · [Operating changes](https://community.victronenergy.com/t/multiplus-ii-shutdown-on-low-battery-with-fully-charged-seplos-lifepo/49681/55) | — | Action | Two VRM exports. At 16:35:20 the [first CSV](https://community.victronenergy.com/uploads/short-url/qz6u0BpHIROuLrIbXtDta0UOexp.csv) shows 23.46 V at VE.Bus and 53.34 V at the battery monitor. The [later CSV](https://community.victronenergy.com/uploads/short-url/dLPK5han2ly3c2gxQgLuqp9k4nl.csv) also contains alarm rows. | The owner reported better operation after wiring and setting changes, then success with a different inverter. The cause of the discrepancy is unresolved. |
| **Dyness · inverter shutdown**<br>[S92 · C22](https://community.victronenergy.com/t/low-battery-voltage-error-on-multiplus-ii-10000-140-with-dyness-dl5-0c-batteries-with-heating/46525/15)<br>[Initial report](https://community.victronenergy.com/t/low-battery-voltage-error-on-multiplus-ii-10000-140-with-dyness-dl5-0c-batteries-with-heating/46525/1) · [Workbook post](https://community.victronenergy.com/t/low-battery-voltage-error-on-multiplus-ii-10000-140-with-dyness-dl5-0c-batteries-with-heating/46525/9) | — | Action | [Gateway workbook](https://community.victronenergy.com/uploads/short-url/6F77EQbC1viXGOOT77zs3Bv1L7e.zip) with 1,009 timestamped rows. All 40 inverter low-battery alarm rows show a DC ripple warning and a clear battery monitor low-voltage flag. | The owner changed the battery cables and removed a current transformer, then reported nearly 30 hours without recurrence. The two effects cannot be separated. |
| **BMV-712 · house bank**<br>[S100 · C30](https://community.victronenergy.com/t/bmv-712-smart-showing-9-87v-when-battery-bank-is-actually-13-2v-what-s-wrong/31531/10)<br>[Display swap](https://community.victronenergy.com/t/bmv-712-smart-showing-9-87v-when-battery-bank-is-actually-13-2v-what-s-wrong/31531/3) · [Meter location](https://community.victronenergy.com/t/bmv-712-smart-showing-9-87v-when-battery-bank-is-actually-13-2v-what-s-wrong/31531/7) | — | Action | A second monitor also showed about 9.8 V. A multimeter read 13.2 V at the battery. | The owner reported normal operation after shunt replacement. The account cannot separate shunt electronics from a change at the connections. |
| **Pylontech · remote sensing**<br>[S101 · C31](https://community.victronenergy.com/t/multiplus-ii-measures-6v-higher-than-pylontech-bms/59243/14)<br>[Initial conditions](https://community.victronenergy.com/t/multiplus-ii-measures-6v-higher-than-pylontech-bms/59243/1) | — | Action | Reported inverter and BMS readings changed from 57.62 and 51.65 V to 51.68 and 51.63 V. | Changing the sensing configuration reduced disagreement from 5.97 to 0.05 V. No independent reference establishes absolute accuracy. |
| **SmartShunt · serial interface**<br>[S102 · C32](https://community.victronenergy.com/t/high-voltages-being-reported-by-smart-shunt/18562/5)<br>[Initial reading](https://community.victronenergy.com/t/high-voltages-being-reported-by-smart-shunt/18562/1) | — | Action | The owner reported more than 250 V on a 12 V system. The displayed value fell when the serial interface was disconnected and rose when reconnected. | An adapter change reportedly improved the reading. No physical overvoltage was verified. |
| **Medical battery · U22**<br>[S56 · 20778765](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=20778765&pc=DSQ) | — | Action | A battery swap cleared the alarm. Return testing found normal cell voltages and IC inputs. | Damage to sensing IC U22 distorted outputs 2 and 3, creating a false imbalance. |
| **Medical battery · B0003**<br>[S56 · 20095962](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=20095962&pc=DSQ) | — | Action | All charger slots indicated trouble. A new battery was issued. Return inspection found charged cells and normal IC inputs. | The manufacturer found damaged U22 outputs on channels 2 and 3. |
| **Medical battery · B0003**<br>[S56 · 21414705](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=21414705&pc=DSQ) | — | Action | A battery swap cleared the alarm. The returned battery reproduced it with abnormal U22 outputs and nominal inputs. | Affected channels and the cause of the IC anomaly remain unresolved. |
| **Mitsubishi i-MiEV · CMU12**<br>[S77 · C06](https://myimiev.com/threads/cmu-reporting-battery-cell-temp-of-57-deg-solved.5045/#post-44806)<br>[Symptoms](https://myimiev.com/threads/cmu-reporting-battery-cell-temp-of-57-deg-solved.5045/#post-44708) | — | Action | [Meter check](https://myimiev.com/threads/cmu-reporting-battery-cell-temp-of-57-deg-solved.5045/#post-44718) near 3.88 V versus 4.095 and 3.695 V on V85–86. T64–66 showed 57 °C versus about 7 °C elsewhere. | The owner reported recovery after work on both a fuse and a chip on the cell monitoring unit (CMU). Either intervention could have mattered. |
| **Peugeot iOn · P1A52**<br>[S78 · C07](https://myimiev.com/threads/help-for-peugeot-ion-2012-that-doesnt-work-solved.5761/page-3#post-52680)<br>[Channel discussion](https://myimiev.com/threads/help-for-peugeot-ion-2012-that-doesnt-work-solved.5761/page-3#post-52546) | — | Action | [Scan](https://myimiev.com/threads/help-for-peugeot-ion-2012-that-doesnt-work-solved.5761/#post-51838) and load-dependent implausible readings on module 1 channels 4, 6 and 8. | Replacing CMU01 reportedly restored operation. The operator altered some readings during troubleshooting. |
| **i-MiEV · CALB conversion**<br>[S89 · C19](https://myimiev.com/threads/calb128-upgrade-cmu-problems-solved.6328/page-2#post-58866)<br>[Initial incident](https://myimiev.com/threads/calb128-upgrade-cmu-problems-solved.6328/#post-58765) | — | Action | [Fuse inspection](https://myimiev.com/threads/calb128-upgrade-cmu-problems-solved.6328/#post-58777) and [board repair](https://myimiev.com/threads/calb128-upgrade-cmu-problems-solved.6328/#post-58828) during a retrofit. | One burnt fuse was reported. Later mapping and measurement issues prevent attribution to a single part. |
| **EV discharge · C3**<br>[S67 · C3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648163/#fig3) | — | — | Published Figure 3 shows an upward spike on channel 31 at sample 3600. | The authors attribute the spike to acquisition error. Earlier downward steps in the same trace have a separate interpretation. |
| **Korean storage systems**<br>[S70 · BMS connector](https://www.mdpi.com/2571-6255/6/10/389) | — | — | Published connector inspection and voltage plots, Figures 11–12. | Shorting between fire-damaged pins can create large spikes after onset. This is secondary damage. |

### Temperature, current and communication

| System and source | Raw BMS window | Repair cause | Evidence available | What was localized |
|---|:---:|:---:|---|---|
| **Cerbo GX MK2 · temperature inputs**<br>[S99 · C29](https://community.victronenergy.com/t/cerbo-gx-temp-sensor-inputs-not-working/20203/8)<br>[Initial setup](https://community.victronenergy.com/t/cerbo-gx-temp-sensor-inputs-not-working/20203/1) · [Probe checks](https://community.victronenergy.com/t/cerbo-gx-temp-sensor-inputs-not-working/20203/4) | — | Action | The installer reported no voltage at the input terminals and no probe detection. Four probes registered on a replacement gateway. | The probes monitored an equipment compartment. The failure was localized only to the gateway installation, outside the pack. |
| **FoxESS EP11 · monitoring**<br>[S95 · C25](https://github.com/dalathegreat/Battery-Emulator/pull/2710)<br>[Initial symptoms](https://github.com/dalathegreat/Battery-Emulator/issues/1664) · [Profile change and log](https://github.com/dalathegreat/Battery-Emulator/issues/1664#issuecomment-4069566783) | — | Action | A revised controller profile cleared an overvoltage indication. The [later CAN capture](https://github.com/user-attachments/files/26032906/canlog_00-26-51.txt) contains 235 RX0 and 31 TX1 frames. | The operator still reported a missing-battery alarm and no closure. A merged driver change addresses keep-alive and voltage limits. No successful retest on this unit was verified. |
| **AGV · CELL TEMP**<br>[S34 · Case 2 · CELL TEMP](https://zenodo.org/records/22731857) | [Pre-event](https://zenodo.org/records/22731857/files/AGV_Anomaly_Detection_Case2_Battery_Raw_Dataset.csv?download=1) | — | Raw CSV. Each BMS ID has eight steps of at least 5 °C within 60 s. Largest changes were 12.11 and 12.18 °C. | The two streams change 2–3 s apart. Physical heating, channel selection and acquisition effects remain possible. |
| **BYD HVS · historical alarms**<br>[S73 · C02](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431786#post4431786)<br>[Native history](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431741#post4431741) | — | — | [Native events](https://www.photovoltaikforum.com/core/file-download/525434/). Six temperature fault rows also flag BIC communication loss. One adds a voltage sampling cable flag. | These snapshots predate the C01 recording. No continuous pre-alarm trace or probe number is available for these flags. |
| **BYD HVS · Fronius code 29**<br>[S79 · C08](https://www.photovoltaikforum.com/thread/227223-fronius-gen24-byd-hvs-fehler-untertemperatur-beim-laden/?postID=4115931#post4115931)<br>[Recurrence](https://www.photovoltaikforum.com/thread/227223-fronius-gen24-byd-hvs-fehler-untertemperatur-beim-laden/?postID=3893570#post3893570) | — | Action | [Charging alert](https://www.photovoltaikforum.com/thread/227223-fronius-gen24-byd-hvs-fehler-untertemperatur-beim-laden/?postID=3733075#post3733075) and [owner follow-up](https://www.photovoltaikforum.com/thread/227223-fronius-gen24-byd-hvs-fehler-untertemperatur-beim-laden/?postID=4115878#post4115878). | No recurrence reported after the top controller was replaced. The specific sensing element remains unknown. |
| **BYD HVS · channel 19**<br>[S79 · C14](https://www.photovoltaikforum.com/thread/227223-fronius-gen24-byd-hvs-fehler-untertemperatur-beim-laden/?postID=4115888#post4115888)<br>[Report](https://www.photovoltaikforum.com/thread/227223-fronius-gen24-byd-hvs-fehler-untertemperatur-beim-laden/?postID=4115817#post4115817) | — | — | A second owner in the same thread reported about 45 °C at module 2, local channel 7, versus 18–20 °C elsewhere. | No repair result for this system. The C08 outcome belongs to a different owner. |
| **Medical device · PCU 8015**<br>[S56 · 23892073](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=23892073&pc=FRN) | — | — | Service log summary, code 120.4610. | A technician diagnosed a failed thermistor. Replacement was recommended. Completion is unverified. |
| **Space Shuttle · STS-68**<br>[S60 · STS-68](https://ntrs.nasa.gov/api/citations/19960001493/downloads/19960001493.pdf#page=21) | — | — | The indicated temperature of the left System A battery fell off scale to 18 °F. Voltage and current stayed stable (pp. 21–22 of the PDF). | An intermittent open in the measurement path was suspected. The report does not isolate a failed element. |
| **Honda · 12 V battery**<br>[S57 · 17V418000](https://static.nhtsa.gov/odi/rcl/2017/RMISC-17V418-5009.pdf) | — | — | Recall file. Four US thermal reports associated with the negative-cable battery sensor. | Moisture shorted the sensor circuit board. The failure was localized to the sensing assembly. |
| **Nissan · current sensing**<br>[S57 · 24V560000](https://static.nhtsa.gov/odi/rcl/2024/RMISC-24V560-1690.pdf#page=4) | — | — | Recall file. Nissan reported 16 warranty cases. Seven returned parts showed no abnormality. | A gap in motor current ripple frequency at certain high speeds could trigger a false diagnosis. The remedy addressed inverter software. |

## Actuators and switching

[Contactor logs](#contactor-feedback-and-precharge-logs) · [Inspections and recalls](#contactor-inspection-replacement-and-recalls) · [Charge switches and heaters](#charge-switches-and-heaters)

### Contactor feedback and precharge logs

Power loss can occur when a controller blocks precharge, a fuse opens, an interlock changes or a contactor fails. These logs provide different ways to distinguish those possibilities.

| System and source | Raw BMS window | Repair cause | Available recording | Diagnostic limit |
|---|:---:|:---:|---|---|
| **BMW i3 · Solax**<br>[S71 · Issue 3126](https://github.com/dalathegreat/Battery-Emulator/issues/3126#issuecomment-6313462727) | [Pre-event](https://github.com/user-attachments/files/33763238/can_log.txt) | — | CAN log. 109 frames indicate engaged and unblocked. After the restarts, 142 and 125 frames indicate open and blocked. | Median current changed from 7.8 A to 0 A. Reset gaps prevent locating the switching instant or proving coil failure. |
| **BYD Dolphin**<br>[S72 · Issue 1043](https://github.com/dalathegreat/Battery-Emulator/issues/1043#issuecomment-2783028176) | [Pre-event](https://github.com/user-attachments/files/19631289/canlog.txt) | — | CAN log. Byte 0 bit 7 rises at 2.609 s and falls between 1116.127 and 1116.227 s. | Commanded shutdown, protection and a test stop remain possible. There is no independent auxiliary contact measurement. |
| **MEB · precharge retries**<br>[S94 · C24](https://github.com/dalathegreat/Battery-Emulator/pull/1439)<br>[Report and log](https://github.com/dalathegreat/Battery-Emulator/issues/1432) | — | — | The [controller log](https://github.com/user-attachments/files/21822363/log_00-00-29.txt) contains 70 start and 71 disable messages from 27.080 to 29.180 s. | The merged change prevents automatic retries after a failure. The messages cannot count physical relay cycles. No same-unit retest was verified. |
| **Tesla Model 3 · Fronius Verto**<br>[S96 · C26](https://github.com/dalathegreat/Battery-Emulator/issues/2129#issuecomment-4129009410)<br>[State excerpt](https://github.com/dalathegreat/Battery-Emulator/issues/2129) | — | Action | The controller reported the positive side stuck open at 125.001 and 126.001 s. The owner reported closure after replacing the power conversion system. | The owner later described an inverter interruption with the pack contactors still closed. This case and C03 have different operators and inverters. |
| **Tesla Model 3 · Deye**<br>[S74 · C03](https://github.com/dalathegreat/Battery-Emulator/issues/2257#issuecomment-4355109625) | — | Action | [Controller log](https://github.com/dalathegreat/Battery-Emulator/issues/2257#issuecomment-4318440299) with 38 samples. A [separate excerpt](https://github.com/dalathegreat/Battery-Emulator/issues/2257#issuecomment-4318548139) indicates positive side stuck open in 8 of 11 samples. | Closure reportedly returned after power conversion system replacement. The interlock and low-voltage supply also changed. |
| **SMA SBS 2.5**<br>[S85 · C15](https://github.com/dalathegreat/Battery-Emulator/issues/1959#issuecomment-3797011480)<br>[Pairing capture](https://github.com/dalathegreat/Battery-Emulator/issues/1959#issuecomment-3765903788) | — | — | [Inverter trace](https://github.com/user-attachments/files/24699269/HVS_Pairing_Start-4-CanStocktNachContaktorsClosing.trc.txt). 726 pairing frames, none with ID 0x610. | A firmware change resolved pairing. A later isolation-related contactor opening cannot be synchronized with this trace. |

For a similar symptom caused by a reported **high-voltage fuse**, see BMW i3 C04 under [repairs](#repairs-and-connection-faults).

### Contactor inspection, replacement and recalls

| System and source | Raw BMS window | Repair cause | Evidence available | What the evidence supports |
|---|:---:|:---:|---|---|
| **Nissan Leaf · relay drive**<br>[S93 · C23](https://github.com/dalathegreat/Battery-Emulator/issues/488#issuecomment-2417533292)<br>[Initial setup](https://github.com/dalathegreat/Battery-Emulator/issues/488) · [Control readings](https://github.com/dalathegreat/Battery-Emulator/issues/488#issuecomment-2393476623) | — | Action | The operator saw the external solid-state relay indicator light at 3.22 V but reported switching only near 3.85 V. | Switching reportedly worked for a week after relay replacement. Interface compatibility and a component defect remain possible. |
| **Lynx BMS NG · return inspection**<br>[S103 · C33](https://community.victronenergy.com/t/high-soc-and-low-voltage-alarm-shutdown/51991/10)<br>[Initial report](https://community.victronenergy.com/t/high-soc-and-low-voltage-alarm-shutdown/51991/1) · [No closure](https://community.victronenergy.com/t/high-soc-and-low-voltage-alarm-shutdown/51991/8) | — | — | The operator reported a shutdown at 96% SOC, a 13.29 V reading just beforehand and later failure to close. | The owner relayed a distributor diagnosis at BMS level. Replacement was pending. Neither contactor damage nor recovery was verified. |
| **Toyota RAV4 EV · BMS_f073**<br>[S80 · C09](https://www.myrav4ev.com/threads/how-to-test-hv-contactors-bms_f073.2871/#post-34767)<br>[Alert](https://www.myrav4ev.com/threads/how-to-test-hv-contactors-bms_f073.2871/#post-33871) | — | Action | Owner measured 1.3 Ω across one nominally open contactor and later drove after contactor and service-disconnect work. | The reported resistance is anomalous. Test conditions, pole and welding remain unverified. |
| **Toyota RAV4 EV · restart failure**<br>[S81 · C10](https://www.myrav4ev.com/threads/1063-check-ev-but-no-tpd-alerts.2918/#post-34429)<br>[Symptoms](https://www.myrav4ev.com/threads/1063-check-ev-but-no-tpd-alerts.2918/#post-34290) · [Code interpretation](https://www.myrav4ev.com/threads/1063-check-ev-but-no-tpd-alerts.2918/#post-34302) | — | Action | [Diagnostic screen](https://www.myrav4ev.com/threads/1063-check-ev-but-no-tpd-alerts.2918/#post-34301), BMS_f073 discussion and replacement report. | Normal operation reportedly returned after replacing both contactors. No pole-level inspection. |
| **Toyota RAV4 EV · charging alert**<br>[S82 · C11](https://www.myrav4ev.com/threads/my-new-check-ev-message-pop-up-bms_f038.2825/page-4#post-34011)<br>[First report](https://www.myrav4ev.com/threads/my-new-check-ev-message-pop-up-bms_f038.2825/#post-33396) · [Diagnostic discussion](https://www.myrav4ev.com/threads/my-new-check-ev-message-pop-up-bms_f038.2825/#post-33400) | — | Action | BMS_f038 discussion, repeated switching sounds and [replacement](https://www.myrav4ev.com/threads/my-new-check-ev-message-pop-up-bms_f038.2825/page-3#post-33774). | The owner drove regularly for five to six weeks after replacement. No continuous diagnostic trace. |
| **Toyota RAV4 EV · separate teardown**<br>[S87 · C17](https://www.myrav4ev.com/threads/hv-battery-contactor-actuation.2533/#post-30185) | — | — | A respondent describes welding between the moving contact and one fixed contact. | No matching vehicle trace. This account cannot establish welding in C09–C11. |
| **Ford · junction box**<br>[S57 · RQ23-004](https://static.nhtsa.gov/odi/inv/2023/INOA-RQ23004-4752.PDF#page=2) | — | — | US investigation with 12 complaints about overheating or sticking after an earlier remedy. | Complaint allegations can overlap the event set below. |
| **Ford · loss of propulsion**<br>[S57 · 23V687000](https://static.nhtsa.gov/odi/rcl/2023/RMISC-23V687-5070.pdf) | — | — | Manufacturer chronology with 107 reports of overheating after action 22S41. | Main contactors in the high-voltage junction box are implicated. Event counts do not measure switch failure rates. |
| **Contactor 1089334-01-K**<br>[S57 · 25V690000](https://static.nhtsa.gov/odi/rcl/2025/RCLRPT-25V690-9693.pdf#page=3) | — | — | Recall report, 26 field reports. High coil resistance and failure to engage prevented drive enable. | Poor coil termination can also cause opening in motion. Individual traces are unavailable. |
| **Sensata GV351RPXX**<br>[S57 · 26E023000](https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26E023-4127.pdf#page=3) | — | — | Recall report, eight packs with stuck-open behavior. | An out-of-specification coil terminal bend was identified. The report's chronology contains a date conflict. |

### Charge switches and heaters

| System and source | Raw BMS window | Repair cause | Evidence available | Diagnostic limit |
|---|:---:|:---:|---|---|
| **Medical battery · charge switch**<br>[S56 · 10319497](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10319497&pc=DSQ) | — | Action | The battery was exchanged. Return testing found the zero-volt charge switch (ZVCHG) enabled unexpectedly with charge and discharge paths inhibited. | The follow-up favored connector geometry for the field disconnect. No operating log was available. |
| **Medical battery · loss of output**<br>[S56 · 10183726](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10183726&pc=DSQ) | — | Action | The battery was exchanged. The returned pack could not supply power and showed an unintended ZVCHG state. | The supplement favored a connector problem. Earlier log entries concerned other power sources. |
| **NASA Terra · heater control**<br>[S59 · BBAT-QHTR](https://ntrs.nasa.gov/api/citations/20100021395/downloads/20100021395.pdf#page=4) | — | — | Flight plots include a pre-event baseline, temperatures and heater pulse widths around saturation in groups 4, 5, 8 and 9. | Control was lost. Command saturation alone cannot establish delivered heat or a failed heater element. |

## Cells, modules and connections

[Labeled datasets](#cell-labels-and-fleet-data) · [Repairs](#repairs-and-connection-faults) · [Thermal precursors](#overvoltage-imbalance-and-thermal-precursors) · [Numbered positions](#reported-failures-at-numbered-positions) · [Fires and damage](#damage-fires-and-uncertain-origins)

### Cell labels and fleet data

The key distinction is the unit of the label. A vehicle-level anomaly can support screening. Identifying a specific cell requires a label tied to a position within the same device, snapshot or test.

| Dataset | Raw BMS window | Repair cause | Available data | Fault labels and limits |
|---|:---:|:---:|---|---|
| **Xie · battery swapping**<br>[S26](https://zenodo.org/records/18328701) · [Study](https://doi.org/10.1016/j.xcrp.2026.103154) | — | — | [Archive](https://zenodo.org/records/18328701/files/DataForPub.rar?download=1). Full feature table for 131,269 device filenames and a predefined raw subset for 271 filenames. | Micro-short circuit. The full CSV and JSON agree on 262 positive positions across 249 filenames. Predefined exports give 24 or 26 positives with 23 in common. |
| **Li · DeFault · internal short**<br>[S27](https://zenodo.org/records/23980122) · [Study](https://doi.org/10.1016/j.ensm.2026.105638) | — | — | [Archive](https://zenodo.org/records/23980122/files/Data%20%26%20Code.rar?download=1). 3,407 paired snapshots from a study of 99 vehicles. Each has 50 samples × 14 voltage channels and 14 numeric labels. | Internal short circuits reported in 23 vehicles. The mapping from numeric code to mechanism remains unresolved. |
| **Li · DeFault · self-discharge**<br>[S27](https://zenodo.org/records/23980122) · [Study](https://doi.org/10.1016/j.ensm.2026.105638) | — | — | The same snapshot release. The provider reports 3,408 segments, one more than the paired files found. | Abnormal self-discharge in 42 vehicles. Some may also have internal shorts. The counts cannot be added. |
| **Cao · EV investigations**<br>[S31](https://zenodo.org/records/10656500) · [Study](https://www.nature.com/articles/s41467-025-56832-8) | — | — | 515 vehicles, about 18.2 million records of voltage, current, temperature, SOC and mileage. Only [GIS.zip · 389 MB](https://zenodo.org/records/10656500/files/GIS.zip?download=1) was inspected. | Internal shorts, electrolyte leakage and thermal runaway. GIS contains 41 groups of serialized tensors. No public event-to-cell key was verified. |
| **Zhang · DyAD**<br>[S15](https://doi.org/10.6084/m9.figshare.23659323) · [Study](https://www.nature.com/articles/s41467-023-41226-5) | — | — | Listed EV charging segments for 347 vehicles. 55 flagged, 292 normal. | Lithium plating, overheating, abnormal voltage or limited range. The release pools several diagnoses. Limited range alone is inconclusive. |
| **EVBattery · three fleets**<br>[S32](https://doi.org/10.6084/m9.figshare.23301881) · [Study](https://arxiv.org/pdf/2201.12358#page=4) | — | — | Listed charging records for 464 vehicles. The three fleets contain 31, 1 and 16 flagged vehicles. | Vehicle labels relate to fire or lithium plating reports. Cases may overlap DyAD. |
| **VW ID.3 · cutoff**<br>[S28](https://mediatum.ub.tum.de/1765567) · [Study](https://arxiv.org/pdf/2508.15517#page=11) | — | — | Listed voltage channels, cutoff voltage and usable capacity for a vehicle with one defective unit. | The unit reaches cutoff early, limiting usable capacity. The physical cell mapping is uncertain. |
| **Chevrolet Bolt · standalone pack**<br>[S90 · C20](https://github.com/finepos/bolt-bicm-empirical-data/tree/25eeb0fb9f64f35867adcc65f268625c9b1b78a7) · [Notes](https://github.com/finepos/bolt-bicm-empirical-data/blob/25eeb0fb9f64f35867adcc65f268625c9b1b78a7/README.md) | — | — | [Extreme events](https://raw.githubusercontent.com/finepos/bolt-bicm-empirical-data/25eeb0fb9f64f35867adcc65f268625c9b1b78a7/03_extreme_imbalance_events.csv), [recovery](https://raw.githubusercontent.com/finepos/bolt-bicm-empirical-data/25eeb0fb9f64f35867adcc65f268625c9b1b78a7/10_recovery_event_2026-05-09_trace.csv) and [balance status](https://raw.githubusercontent.com/finepos/bolt-bicm-empirical-data/25eeb0fb9f64f35867adcc65f268625c9b1b78a7/01_pid_431C_balance_status_log.csv). | Position 49 is lowest in 1,980 selected extreme rows and 107 of 242 recovery rows. The vehicle controller was absent. Recurrence alone cannot diagnose a cell. |

### Repairs and connection faults

**Before repair** can mean the fault is already present throughout the recording. The two most useful comparisons here are replacement of a parallel group and repair of a busbar contact.

| System and source | Raw BMS window | Repair cause | Evidence available | What changed |
|---|:---:|:---:|---|---|
| **Egyptian e-bike · 13S4P**<br>[S29](https://zenodo.org/records/24138446) | [Pre-repair](https://zenodo.org/records/24138446/files/ebike-pack-dataset.zip?download=1) | Action | Before and after logs. The pre-repair file has 1,305 rows with a group 8 voltage. | All four cells in parallel group 8 were replaced. The measurements cannot isolate a single member. |
| **STABL · second-life storage**<br>[S30](https://zenodo.org/records/22281621) · [Study](https://arxiv.org/pdf/2609.04487#page=14) | [Pre-repair](https://zenodo.org/records/22281621/files/martincornejo%2FBatteryRecursiveGPs.jl-v0.1.0.zip?download=1) | **Confirmed** | Voltage archive. Both affected channels are populated in 3,558 rows. Each monitors two parallel cells. | Inspection located busbar contact faults at P1M6C1 and P3M5C12. Both connections were repaired. These are passive joints. |
| **RWTH M5BAT · Pb1**<br>[S47 · 2023-08-10](https://publications.rwth-aachen.de/record/1038622) · [Study](https://www.mdpi.com/1996-1073/19/17/4141) | — | Action | Listed 4.33 GB archive of one-second string current, voltage, energy and temperature measurements. | A high-resistance cell repeatedly tripped protection. Bypass changed 300S to 299S. Voltage monitoring covered three-cell groups. |
| **MultiPlus · DC cable**<br>[S97 · C27](https://community.victronenergy.com/t/at-full-charge-multiplus-is-giving-low-battery-alarm-battery-low-voltage-shutting-down/34366/4)<br>[Report and readings](https://community.victronenergy.com/t/at-full-charge-multiplus-is-giving-low-battery-alarm-battery-low-voltage-shutting-down/34366/1) | — | **Owner** | Low-voltage shutdown under load. The owner cited 12.85 V at the battery and 12.15 V at the inverter. | A corroded wire between the main switch and main fuse was replaced. The owner reported recovery. |
| **Caravan · positive busbar**<br>[S98 · C28](https://community.victronenergy.com/t/new-multiplus-setup-advice-not-sure-if-this-is-charging-the-battery/58101/4)<br>[Initial symptoms](https://community.victronenergy.com/t/new-multiplus-setup-advice-not-sure-if-this-is-charging-the-battery/58101/1) | — | **Owner** | The owner measured 13.27 V at the battery and 0.66 V at the inverter. A nut between the 300 A fuse and busbar was loose. | After tightening the joint the owner measured 13.27 V at the inverter and observed charging. These are spot readings. |
| **BMW i3 · high-voltage fuse**<br>[S75 · C04](https://github.com/dalathegreat/Battery-Emulator/issues/2313#issuecomment-5127765762)<br>[Third capture](https://github.com/dalathegreat/Battery-Emulator/issues/2313#issuecomment-4612227591) · [Second pack](https://github.com/dalathegreat/Battery-Emulator/issues/2313#issuecomment-4740992450) | — | **Owner** | Three short CAN captures [A](https://github.com/user-attachments/files/27648330/canlog_00-40-58.txt), [B](https://github.com/user-attachments/files/27648348/canlog_00-45-23.txt), [C](https://github.com/user-attachments/files/28550360/canlog_01-16-35.txt). Each 0x112 stream spans less than 1 s during integration. | The operator reported a blown fuse and recovery after replacement. Its opening time and cause are unknown. A second pack had a separate imbalance. |
| **Mitsubishi i-MiEV · P1A71**<br>[S83 · C12](https://myimiev.com/threads/tech-help-needed-with-battery-temp-sensor-solved.5159/#post-45515)<br>[Reproduction](https://myimiev.com/threads/tech-help-needed-with-battery-temp-sensor-solved.5159/#post-45467) | — | **Owner** | T40 reportedly rose from 2 to 30 °C over 200 m. Shutdown followed at 60 °C. | The owner found a loose nut at terminal 53 and reported resolution. An apparent temperature fault can point to a connection problem. |
| **BYD B-Box HV · 6009**<br>[S84 · C13](https://www.photovoltaikforum.com/thread/251567-batterie-byd-hvs-10-2-pl%C3%B6tzlich-aus/?postID=4520404#post4520404)<br>[Owner report](https://www.photovoltaikforum.com/thread/251567-batterie-byd-hvs-10-2-pl%C3%B6tzlich-aus/?postID=4439368#post4439368) | — | Action | Module 4 of 7 reportedly showed no voltage. [Isolation](https://www.photovoltaikforum.com/thread/251567-batterie-byd-hvs-10-2-pl%C3%B6tzlich-aus/?postID=4444364#post4444364) restored operation with six modules. | A replacement arrived. Full post-installation behavior and the internal cause remain unverified. |
| **BYD HVS · module 1**<br>[S88 · C18](https://www.photovoltaikforum.com/thread/238666-byd-hvs-modul1-tanzt-aus-der-reihe/?postID=4179833#post4179833)<br>[Alternative interpretation](https://www.photovoltaikforum.com/thread/238666-byd-hvs-modul1-tanzt-aus-der-reihe/?postID=4042062#post4042062) | — | Action | [Channel 12](https://www.photovoltaikforum.com/thread/238666-byd-hvs-modul1-tanzt-aus-der-reihe/?postID=4040195#post4040195) repeatedly read low, including a reading below 3 V. | Balancing reportedly improved after the module was replaced. This intervention does not isolate cell 12. |
| **Pylontech US2000C**<br>[S86 · C16](https://powerforum.co.za/topic/18343-pylontech-us2000c-doesnt-charge-neither-produces-output/) | — | — | **Unverified attachments.** Discussion of loss of charge or output mentions BatteryView files. The host returned HTTP 403. | High voltage and short-circuit flags concern separate packs. No values, timing or repair were independently checked. |

### Overvoltage, imbalance and thermal precursors

| System and source | Raw BMS window | Repair cause | Signal and timing | Interpretation |
|---|:---:|:---:|---|---|
| **BYD HVS · overvoltage**<br>[S73 · C01](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431786#post4431786)<br>[Continuous log](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4430793#post4430793) · [Native history](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431741#post4431741) | [Pre-event](https://www.photovoltaikforum.com/core/file-download/525315/) | — | 96-channel log. Ucell58 reaches 3.673 V. Four peaks align by order with four warnings identifying position 58. | Candidate clock offsets span 6,759–6,762 s. The clock reference and a physical failure remain unconfirmed. |
| **BYD · voltage extremes**<br>[S76 · C05](https://www.photovoltaikforum.com/thread/229480-byd-hvs-hvm-ladungs-balancing-sammelthread/?postID=4156686#post4156686)<br>[Logger attachment](https://www.photovoltaikforum.com/thread/229480-byd-hvs-hvm-ladungs-balancing-sammelthread/?postID=4156635#post4156635) | [Pre-event](https://www.photovoltaikforum.com/core/file-download/473787/) | — | 128-channel log. Ucell27 reaches 3.657 V at line 2460. Ucell39 reaches 2.701 V at line 5119. | These are different times. Their difference cannot be treated as a simultaneous voltage spread. |
| **AGV · accident recording**<br>[S34 · Accident AGV](https://zenodo.org/records/22731857) | **[Incident-linked](https://zenodo.org/records/22731857/files/Accident_AGV_Battery_Raw_Dataset.csv?download=1)** | — | Accident CSV. Each BMS ID has 1,253,058 rows with eight voltage columns. | The incident time, initiating position and physical relationship between the two streams are unknown. |
| **EV discharge · C2**<br>[S67 · C2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648163/#fig2) | — | — | Figure 2 shows drops on channel 47 beginning at sample 425 and recurring near 900 and 1100 before the alarm. | The authors attribute the drops to a weak internal short. The figure alone cannot establish the mechanism. |
| **EV discharge · C3**<br>[S67 · C3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648163/#fig3) | — | — | Figure 3 shows drops on channel 31 at about samples 350 and 1960 before the alarm. | A possible weak internal short. The positive spike at sample 3600 is classified separately as acquisition error. |
| **EV thermal event · vehicle 1**<br>[S68 · Vehicle 1](https://zgglxb.chd.edu.cn/CN/10.19721/j.cnki.1001-7372.2024.10.020) | — | — | Figures 5–8 show changes at positions 59, 60, 61, 63 and 65 at sample 825. | Position 65 is a proposed origin. A 10 s reporting interval limits ordering. |
| **EV charging · vehicle 5**<br>[S68 · Vehicle 5](https://zgglxb.chd.edu.cn/CN/10.19721/j.cnki.1001-7372.2024.10.020) | — | — | Figure 18a identifies channel 92. Voltage spread rises from about 13 to 33 and then 105 mV by sample 1249. | Progressive divergence before runaway. No teardown cause was verified. |
| **EV driving · vehicle 6**<br>[S68 · Vehicle 6](https://zgglxb.chd.edu.cn/CN/10.19721/j.cnki.1001-7372.2024.10.020) | — | — | Figure 18b shows a roughly 70 mV drop at position 21 at sample 652, partial recovery and recurrence 11 samples later. | An abrupt precursor before runaway in a different vehicle from the charging example. |
| **Haikou electric bus**<br>[S69 · Haikou 2023-08-27](https://doi.org/10.3390/fire9050211) | — | — | Published charging traces show drops at positions 147 and 165 with rising temperature around minute 54. | Investigators proposed an external short. Metal debris was found, but bridging was inferred. The paper gives conflicting chemistry descriptions. |
| **Korean energy storage**<br>[S70 · Phase 2](https://www.mdpi.com/2571-6255/6/10/389) | — | — | Published plots and site accounts from Yesan, Pyeongchang, Gunwi and Gimhae show voltage collapse and module heating. | Site-specific raw logs and a reusable cell identification key were unavailable. |

### Reported failures at numbered positions

These **13 findings** have a failed position explicitly identified by the source. The first ten are FDA MAUDE medical device reports. They contain manufacturer summaries and return measurements. The original power logs are unavailable. Battery numbers and cell positions are local to each report.

| Source | Raw BMS window | Repair cause | Position | Observation and verification |
|---|:---:|:---:|---|---|
| **FDA · low voltage**<br>[S56 · 20976279](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=20976279&pc=OZD) | — | — | Battery 2, cell 4 | Log and return test agree. The cell measured 0 V. The evaluation checkbox conflicts with the narrative. |
| **FDA · startup and operating alarms**<br>[S56 · 20914545](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=20914545&pc=OZD) | — | — | Battery 1, cell 1 | The long-term power log identifies the cell. The physical mechanism remains unknown. |
| **FDA · imbalance**<br>[S56 · 18256855](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=18256855&pc=OZD) | — | — | Battery 1, cell 1 | The log gives a 600 mV imbalance. Return testing measured 683 mV on the affected cell against about 4 V on peers. |
| **FDA · shutdown**<br>[S56 · 17980451](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=17980451&pc=OZD) | — | — | Battery 1, cell 3 | The cell was 300 mV below peers after return. The reported 0 V applies to pack output. |
| **FDA · low cell voltage**<br>[S56 · 18011533](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=18011533&pc=OZD) | — | — | Battery 1, cell 4 | The imbalance flag and return test identify the same position. The cell measured 200 mV. |
| **FDA · alarm during update**<br>[S56 · 17906733](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=17906733&pc=OZD) | — | — | Battery 2, cell 4 | The manufacturer reproduced the failure. A diagnostic check found a 387 mV deficit relative to peers. |
| **FDA · startup alarm**<br>[S56 · 18551572](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=18551572&pc=OZD) | — | — | Battery 1, cell 3 | A supplement reports reproduction and a matching imbalance in the log. Onset remains unknown. |
| **FDA · two alarms**<br>[S56 · 18822651](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=18822651&pc=OZD) | — | — | Battery 2, cell 1 | Diagnostics indicated 0 mV at the cell. Bench testing reproduced the failure. |
| **FDA · low output**<br>[S56 · 20008097](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=20008097&pc=OZD) | — | — | Battery 2, cell 4 | Logs localized the imbalance. Bench testing reproduced the alarm and zero pack output. Cell voltage was unspecified. |
| **FDA · console review**<br>[S56 · 18642334](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=18642334&pc=OZD) | — | Action | Battery 2, cell 1 | The console was replaced. Logs and return testing agreed on the cell. Corrosion near C69 and C70 explained a separate communication error. |
| **NASA Terra · in orbit**<br>[S59 · BBAT-50](https://terra.nasa.gov/wp-content/uploads/2014/03/ESMO_TerraWebStatus_June2014.pdf#page=4) | — | — | Hex bay BBAT, cell 50 | Anomaly on 13 October 2009, out of service on 15 October. The heater anomaly is a separate observation. |
| **Boeing 787 · Narita**<br>[S58 · JA834J](https://www.mlit.go.jp/common/001064275.pdf#page=7) | — | — | JA834J main battery, cell 5 | Ground inspection found overheating and a ruptured vent. The other seven cells retained voltage. |
| **FitzPatrick · standby battery**<br>[S61 · IR 04540528](https://adamswebsearch2.nrc.gov/webSearch2/main.jsp?AccessionNumber=ML23123A168#page=11) | — | Action | Battery A, cell 171 | Surveillance voltage fell from 2.08 to 2.06 V on consecutive days. The operator replaced the cell on 4 December 2022. |

### Damage, fires and uncertain origins

| Source | Raw BMS window | Repair cause | Evidence available | Limit on attribution |
|---|:---:|:---:|---|---|
| **FDA · persistent imbalance**<br>[S56 · 20976136](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=20976136&pc=OZD) | — | — | Return testing located an imbalance at battery 1, cell 1 after a service startup. | The event-day power log was missing. The evidence localizes a channel. |
| **FDA · leaking pouches**<br>[S56 · 8941874](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=8941874&pc=EHD) | — | — | Inspection identified swelling and leakage in upper-pack cells 4, 5 and 6. | Timing relative to circuit board damage is unknown. Internal runaway was ruled out. |
| **FDA · post-event low voltage**<br>[S56 · 9820640](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=9820640&pc=EHD) | — | — | Inspection documented leakage, swelling and voltages for upper-pack cells 4–6. | The report does not assign individual pouch damage. Cell 6 may have supplied energy to a board fault. |
| **FDA · internal short**<br>[S56 · 22108202](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=22108202&pc=IYN) | — | — | External inspection identified a single-cell failure with thermal runaway. | The report gives no position. |
| **FDA · Totex battery**<br>[S56 · 17712371](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=17712371&pc=DPS) | — | — | The manufacturer reported an internal short and thermal runaway in one cell. | Cell position and propagation extent are unknown. |
| **Boeing 787 · Takamatsu**<br>[S58 · JA804A](https://www.mlit.go.jp/jtsb/eng-air_report/JA804A.pdf#page=4) | — | — | In-flight event record and teardown of JA804A. | Cell 6 was considered the likely initiator. An internal short was probable. |
| **Boeing 787 · Boston**<br>[S62 · DCA13IA037](https://www.ntsb.gov/investigations/AccidentReports/Reports/AIR1401.pdf#page=91) | — | — | Flight records and teardown of the auxiliary power unit battery document an internal short with propagation. | Either cell 5 or 6 initiated the event. The evidence cannot distinguish them. |
| **Liverpool storage · Carnegie Road**<br>[S63 · 018965](https://planningregister.cherwell.gov.uk/Document/Download?fileName=Appendix+2++-+Liverpool+BESS+Significant+Investigation+Report+%281%29.pdf&imageId=30&isPlan=False&module=PLA&planId=1951104&recordNumber=154109#page=26) | — | — | Scene observations and CCTV document container deflagration and fire. | Investigators attributed the deflagration to gas ignition. Thermal runaway was suspected. |
| **Victorian Big Battery**<br>[S64 · VBB 2021-07-30](https://www.energysafe.vic.gov.au/sites/default/files/2022-12/VBB_StatementOfFindings_FINAL_28Sep2021.pdf#page=1) | — | — | Commissioning telemetry, video and inspection cover two destroyed Megapacks in one incident. | The regulator favored a coolant leak followed by an electronics short. The initiating cell is unknown. |
| **McMicken storage**<br>[S65 · BN-X115](https://www.aps.com/-/media/APS/APSCOM-PDFs/About/Our-Company/Newsroom/McMickenFinalTechnicalReport.pdf?hash=37F06DD16761765FD61DDA9AE7C9C4EF&la=en#page=32) | — | — | Published voltage and temperature histories plus teardown point to rack 15, module 2, pair 7. | DNV GL proposed cell 7-2. The voltage channel spans two cells and the initiation mechanism is disputed. |

## Charging station faults

| Dataset | Raw BMS window | Repair cause | Measurements and labels | Interpretation |
|---|:---:|:---:|---|---|
| **Shenzhen · Autosun v3**<br>[S66 · Autosun v3](https://data.mendeley.com/datasets/c7gg94tmvz/3) · [DOI](https://doi.org/10.17632/c7gg94tmvz.3) | — | — | [Workbook archive · 207 MB](https://data.mendeley.com/public-api/zip/c7gg94tmvz/download/3). One-minute voltage, current, power, SOC and two connector temperatures from 30 charging stations. | 5,680 of 31,449 sessions carry label 1. It combines engineer reports and thermal interruptions. There are no cell voltages or component-specific labels. |

The longer-session workbook contains 18,531 overlapping transaction IDs, including 747 positives. All occur in the main workbook. The landing page reports 21,175 longer sessions. Use the actual IDs when splitting data. Normal sessions were downsampled, so the positive fraction cannot estimate a fleet failure rate.

## Laboratory failure tests

Use controlled tests to study a known trigger or a measured physical response. Their sampling conditions and labels differ from those of an operating pack. A test, a cell, a module and a particle sample are distinct units.

### Internal shorts and overcharge

| Source | Raw BMS window | Repair cause | Experiment and signals | Outcome or limitation |
|---|:---:|:---:|---|---|
| **Clausthal · pouch cells**<br>[S35](https://zenodo.org/records/15852707) · [Study](https://www.mdpi.com/2313-0105/9/10/496) | N/A | N/A | Needle penetration with voltage, force, temperature and displacement. | All 18 main-test cells experienced a first short. Some recovered. Eight preliminary tests are excluded. |
| **Xu · solid-state lithium metal**<br>[S46](https://zenodo.org/records/16746041) | N/A | N/A | Three-electrode measurements of electrode potentials, pressure and impedance. | A soft short showed partial voltage recovery. Impedance changes support a conductive path. |
| **Lithium–sulfur**<br>[S54](https://zenodo.org/records/17903166) | N/A | N/A | Overcharge experiments and electrochemical characterization. | The authors attribute soft internal shorts to lithium dendrites. Only experimental observations are indexed. |
| **UPV · semi-solid-state**<br>[S43](https://zenodo.org/records/22273467) | N/A | N/A | One cell and two three-cell module tests. Voltage, thermocouples, pressure and coolant temperature. | Loss of continuity in the first module and thermal propagation under overcharge. The number of affected cells remains unresolved. |

### Heating, venting and propagation

| Source | Raw BMS window | Repair cause | Experiment and signals | Outcome or limitation |
|---|:---:|:---:|---|---|
| **NREL · Battery Failure Databank**<br>[S01](https://www.nlr.gov/transportation/battery-failure) · [Study](https://www.sciencedirect.com/science/article/pii/S0378775324000570) | N/A | N/A | Hundreds of single-cell tests using external heating, nail penetration or internal short triggers. | Heat release, mass loss and ejection by test ID. Check the provider's attribution requirements. |
| **Kriston · induction heating**<br>[S36](https://data.mendeley.com/datasets/95gtghgwkr/1) · [Study](https://doi.org/10.1016/j.jpowsour.2020.227914) | N/A | N/A | Voltage and temperature on three cylindrical, two pouch and one prismatic cell. | All six entered runaway. Five ignited. Cell 5 shows why ignition and runaway need separate labels. |
| **Gulsoy · Sony VTC6A**<br>[S03](https://data.mendeley.com/datasets/rgfhdhcd9k/2) · [Study](https://doi.org/10.1016/j.jpowsour.2024.235147) | N/A | N/A | Three cylindrical cells with internal temperature, gas pressure and voltage measurements in MAT files. | All three entered runaway. Venting and explosion stages belong to the same tests. |
| **BAK · N21700CG-50**<br>[S06](https://zenodo.org/records/18849418) | N/A | N/A | Eight negative-terminal overheating tests at 60% SOC. Temperature, gas pressure, composition and images. | Repeat-test count is available. The outcome of each distinct physical cell was not individually verified. |
| **OSF · fresh and aged cells**<br>[S38](https://doi.org/10.17605/OSF.IO/C2HNQ) · [Study](https://www.nature.com/articles/s41597-026-07857-1) | N/A | N/A | External heating with multimodal measurements on NMC pouch and 2170 cylindrical cells and modules. | Six cell and two module runaway tests. Aging defines the comparison groups. |
| **TUM · NMC811 and LFP**<br>[S53](https://doi.org/10.14459/2023mp1717758) · [Study](https://www.sciencedirect.com/science/article/pii/S2590116823000802) | N/A | N/A | Five prismatic cells per stack. Voltage, temperature, venting and video during overheating. | Distinguish the initiating cell from those reached by propagation. Stack size alone gives no failure count. |
| **RWTH Aachen and CEA**<br>[S52](https://zenodo.org/records/15438359) · [Study](https://www.mdpi.com/2313-0105/11/6/225) | N/A | N/A | Three 51 Ah NMC622 prismatic cells. Temperature, pressure, voltage, particle size and mass. | Three runaway outcomes with mass loss and particle ejection under external heating. |
| **Preisler · fire particles**<br>[S55](https://zenodo.org/records/14733050) | N/A | N/A | CSV and text files with particle size, morphology and elemental composition. | Post-fire samples characterize ejecta. The mapping from particles to distinct cells is unavailable. |

## FAQ

**How do I find pre-alarm data?** In the [evidence filter](data/evidence-filter.csv), use `Public evidence = Gateway export` and `Time coverage = Before alarm` for the two inverter cases. Use `Raw BMS timing = Pre-event` for the five BMS or CAN recordings. Keep these groups separate when estimating warning times.

**How can I explore the data without code?** Use the tables above or open [FAULTS](FAULTS/) for a single topic. For interactive search, use **Code → Download ZIP**, extract the repository and open [index.html](index.html) locally. Search by source ID, case ID or fault code, expand a row and export the selection as CSV.

**Can I use the last sample as failure time?** Only if the source identifies it that way. A restart, a repair and a reported alarm have different time references. Preserve the original timestamps and check gaps before calculating lead time.

**Does a numbered voltage channel identify one cell?** A channel may cover a parallel group. Check the wiring and the unit of the label. For example, the S29 e-bike measures four cells together and S30 monitors pairs.

**Can I estimate failure rates?** These are selected cases with overlapping sources, different reporting units and no common population denominator. Counts describe the catalog only.

## Repository Structure

**Scope and access.** This repository contains the index, documentation, code and artwork. Data remain with the providers. Some sites restrict automated access. Review [source terms](NOTICE.md) before reuse. These research records do not provide repair instructions.

| Path | Contents |
|---|---|
| [FAULTS/](FAULTS/) | Six topic folders, each with a readable guide and a CSV for that topic. |
| [data/](data/) | [All findings](data/catalog.csv), [field evidence](data/field-evidence.csv), [SQLite database](data/atlas.sqlite) and [file manifest](data/files.csv) with sizes, checksums and links. |
| [METHODS.md](METHODS.md) | Inclusion rules, label definitions, CAN decoding and time alignment. |
| [VERIFICATION.md](VERIFICATION.md) | Source checks, numerical discrepancies, access limitations and reproducibility. |
| [scripts/](scripts/) | Offline build, validation, size-limited collection and signal analysis. |

## Validation

Use Python 3.10 or later in the repository root. Both commands work offline.

```sh
python3 scripts/build.py
python3 scripts/check.py
```

### Optional local data checks

To reproduce the BYD and Chevrolet examples, first preview the download size. The command with `--fetch` uses curl and writes the selected files outside this repository.

```sh
mkdir -p ../battery-data
python3 scripts/collect_field.py ../battery-data S73 S76 S90
python3 scripts/collect_field.py ../battery-data S73 S76 S90 --fetch
python3 scripts/audit_community.py ../battery-data S73 S76 S90
```

For the five gateway and controller files above, the combined download is 406,307 bytes.

```sh
python3 scripts/collect_field.py ../battery-data S91 S92 S94 S95 --fetch
python3 scripts/audit_community.py ../battery-data S91 S92 S94 S95
```

For the pre-repair archives select S29 and S30. For the contactor logs select S71 and S72. Then run `python3 scripts/audit_windows.py ../battery-data`. The collector limits each selection to 500 MiB per source and 1,024 MiB of new data per invocation. Use individual [manifest paths](data/files.csv) for larger sources such as S34. The optional [archive audit](scripts/audit_field.py) requires bsdtar with RAR support for S26.

## Acknowledgements

Feng Guo acknowledges support from the Research Foundation – Flanders (FWO) through a Senior Postdoctoral Fellowship (grant number **1252326N**).

## Research Collaboration

Contact **Feng Guo** at [feng.guo@vito.be](mailto:feng.guo@vito.be) about research collaborations on battery fault diagnosis and early warning.

We welcome field cases from vehicle fleets, energy storage operators and repair teams, especially sensor and actuator faults. The most useful cases connect a timestamped BMS log from before the fault to an inspection or repair of the same component. Please start with a public link or a nonconfidential summary of the system, signals, event time and repair findings. Omit personal identifiers and restricted data.

## Contributing and Citation

[Contributions](CONTRIBUTING.md) are especially useful when a timestamped trace, a device or channel identifier and a later inspection can be matched. Include original links and any uncertainty about that match.

Cite the original sources and their versions alongside the catalog. Include the source and record IDs you used. If you worked from GitHub, include the commit hash.

> Guo, F. *Battery Failure Atlas (BatFA)* (Version 1.0) [Data catalog]. [GitHub](https://github.com/FrankSuperG/battery-failure-atlas).

[Download citation metadata](CITATION.cff) · [Zenodo metadata](.zenodo.json)

See [licensing and source attribution](NOTICE.md) for reuse guidance. Original code and documentation use the [MIT license](LICENSE). Original catalog descriptions and compilation use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where rights are held. External measurements, reports and attachments remain with their providers and retain their own terms.
