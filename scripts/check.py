"""Offline publication checks and negative tests of the transfer guards."""
import csv
import re
from guides import PAGES, TOPICS, selected, section, validate_rows
import json
import sqlite3
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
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
assert query('SELECT count(*) FROM catalog') == len(catalog) == 106
assert query('SELECT count(*) FROM projects') == 70
assert query("SELECT count(*) FROM projects WHERE scenario='Field'") == 58
assert query('SELECT count(*) FROM indexed_field_failures') == 13
assert dict(db.execute('SELECT category,count(*) FROM field_evidence GROUP BY category')) == {
    'Battery':51,'Sensor':23,'Actuator':19,'Mixed':1}
assert dict(db.execute('SELECT tier,count(*) FROM community GROUP BY tier')) == {
    'Log review':9,'Repair follow-up':19,'Context only':5}
assert table('indexed-field-failures.csv') == [r for r in catalog if r['Identification']=='Indexed failure']
assert query('SELECT count(*) FROM indexed_field_failures') == len(table('indexed-field-failures.csv'))
assert not query("SELECT count(*) FROM catalog WHERE category != 'Battery' AND confirmed_cells IS NOT NULL")
assert query('SELECT count(*) FROM files') == len(manifest())
field = table('field-evidence.csv')
assert field == [r for r in catalog if r['Setting']=='Field']
assert query('SELECT count(*) FROM field_evidence') == len(field)
assert query('SELECT count(*) FROM pre_event') == sum(r['Time coverage'] in ('Before event','Before restart','Before signal change','Before alarm','Before voltage extreme') for r in field)
assert not query("SELECT count(*) FROM sqlite_master WHERE name IN ('field_positions','snapshot_codes','snapshot_positions','agv_coverage')")
assert all(r['Operating context'] and r['Time coverage'] and r['Public evidence'] for r in field)
assert len({r['Record ID'] for r in field if r['Source ID']=='S56'}) == sum(r['Source ID']=='S56' for r in field)
assert {r['Fault class'] for r in field if r['Source ID']=='S67' and r['Record ID']=='C3'} == {'Battery','Sensor'}
assert not any(r['Source ID']=='S66' and r['Fault class']!='Mixed' for r in field)
assert len({r['Source ID'] for r in table('original-six.csv')}) == 6
windows=table('raw-bms-windows.csv')
assert len(windows) == len({r["Raw window URL"] for r in windows}) == 8
assert windows == [r for r in field if r['Raw window URL']]
assert {(r['Source ID'],r['Fault class']) for r in windows} == {('S29','Battery'),('S30','Battery'),('S34','Battery'),('S34','Sensor'),('S71','Actuator'),('S72','Actuator'),('S73','Battery'),('S76','Battery')}
assert all(not r['Documented cells'] and r['Raw window URL'].startswith('https://') for r in windows)
assert sorted(db.execute('SELECT id,record,raw_url FROM raw_bms_windows'))==sorted((r['Source ID'],r['Record ID'],r['Raw window URL']) for r in windows)
page = (ROOT / 'index.html').read_text(encoding='utf8')
payload = json.JSONDecoder().raw_decode(page.split('const {rows,columns,leads,files,followups,caseFiles}=',1)[1])[0]
assert all(token not in page for token in ['__ICON__','__LOGO__','__ATLAS_DATA__'])
assert not any((data/name).exists() for name in ['snapshot-positions.csv','field-positions.csv','agv-coverage.csv','snapshot-codes.csv'])
community=table('community.csv')
assert community==sorted((r for r in field if r['Community evidence']),key=lambda r:r['Record ID'])
assert {r['Record ID'] for r in community}=={f'C{i:02}' for i in range(1,34)}
assert query('SELECT count(*) FROM community_evidence')==len(community)
assert not query("SELECT count(*) FROM community_evidence WHERE confirmed_cells IS NOT NULL")
assert sorted(db.execute('SELECT case_id,label,url FROM community JOIN evidence_links USING(oid)'))==sorted(
    (case,label,url) for case,links in payload['followups'].items() for label,url in links.items())
assert {r['Record ID'] for r in community if r['Raw window URL']}=={'C01','C05'}
assert {r['Record ID'] for r in community if r['Community evidence']=='Context only'}=={'C14','C15','C16','C17','C20'}
assert all(r['Source ID']=='S73' for r in community if r['Record ID'] in ('C01','C02'))
assert not query("SELECT count(*) FROM pre_event WHERE id='S73' AND record='C02'")
assert payload['files'] == list(manifest().values())
attachments = table('community-files.csv')
assert len(attachments)==18 and len({r['Download URL'] for r in attachments})==16
assert [tuple(r.values()) for r in attachments] == [
    tuple(map(str, row)) for row in db.execute('SELECT * FROM community_files ORDER BY record,path')]
