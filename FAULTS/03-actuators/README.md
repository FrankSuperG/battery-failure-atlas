# Actuators and switching

[Column key](../../README.md#screen-by-evidence) · [All topics](../README.md) · [Full atlas](../../README.md) · [Topic CSV](index.csv)

[Contactor logs](#contactor-feedback-and-precharge-logs) · [Inspections and recalls](#contactor-inspection-replacement-and-recalls) · [Charge switches and heaters](#charge-switches-and-heaters)

### Contactor feedback and precharge logs

Power loss can occur when a controller blocks precharge, a fuse opens, an interlock changes or a contactor fails. These logs provide different ways to distinguish those possibilities.

| System and source | Raw BMS window | Repair cause | Available recording | Diagnostic limit |
|---|:---:|:---:|---|---|
| **BMW i3 · Solax**<br>[S71 · Issue 3126](https://github.com/dalathegreat/Battery-Emulator/issues/3126#issuecomment-6313462727) | [Pre-event](https://github.com/user-attachments/files/33763238/can_log.txt) | — | CAN log. 109 frames indicate engaged and unblocked. After the restarts, 142 and 125 frames indicate open and blocked. | Median current changed from 7.8 A to 0 A. Reset gaps prevent locating the switching instant or proving coil failure. |
| **BYD Dolphin**<br>[S72 · Issue 1043](https://github.com/dalathegreat/Battery-Emulator/issues/1043#issuecomment-2783028176) | [Pre-event](https://github.com/user-attachments/files/19631289/canlog.txt) | — | CAN log. Byte 0 bit 7 rises at 2.609 s and falls between 1116.127 and 1116.227 s. | Commanded shutdown, protection and a test stop remain possible. There is no independent auxiliary contact measurement. |
| **Tesla Model 3 · Deye**<br>[S74 · C03](https://github.com/dalathegreat/Battery-Emulator/issues/2257#issuecomment-4355109625) | — | Action | [Controller log](https://github.com/dalathegreat/Battery-Emulator/issues/2257#issuecomment-4318440299) with 38 samples. A [separate excerpt](https://github.com/dalathegreat/Battery-Emulator/issues/2257#issuecomment-4318548139) indicates positive side stuck open in 8 of 11 samples. | Closure reportedly returned after power conversion system replacement. The interlock and low-voltage supply also changed. |
| **SMA SBS 2.5**<br>[S85 · C15](https://github.com/dalathegreat/Battery-Emulator/issues/1959#issuecomment-3797011480)<br>[Pairing capture](https://github.com/dalathegreat/Battery-Emulator/issues/1959#issuecomment-3765903788) | — | — | [Inverter trace](https://github.com/user-attachments/files/24699269/HVS_Pairing_Start-4-CanStocktNachContaktorsClosing.trc.txt). 726 pairing frames, none with ID 0x610. | A firmware change resolved pairing. A later isolation-related contactor opening cannot be synchronized with this trace. |

For a similar symptom caused by a reported **high-voltage fuse**, see BMW i3 C04 under [repairs](../../README.md#repairs-and-connection-faults).

### Contactor inspection, replacement and recalls

| System and source | Raw BMS window | Repair cause | Evidence available | What the evidence supports |
|---|:---:|:---:|---|---|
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
