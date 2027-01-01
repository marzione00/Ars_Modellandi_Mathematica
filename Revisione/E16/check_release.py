"""Verify an E16 stage and its editorial record. Supply --write only for a new release."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import io
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

here = Path(__file__).resolve().parent
repo = here.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('stage',type=Path)
parser.add_argument('--write',action='store_true')
args = parser.parse_args()
stage = args.stage.resolve()
files = sorted(p.relative_to(stage) for p in stage.rglob('*') if p.is_file())
if len(files)!=970 or sum(p.suffix=='.pdf' for p in files)!=62:
    raise ValueError('Check the staged file list and the number of books')
record = io.StringIO()
writer = csv.writer(record, lineterminator='\n')
writer.writerow(['path','bytes','sha256'])
for path in files:
    payload = (stage/path).read_bytes()
    if not payload or (repo/path).read_bytes()!=payload:
        raise ValueError(f'Check stage against sources for {path}')
    writer.writerow([path.as_posix(),len(payload),sha256(payload).hexdigest()])
with ZipFile(stage/'Sorgenti.zip') as archive:
    if len(archive.namelist())!=462 or len(set(archive.namelist()))!=462:
        raise ValueError('Source inventory differs')
    for member in archive.namelist():
        if archive.read(member)!=(repo/member).read_bytes():
            raise ValueError(member)

with tempfile.TemporaryDirectory() as tmp:
    current = Path(tmp)/'report.csv'
    subprocess.run([sys.executable,'-B',str(here.parent/'E00/audit.py'),'--check','--write',str(current)],
                   cwd=repo,check=True)
    with current.open(encoding='utf-8') as f:
        rows = csv.reader(f)
        header = next(rows)
        actual = Counter(tuple(row) for row in rows)
    decisions = Counter()
    for path in sorted(here.parent.glob('E*/retained.csv')):
        with path.open(encoding='utf-8') as f:
            for row in csv.DictReader(f):
                if not row['decision'].strip():
                    raise ValueError(f'No editorial reason in {path}')
                decisions[tuple(row[k] for k in header)] += 1
    if decisions!=actual:
        raise ValueError(f'Unreviewed {actual-decisions}, stale {decisions-actual}')
manifest = here/'release.csv'
if args.write:
    manifest.write_text(record.getvalue(),encoding='utf-8')
if manifest.read_text(encoding='utf-8')!=record.getvalue():
    raise ValueError('Staged files differ from release.csv')
print(len(files),'files, 462 archive members and',sum(actual.values()),'individual decisions agree.')
