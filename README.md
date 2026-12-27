<p align="center"><img src="assets/batfa.svg" width="424" alt="BatFA · Battery Failure Atlas"></p>

# Battery Failure Atlas

[简体中文](README.zh-CN.md) · [Raw BMS windows](data/raw-bms-windows.csv) · [Community cases](data/community.csv) · [Full catalog](data/catalog.csv) · [Verification](VERIFICATION.md)

**What did the battery management system record before the problem, and what did inspection or repair establish?** BatFA connects measurements to the affected component, operating conditions, time coverage and source evidence. It covers electric vehicles, stationary storage, industrial equipment and controlled battery tests.

**v0.6** includes 57 source records and 93 findings. Of these, 81 findings come from field, service or integration settings and 12 from controlled tests. The 20 community entries are included in those totals. Multiple entries can describe one device.

## Start with a question

| Research question | Best starting point | What to check |
|---|---|---|
| Can I see the voltage before a cell alarm? | [BYD HVS · C01](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4430793#post4430793) | 96 voltage channels. Four peaks on channel 58 match the order of four alarms. The two clocks differ by about 6,760 s. |
| Is the temperature sensor really faulty? | [BYD event history · C02](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431786#post4431786) · [i-MiEV terminal · C12](https://myimiev.com/threads/tech-help-needed-with-battery-temp-sensor-solved.5159/#post-45515) | Communication faults accompany the temperature flags in C02. In C12 a loose terminal was found after a rapid temperature rise. |
| Can I observe contactor operation? | [BMW i3 · S71](https://github.com/dalathegreat/Battery-Emulator/issues/3126#issuecomment-6313462727) · [BYD Dolphin · S72](https://github.com/dalathegreat/Battery-Emulator/issues/1043#issuecomment-2783028176) | The BMW logger restarts. The Dolphin status frames cover a falling feedback edge. Both are integration tests. |
| What did the repair change? | [Tesla PCS · C03](https://github.com/dalathegreat/Battery-Emulator/issues/2257#issuecomment-4355109625) · [BMW fuse · C04](https://github.com/dalathegreat/Battery-Emulator/issues/2313#issuecomment-5127765762) · [CMU12 · C06](https://myimiev.com/threads/cmu-reporting-battery-cell-temp-of-57-deg-solved.5045/#post-44806) | Follow the original poster from symptom to repair. Check for simultaneous interventions and different packs in the same thread. |
| Where can I find a pre-incident file? | [AGV · S34](https://zenodo.org/records/22731857) | The accident CSV contains two BMS IDs with eight voltage columns each. The incident time and initiating cell are unknown. |
| Which positions have supporting inspection evidence? | [E-bike · S29](https://zenodo.org/records/24138446) · [Stationary storage · S30](https://zenodo.org/records/22281621) | Group 8 before replacement and the busbar positions P1M6C1 and P3M5C12. A defect may already be present before service. |

**Evidence limit.** None of the six raw windows establishes both a continuous pre-failure trace in normal service and a subsequently confirmed failure of a specific sensor or actuator. A BMS flag, a physical fault and a successful repair answer different questions.

## Browse the atlas

Download the repository using **Code → Download ZIP**, extract it and open [index.html](index.html) locally. Search by source ID, case ID, signal, location or diagnostic code. Select a filter, expand a row to inspect the supporting links, then export the selection as CSV. The interface works offline. Opening external sources requires an internet connection.

| File | Contents |
|---|---|
| [Raw BMS windows](data/raw-bms-windows.csv) | Six numeric files with observations before an incident, alarm, restart, signal change or voltage extreme. The **Raw window URL** column points to each file. |
| [Community evidence](data/community.csv) | C01–C20. Five log reviews, ten repair follow-ups and five context-only entries. The **Follow-up links** column gives the post sequence. |
| [Field evidence](data/field-evidence.csv) | 49 battery or connection findings, 16 measurement findings, 15 switching or actuator findings and one mixed charging entry. |
| [Indexed field failures](data/indexed-field-failures.csv) | 13 findings with a failed position identified by the source. These include returned equipment and service cases. |
| [File manifest](data/files.csv) | Selected download URLs, byte lengths and available integrity checks. |
| [SQLite database](data/atlas.sqlite) | Searchable metadata, linked evidence and file references. |
| [Methods](METHODS.md) · [Verification](VERIFICATION.md) | Inclusion rules, time alignment, reproducibility checks, discrepancies and access limitations. |

Use the source ID together with the record and finding. Cell numbers are local to the monitored system. An indexed channel can represent a parallel group. Counts have no population denominator and cannot estimate failure rates.

## Reproduce the results

Python 3.10+ and the standard library are enough to rebuild and test the index. Run these commands at the repository root.

```sh
python3 scripts/build.py
python3 scripts/check.py
```

For example, join community observations to the original posts in SQLite.

```sql
SELECT c.case_id, c.category, c.coverage, c.fault, e.label, e.url
FROM community_evidence AS c
JOIN evidence_links AS e USING (oid)
WHERE c.category IN ('Sensor', 'Actuator')
ORDER BY c.case_id, e.rowid;
```

### Optional local data checks

The repository contains metadata, source links, artwork and code. Measurements, reports and individual label extracts stay with their respective providers. Check their terms before use. The first collection command previews the size. Adding `--fetch` downloads the selected files with curl to a separate directory.

```sh
mkdir -p ../battery-data
python3 scripts/collect_field.py ../battery-data S73 S76 S90
python3 scripts/collect_field.py ../battery-data S73 S76 S90 --fetch
python3 scripts/audit_community.py ../battery-data S73 S76 S90
python3 scripts/inventory.py ../battery-data
```

For the contactor logs, select S71 and S72, then run `python3 scripts/audit_windows.py ../battery-data`. The collector limits a selection to 500 MiB per source and 1,024 MiB of new data per invocation. Use individual manifest paths for larger sources such as S34. The optional [archive audit](scripts/audit_field.py) requires bsdtar with RAR support for S26.

## Citation and reuse

Cite the original source, version and observation first. For the index, cite *Battery Failure Atlas contributors, Battery Failure Atlas (BatFA), v0.6*, the Git commit and the relevant source or case IDs.

The [MIT license](LICENSE) covers original code and documentation. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers original catalog descriptions and compilation where rights are held. These permissions do not extend to external datasets, forum attachments or third-party reports.

[Contribute or correct a finding](CONTRIBUTING.md) · [Screening log](data/leads.json) · [Original six sources](data/original-six.csv)
