"""Rebuild the English atlas offline with Python 3.10+."""
import csv, json, sqlite3, re
from collect_field import manifest
from guides import PAGES, publish
if not __debug__:
    raise SystemExit("Run without -O to validate all records.")
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
def read(p): return json.loads((DATA/p).read_text(encoding='utf8'))
projects,leads=read('projects.json'),read('leads.json')
columns=dict(id='Source ID',name='Source',group='Setting',kind='Evidence format',batch='Collection',
 category='Fault class',access='Public evidence',window='Time coverage',phase='Operating context',record='Record ID',locator='Identification',location='Location',level='System or level',
 tags='Failure modes',fault='Reported fault',scope='Scope',report='Reported amount',quantity='Quantity',unit='Unit',
 confirmed_cells='Documented cells',signals='Measurements',note='Interpretation',license='Data terms',
 evidence='Evidence basis',url='Source URL',reference='Evidence URL',raw='Raw window URL',tier='Community evidence',links='Follow-up links',
 bms='Raw BMS timing',repair='Repair cause',bms_url='Raw BMS download')
assert len(projects)==len({p['id'] for p in projects})==len({p['url'] for p in projects})
assert {p['id'] for p in projects if p['batch']=='Original six'}=={'S01','S15','S26','S27','S31','S35'}
rows=[]
case_paths=[]
files=manifest()
tmp=DATA/'atlas.tmp'
if tmp.exists():tmp.unlink()
db=sqlite3.connect(str(tmp))
db.executescript("""
PRAGMA foreign_keys=ON;
CREATE TABLE projects(id TEXT PRIMARY KEY,name TEXT,scenario TEXT,kind TEXT,batch TEXT,scope TEXT,
    signals TEXT,url TEXT UNIQUE,license TEXT,evidence TEXT);
CREATE TABLE observations(oid INTEGER PRIMARY KEY,project_id TEXT REFERENCES projects,
    category TEXT CHECK(category IN ('Battery','Sensor','Actuator','Mixed')),access TEXT NOT NULL,coverage TEXT NOT NULL,phase TEXT NOT NULL,record TEXT,locator TEXT,
    location TEXT,level TEXT,reference TEXT,fault TEXT,report TEXT,quantity INTEGER,unit TEXT,
    confirmed_cells INTEGER CHECK(confirmed_cells>0),note TEXT,
    bms TEXT NOT NULL,repair TEXT NOT NULL,bms_url TEXT NOT NULL,UNIQUE(project_id,record,fault));
CREATE TABLE community(oid INTEGER PRIMARY KEY REFERENCES observations, case_id TEXT UNIQUE NOT NULL,
    tier TEXT NOT NULL CHECK(tier IN ('Log review','Repair follow-up','Context only')));
CREATE TABLE evidence_links(oid INTEGER REFERENCES community, label TEXT, url TEXT, PRIMARY KEY(oid,label));
CREATE TABLE tags(oid INTEGER REFERENCES observations,tag TEXT,PRIMARY KEY(oid,tag));
CREATE TABLE leads(status TEXT,name TEXT,note TEXT,url TEXT PRIMARY KEY);
CREATE VIEW catalog AS SELECT p.*,o.oid,o.category,o.access,o.coverage,o.phase,o.record,o.locator,o.location,o.level,o.reference,
    o.fault,o.report,o.quantity,o.unit,o.confirmed_cells,o.note,o.bms,o.repair,o.bms_url FROM projects p JOIN observations o ON p.id=o.project_id;
CREATE VIEW field_evidence AS SELECT * FROM catalog WHERE scenario='Field';
CREATE TABLE window_files(oid INTEGER PRIMARY KEY REFERENCES observations, path TEXT REFERENCES files);
CREATE VIEW raw_bms_windows AS SELECT c.*, f.path, f.url AS raw_url, f.bytes FROM field_evidence c JOIN window_files USING(oid) JOIN files f USING(path);
CREATE TABLE case_files(oid INTEGER REFERENCES community, path TEXT REFERENCES files, PRIMARY KEY(oid,path));
CREATE VIEW community_files AS
    SELECT c.id,c.record,c.name,c.category,c.access,c.coverage,c.repair,f.path,f.bytes,f.url,
           f.snapshot_sha256,c.reference
    FROM community_evidence c JOIN case_files USING(oid) JOIN files f USING(path);
CREATE VIEW community_evidence AS SELECT c.*,m.case_id,m.tier FROM catalog c JOIN community m USING(oid);
CREATE VIEW pre_event AS SELECT * FROM field_evidence WHERE coverage IN ('Before event','Before restart','Before signal change','Before alarm','Before voltage extreme');
CREATE VIEW by_type AS SELECT scenario,category,tag,COUNT(DISTINCT id) AS sources,
    COUNT(DISTINCT CASE WHEN confirmed_cells IS NOT NULL THEN id END) AS with_cell_counts
    FROM catalog JOIN tags USING(oid) GROUP BY scenario,category,tag;
CREATE VIEW indexed_field_failures AS SELECT * FROM catalog WHERE scenario='Field' AND category='Battery' AND locator='Indexed failure';
CREATE VIEW indexed_field_damage AS SELECT * FROM catalog WHERE scenario='Field' AND locator='Indexed damage';
""")
for p in projects:
    assert re.fullmatch(r'S[0-9]{2,}', p['id'])
    assert p['group'] in ('Field','Induced') and p['observations']
    assert p['kind'] in ('Dataset','Registry','Investigation','Community report')
    db.execute('INSERT INTO projects VALUES (:id,:name,:group,:kind,:batch,:scope,:signals,:url,:license,:evidence)',p)
    for o in p['observations']:
        r=dict(p,**o)
        r['tier']=o.get('tier','')
        links=o.get('links',{})
        assert bool(links)==bool(r['tier'])==(p['batch']=='Community')
        r['links']=' | '.join(label+' '+url for label,url in links.items())
        r['raw']=''
        if 'raw_path' in o:
            source=files[o['raw_path']]
            assert source['path'].startswith(p['id']+'/') and p['group']=='Field'
            assert source['snapshot_sha256'] and o['window'] in ('Incident time unknown','Before signal change','Before restart','Before alarm','Before voltage extreme')
            r['raw']=source['url']
        fallback = 'N/A' if p['group']=='Induced' else 'Not verified'
        r['repair'] = o.get('repair', fallback)
        assert r['repair'] in (fallback,'Confirmed','Owner','Action')
        if r['repair']=='Owner':
            assert links and r['tier']!='Context only'
        r['bms'], r['bms_url'] = fallback, r['raw']
        if r['raw']:
            r['bms'] = 'Incident-linked' if r['window']=='Incident time unknown' else 'Pre-event'
        if 'pre_repair_path' in o:
            source = files[o['pre_repair_path']]
            assert not r['raw'] and r['window']=='Before repair' and source['snapshot_sha256']
            assert source['path'].startswith(p['id']+'/') and p['group']=='Field'
            r['bms'], r['bms_url'] = 'Pre-repair', source['url']
            r['raw'] = r['bms_url']
        assert o['access'] and o['window'] and o['phase']
        assert (o['window']=='During test')==(p['group']=='Induced')
        assert bool(o['unit'])==(o['quantity'] is not None)
        assert o['tags'] and o['note'] and o['fault'] and p['evidence']
        assert all(r[k].startswith('https://') for k in ('url','reference'))
        if o['confirmed_cells'] is not None:
            assert o['category']=='Battery' and 0<o['confirmed_cells']<=o['quantity']
            assert o['locator'] in ('Lab sample','Indexed failure','Indexed damage','Unindexed cell')
        if o['locator']=='Indexed failure':assert o['confirmed_cells'] and o['record'] and p['group']=='Field' and r['location']
        oid=db.execute('INSERT INTO observations VALUES(NULL,:id,:category,:access,:window,:phase,:record,:locator,:location,:level,:reference,:fault,:report,:quantity,:unit,:confirmed_cells,:note,:bms,:repair,:bms_url)',r).lastrowid
        if links:
            assert re.fullmatch('C[0-9]{2,}',o['record']) and all(url.startswith('https://') for url in links.values())
            db.execute('INSERT INTO community VALUES (?,?,?)',(oid,o['record'],o['tier']))
            db.executemany('INSERT INTO evidence_links VALUES (?,?,?)',[(oid,label,url) for label,url in links.items()])
        for path in o.get('file_paths', []):
            assert links and path.startswith(p['id']+'/') and files[path]['snapshot_sha256']
            case_paths.append((oid,path))
        db.executemany('INSERT INTO tags VALUES (?,?)',[(oid,t) for t in o['tags']])
        rows.append({k:(' / '.join(r[k]) if k=='tags' else r[k]) for k in columns})
