"""Publish the six topic folders from the corresponding sections of README.md."""
import csv
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
# Each field finding belongs to one component group. Raw files form an overlapping view.
TOPICS = [
    ('01-raw-bms', 'Raw BMS downloads', 'Raw'),
    ('02-sensors', 'Sensors and measurement circuits', 'Sensor'),
    ('03-actuators', 'Actuators and switching', 'Actuator'),
    ('04-cells-and-connections', 'Cells, modules and connections', 'Battery'),
    ('05-charging', 'Charging station faults', 'Mixed'),
    ('06-lab-tests', 'Laboratory failure tests', 'Induced'),
]
PAGES = ['FAULTS/README.md'] + [
    f'FAULTS/{slug}/{file}' for slug, _, _ in TOPICS for file in ('README.md', 'index.csv')
]


def selected(row, group):
    if group == 'Raw':
        return bool(row['raw'])
    if group == 'Induced':
        return row['group'] == 'Induced'
    return row['group'] == 'Field' and row['category'] == group


def section(text, title):
    marker = f'## {title}\n'
    if text.count(marker) != 1:
        raise ValueError(f'Expected a single section for {title}')
    return text.split(marker)[1].split('\n## ')[0].strip()


def flags(row):
    timing, cause = row['bms'], row['repair']
    if row['bms_url']:
        timing = f"[{timing}]({row['bms_url']})"
        if row['bms']=='Incident-linked':
            timing = f'**{timing}**'
    if cause in ('Confirmed','Owner'):
        cause = f'**{cause}**'
    return tuple('—' if x=='Not verified' else x for x in (timing,cause))


def validate_rows(body, rows, group):
    """Match the source, record and evidence URL together, even for shared studies."""
    lines = [line for line in body.splitlines() if line.startswith('| **')]
    expected = Counter((' · '.join(filter(None, (r['id'], r['record']))),
                        unquote(r['reference']), unquote(r['raw']), flags(r)) for r in rows)
    for line in lines:
        assert line.count('|') == 6, line
        labels = tuple(c.strip() for c in line.split('|')[2:4])
        key = re.search(r'<br>\[(S\d+[^\]]*)\]', line).group(1)
        urls = {unquote(url) for url in re.findall(r'\]\((https://[^)]+)\)', line)}
        matches = [k for k in expected if k[0] == key and k[1] in urls and (not k[2] or k[2] in urls) and k[3] == labels]
        if len(matches) != 1:
            raise ValueError(f'{group} has an unmatched or ambiguous row for {key}')
        match = matches[0]
        expected[match] -= 1
        if not expected[match]:
            del expected[match]
    if expected:
        raise ValueError(f'{group} is missing {expected}')


def publish(rows, columns, files):
    text = (ROOT / 'README.md').read_text(encoding='utf8')
    landing = ['# Fault guides', '', '[Full atlas](../README.md) · [All findings](../data/catalog.csv)',
               '', 'Open a guide for the evidence and its limits, or select CSV for the records. '
               'See the [column key](../README.md#screen-by-evidence) before filtering. The first group overlaps the others.',
               '', '| Guide | Records | Export |', '|---|---:|---|']
    for slug, title, group in TOPICS:
        subset = [r for r in rows if selected(r, group)]
        body = section(text, title)
        validate_rows(body, subset, group)
        folder = ROOT / 'FAULTS' / slug
        folder.mkdir(parents=True, exist_ok=True)
        landing.append(f'| [{title}]({slug}/) | {len(subset)} | [CSV]({slug}/index.csv) |')
        nav = '[Column key](../../README.md#screen-by-evidence) · [All topics](../README.md) · [Full atlas](../../README.md) · [Topic CSV](index.csv)'
        # Keep same-page section links local. Jump to the main guide for other topics.
        body = body.replace('](#repairs-and-connection-faults)', '](../../README.md#repairs-and-connection-faults)') if group == 'Actuator' else body
        (folder / 'README.md').write_text(f'# {title}\n\n{nav}\n\n{body}\n', encoding='utf8')
        keys = ['id','record','name','fault','access','window','location','note','reference','url']
        if group == 'Raw':
            keys = ['id','record','name','raw','bytes','signals','window','note','reference']
        else:
            keys += ['raw','links']
        keys[2:2] = ['bms', 'repair']
        if group != 'Raw':
            keys[keys.index('raw')] = 'bms_url'
        with (folder / 'index.csv').open('w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow([columns.get(k, 'Bytes') for k in keys])
            sizes = {file['url']:file['bytes'] for file in files.values()}
            for row in subset:
                writer.writerow([sizes[row['raw']] if k == 'bytes' else row[k] for k in keys])
    (ROOT / 'FAULTS/README.md').write_text('\n'.join(landing)+'\n', encoding='utf8')
