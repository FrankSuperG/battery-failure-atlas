"""Plan by default. Download selected, size-bounded files only with --fetch."""
import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIB = 1024**2


def manifest():
    with (ROOT / 'data/files.csv').open(encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    files = {}
    for r in rows:
        path = r['path']
        if (not re.fullmatch(r'S[0-9]{2,}/[^/\\]+', path) or Path(path).name in ('.','..','')
                or path.endswith(('/.', '/..')) or path in files or not r['url'].startswith('https://')
                or int(r['bytes']) <= 0 or not (r['source_md5'] or r['snapshot_sha256'])):
            raise ValueError(f'Invalid manifest entry {path}')
        files[path] = r
    return files


def verify(file, row):
    if file.is_symlink() or file.stat().st_size != int(row['bytes']):
        raise ValueError('Size mismatch or symlink')
    md5, sha = hashlib.md5(usedforsecurity=False), hashlib.sha256()
    with file.open('rb') as f:
        for chunk in iter(lambda: f.read(MIB), b''):
            md5.update(chunk)
            sha.update(chunk)
    if row['source_md5'] and row['source_md5'] != 'md5:' + md5.hexdigest():
        raise ValueError('Published MD5 mismatch')
    if row['snapshot_sha256'] and row['snapshot_sha256'] != sha.hexdigest():
        raise ValueError('Snapshot SHA256 mismatch')
    if row['path'].startswith('S56/'):
        records = json.loads(file.read_bytes())['results']
        if len(records) != 1 or str(records[0]['mdr_report_key']) != Path(row['path']).stem:
            raise ValueError('Report ID mismatch')
    if row['path'].endswith('.pdf'):
        with file.open('rb') as f:
            if f.read(5) != b'%PDF-':
                raise ValueError('Missing PDF signature')
            f.seek(max(0, file.stat().st_size - 2048))
            if b'%%EOF' not in f.read():
                raise ValueError('Missing PDF end marker')
    return sha.hexdigest()


def acquire(root, row):
    dst = root / row['path']
    receipt = Path(str(dst) + '.receipt.json')
    if dst.parent.is_symlink() or dst.is_symlink() or receipt.is_symlink():
        raise ValueError('Refusing symlink')
    dst.parent.mkdir(exist_ok=True)
    if dst.exists():
        sha = verify(dst, row)
    else:
        if receipt.exists():
            raise ValueError('Receipt without data. Review locally.')
        with tempfile.TemporaryDirectory(dir=dst.parent) as temp:
            path = Path(temp) / 'payload'
            subprocess.run(['curl', '-q', '-fsSL', '--proto', '=https', '--max-time', '1800',
                            '--max-filesize', row['bytes'], '-o', str(path), row['url']], check=True)
            sha = verify(path, row)
            with path.open('rb') as src, dst.open('xb') as f:
                shutil.copyfileobj(src, f)
            verify(dst, row)
    if receipt.exists():
        prior = json.loads(receipt.read_bytes())
        if (prior['sha256'], prior['size'], prior['file'], prior['source_md5'] or '') != (
                sha, int(row['bytes']), row['path'], row['source_md5']):
            raise ValueError('Receipt mismatch')
    else:
        with receipt.open('x') as f:
            json.dump(dict(id=dst.parent.name, file=row['path'], size=int(row['bytes']), sha256=sha,
                           source_md5=row['source_md5'] or None, url=row['url'],
                           verified_utc=datetime.now(timezone.utc).isoformat()), f, indent=2)
    print('Verified', row['path'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('sources', nargs='+', help='Source ID or exact path from files.csv')
    parser.add_argument('--fetch', action='store_true')
    parser.add_argument('--source-mib', type=int, default=500)
    parser.add_argument('--total-mib', type=int, default=1024)
    args = parser.parse_args()
    root = args.archive.resolve()
    if ROOT == root or ROOT in root.parents or not root.is_dir():
        parser.error('Choose an existing data folder outside the repository')
    files = manifest()
    chosen = {}
    for key in args.sources:
        matches = {k:v for k,v in files.items() if k == key or k.startswith(key + '/')}
        if not matches:
            parser.error('No pinned files for ' + key)
        chosen.update(matches)
    totals, needed = {}, 0
    for name, row in chosen.items():
        size = int(row['bytes'])
        code = name.split('/')[0]
        totals[code] = totals.get(code, 0) + size
        if not (root / name).exists():
            needed += size
    for code, size in totals.items():
        print(f'{code} selected {size:,} bytes ({size/MIB:.2f} MiB)')
    print(f'Missing {needed:,} bytes. Existing files are checked on --fetch.')
    if any(n > args.source_mib*MIB for n in totals.values()) or needed > args.total_mib*MIB:
        raise SystemExit('Over budget. No transfer started.')
    if not args.fetch:
        return
    if needed + max(int(r['bytes']) for r in chosen.values()) > shutil.disk_usage(root).free:
        raise SystemExit('Insufficient free space')
    for row in chosen.values():
        acquire(root, row)


if __name__ == '__main__':
    main()
