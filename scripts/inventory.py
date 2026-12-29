"""Verify an archive against the pinned file list and local receipts."""
import csv
import json
import sys
import re
from pathlib import Path
from collect_field import manifest, verify

root = Path(sys.argv[1])
if not root.is_dir():
    raise SystemExit('Choose an existing archive')
out = csv.writer(sys.stdout, lineterminator='\n')
out.writerow(['Path','Status','Bytes','SHA256','Source MD5','Verification'])
files = manifest()
bad = False
for path in sorted(root.glob('S[0-9][0-9]*/*')):
    if not re.fullmatch(r'S[0-9]{2,}', path.parent.name):
        continue
    if path.name.startswith('.') or path.name.endswith('.receipt.json') or not path.is_file():
        continue
    name = path.relative_to(root).as_posix()
    sha = md5 = ''
    status, note = 'Partial', 'Excluded from verified totals'
    if not name.endswith('.partial'):
        try:
            if path.parent.is_symlink():
                raise ValueError('Symlink')
            row = files[name]
            md5 = row['source_md5']
            sha = verify(path, row)
            receipt = Path(str(path) + '.receipt.json')
            if receipt.is_symlink():
                raise ValueError('Receipt symlink')
            r = json.loads(receipt.read_bytes())
            if (r['id'],r['file'],r['size'],r['sha256'],r['source_md5'] or '') != (
                    path.parent.name, name, path.stat().st_size, sha, md5):
                raise ValueError('Receipt mismatch')
            status = 'Verified'
            note = ('Published MD5 + size' if md5 else 'Snapshot size') + ' + SHA256 + receipt'
            if name.startswith('S56/'):
                note += ' + report ID'
            if name.endswith('.pdf'):
                note += ' + PDF markers'
        except (ValueError, KeyError, OSError, TypeError) as e:
            status, note, bad = 'Unverified', str(e), True
    out.writerow([name, status, path.stat().st_size, sha, md5, note])
if bad:
    raise SystemExit(1)