assert {r['Manifest path'] for r in attachments} == {
    name for name in manifest() if name.split('/')[0] in {r['Source ID'] for r in community}}
assert {(r['Record ID'],r['Manifest path']) for r in attachments} == {
    (case,path) for case,paths in payload['caseFiles'].items() for path in paths}
assert set(payload['caseFiles']['C02']) == {'S73/PV-525434.zip','S73/PV-525444.zip'}
assert {r['Record ID'] for r in community if r['Public evidence']=='Gateway export'} == {'C21','C22'}
assert query("SELECT count(*) FROM pre_event WHERE access='Gateway export' AND bms_url=''") == 2
assert not query("SELECT count(*) FROM raw_bms_windows WHERE access='Gateway export'")
assert query("SELECT count(*) FROM catalog WHERE id IN ('S100','S101','S102','S103')") == 4
assert [{label: str(row[k]) if row[k] is not None else '' for k,label in payload['columns'].items()}
        for row in payload['rows']] == catalog
# Data availability alone does not establish a pre-event window.
assert not query("SELECT count(*) FROM pre_event WHERE bms IN ('Incident-linked','Pre-repair')")
assert db.execute("SELECT coverage FROM catalog WHERE record='C01'").fetchone() == ('Before voltage extreme',)
assert query("SELECT count(*) FROM pre_event WHERE bms='Pre-event'") == 5
assert all(r['Raw window URL'] == r['Raw BMS download'] for r in catalog)
quick = table('evidence-filter.csv')
keys = list(quick[0])
assert Counter(tuple(r[k] for k in keys) for r in quick) == Counter(tuple(r[k] for k in keys) for r in catalog)
assert dict(db.execute('SELECT bms,count(*) FROM catalog GROUP BY bms')) == {
    'Incident-linked':1,'Pre-event':5,'Pre-repair':2,'Not verified':86,'N/A':12}
assert dict(db.execute('SELECT repair,count(*) FROM catalog GROUP BY repair')) == {
    'Confirmed':1,'Owner':4,'Action':28,'Not verified':61,'N/A':12}
assert db.execute("SELECT id,record FROM catalog WHERE bms='Incident-linked'").fetchall()==[('S34','Accident AGV')]
assert db.execute("SELECT id,bms FROM catalog WHERE repair='Confirmed'").fetchall()==[('S30','Pre-repair')]
assert set(db.execute("SELECT record FROM catalog WHERE repair='Owner'"))=={('C04',),('C12',),('C27',),('C28',)}
assert not query("SELECT count(*) FROM catalog WHERE bms='Incident-linked' AND repair IN ('Confirmed','Owner')")
assert not query("SELECT count(*) FROM catalog WHERE (scenario='Induced') != (bms='N/A' AND repair='N/A')")
assert not query("SELECT count(*) FROM catalog WHERE bms_url!='' AND NOT EXISTS (SELECT 1 FROM files WHERE source_id=catalog.id AND url=bms_url AND snapshot_sha256!='')")
assert Counter((r['Source ID'],r['Record ID'],r['Raw BMS timing'],r['Repair cause'],r['Raw BMS download']) for r in quick) == Counter(db.execute('SELECT id,record,bms,repair,bms_url FROM catalog'))
# Check the reader-facing tables, direct file links and navigation.
readme = (ROOT / 'README.md').read_text(encoding='utf8')
assert f'{len(catalog)} findings from {query("SELECT count(*) FROM projects")} sources' in readme
assert f'[{len(community)} community cases]' in readme
assert f'Of these, {len(field)} describe field operation' in readme
assert f'**Action** ({sum(r["Repair cause"]=="Action" for r in field)} interventions' in readme
assert f'**Owner** ({sum(r["Repair cause"]=="Owner" for r in field)} self-reported' in readme
# Check the archived catalog metadata without adding a YAML runtime dependency.
zenodo = json.loads((ROOT / '.zenodo.json').read_text(encoding='utf8'))
citation = (ROOT / 'CITATION.cff').read_text(encoding='utf8')
assert zenodo['upload_type'] == 'dataset' and zenodo['license'] == 'cc-by-4.0'
assert zenodo['creators'][0]['name'] == 'Guo, Feng'
assert zenodo['creators'][0]['orcid'] in citation
assert zenodo['title'] in citation and zenodo['title'] in readme
assert f'version: "{zenodo["version"]}"' in citation
assert f'Version {zenodo["version"]} covers {len(catalog)} findings' in zenodo['description']
for document in (readme, citation, zenodo['description'], (ROOT / 'index.html').read_text(encoding='utf8')):
    assert 'FWO' in document and '1252326N' in document
diagram = ET.parse(ROOT / 'assets/fault-paths.svg').getroot()
assert diagram.find('{*}title') is not None and diagram.find('{*}desc') is not None
assert '](assets/fault-paths.svg)' in readme
for element in diagram.iter():
    assert element.tag.rsplit('}',1)[-1] not in ('script','foreignObject','image')
    assert not any(k.lower().startswith('on') or k.endswith('href') for k in element.attrib)
