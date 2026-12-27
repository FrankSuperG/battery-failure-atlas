<p align="center"><img src="assets/batfa.svg" width="460" alt="BatFA · Battery Failure Atlas"></p>

# Battery Failure Atlas

**Which component failed, and what was recorded before it happened?** BatFA links battery system observations to source data, investigations and manufacturer reports. It separates battery faults from measurement errors, switching failures and controlled tests.

**v0.5** · 39 sources · 73 findings · 27 field sources · 12 laboratory sources

[Raw BMS windows](data/raw-bms-windows.csv) · [Field evidence](data/field-evidence.csv) · [All findings](data/catalog.csv) · [Indexed cell reports](data/indexed-field-failures.csv) · [Source files and sizes](data/files.csv) · [Methods](METHODS.md)

Open [index.html](index.html) after downloading the repository for offline search, filters and CSV export. The source links need internet access. This repository distributes the index, artwork and utilities. The original measurements, per-position label extracts and report files stay outside Git.

## Downloadable BMS windows

These four files contain measurements leading up to a reported incident or an observable change. **None confirms the physical failure of a particular sensor or actuator.** The two vehicle packs were connected to external controllers during integration. In each CAN log, only incoming battery messages were used for the checks.

| Raw file | What to look for | Interpretation |
|---|---|---|
| [AGV Case 2 · 327.57 MiB](https://zenodo.org/records/22731857/files/AGV_Anomaly_Detection_Case2_Battery_Raw_Dataset.csv?download=1) | CELL TEMP on both BMS IDs, 23 July 2024, 10:28–10:55 | Eight paired steps. The first pair exceeds 9 °C in 30 s. No individual probe mapping. |
| [BMW i3 · 4.42 MiB](https://github.com/user-attachments/files/33763238/can_log.txt) | Three segments with a controller restart between captures | Engaged before restart, open and precharge blocked afterwards. The transition itself is missing. |
| [BYD Dolphin · 9.71 MiB](https://github.com/user-attachments/files/19631289/canlog.txt) | Main contactor feedback clears at 1116.227 s | Continuous status frames. Intentional shutdown remains possible. |
| [AGV accident · 282.66 MiB](https://zenodo.org/records/22731857/files/Accident_AGV_Battery_Raw_Dataset.csv?download=1) | Two BMS IDs and eight voltage channels per ID | The source describes pre-incident data. The event timestamp and initiating cell are unknown. |

Use the [audit procedure](METHODS.md#raw-bms-windows) to check line numbers, source clocks and decoder assumptions. The two CAN files are public attachments with unverified reuse terms.

## Other evidence

| Question | Source | What is available |
|---|---|---|
| Can I read the BMS channels before a reported accident? | [S34 · AGV](https://zenodo.org/records/22731857) | The accident CSV has two BMS IDs and eight voltage columns per ID. The exact initiating position and event clock time are unverified. |
| Can I pair a position with a repair? | [S29 · e-bike](https://zenodo.org/records/24138446) · [S30 · storage](https://zenodo.org/records/22281621) | Group 8 before replacement and the two busbar contact locations P1M6C1 and P3M5C12. The fault may already be present in the traces. |
| Can one trace contain both a cell issue and a measurement error? | [S67 · EV C3, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648163/#fig3) | Cell 31 shows two drops attributed to a weak short. The upward spike at sample 3600 is attributed to acquisition. Only plots were verified. |
| Which positions changed before thermal runaway? | [S68 · vehicles 5 and 6, Fig. 18](https://doi.org/10.19721/j.cnki.1001-7372.2024.10.020) · [S69 · Haikou bus, Fig. 9](https://doi.org/10.3390/fire9050211) | Positions 92 and 21 on separate EVs, and 147 and 165 in a charging bus. The proposed mechanisms differ in certainty. |
| Did the measurement path misreport healthy cells? | [S56 · U22](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=20095962&pc=DSQ) | Normal inputs and erroneous outputs for channels 2 and 3. Manufacturer circuit tests. |
| Is the switch fault tied to a part? | [S57 · Sensata GV351RPXX](https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26E023-4127.pdf#page=3) · [Tesla 1089334-01-K](https://static.nhtsa.gov/odi/rcl/2025/RCLRPT-25V690-9693.pdf#page=3) | Returned contactors and reports of actuation or coil problems. No per-event waveforms verified. |
| Are there operational plots for a heater control failure? | [S59 · Terra, Appendix 3](https://ntrs.nasa.gov/api/citations/20100021395/downloads/20100021395.pdf#page=10) | Flight telemetry shows saturation around the anomaly. Heater command and delivered heat are different quantities. |
| Which data come from the charger? | [S66 · Shenzhen](https://data.mendeley.com/datasets/c7gg94tmvz/3) | The broader workbook contains 31,449 sessions. Labels pool multiple reasons for interruption. |

## How to read the counts

Among 61 field findings, 41 concern the battery or pack, 10 concern measurement, 9 concern actuation or switching and 1 covers mixed charging labels. The 13 indexed cell findings include startup, service and return investigations. A report, a signal channel and a physical cell are different counting units. The atlas supplies no population denominator for estimating incidence.

Use **Raw BMS windows** to exclude plots and reports. **Before event** also includes curves. Use **Before repair** for records preceding service. Check **Operating context** to exclude commissioning or service cases. Combine with **Public evidence** to distinguish numeric files from plots and log summaries. The full catalog includes laboratory sources for comparison.

## Reproduce the index

Python 3.10+ and the standard library are sufficient for an offline build.

```sh
python3 scripts/build.py
python3 scripts/check.py
```

[SQLite](data/atlas.sqlite) contains catalog metadata only. For example, query the evidence with a pre-event time reference.

```sql
SELECT id, record, category, location, access, coverage, phase, reference
FROM pre_event ORDER BY category, id, record;
```

Optional local checks use a separate archive. Read the source terms before downloading. The first call previews sizes. The second downloads only the named files using curl.

```sh
mkdir -p ../battery-data
python3 scripts/collect_field.py ../battery-data S29 S30 S34/Accident_AGV_Battery_Raw_Dataset.csv
python3 scripts/collect_field.py ../battery-data S29 S30 S34/Accident_AGV_Battery_Raw_Dataset.csv --fetch
python3 scripts/collect_field.py ../battery-data S71 S72 S34/AGV_Anomaly_Detection_Case2_Battery_Raw_Dataset.csv --fetch
python3 scripts/audit_windows.py ../battery-data
python3 scripts/inventory.py ../battery-data > inventory.csv
```

Default limits are 500 MiB per selection from one source and 1,024 MiB of missing files per invocation. Larger releases are indexed for planning. For S26, S27 and S34, the optional [audit](scripts/audit_field.py) uses bsdtar with RAR support. Run e.g. `python3 scripts/audit_field.py ../battery-data ../private-audit --only S34`. Keep derived rows outside the repository.

## Reuse

[MIT](LICENSE) covers original code and documentation. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers original catalog descriptions and compilation where rights are held. External material retains its own terms. Cite each primary source and version, plus *Battery Failure Atlas contributors, BatFA v0.5*, the commit and the source IDs you used.

[Contribute](CONTRIBUTING.md) · [Screening decisions](data/leads.json) · [Original six sources](data/original-six.csv)
