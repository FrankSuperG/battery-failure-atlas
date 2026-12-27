"""Recompute selected community summaries from pinned files, without extracting archives."""
import argparse
import csv
import io
import statistics
import zipfile
from datetime import datetime
from pathlib import Path
from collect_field import manifest, verify


def table(path, member):
    with zipfile.ZipFile(path) as archive:
        info = archive.getinfo(member)
        if info.file_size > 12 * 1024**2:
            raise ValueError('Unexpected member size')
        with archive.open(info) as raw:
            return list(csv.reader(io.TextIOWrapper(raw, encoding='utf-8-sig'), delimiter='\t'))


def voltages(path, member, channels):
    raw = table(path, member)
    header = raw[3]
    fields = [header.index(f'Ucell{k}') for k in range(1, channels + 1)]
    samples = []
    for line, row in enumerate(raw[4:], 5):
        values = [round(float(row[i].replace(',', '.')) * 1000) for i in fields]
        samples.append((line, datetime.fromisoformat(row[0]), values))
    intervals = [(b[1] - a[1]).total_seconds() for a, b in zip(samples, samples[1:])]
    print(path.name, len(samples), 'samples, median interval (s)', statistics.median(intervals))
    print('Minimum (mV, channel, line)', min((min(v), v.index(min(v))+1, i) for i, t, v in samples))
    print('Maximum (mV, channel, line)', max((max(v), v.index(max(v))+1, i) for i, t, v in samples))
    return samples


def tower(folder):
    samples = voltages(folder/'PV-525315.zip', '20250821_BYD_BMS1.log', 96)
    events = table(folder/'PV-525444.zip', 'BMS Historical Info ()2025-08-22 155002.txt')
    native = table(folder/'PV-525434.zip', 'bmslog.xls')
    print('Native and converted record counts', len(native), len(events)-1)
    # Only the cited rows have been matched across exports.
    def check_line(n):
        if native[n-1][:2] != events[n-1][:2]:
            raise ValueError(f'Native time/code mismatch on line {n}')

    flags = [i for i, row in enumerate(events, 1) if 'Temperature Sensor Failure' in row[6]]
    for n in flags:
        check_line(n)
    if flags != [24,25,93,94,97,98] or any('BIC Communication Failure' not in events[n-1][6] for n in flags):
        raise ValueError('Check C02 alarm rows')
    print('Temperature flag lines', flags,
          'with BIC fault', sum('BIC Communication Failure' in events[n-1][6] for n in flags))
    print('Sampling cable flag lines', [i for i,r in enumerate(events,1) if 'Voltage Sampling cable off' in r[3]])
    peaks = [(n,t) for n,t,v in samples if v[57] >= 3650 and v[57] == max(v)]
    alarms = [(i,r) for i,r in enumerate(events,1) if r[0].startswith('2025-08-21')
              and r[1]=='2' and r[4]=='Cells OverVoltage;']
    offsets = []
    for (line, t), (i, event) in zip(peaks, alarms, strict=True):
        pos, = [j for j,r in enumerate(events,1) if r[0]==event[0] and r[1]=='21' and r[13]=='Cell NO.58']
        check_line(i)
        check_line(pos)
        offsets.append((t-datetime.fromisoformat(event[0])).total_seconds())
        print('Candidate logger / event / position lines', line, i, pos)
    if offsets != [6759,6760,6762,6760]:
        raise ValueError('Check C01 alignment')
    print('Candidate offsets (s)', offsets, 'median', statistics.median(offsets))


def bolt(folder):
    for path in sorted(folder.glob('*.csv')):
        if 'S90/'+path.name not in manifest():
            continue
        with path.open(encoding='utf-8-sig', newline='') as f:
            rows = list(csv.DictReader(f))
        spreads = [int(x['cell_max_mv'])-int(x['cell_min_mv']) for x in rows]
        field = 'cell_min_position_1_indexed'
        hits = sum(r[field]=='49' for r in rows) if field in rows[0] else 'unavailable'
        if path.name.startswith('10_'):
            print('Penultimate spread (mV)', spreads[-2])
            if (len(rows), hits, spreads[0], spreads[-2:]) != (242, 107, 148, [35, 36]):
                raise ValueError('Check C20 recovery')
        if path.name.startswith('03_') and (len(rows), hits) != (1980, 1980):
            raise ValueError('Check C20 selected events')
        print(path.name, len(rows), 'rows, min position 49', hits,
              'first and last spreads (mV)', spreads[0], spreads[-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('sources', nargs='+', choices=['S73','S76','S90'])
    args = parser.parse_args()
    for source in args.sources:
        for name, row in manifest().items():
            if name.startswith(source+'/'):
                verify(args.archive/name, row)
        folder = args.archive/source
        if source=='S73':
            tower(folder)
        elif source=='S76':
            voltages(folder/'PV-473787.zip', '20250206_BYD_BMS1 - Kopie.log', 128)
        else:
            bolt(folder)


if __name__ == '__main__':
    main()