new_logs = [r for r in attachments if r['Record ID'] in ('C21','C22','C24','C25')]
assert len(new_logs)==5 and sum(int(r['Bytes']) for r in new_logs)==406307
assert all(readme.count(']('+r['Download URL']+')')==2 for r in new_logs)
for slug, title, group in TOPICS:
    subset = [r for r in payload['rows'] if selected(r, group)]
    validate_rows(section(readme, title), subset, group)
    topic = ROOT / 'FAULTS' / slug
    guide = (topic / 'README.md').read_text(encoding='utf8')
    validate_rows(guide, subset, group)
    with (topic / 'index.csv').open(encoding='utf-8-sig') as f:
        compact = list(csv.DictReader(f))
    assert [(r['Source ID'],r['Record ID'],r['Evidence URL']) for r in compact] == [
        (r['id'],r['record'],r['reference']) for r in subset]
    assert f'[{len(subset)} ' in next(line for line in readme.splitlines() if f'(FAULTS/{slug}/)' in line)
    assert [(r['Raw BMS timing'],r['Repair cause']) for r in compact] == [
        (r['bms'],r['repair']) for r in subset]
    if group == 'Raw':
        sizes = {f['url']:f['bytes'] for f in payload['files']}
        assert all(r['Bytes']==sizes[r['Raw window URL']] for r in compact)

for name in ['README.md','data/README.md','NOTICE.md','CONTRIBUTING.md','METHODS.md','VERIFICATION.md',*PAGES]:
    if not name.endswith('.md'):
        continue
    doc = ROOT / name
    body = doc.read_text(encoding='utf8')
    assert not re.search(r'[\u3400-\u9fff]', body), name
    for target in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"', body):
        link = target[0] or target[1]
        if link.startswith('mailto:'):
            assert name == 'README.md' and re.fullmatch(r'mailto:[a-z.]+@vito\.be', link)
            continue
        if link.startswith('https://'):
            continue
        path, _, anchor = link.partition('#')
        dest = (doc.parent / path).resolve() if path else doc
        assert dest.is_relative_to(ROOT) and dest.exists(), (name,link)
        if anchor:
            headings = re.findall(r'^#+ (.+)$',dest.read_text(encoding='utf8'),re.M)
            assert anchor in {re.sub(r'[^\w -]', '', h.lower()).replace(' ','-') for h in headings}, (name,link)
with zipfile.ZipFile(ROOT / 'Battery-Failure-Atlas-v0.9.zip') as archive:
    assert not archive.testzip()
    released = {str(Path(x).relative_to('battery-failure-atlas')) for x in archive.namelist()}
    if (ROOT/'.git').exists():
        tracked = set(subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')) - {''}
        assert released == tracked, f'Review tracked paths and release manifest: {released ^ tracked}'
    for entry in archive.namelist():
        relative = Path(entry).relative_to('battery-failure-atlas')
        if relative.parts[0] == 'FAULTS':
            assert relative.as_posix() in PAGES
        else:
            assert relative.parts[0] in ('data','scripts','.github','assets') or len(relative.parts)==1
        assert relative.suffix not in ('.rar','.zip','.pdf','.partial')
        assert relative.name not in ('storage.csv','START_HERE.md','agv-coverage.csv','snapshot-codes.csv')
        assert not relative.name.endswith(('-positions.csv','.receipt.json','.xlsx','.pkl'))
        if relative.parts[0]=='data':
            assert relative.name in ('README.md','evidence-filter.csv','community.csv','community-files.csv','raw-bms-windows.csv','catalog.csv','field-evidence.csv','files.csv','indexed-field-failures.csv','original-six.csv','projects.json','leads.json','atlas.sqlite')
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
    # Exercise both archive layouts without including any provider data in Git.
    from audit_windows import repair_series
    for sid, member, columns, count in [
        ('S29', 'raw/jk_001_before_repair.csv', ['cell08'], 1305),
        ('S30', 'yuasa/data/cycles/cell_voltages.csv', ['cell_voltage_1_6_1_1', 'cell_voltage_3_5_1_12'], 3558),
    ]:
        path = Path(temp)/sid/'fixture.zip'
        path.parent.mkdir()
        header = ','.join(columns) + '\n'
        sample = ','.join(['3.5'] * len(columns)) + '\n'
        for bad in (False, True):
            with zipfile.ZipFile(path, 'w') as z:
                first = sample.replace('3.5', 'nan', 1) if bad else sample
                z.writestr('folder/' + member, header + first + sample * (count - 1))
            try:
                repair_series(path)
            except ValueError as exc:
                assert bad and 'Nonfinite' in str(exc)
            else:
                assert not bad, 'Nonfinite reading accepted'
print('Offline checks passed')
