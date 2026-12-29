# Contributing a finding

1. Search for the incident, device, registry key and DOI first. Record a follow-up under its existing event when the evidence supports that link.
2. Edit [projects.json](data/projects.json) for included findings or [leads.json](data/leads.json) for screening decisions. Use a new stable S-number with at least two digits for a new source. Provide a persistent link, an exact evidence location, terms, a quantity with its original unit, and a limitation. Document competing accounts. Choose access, window and phase from the existing public evidence, time coverage and operating context values. Keep charger-only labels with mixed causes out of the three component counts.
3. Keep telemetry, registry narratives, reports, third-party contact information and private keys outside Git. For optional downloads add a pinned HTTPS path, exact bytes and published checksum or reviewed snapshot hash to [files.csv](data/files.csv).
4. Follow [the classification rules](METHODS.md). Record the measurement topology, e.g. two parallel cells per channel. Unknown counts are null. A label, a repair, a voltage dip and a teardown finding carry different evidence.
5. Run both offline commands in the README. Check the resulting CSV and HTML diff. Add checks and update version counts when changing the release. In your pull request identify what changed, how you verified it and which questions remain.

Report mistakes with a source ID, row or event key and the evidence for the correction. Omit personal details and third-party attachments.

## Community submissions

Preserve existing C-numbers. For a new case use the next unused C-number, the Community collection and a tier from [Methods](METHODS.md). Add named HTTPS links to the initial report, relevant attachment post and any follow-up. Specify whether the same operator and equipment can be traced through those posts. Keep unrelated accounts separate. State the time anchor and give a reproducible row or frame selection. Include conflicting observations. Remove personal identifiers, precise locations and private links.

List reviewed attachment paths under `file_paths` for each community observation, including shared attachments only where relevant. Pin their sizes and digests in the manifest. Gateway exports and logs that begin during symptoms should appear only under `file_paths`. Update the release checks and evidence notes accordingly. Never commit extracted traces. The release manifest in [build.py](scripts/build.py) must match the tracked files. Review each new file before adding it to both the manifest and Git.

## Keep the reader guides in sync

Edit the corresponding table in the main [README](README.md) alongside each catalog change. Preserve the source and record label in the first column and the exact evidence link. Include a direct file link for raw windows in both the raw table and the component table. The build checks these entries and generates the [topic guides](FAULTS/) and compact CSVs from the six sections. Commit the regenerated files with your changes.

Apply the [screening rules](METHODS.md#screening-by-raw-timing-and-repair-outcome) to the same equipment and finding. Use `pre_repair_path` for a verified pre-repair archive and `raw_path` for a checked event recording. If the file is linked to an incident without a verifiable time anchor, set `window` to `Incident time unknown`. Set `repair` to Confirmed, Owner or Action only when supported. Omit unsupported fields. Match the two table labels to these classifications, including the direct download URL on the timing label.