db.executemany('INSERT INTO leads VALUES (?,?,?,?)',leads)

db.execute("""CREATE TABLE files(path TEXT PRIMARY KEY, bytes INTEGER, source_md5 TEXT,
              snapshot_sha256 TEXT, url TEXT, doi TEXT, source_id TEXT REFERENCES projects)""")
for path, fields in files.items():
    db.execute('INSERT INTO files VALUES (?,?,?,?,?,?,?)', (*fields.values(),path.split('/')[0]))
db.executemany('INSERT INTO case_files VALUES (?,?)',case_paths)
for i,row in enumerate(rows,1):
    if row['raw']:
        db.execute('INSERT INTO window_files SELECT ?, path FROM files WHERE url=? AND source_id=?',(i,row['raw'],row['id']))
assert db.execute('SELECT count(*) FROM raw_bms_windows').fetchone()[0]==sum(bool(r['raw']) for r in rows)
assert not db.execute('PRAGMA foreign_key_check').fetchall()
assert db.execute('PRAGMA integrity_check').fetchone()==('ok',)
assert db.execute('SELECT count(*) FROM catalog').fetchone()[0]==len(rows)
with (DATA/'community-files.csv').open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow([columns[k] for k in ['id','record','name','category','access','window','repair']]
                    + ['Manifest path','Bytes','Download URL','SHA256','Evidence URL'])
    writer.writerows(db.execute('SELECT * FROM community_files ORDER BY record,path'))
