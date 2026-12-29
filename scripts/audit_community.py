"""Recompute selected community summaries from pinned files, without extracting archives."""
import argparse
import csv
import io
import statistics
import zipfile
import xml.etree.ElementTree as ET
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


def compare(actual, expected, label):
    if actual != expected:
        raise ValueError(f'{label}: got {actual!r}, expected {expected!r}')
    print(label, actual)


def seplos(folder):
    """Match device and signal headers together. A blank is not a negative alarm."""
    for suffix, total, alarms, no_alarm in [('1630', 36, 8, 35), ('2222', 65, 6, 64)]:
        path = folder / f'seplos-{suffix}.csv'
        with path.open(encoding='utf-8-sig', newline='') as f:
            devices, signals, units, *rows = csv.reader(f)
        columns = list(zip(devices, signals, strict=True))
        def index(device, signal):
            i, = [i for i, col in enumerate(columns) if col == (device, signal)]
            return i
        bus, monitor = 'VE.Bus System [276]', 'Battery Monitor [512]'
        inv, bat = index(bus, 'Voltage'), index(monitor, 'Voltage')
        low, warn = index(bus, 'Low battery'), index(monitor, 'Low voltage alarm')
        compare((units[inv], units[bat]), ('V', 'V'), 'Voltage units')
        flags = [i for i, r in enumerate(rows, 4) if r[low] == 'Alarm']
        counts = len(rows), len(flags), sum(r[warn] == 'No alarm' for r in rows)
        compare(counts, (total, alarms, no_alarm), f'{path.name} rows / inverter alarms / monitor clear')
        if suffix == '1630':
            compare(flags[0], 14, 'First inverter alarm line')
            compare((rows[6][0], rows[6][inv], rows[6][bat], rows[6][warn], rows[10][0]),
                    ('2025-12-02 16:35:20', '23.46', '53.34', 'No alarm', '2025-12-02 16:35:30'),
                    'Line 10 timestamp / VE.Bus V / monitor V / monitor flag / line 14 timestamp')


def dyness(folder):
    """Read the specific pinned workbook in memory. Worksheet row 1 is empty."""
    with zipfile.ZipFile(folder/'dyness-vrm.zip') as archive:
        member, = [p for p in archive.namelist() if '/' not in p and p.endswith('.xlsx')]
        if archive.getinfo(member).file_size > 1024**2:
            raise ValueError('Unexpected workbook size')
        workbook = io.BytesIO(archive.read(member))
    with zipfile.ZipFile(workbook) as book:
        sheet = 'xl/worksheets/sheet1.xml'
        if book.getinfo(sheet).file_size > 16 * 1024**2:
            raise ValueError('Unexpected worksheet size')
        xml = ET.fromstring(book.read(sheet))
    rows = {}
    for row in xml.findall('.//{*}row'):
        number = int(row.attrib['r'])
        rows[number] = {cell.attrib['r'].removesuffix(str(number)):
                        ''.join(cell.itertext()) for cell in row.findall('./{*}c')}
    compare(tuple(rows[3][k] for k in ('BB', 'BF', 'CL')),
            ('Low battery', 'High DC Ripple', 'Low voltage alarm'), 'Alarm columns')
    data = {n: r for n, r in rows.items() if n >= 5 and r.get('A')}
    alarms = [n for n, r in data.items() if r['BB'] == 'Alarm']
    overlap = sum(data[n]['BF'] == 'Warning' and data[n]['CL'] == 'No alarm' for n in alarms)
    compare((len(data), len(alarms), overlap, min(alarms)), (1009, 40, 40, 166),
            'Rows / inverter alarms / ripple warning with monitor clear / first alarm row')
    compare(tuple(data[166][k] for k in ('A','AQ','CC')),
            ('2025-10-05 07:10:50', '52.32', '52.37'), 'Timestamp / VE.Bus V / monitor V')


def precharge(folder):
    lines = (folder/'precharge.txt').read_text(encoding='utf-8').splitlines()
    starts = [line for line in lines if 'Precharge: Starting sequence' in line]
    stops = [line for line in lines if 'Precharge: Disabling Precharge' in line]
    compare((len(starts), len(stops), lines[0].split()[0], lines[-1].split()[0]),
            (70, 71, '27.080', '29.180'), 'Start / disable messages / first and last time (s)')


def foxess(folder):
    rows = [line.split() for line in (folder/'ep11.txt').read_text(encoding='utf-8').splitlines()]
    rx = [row for row in rows if row[1] == 'RX0']
    tx = [row for row in rows if row[1] == 'TX1']
    limits = [row for row in rx if row[2] == '1872']
    compare((len(rows), len(rx), len(tx), len(limits)), (266, 235, 31, 13),
            'Frames / RX0 / TX1 / RX0 ID 1872')
    compare({tuple(row[4:8]) for row in limits}, {('E0', '10', '20', '0D')},
            'First four bytes of received 1872 frames')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    audits = {'S73': tower, 'S76': lambda d: voltages(d/'PV-473787.zip', '20250206_BYD_BMS1 - Kopie.log', 128),
              'S90': bolt, 'S91': seplos, 'S92': dyness, 'S94': precharge, 'S95': foxess}
    parser.add_argument('sources', nargs='+', choices=audits)
    args = parser.parse_args()
    for source in args.sources:
        for name, row in manifest().items():
            if name.startswith(source+'/'):
                verify(args.archive/name, row)
        audits[source](args.archive/source)


if __name__ == '__main__':
    main()
