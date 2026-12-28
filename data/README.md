# Data directory

[Read the complete fault index](../README.md) · [Browse six topic folders](../FAULTS/)

| I need | Open |
|---|---|
| Raw BMS timing and repair confirmation side by side | [Evidence filter](evidence-filter.csv) · [Column key](../README.md#screen-by-evidence) |
| Direct links, download sizes and timing labels | [Eight BMS files](../FAULTS/01-raw-bms/index.csv) |
| All five pre-event, two pre-repair and one incident-linked recordings | [Raw BMS windows](raw-bms-windows.csv) |
| Findings from a specific component | [Sensors](../FAULTS/02-sensors/index.csv) · [Actuators](../FAULTS/03-actuators/index.csv) · [Cells and connections](../FAULTS/04-cells-and-connections/index.csv) |
| Charging sessions or controlled experiments | [Charging](../FAULTS/05-charging/index.csv) · [Laboratory tests](../FAULTS/06-lab-tests/index.csv) |
| A repair discussion and its follow-up posts | [Community cases](community.csv) |
| Failed positions explicitly named by a field source | [Indexed field failures](indexed-field-failures.csv) |
| All observations for analysis | [Catalog](catalog.csv) · [Field subset](field-evidence.csv) · [SQLite](atlas.sqlite) |
| File sizes, integrity checks and access links | [Download manifest](files.csv) |

For a reproducible reference use **Source ID + Record ID + Reported fault**. Some records share a source and an ID. The raw recordings and third-party reports remain with their providers.

## SQLite example

Find the links behind community reports on sensing and switching.

```sql
SELECT c.case_id, c.category, c.coverage, c.fault, e.label, e.url
FROM community_evidence AS c
JOIN evidence_links AS e USING (oid)
WHERE c.category IN ('Sensor', 'Actuator')
ORDER BY c.case_id, e.rowid;
```

[Source metadata](projects.json) · [Screening decisions](leads.json) · [Original six sources](original-six.csv) · [Contributing](../CONTRIBUTING.md)
