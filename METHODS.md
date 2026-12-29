# Evidence and reproducibility

## Unit of evidence

One row describes a finding. A source may represent several findings, and different sources may overlap. Preserve each reported unit. No global summation of cells, claims, incident counts or affected vehicles is justified. The catalog does not establish representativeness or data access for every source.

- **Field** includes in-service events, inspections of returned equipment and unplanned incidents during commissioning. **Induced** includes controlled physical tests. A registry or investigation can report measurements without releasing raw telemetry.
- **Battery** includes passive pack connections and battery system events. **Sensor** covers the measurement path, including communication and discrepancies between monitors. It does not imply a failed transducer. **Actuator** covers commanded physical outputs. A faulty measurement path cannot establish a failed cell.
- **Indexed failure** requires explicit identification of a failed position by the field source. A functional failure need not have a known internal mechanism. **Indexed damage** records damage with unresolved causality. **Indexed channel** records a signal or annotation. **Probable origin** includes ambiguous and disputed attributions. Only indexed failures enter the dedicated field view.
- Null documented-cell counts mean insufficient evidence or an inapplicable unit. Quantities may refer to laboratory samples, affected assets, voltage readings or files. Filters overlap. The original six are retained for continuity.
- Each source has a persistent ID. Use the source ID, record and finding together. Database row numbers are build-local. Review [openFDA terms](https://open.fda.gov/terms/) before using registry data. No individual narratives are bundled.

## Screening by raw timing and repair outcome

Use [the compact filter](data/evidence-filter.csv) or the SQLite columns `bms`, `repair` and `bms_url` in the catalog view. The two axes are assessed separately for each finding. Keep the event, device and time window together.

| Raw BMS timing | Inclusion rule |
|---|---|
| Incident-linked | The provider associates a recording with an accident. No timestamp establishes which samples, if any, came before the incident. |
| Pre-event | The reviewed file includes samples before a signal change, restart or voltage extreme. Alignment to a separate alarm log may be provisional. This does not date a physical failure. |
| Pre-repair | Measured BMS channels are available before corrective work. A fault may already be visible. The archive may also include later measurements. |

| Repair cause | Inclusion rule |
|---|---|
| Confirmed | A technical source links a specific physical defect to the observed behavior by inspection and reports repair of that defect on the same equipment. This establishes the proximate fault only. |
| Owner | An operator reports a specific physical finding, corrective work and recovery on the same equipment. The attribution is self-reported. |
| Action | A replacement, adjustment, bypass or repair is reported. The intervention alone leaves the specific defect unresolved or several changes occurred together. Separate inspection evidence may identify the cause. |

A dash in the guide corresponds to **Not verified** in exports. A listing, plot, snapshot, log during symptoms, unrelated trace or missing time reference cannot establish a qualifying pre-event window. A service recommendation, recall remedy, diagnosis or teardown alone cannot establish completed repair. **N/A** excludes controlled tests from both field questions. Use the complete evidence notes to distinguish a lack of relevant evidence from an unverified outcome.

## Public evidence and timing

Use the combination of source, record and reported fault. Identical record IDs within a paper can identify different phenomena in one trace. Public evidence refers to the linked material, not the contents of the Git repository.

| Evidence | Meaning |
|---|---|
| Series available / subset / listed | A numeric release was inspected, only part was checked or only the listing was reviewed. A subset may include features instead of complete raw traces. |
| Processed snapshots / charger series | Segmented telemetry or station-side data. The context differs from continuous onboard BMS logs. |
| Published plots / log summary | Curves or descriptions are available. No corresponding numeric source file was verified for that finding. |
| Report only / lab source | Documentary evidence only, or an induced experiment outside the field scope. |

The `pre_event` view requires a segment before an identifiable event. It excludes the S34 accident file. Coverage is relative to the row's event. For C3 the acquisition spike and the earlier voltage drops are different targets. Exposure before an alarm or fire may already include a developing fault. Before repair is a different anchor. Do not align a file's final row with the incident unless the source supports that assignment.

Operating context indicates the reported circumstance, not necessarily the onset. Field review and fleet reports leave the specific operating state unresolved. An in-operation record can also include later return tests. A measured FET state, a diagnostic false trip and thermal damage to a connector do not establish three initiating hardware defects.

## S26 · File-specific micro-short labels

[Data, Shaohua Xie](https://doi.org/10.5281/zenodo.18328701) (CC BY 4.0) and [author code](https://doi.org/10.5281/zenodo.18327925) (MIT). The local position table derives from published labels. It omits measurement values. In the code release, dataProcess.ipynb defines case 1. The reorganization and full-dataset notebooks use one-based cell indices. Match the filename and cell index together.

| Input | Positive positions | Distinct filenames |
|---|---:|---:|
| fullDataset/cellFeature.csv and fullDataset/fullDataset.json | 262 | 249 |
| predefined_device_cell_level.csv | 24 | 22 |
| predefinedFeatures.json and DataLabel.xlsx | 26 | 23 |

The full CSV has 2,503,660 rows across 131,269 filenames. Its label-1 keys agree exactly with the full JSON case1 keys. The predefined CSV and JSON share 23 positives. One key occurs only in that CSV relative to the JSON, and three occur only in the JSON relative to that CSV. The workbook agrees with the predefined JSON. The files are related exports, so agreement is an internal check. No file is treated as independent physical validation.

The optional audit writes a local union of positive keys. Each flag denotes a positive entry in that version. A zero can indicate absence from a release. Only one positive key is common to all versions. Do not combine counts or assume the predefined release is a consistent subset.

## S27 · Processed EV snapshots

[Data, Jinwen Li](https://doi.org/10.5281/zenodo.23980122) (CC BY 4.0). Cite [Li et al., Decoupling battery faults from sparse voltage snapshots via cross-modal topology](https://doi.org/10.1016/j.ensm.2026.105638). Match Data and Label by basename and strip the header from both. The README reports 3,408 segments. Files 0.csv through 3406.csv form 3,407 pairs. Each has 50 voltage rows, 14 columns and 14 labels. The audit checks dimensions and numeric label membership.

The optional local position extract retains 2,896 nonzero entries with one-based column numbers. The summary includes code zero. No numeric code is assigned to a mechanism here. The paper's 23 and 42 vehicle counts can overlap. A snapshot does not supply a stable public vehicle key for splitting or deduplication.

## S34 · Accident stream

[Cheng-Wei Lin, AGV BMS dataset](https://doi.org/10.5281/zenodo.22731857) (CC BY 4.0). All three files were audited. The following counts are specific to Accident_AGV_Battery_Raw_Dataset.csv. The description mentions V1–V16. The actual header has V1–V8, with BMS IDs 0 and 1. Keep the two streams separate. The observed channels do not identify their physical interconnection.

Each ID has 1,253,058 rows and 109 backward steps in file order. Repeated times count rows beyond the first per ID and timestamp, regardless of signal values. Gaps use sorted unique timestamps with no timezone conversion. Both modes are 30 seconds. The 300-second threshold is a descriptive screen. Both maximum gaps exceed 48 days. Finite readings do not establish calibration or correct scaling. No incident time is assigned to the final sample.

## Raw BMS windows

The SQLite view `raw_bms_windows` and the [CSV](data/raw-bms-windows.csv) include all eight checked BMS downloads. The CSV retains both `Raw window URL` and `Raw BMS download` for compatibility. Filter `Raw BMS timing` to `Pre-event` for the five recordings with a signal or restart reference. The separate `pre_event` view also covers published plots. The category describes which signal path is under study. A transition alone does not identify a failed part. Operator tests of real equipment are marked **Integration test**. Exclude these from estimates of failures in normal service.

For S29, S30, S34, S71 and S72, run [audit_windows.py](scripts/audit_windows.py) with the archive path. The script verifies file sizes and digests before analysis. It skips missing files and reports their names. Line numbers start at 1 and include headers. CAN times are logger-relative. Only well-formed eight-byte RX0 frames with the specified IDs are used. Mappings come from a pinned community implementation. They have no independent OEM validation.

### Temperature channel · S34

Within each file and BMS ID, order by timestamp with file order as a tie breaker. Reject pairs with duplicate endpoints or gaps outside 1–60 s. Screen absolute CELL TEMP changes of at least 5 °C. These exploratory choices are specific to this check. They are not manufacturer alarm thresholds. The Case 2 file has 2,907,136 rows. The first steps are at lines 22928 → 22930 and 22929 → 22931. Each ID has eight steps on 23 July 2024 with the second ID following by 2–3 s. The largest two occur at lines 23018 → 23020 and 23019 → 23021. Case 1 (1,273,071 rows) and Accident (2,506,116 rows) have zero qualifying steps. These records cannot distinguish a physical temperature change, channel selection, common acquisition effects or a sensor defect.

### Restart and precharge · S71

The [operator](https://github.com/dalathegreat/Battery-Emulator/issues/3126#issuecomment-6313462727) describes two restarts. Split on each reconnect marker. For [0x1FA](https://github.com/dalathegreat/Battery-Emulator/blob/fa587267c16976ebf477fdbf35f504a378abf7c2/Software/src/battery/BMW-I3-BATTERY.cpp#L756-L764), read bits 5–4 and 3–2 of the second byte. [State codes](https://github.com/dalathegreat/Battery-Emulator/blob/fa587267c16976ebf477fdbf35f504a378abf7c2/Software/src/battery/BMW-I3-HTML.cpp#L26-L46) change from (2,1) in 109 frames over 108.003 s to (0,2) in all 267 subsequent status frames. Median currents use 0x112 bytes 0–1 as an unsigned little-endian integer, subtract 8192 and divide by 10. Exclude malformed lines 90591, 90620 and 90656. Do not join reset clocks or attribute this lockout to an actuator defect.

### Main contactor feedback · S72

The [operator](https://github.com/dalathegreat/Battery-Emulator/issues/1043#issuecomment-2783028176) reports logger refreshes and used an Atto 3 profile. Use the [profile's bit definition](https://github.com/dalathegreat/Battery-Emulator/blob/fa587267c16976ebf477fdbf35f504a378abf7c2/Software/src/battery/BYD-ATTO-3-BATTERY.h#L402-L425) with caution on a Dolphin. For each RX0 0x344 frame require the eight bytes to sum to 255 modulo 256. Track bit 7 of byte 0 in file order. All 11,139 frames passed. The two edges occur at 2.609 s and 1116.227 s. The falling edge follows a closed indication at 1116.127 s. No direct auxiliary contact or coil measurement establishes mechanical position. The late change cannot be assigned to the short cycling described by the operator.

### Community windows · S73 and S76

Run [audit_community.py](scripts/audit_community.py) with the archive path and source IDs. The two BYD logs use tab delimiters and decimal commas. Identify voltage columns by name, convert volts to millivolts and retain file order. An extreme is relative to that file and its named channels. A five-second median sample interval does not guarantee uninterrupted coverage. See the [verification record](VERIFICATION.md) for line numbers, the candidate clock alignment and the separate historical events.

## Community evidence

[Community records](data/community.csv) have persistent C-numbers and a **primary** evidence type. **Log review** means a numeric attachment or event export was examined and can also include a repair account. **Repair follow-up** tracks a reported intervention or inspection without a comparable log. **Context only** retains separate equipment, uncertain alignment, unverified attachments and other leads. A type describes the material available. It gives no probability of a diagnosis.

Match author, device, timing and intervention separately. A respondent can supply a conversion of an earlier attachment or discuss a different pack entirely. Preserve gaps, diagnostic-code ambiguity, changes in firmware and simultaneous interventions. A replacement followed by recovery does not isolate a mechanism. Neither repeated position numbers nor a shared thread establish device identity.

The field grouping includes retrofit and commissioning work, user accounts and context-only leads. Filter by operating context and read the note before selecting a cohort. Reported readings, event snapshots and controller logs can lack pre-event samples. Only C01 and C05 in the community collection qualify for the raw BMS view. C21 and C22 qualify for the broader pre-event view.

### Gateway and controller recordings

The [community file index](data/community-files.csv) maps cases to reviewed attachments. The same file can support multiple observations. Count unique manifest paths for download size. Use `Public evidence` and `Time coverage` with `Raw BMS timing`. A gateway export can contain readings before an inverter alarm even when no native pre-alarm BMS series is verified.

Run `python3 scripts/audit_community.py ../battery-data S91 S92 S94 S95` after the [optional downloads](README.md#optional-local-data-checks). Keep timestamps as recorded. Compare readings from the same export row, without assuming synchronous sampling, equal sensor locations or fresh values. Blanks are missing observations. Repeated alarm rows can describe a single episode.

| Case | Reproduction details | Interpretation |
|---|---|---|
| C21 · Seplos | Match both device and field names in the first two CSV headers. Data begin on line 4. In the 16:30 export, compare lines 9–14 using VE.Bus System 276 voltage and low-battery status, and Battery Monitor 512 voltage and low-voltage status. | At 16:35:20 the voltage fields differ by 29.88 V. The first exported alarm at 16:35:30 is 10 s later. The physical failure time remains unknown. |
| C22 · Dyness | In the ZIP, read the top-level workbook. Worksheet row 1 is blank. Rows 2–4 identify devices, signals and units. Read timestamps in A, inverter voltage in AQ, low-battery status in BB, ripple warning in BF, monitor voltage in CC and low-voltage status in CL. | The first inverter alarm appears on row 166. The previous row is 48 s earlier. A transient between samples cannot be excluded. |
| C24 · MEB | Count the start and disable messages in the text log, preserving controller time. | The controller may issue repeated commands without corresponding relay motion. |
| C25 · FoxESS | Use only the later log attached to the profile update. Count RX0 and TX1 separately. For RX0 identifier 1872, compare the first four payload bytes across frames. | Received frames establish traffic during this capture. The interval does not establish when the controller raised a missing-battery alarm. |

## Investigations added in v0.3

| ID | Traceable evidence | Interpretation limit |
|---|---|---|
| S62 | [NTSB AIR-14/01, finding 2](https://www.ntsb.gov/investigations/AccidentReports/Reports/AIR1401.pdf#page=91) | Cell 5 or 6. Exclude laboratory reproductions. |
| S63 | [Merseyside report, section 6](https://planningregister.cherwell.gov.uk/Document/Download?fileName=Appendix+2++-+Liverpool+BESS+Significant+Investigation+Report+%281%29.pdf&imageId=30&isPlan=False&module=PLA&planId=1951104&recordNumber=154109#page=26) | Suspected thermal runaway and observed deflagration. No cell number. |
| S64 | [Energy Safe Victoria, p. 1](https://www.energysafe.vic.gov.au/sites/default/files/2022-12/VBB_StatementOfFindings_FINAL_28Sep2021.pdf#page=1) | Commissioning fire and probable cooling leak. Two units, one event. |
| S65 | [DNV GL, pp. 24–26](https://www.aps.com/-/media/APS/APSCOM-PDFs/About/Our-Company/Newsroom/McMickenFinalTechnicalReport.pdf?hash=37F06DD16761765FD61DDA9AE7C9C4EF&la=en#page=32) and [competing account](https://spectrum.ieee.org/dispute-erupts-over-what-sparked-an-explosive-liion-energy-storage-accident) | Rack 15, module 2, pair 7. DNV GL identified 7-2. The initiation mechanism is disputed. |

## File provenance

The [manifest](data/files.csv) records lengths and checksums for selected Zenodo and Figshare releases, reports and individual registry responses. For S26 the author code archive is listed alongside the dataset. Report and registry sizes describe specific copies. A snapshot SHA256 checks byte identity with the reviewed copy. It does not authenticate the publisher. A source MD5 is the repository's published integrity check. Dynamic registry or web responses can change and then fail the strict snapshot check. Never interpret missing local files as negative findings.


## Field checks in v0.4

- **S29 and S30.** The e-bike pre-repair file contains 1,305 rows with a group-8 reading. The STABL archive has 3,558 rows with both reported positions in yuasa/data/cycles/cell_voltages.csv. Their headers are cell_voltage_1_6_1_1 and cell_voltage_3_5_1_12. Run `python3 scripts/audit_windows.py ../battery-data --only S29` or substitute S30 to check the file digest, member path, row count and finite readings. These counts describe populated columns only. The distinction between a connection defect and a defective cell comes from the authors’ inspection.
- **S31.** Only GIS.zip was inspected from the [Cao release](https://zenodo.org/records/10656500). The 41 numbered folders each contain three serialized tensors. Static inspection of pickle operations gave matching leading dimensions within each group and a total of 571,685 leading rows across groups. No pickle objects were loaded. No event-to-cell key was established.
- **S56.** Screened openFDA manufacturer narratives with phrases including single cell failure, U22, battery thermistor and discharge FET. Matched each selected MDR key against its single-record result and retained the manufacturer report number. Supplemental accounts are read together. A repeated position across different controllers is not a shared device ID. Reports 10319497 and 10183726 describe a switch state in returned batteries. Later accounts favor the connector interface for specific field symptoms. Neither proves a failed transistor caused a field outage.
- **S57.** Used recall chronologies and component identifiers. The Nissan current path is a diagnostic false trip with no demonstrated physical sensor failure. The reported decision date in 26E023 conflicts with its own chronology. Do not infer a failure date from that field.
- **S66.** [Yang et al., Mendeley Data v3](https://doi.org/10.17632/c7gg94tmvz.3), CC BY 4.0. Checked SHA256 for all three members against the release API. Counted shared-string transaction IDs across all eight sheets per workbook. Each ID had a single binary label. The main workbook has 1,556,000 samples in 31,449 sessions with 5,680 positive labels. The longer-than-30 workbook has 1,382,319 samples and 18,531 sessions with 747 positives. All 18,531 IDs and labels also occur in the main workbook. The landing page reports 21,175 longer sessions and 1,547,432 samples. The reason for the mismatch is unknown. Keep these records in the Mixed class.
- **S67–S70.** These studies provide plots and interpretations. In S67 the acquisition error does not identify a failed sensor chip. In S68 a possible origin is distinguished from concurrent drops. In S69 the authors propose a debris-related external short. Their text refers to both ternary and LFP chemistry, so chemistry is left unresolved. S70 distinguishes a voltage collapse from connector damage after onset.

Search scope included English and Chinese EV and storage studies, Zenodo, Mendeley Data, NASA, openFDA and NHTSA. This is a targeted review rather than a systematic census. A missing numeric series means one was not verified in the reviewed material. Archived sizes refer to individual downloads and can change upstream.
