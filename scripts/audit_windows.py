"""Read verified BMS files and report signal transitions without assigning fault labels."""
import argparse
import csv
import re
from io import TextIOWrapper
from math import isfinite
from zipfile import ZipFile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from statistics import median
from collect_field import manifest, verify

def repair_series(path):
    """Check that the reported group voltages are numeric in each measurement row."""
    member, channels, expected = {
        'S29': ('raw/jk_001_before_repair.csv', ['cell08'], 1305),
        'S30': ('yuasa/data/cycles/cell_voltages.csv',
                ['cell_voltage_1_6_1_1', 'cell_voltage_3_5_1_12'], 3558),
    }[path.parent.name]
    with ZipFile(path) as archive:
        matches = [f for f in archive.namelist() if f.endswith('/' + member)]
        if len(matches) != 1:
            raise ValueError(f'Expected a unique member ending in {member}')
        with archive.open(matches[0]) as stream, TextIOWrapper(stream, encoding='utf-8-sig', newline='') as f:
            reader = csv.reader(f)
            header = next(reader)
            indices = [header.index(c) for c in channels]
            count = 0
            for count, row in enumerate(reader, 1):
                if not all(isfinite(float(row[i])) for i in indices):
                    raise ValueError(f'Nonfinite reading in {member}, row {count}')
    if count != expected:
        raise ValueError(f'Expected {expected} measurement rows in {member}, found {count}')
    print(member, count, 'rows with finite readings for', ', '.join(channels))


def temperatures(path):
    streams = defaultdict(list)
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f)
        header = next(reader)
        indexes = [header.index(k) for k in ('TIME', 'BMS ID', 'CELL TEMP')]
        for line, row in enumerate(reader, 2):
            t, k, v = (row[i] for i in indexes)
            streams[k].append((t, line, round(float(v)*1000)))
    for k, data in sorted(streams.items()):
        data.sort()
        counts = Counter(t for t, _, _ in data)
        jumps = []
        prev = data[0]
        for cur in data[1:]:
            a, i, v = prev
            b, j, w = cur
            prev = cur
            if abs(w-v) < 5000 or counts[a] != 1 or counts[b] != 1:
                continue
            delta = (datetime.fromisoformat(b)-datetime.fromisoformat(a)).total_seconds()
            if 0 < delta <= 60:
                jumps.append((i, j, a, b, v/1000, w/1000, (w-v)/1000))
        print(path.name, 'ID', k, len(data), 'rows,', len(jumps), 'steps >= 5 degrees C')
        for step in jumps:
            print(*step)
        del counts

def frames(path):
    segment = 0
    with path.open(encoding='ascii') as f:
        for i, line in enumerate(f, 1):
            if line.startswith('# reconnect'):
                segment += 1
                continue
            if not line.strip():
                continue
            m = re.fullmatch(r'\(([0-9]+\.[0-9]+)\) (rx\d|tx\d) ([a-f0-9]+) \[(\d+)\]((?: [0-9a-f]{2})*)', line.strip().lower())
            if not m or len(m[5]) != int(m[4])*3:
                print('Dropped malformed line', i)
                continue
            if m[2]=='rx0' and m[4]=='8':
                yield segment, i, round(float(m[1])*1000), int(m[3], 16), bytes.fromhex(m[5])

def bmw(path):
    states, current = defaultdict(list), defaultdict(list)
    for seg, line, ms, can_id, b in frames(path):
        if can_id == 0x1FA:
            states[seg].append((line, ms, (b[1] >> 4) & 3, (b[1] >> 2) & 3))
        elif can_id == 0x112:
            current[seg].append((int.from_bytes(b[:2], 'little')-8192)/10)
    for seg, rows in states.items():
        print('Segment', seg, 'lines', rows[0][0], rows[-1][0], 'status times ms', rows[0][1], rows[-1][1],
              'switch/precharge', dict(Counter(r[2:] for r in rows)),
              'current frames', len(current[seg]), 'median A', median(current[seg]))

def byd(path):
    rows = []
    for _, line, ms, can_id, b in frames(path):
        if can_id == 0x344:
            if sum(b) % 256 != 255:
                raise ValueError(f'Bad status checksum on line {line}')
            rows.append((line, ms, (b[0] >> 7) & 1))
    gaps = [b[1]-a[1] for a,b in zip(rows, rows[1:])]
    print('Main feedback', len(rows), 'frames, min/max interval ms', min(gaps), max(gaps))
    for a,b in zip(rows, rows[1:]):
        if a[2] != b[2]:
            print('Adjacent (line, ms, bit)', a, b)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    audits = {'S29': repair_series, 'S30': repair_series, 'S34': temperatures, 'S71': bmw, 'S72': byd}
    p.add_argument('--only', choices=audits)
    args = p.parse_args()
    checked = 0
    for name, row in manifest().items():
        sid = name.split('/')[0]
        if sid not in audits or (args.only and args.only != sid):
            continue
        path = args.archive/name
        if path.suffix not in ('.csv','.txt','.zip'):
            continue
        if not path.exists():
            print('Missing', name)
            continue
        verify(path, row)
        print('Verified', name)
        audits[sid](path)
        checked += 1
    if not checked:
        raise SystemExit('No matching files present')
