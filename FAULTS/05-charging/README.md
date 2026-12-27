# Charging station faults

[Column key](../../README.md#screen-by-evidence) · [All topics](../README.md) · [Full atlas](../../README.md) · [Topic CSV](index.csv)

| Dataset | Raw BMS window | Repair cause | Measurements and labels | Interpretation |
|---|:---:|:---:|---|---|
| **Shenzhen · Autosun v3**<br>[S66 · Autosun v3](https://data.mendeley.com/datasets/c7gg94tmvz/3) · [DOI](https://doi.org/10.17632/c7gg94tmvz.3) | — | — | [Workbook archive · 207 MB](https://data.mendeley.com/public-api/zip/c7gg94tmvz/download/3). One-minute voltage, current, power, SOC and two connector temperatures from 30 charging stations. | 5,680 of 31,449 sessions carry label 1. It combines engineer reports and thermal interruptions. There are no cell voltages or component-specific labels. |

The longer-session workbook contains 18,531 overlapping transaction IDs, including 747 positives. All occur in the main workbook. The landing page reports 21,175 longer sessions. Use the actual IDs when splitting data. Normal sessions were downsampled, so the positive fraction cannot estimate a fleet failure rate.
