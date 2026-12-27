"""Recompute field label and time coverage tables without extracting/executing source code."""
import argparse
import csv
import json
import math
import io
import os
import xml.etree.ElementTree as ET
import zipfile
import subprocess
import tarfile
from collections import Counter
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from collect_field import manifest, verify


@contextmanager
def archive_stream(path, member=None):
    cmd = ['bsdtar', '-xOf', str(path), member] if member else [
        'bsdtar', '-cf', '-', '--format', 'pax', '@' + str(path)]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, env=dict(os.environ, LC_ALL='C')) as proc:
        with proc.stdout as stream:
            yield stream
        if proc.wait():
            raise ValueError(f'Cannot read {path} / {member}')


def write(out, filename, header, rows):
    with (out / filename).open('w', newline='', encoding='utf8') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def positions(root, out):
    path = root / 'S26/DataForPub.rar'
    with archive_stream(root / 'S26/author-code.rar', 'code/dataProcess.ipynb') as f:
        notebook = json.load(f)
        if not any('Case 1 indicates a micro-short circuit' in ''.join(c['source'])
                   for c in notebook['cells']):
            raise ValueError('Review the codebook')
    names = subprocess.check_output(['bsdtar', '-tf', str(path)], text=True,
                                    env=dict(os.environ, LC_ALL='C')).splitlines()
    raw = {Path(n).name for n in names if n.startswith('predefinedDataset/data/') and n.endswith('.csv')}
    sets = []
    for member in ['predefinedDataset/processedData/predefined_device_cell_level.csv',
                   'fullDataset/cellFeature.csv']:
        labels, devices = set(), set()
        with archive_stream(path, member) as f:
            header = next(f).decode().strip().split(',')
            index = header.index('cell_index')
            label = header.index('cell_label_true' if index == 1 else 'cell_label')
            for n, line in enumerate(f, 1):
                row = line.split(b',', 3)
                devices.add(row[0])
                if float(row[label]) == 1:
                    i = float(row[index])
                    if not i.is_integer() or i < 1:
                        raise ValueError(row[:3])
                    labels.add((row[0].decode(), int(i)))
        print(member, n, 'rows,', len(devices), 'filenames,', len(labels),
              'positions across', len({d for d, i in labels}), 'filenames')
        sets.append(labels)
    subset, full = sets
    with archive_stream(path, 'predefinedDataset/processedData/predefinedFeatures.json') as f:
        features = json.load(f)
    predefined = {(d, int(i)) for d, x in features.items() for i in x['device_label']['case1']}
    with archive_stream(root / 'S26/author-code.rar', 'DataLabel.xlsx') as f:
        with zipfile.ZipFile(io.BytesIO(f.read())) as z:
            sheet = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    rows = sheet.findall('.//{*}row')
    if ''.join(rows[0][2].itertext()) != 'case1':
        raise ValueError('Check label workbook')
    workbook = {(''.join(row[0].itertext()), int(i)) for row in rows[1:]
                for i in ''.join(row[2].itertext()).split(',') if i}
    # Stream one device at a time using this pinned version's indentation.
    full_json, seen, block = set(), set(), []
    with archive_stream(path, 'fullDataset/fullDataset.json') as f:
        for line in f:
            if line.startswith(b'  "') and line.rstrip().endswith(b'{'):
                block = [line]
            elif block:
                block.append(line)
                if line.startswith(b'  }'):
                    entry = json.loads(b'{' + b''.join(block).rstrip().rstrip(b',') + b'}')
                    d, x = next(iter(entry.items()))
                    seen.add(d.encode())
                    full_json.update((d, int(i)) for i in x['device_label']['case1'])
                    block = []
    if seen != devices or full_json != full:
        raise ValueError('Full CSV and JSON differ. Review before publishing.')
    print('Full CSV and JSON match. Predefined CSV / JSON / workbook / raw files:',
          len(subset), len(predefined), len(workbook), len(raw))
    write(out, 'field-positions.csv',
          ['source_id', 'filename', 'cell_index', 'label', 'full_csv_and_json',
           'predefined_csv', 'predefined_json', 'author_workbook', 'raw_available', 'filename_in_full'],
          (['S26', d, i, 'case1', int((d, i) in full), int((d, i) in subset),
            int((d, i) in predefined), int((d, i) in workbook), int(d in raw), int(d.encode() in devices)]
           for d, i in sorted(full | subset | predefined | workbook)))


