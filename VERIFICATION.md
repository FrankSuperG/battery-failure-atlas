# Verification record · v0.9

## Pre-publication review · 29 December 2026

**Scope.** The catalog contains 106 findings from 70 sources. The field group includes operating systems, return inspections, commissioning and unresolved accounts. The 94 field findings are not a population of independent failures. No reviewed case combines a verified pre-failure recording in service with inspection and targeted repair of the same failed component.

### New field evidence

The final search covered EV repair forums, solar and storage communities, Battery-Emulator issues, public repositories and data archives. It prioritized measurements before an observable event and reports that identify a specific part or intervention. Thirteen community findings were added. Nine Victron discussions and four GitHub issues were checked against the original posts. Account matches support continuity of a report. They cannot authenticate the equipment or a diagnosis. The linked software changes were checked separately from the operators' posts.

| Cases | What could be verified | Remaining uncertainty |
|---|---|---|
| [C21 · Seplos](https://community.victronenergy.com/t/multiplus-ii-shutdown-on-low-battery-with-fully-charged-seplos-lifepo/49681/1) | Two CSVs contain 36 and 65 data rows, including 8 and 6 inverter low-battery alarm rows. The [operator later changed inverters](https://community.victronenergy.com/t/multiplus-ii-shutdown-on-low-battery-with-fully-charged-seplos-lifepo/49681/75) after other changes. | Repeated status rows are not event counts. No synchronized waveform or failed sensor was identified. |
| [C22 · Dyness](https://community.victronenergy.com/t/low-battery-voltage-error-on-multiplus-ii-10000-140-with-dyness-dl5-0c-batteries-with-heating/46525/9) | All 40 inverter alarm rows coincide with a ripple warning and a clear battery monitor low-voltage flag. The [operator changed two things](https://community.victronenergy.com/t/low-battery-voltage-error-on-multiplus-ii-10000-140-with-dyness-dl5-0c-batteries-with-heating/46525/15). | Neither the current transformer nor the cables can be isolated as the cause. |
| [C24 · precharge](https://github.com/dalathegreat/Battery-Emulator/issues/1432) and [C25 · CAN monitoring](https://github.com/dalathegreat/Battery-Emulator/issues/1664#issuecomment-4069566783) | Message and frame counts reproduce from the attachments. [Change 1439](https://github.com/dalathegreat/Battery-Emulator/pull/1439) latches a failure state. [Change 2710](https://github.com/dalathegreat/Battery-Emulator/pull/2710) addresses keep-alive and voltage limits. | Merging a change does not demonstrate recovery on the reporting operator's equipment. |
| [C23, C26 and C33](README.md#actuators-and-switching) | The first two reports include switching observations and a substitution. C33 describes a return assessment. C26 and the earlier C03 have different operators and inverters. | Substitutions can alter wiring or compatibility. C33 lacks a completed replacement outcome. |
| [C27 and C28](README.md#repairs-and-connection-faults) | Each original poster describes a physical connection problem, a specific correction and recovery. C28 includes terminal readings before and after the correction. | Both are owner accounts. Neither includes a continuous pre-failure trace. |
| [C29–C32](README.md#sensors-and-measurement-circuits) | Reports cover gateway inputs, a shunt assembly, remote voltage sensing and a serial interface. C31's reported absolute voltage difference changes from 5.97 to 0.05 V. | No component-level teardown or synchronized calibration reference was provided. |

[Five additional files](README.md#gateway-and-controller-logs) total 406,307 bytes. Full repeat downloads matched the inspected copies by SHA-256. These are three gateway exports and two controller or CAN logs. The eight original raw BMS selections are unchanged. See [the reproduction procedure](METHODS.md#gateway-and-controller-recordings) and [the screening log](data/leads.json) for the distinction between pre-alarm evidence, a log starting during a symptom and controlled switching tests.

### Inventory, access and reproducibility

- The [file manifest](data/files.csv) has 108 entries. Bounded HTTPS probes returned 200 or 206 for all 108. For each of the eight primary BMS downloads, the first 4,096 bytes and advertised full length matched the local copy. Range probes do not verify the rest of a remote file.
- Full local checks covered 74 files and 1,682,223,753 bytes. Six incomplete transfers were excluded. File sizes and available publisher digests matched 51 file listings across 15 Zenodo and Figshare sources. These subsets overlap.
- The 21 selected openFDA report keys and narrative fields matched local snapshots. Eight earlier community attachments matched by SHA-256 after another download. S26, S27 and S34 audit tables matched the previous run byte for byte. The BYD, Bolt, contactor and pre-repair checks reproduced the reported measurements.
- Among 221 distinct catalog, follow-up and screening URLs, 202 returned 200 or 206 after one retry, two returned 202, 14 returned 403 and three returned 503. URL fragments count separately. A 403 or 503 can reflect restrictions or a temporary outage. C16 remains an unverified attachment lead. A successful response alone does not establish access rights or data validity.

Two external gateway exports include device identifiers. The atlas omits their values. See [data handling](README.md#gateway-and-controller-logs) before using the public attachments.

The [community file index](data/community-files.csv) and SQLite view agree on 18 case-to-file links for 16 distinct files. Two event exports support both C01 and C02. C02 excludes the later continuous recording. Filtering for gateway exports gives C21 and C22. Neither enters the raw BMS view.

---

## Earlier review · v0.8


### Source and file review · 28 December 2026

**Timing correction.** The [AGV deposit](https://zenodo.org/records/22731857) names a study of thermal runaway precursors and labels one file *Accident*. Neither the deposit description, its README nor the CSV identifies an accident timestamp. The last sample cannot serve as a failure label. S34 Accident AGV now appears as **Incident-linked** and is excluded from `pre_event`. S34 Case 2 has a separate, measurable temperature change. For C01, the time reference is the voltage peak in the logger. Matching it to a warning in another clock remains provisional.

| Evidence checked | Result and limit |
|---|---|
| [Eight downloads](FAULTS/01-raw-bms/) | Each host returned bytes 0–4095 matching the local file and a total length matching the manifest. Full local SHA-256 values matched. A range check cannot detect changes elsewhere in a remote file. |
| Source metadata and inventory | Sizes and available publisher digests agreed for 51 manifest entries across 15 Zenodo and Figshare sources. Local verification covered 69 complete files. Six partial transfers were excluded. These groups overlap. |
| S26, S27 and S66 | The full S26 table reproduced 262 labeled positions across 249 filenames. Its predefined CSV has 24 positions, compared with 26 in the JSON and workbook. S27 has 3,407 data and label pairs despite a published count of 3,408. S66 has 5,680 flagged sessions among 31,449. All 18,531 sessions in the longer-duration subset occur in the main workbook. |
| S29 and S30 | The pre-repair archives contain 1,305 and 3,558 rows respectively with finite readings on the listed channels. Each channel covers a group of cells. Evidence of repair comes from the archive documentation and the STABL study. |
| S71 and S72 | The uploaders describe two restarts and logger refreshes, respectively. Reprocessing found three BMW segments and 11,139 BYD status frames. Neither case establishes a mechanical failure. |
| Community history | Eight repeat attachment downloads matched their saved SHA-256 values. Selected posts were matched by account in 12 forum cases and three GitHub issues. This checks authorship continuity only. The C16 thread mentions two packs. Its attachments remain unverified. |
| S56 and S57 | All 21 selected openFDA report numbers and narratives matched local copies. The [Nissan chronology, PDF p. 4](https://static.nhtsa.gov/odi/rcl/2024/RMISC-24V560-1690.pdf#page=4) reports 16 warranty cases, seven returned parts without an abnormality and a possible false diagnosis under specific conditions. Those counts describe different units. |

Additional spot checks included the [NRC report on cell 171](https://adamswebsearch2.nrc.gov/webSearch2/main.jsp?AccessionNumber=ML23123A168#page=11), the [STS-68 report, PDF pp. 21–22](https://ntrs.nasa.gov/api/citations/19960001493/downloads/19960001493.pdf#page=21), [S67 Figures 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648163/#fig3) and [S68 Figures 5–8 and 18](https://zgglxb.chd.edu.cn/CN/10.19721/j.cnki.1001-7372.2024.10.020). These checks establish what sources report. They cannot authenticate the original logger, prove that all reported events are independent or confirm a physical cause without inspection evidence.

### Release checks · v0.8

A follow-up check on 27 December 2026 covered all eight raw timing links, including the two pre-repair archives. All eight served partial content over HTTPS. Of 175 source, evidence, follow-up and screening URLs, 156 returned 200 or 206, two returned 202, 14 returned 403 and three returned 503. Fragment variants were counted separately. The limited requests checked server responses only. They do not prove that the linked content is complete, unchanged or reusable.

The local inventory check verified 69 complete files against expected sizes, digests and receipts. The S34, S71, S72, S73, S76 and S90 numerical summaries reproduced the prior results. The release check compares the files tracked in Git against the package manifest. The source archives and per-device extracts stay outside both.

### Timing and repair review · v0.8

The [screening table](data/evidence-filter.csv) has one row per finding. All eight linked downloads have a reviewed file size and SHA-256 in the manifest. There are five pre-event recordings, two pre-repair archives and one incident-linked file with unknown timing. S47 is a listing and C04 captures an existing symptom. Neither qualifies as verified pre-failure data.

The [STABL study, page 14](https://arxiv.org/pdf/2609.04487#page=14) identifies the affected busbar contacts by inspection after the measurements and reports their repair. The recorded deviations are already present. The S29 archive documents group replacement without identifying a failed member. The C04 and C12 repair outcomes come from the operators. Their scopes are fuse opening and a loose terminal, respectively. Neither describes what caused the defect to develop.

In S56, a whole-battery exchange can resolve an alarm while a separate return inspection identifies damaged electronics. Reports 20778765 and 20095962 support U22 attribution. Report 21414705 leaves causation unresolved. These actions have the same repair label because the swap cannot isolate the chip. For 23892073, battery replacement was recommended without documented completion.

## Guide review from v0.7

The v0.7 guide reorganizes the v0.6 evidence without adding cases. Each section is checked against its catalog subset by source, record and evidence link. Raw-file rows also require the corresponding download URL. These checks cover indexing and do not independently confirm physical diagnoses.

## Source review from v0.6

Reviewed 27 December 2026. This is a targeted review of source provenance, internal consistency and selected numerical claims. No equipment was physically inspected by the project. A matching file digest establishes byte identity. A diagnosis still needs independent evidence.

## What was checked

| Check | Result | Scope |
|---|---|---|
| Local inventory vs [manifest](data/files.csv) | 69 complete snapshots, 1,681,817,446 bytes. Six incomplete transfers excluded. | Other listed files can be metadata only. |
| Repository metadata | File sizes and published checksums matched for 51 entries across 15 source IDs on Zenodo and Figshare. | Includes large files checked using metadata only. |
| Community attachments | Repeat downloads of eight attachments from S73, S75, S76 and S85 matched SHA-256. Three S90 files are tied to a Git commit. | The C03 controller log is referenced via its post. C16 attachment contents remain unverified. |
| S56 openFDA | Report numbers and narrative fields matched saved responses for 21 selected MDR keys. | Multiple accounts can refer to one event. Reports alone cannot demonstrate causation. |
| Signal calculations | Repeated the S34, S71 and S72 analysis. Separately checked selected BYD and Bolt values with a second implementation. | Independent calculations use the same underlying files. |
| Link availability | Of 175 distinct source, evidence, follow-up and screening URLs, 153 returned HTTP 200 or 206, two returned 202, 14 returned 403, three returned 503 and three timed out. | Limited range requests, with fragment variants counted separately. File-manifest URLs were outside this probe. A successful response need not contain the expected evidence. |

The groups overlap. These are counts of checks, files or records, never counts of independent failures. Publisher restrictions, session requirements and transient errors can affect retrieval. Unresolved links remain visible for follow-up. The S03 publication link uses the [DOI](https://doi.org/10.1016/j.jpowsour.2024.235147) after a repository PDF timed out.

## BYD HVS · S73

The [logger](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4430793#post4430793) and [native history](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431741#post4431741) came from one operator. A participant posted a [converted history](https://www.photovoltaikforum.com/thread/251368-nach-speicheraufr%C3%BCstung-%C3%BCberspannung-einer-batteriezelle-sma-stse10-0-byd-hvs/?postID=4431786#post4431786). The native tabular file has 8,400 rows and the conversion has 8,398 data rows. Only the timestamps and codes on the cited event and position lines were matched across exports. Line numbers start at one and include headers.

**C01.** The 21 August 2025 log contains 10,222 samples of 96 named cell channels at a median interval of 5 s. Select rows where Ucell58 is a maximum among those channels and reaches at least 3,650 mV. This is an exploratory screen chosen after inspection. Pair the four rows in file order with that day's four code 2 cell overvoltage warnings. Require a code 21 record at the same event time naming position 58.

| Logger line | Ucell58 (mV) | Warning line | Position line | Logger time minus event time (s) |
|---:|---:|---:|---:|---:|
| 3672 | 3650 | 8374 | 8376 | 6759 |
| 3686 | 3660 | 8379 | 8380 | 6760 |
| 3702 | 3673 | 8383 | 8384 | 6762 |
| 3789 | 3664 | 8389 | 8392 | 6760 |

The consistent offsets support a **candidate** alignment. Neither the absolute clock reference nor the onset of a physical failure is established. The channel maximum uses Ucell columns, excluding the separate controller summary. Do not equate these events with an inverter outage.

**C02.** Six temperature fault rows (24–25, 93–94, 97–98) also contain a BIC communication fault. Line 98 adds a voltage sampling cable flag. These historical snapshots precede the August log. No corresponding continuous pre-alarm series or failed probe ID was verified. C02 is excluded from both pre-event and raw-window selections.

## Additional cross-checks

- **C05 / S76.** In 5,905 rows with 128 voltage channels, Ucell27 reaches 3.657 V at line 2460 and Ucell39 reaches 2.701 V at line 5119. They occur at different times. Their difference would not be a simultaneous pack spread.
- **C20 / S90.** In the [pinned Bolt release](https://github.com/finepos/bolt-bicm-empirical-data/tree/25eeb0fb9f64f35867adcc65f268625c9b1b78a7), position 49 is the minimum in all 1,980 selected extreme rows and 107 of 242 recovery rows. Subtracting cell_min_mv from cell_max_mv gives 148 mV at the start and 36 mV at 12:59:32 UTC (3,525 − 3,489). The preceding sample at 12:59:02 gives 35 mV, the value in the source summary. The author's choice of endpoint is unknown. The standalone pack lacked its vehicle controller.
- **Repair reports.** C08 and C14 come from different operators in one thread. C04 concerns multiple packs. C15's pairing trace and later opening cannot be synchronized. C17 is a separate teardown account. C18 supports module replacement. C19 concerns a retrofit. None of these accounts establishes a failed numbered cell.

## Reproduction

Follow the [collection example](README.md#optional-local-data-checks). Run [audit_community.py](scripts/audit_community.py) for S73, S76, S90, S91, S92, S94 and S95 and [audit_windows.py](scripts/audit_windows.py) for S29, S30, S34, S71 and S72. Check which inputs are present. The [offline checks](scripts/check.py) validate the published metadata, view membership, links between tables, packaging and download guards. They do not retrieve third-party materials or repeat the clinical, engineering or forum assessments.
