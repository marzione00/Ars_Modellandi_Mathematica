"""Record the teaching tree. Run on a clean checkout before making corrections.

The baseline is historical. Check it against that checkout, never against a revised module.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import io
import fitz


def area(p):
    parts=p.parts
    if parts[0]=='Corso':
        if parts[1].isdigit():
            return 'M'+parts[1]
        return 'Guide' if parts[1]=='Guide' else 'Portal'
    if parts[0] in ('Slide','Sorgenti','Laboratorio','archivio'):
        return 'Earlier'
    return 'Portal' if parts[0]=='sito' or parts[0]=='index.html' else 'Distribution'


def classify(p):
    if p.name=='marchio.pdf':
        return 'emblem'
    if p.suffix=='.pdf':
        return 'handout' if area(p)=='Guide' else 'solutions' if 'Solutions' in p.name else (
            'practice' if 'Practice' in p.name else 'notes' if 'notes' in p.name else 'lecture')
    if 'Laboratorio' in p.parts:
        return 'lab'
    return {'.ttf':'font','.tex':'tex','.md':'documentation','.svg':'vector',
            '.zip':'archive','.json':'data','.js':'web','.html':'web','.css':'web',
            '.py':'script','.sh':'script','.cjs':'test'}.get(p.suffix,'support')


def snapshot(root):
    out=io.StringIO()
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['area','role','path','pdf_pages','sha256'])
    for file in sorted(root.rglob('*')):
        p=file.relative_to(root)
        if p.parts[0] in ('.git','Revisione','_sito') or '__pycache__' in p.parts or not file.is_file():
            continue
        pages=''
        if p.suffix=='.pdf':
            with fitz.open(file) as pdf:
                pages=len(pdf)
        writer.writerow([area(p),classify(p),p.as_posix(),pages,hashlib.sha256(file.read_bytes()).hexdigest()])
    return out.getvalue()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout',type=Path)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=snapshot(args.checkout.resolve())
    if args.verify:
        if result!=Path(__file__).with_name('baseline.csv').read_text(encoding='utf-8'):
            raise SystemExit('Tree differs from the pre-review baseline.')
        print('Baseline matches.')
    else:
        print(result,end='')