db.commit()
db.close()
tmp.replace(DATA/'atlas.sqlite')
def export(name,selected):
    with (DATA/name).open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(columns.values())
        writer.writerows(row.values() for row in selected)
export('catalog.csv',rows)
filter_keys = ('id','record','bms','repair','category','access','window','name','fault','bms_url','reference','note')
timings = ('Pre-event', 'Pre-repair', 'Incident-linked', 'Not verified', 'N/A')
causes = ('Confirmed', 'Owner', 'Action', 'Not verified', 'N/A')
with (DATA/'evidence-filter.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer = csv.writer(f,lineterminator='\n')
    writer.writerow([columns[k] for k in filter_keys])
    for row in sorted(rows,key=lambda r:(timings.index(r['bms']),causes.index(r['repair']),r['id'])):
        writer.writerow([row[k] for k in filter_keys])
community=sorted([r for r in rows if r['tier']],key=lambda r:r['record'])
export('community.csv',community)
export('raw-bms-windows.csv',[r for r in rows if r['raw']])
export('field-evidence.csv',[r for r in rows if r['group']=='Field'])
export('indexed-field-failures.csv',[r for r in rows if r['locator']=='Indexed failure'])
export('original-six.csv',[r for r in rows if r['batch']=='Original six'])
followups={o['record']:o['links'] for p in projects for o in p['observations'] if 'links' in o}
caseFiles={o['record']:o['file_paths'] for p in projects for o in p['observations'] if 'file_paths' in o}
payload=json.dumps(dict(rows=rows,followups=followups,columns=columns,leads=leads,files=list(files.values()),caseFiles=caseFiles),ensure_ascii=False).replace('<',r'\u003c')
from base64 import b64encode
def embedded(name):
    return 'data:image/svg+xml;base64,' + b64encode((ROOT/'assets'/name).read_bytes()).decode('ascii')
page=(ROOT/'scripts/template.html').read_text(encoding='utf8').replace('__ATLAS_DATA__',payload).replace('__LOGO__',embedded('batfa.svg')).replace('__ICON__',embedded('batfa-mark.svg'))
assert not re.search('[\u3400-\u9fff]',page)
(ROOT/'index.html').write_text(page,encoding='utf8')
print(len(projects),'sources,',len(rows),'observations,',len(leads),'screening decisions')
publish(rows, columns, files)
release = PAGES + [
    'CITATION.cff', '.zenodo.json', 'README.md', 'data/README.md', 'scripts/guides.py', 'VERIFICATION.md', 'data/community.csv', 'data/community-files.csv', 'scripts/audit_community.py', 'LICENSE', 'NOTICE.md', 'CONTRIBUTING.md', 'METHODS.md', '.gitignore',
    '.github/workflows/check.yml', 'index.html', 'scripts/build.py', 'scripts/check.py',
    'scripts/template.html', 'scripts/collect_field.py', 'scripts/inventory.py', 'scripts/audit_field.py', 'scripts/audit_windows.py', 'data/raw-bms-windows.csv',
    'data/projects.json', 'data/leads.json', 'data/atlas.sqlite', 'data/files.csv',
    'assets/fault-paths.svg', 'assets/batfa-mark.svg', 'assets/batfa.svg', 'assets/batfa.png',
    'data/field-evidence.csv', 'data/catalog.csv', 'data/evidence-filter.csv', 'data/indexed-field-failures.csv', 'data/original-six.csv'
]
with ZipFile(ROOT/'Battery-Failure-Atlas-v1.0.zip','w',ZIP_DEFLATED) as z:
    for name in release:
        z.write(ROOT/name,'battery-failure-atlas/'+name)