def snapshots(root, out):
    data, labels = {}, {}
    with archive_stream(root / 'S27/Data & Code.rar') as stream:
        with tarfile.open(fileobj=stream, mode='r|') as tar:
            for item in tar:
                if not item.isfile() or not item.name.startswith(('Data & Code/Data/', 'Data & Code/Label/')):
                    continue
                _, folder, name = item.name.split('/')
                lines = tar.extractfile(item).read().splitlines()
                table = data if folder == 'Data' else labels
                if name in table:
                    raise ValueError('Duplicate ' + name)
                if folder == 'Data':
                    width = len(lines[0].split(b','))
                    if len(lines) < 2 or any(len(row.split(b',')) != width for row in lines):
                        raise ValueError(name)
                    data[name] = (len(lines)-1, width)
                else:
                    values = [float(v) for v in lines[1:]]
                    if lines[0] != b'0' or any(v not in range(5) for v in values):
                        raise ValueError(name)
                    labels[name] = list(map(int, values))
    if not data or data.keys() != labels.keys() or any(data[k][1] != len(v) for k,v in labels.items()):
        raise ValueError('Snapshot and label mismatch')
    print('S27', len(data), 'pairs', Counter(data.values()))
    counts = Counter(v for values in labels.values() for v in values)
    write(out, 'snapshot-codes.csv', ['source_id','code','positions','snapshots_with_code'],
          (['S27', i, counts[i], sum(i in v for v in labels.values())] for i in sorted(counts)))
    write(out, 'snapshot-positions.csv', ['source_id','snapshot','column_1based','code'],
          (['S27', k, i, code] for k in sorted(labels, key=lambda x:int(Path(x).stem))
           for i, code in enumerate(labels[k],1) if code != 0))


def coverage(root, out):
    times, counts = {}, {}
    with (root / 'S34/Accident_AGV_Battery_Raw_Dataset.csv').open(encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f)
        header = next(reader)
        if header[1:11] != ['TIME', 'BMS ID'] + [f'V{i}' for i in range(1,9)] or 'V9' in header:
            raise ValueError(header)
        amp = header.index('AMP')
        for row in reader:
            if len(row) != len(header) or not row[2]:
                raise ValueError(reader.line_num)
            k = row[2]
            t = datetime.fromisoformat(row[1])
            if k not in times:
                times[k], counts[k] = [], Counter()
            seq, count = times[k], counts[k]
            if seq and t < seq[-1]:
                count['backward'] += 1
            seq.append(t)
            try:
                volts = list(map(float, row[3:11]))
                if not all(map(math.isfinite, volts + [float(row[amp])])):
                    raise ValueError()
                if min(volts) <= 0:
                    count['nonpositive'] += 1
            except ValueError:
                count['invalid'] += 1
    rows = []
    for k, seq in sorted(times.items()):
        count = counts[k]
        unique = sorted(set(seq))
        gaps = Counter(int((b-a).total_seconds()) for a,b in zip(unique, unique[1:]))
        rows.append(['S34', k, len(seq), 8, min(seq), max(seq), len(seq)-len(unique),
                     count['backward'], count['invalid'], count['nonpositive'],
                     gaps.most_common(1)[0][0], max(gaps), sum(n for s,n in gaps.items() if s>300)])
    write(out, 'agv-coverage.csv', ['source_id','bms_id','rows','voltage_channels','first_time',
          'last_time','repeated_times','backward_steps','invalid_voltage_or_current_rows',
          'nonpositive_voltage_rows_among_valid','modal_gap_s','max_gap_s','gaps_over_300s'], rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--only', choices=['S26','S27','S34'])
    args = parser.parse_args()
    project = Path(__file__).resolve().parents[1]
    if args.out.resolve().is_relative_to(project):
        parser.error('Choose an output folder outside the public index')
    args.out.mkdir(exist_ok=True, parents=True)
    files = manifest()
    inputs = {
        'S26': ('S26/DataForPub.rar', 'S26/author-code.rar'),
        'S27': ('S27/Data & Code.rar',),
        'S34': ('S34/Accident_AGV_Battery_Raw_Dataset.csv',),
    }
    for code, fn in [('S26', positions), ('S27', snapshots), ('S34', coverage)]:
        if args.only in (None, code):
            for name in inputs[code]:
                verify(args.archive / name, files[name])
            fn(args.archive.resolve(), args.out)
