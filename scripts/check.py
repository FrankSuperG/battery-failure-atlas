"""Offline publication checks and negative tests of the transfer guards."""
import csv
import json
import sqlite3
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from collect_field import ROOT, manifest, verify

if not __debug__:
    raise SystemExit('Run tests without -O')
data = ROOT / 'data'
db = sqlite3.connect((data/'atlas.sqlite').as_uri()+'?mode=ro', uri=True)
def query(sql):
    return db.execute(sql).fetchone()[0]

def table(name):
    with (data/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

assert query('PRAGMA integrity_check') == 'ok'
assert not db.execute('PRAGMA foreign_key_check').fetchall()
catalog = table('catalog.csv')
assert query('SELECT count(*) FROM catalog') == len(catalog)
assert table('indexed-field-failures.csv') == [r for r in catalog if r['Identification']=='Indexed failure']
assert query('SELECT count(*) FROM indexed_field_failures') == len(table('indexed-field-failures.csv'))
assert not query("SELECT count(*) FROM catalog WHERE category != 'Battery' AND confirmed_cells IS NOT NULL")
assert query('SELECT count(*) FROM files') == len(manifest())
field = table('field-evidence.csv')
assert field == [r for r in catalog if r['Setting']=='Field']
assert query('SELECT count(*) FROM field_evidence') == len(field)
assert query('SELECT count(*) FROM pre_event') == sum(r['Time coverage'] in ('Before event','Pre-incident file','Before restart','Before signal change') for r in field)
assert not query("SELECT count(*) FROM sqlite_master WHERE name IN ('field_positions','snapshot_codes','snapshot_positions','agv_coverage')")
assert all(r['Operating context'] and r['Time coverage'] and r['Public evidence'] for r in field)
assert len({r['Record ID'] for r in field if r['Source ID']=='S56'}) == sum(r['Source ID']=='S56' for r in field)
assert {r['Fault class'] for r in field if r['Source ID']=='S67' and r['Record ID']=='C3'} == {'Battery','Sensor'}
assert not any(r['Source ID']=='S66' and r['Fault class']!='Mixed' for r in field)
assert len({r['Source ID'] for r in table('original-six.csv')}) == 6
windows=table('raw-bms-windows.csv')
assert windows == [r for r in field if r['Raw window URL']]
assert {(r['Source ID'],r['Fault class']) for r in windows} == {('S34','Battery'),('S34','Sensor'),('S71','Actuator'),('S72','Actuator')}
assert all(not r['Documented cells'] and r['Raw window URL'].startswith('https://') for r in windows)
assert sorted(db.execute('SELECT id,record,raw_url FROM raw_bms_windows'))==sorted((r['Source ID'],r['Record ID'],r['Raw window URL']) for r in windows)
page = (ROOT / 'index.html').read_text(encoding='utf8')
payload = json.JSONDecoder().raw_decode(page.split('const {rows,columns,leads,files}=',1)[1])[0]
assert all(token not in page for token in ['__ICON__','__LOGO__','__ATLAS_DATA__'])
assert not any((data/name).exists() for name in ['snapshot-positions.csv','field-positions.csv','agv-coverage.csv','snapshot-codes.csv'])
assert payload['files'] == list(manifest().values())
assert [{label: str(row[k]) if row[k] is not None else '' for k,label in payload['columns'].items()}
        for row in payload['rows']] == catalog
with zipfile.ZipFile(ROOT / 'Battery-Failure-Atlas-v0.5.zip') as archive:
    assert not archive.testzip()
    for entry in archive.namelist():
        relative = Path(entry).relative_to('battery-failure-atlas')
        assert relative.parts[0] in ('data','scripts','.github','assets') or len(relative.parts)==1
        assert relative.suffix not in ('.rar','.zip','.pdf','.partial')
        assert relative.name not in ('storage.csv','START_HERE.md','agv-coverage.csv','snapshot-codes.csv')
        assert not relative.name.endswith(('-positions.csv','.receipt.json','.xlsx','.pkl'))
        if relative.parts[0]=='data':
            assert relative.name in ('raw-bms-windows.csv','catalog.csv','field-evidence.csv','files.csv','indexed-field-failures.csv','original-six.csv','projects.json','leads.json','atlas.sqlite')
        content = archive.read(entry)
        assert all((b'/' + prefix + b'/') not in content for prefix in (b'Volumes', b'Users'))
        assert content == (ROOT / relative).read_bytes()
with tempfile.TemporaryDirectory() as temp:
    args = [sys.executable, str(ROOT/'scripts/collect_field.py'), temp]
    for selection, expected in [(['S26'],0),(['S31','--fetch'],1),(['S27','--total-mib','1','--fetch'],1)]:
        result = subprocess.run(args + selection,capture_output=True)
        assert result.returncode == expected and not list(Path(temp).iterdir())
    test = Path(temp)/'altered'
    test.write_bytes(b'wrong')
    try:
        verify(test, dict(bytes=5,source_md5='md5:'+'0'*32))
    except ValueError as exc:
        assert 'MD5' in str(exc)
    else:
        raise AssertionError('Modified data accepted')
print('Offline checks passed')
