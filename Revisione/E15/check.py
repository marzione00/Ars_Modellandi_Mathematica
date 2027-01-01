"""Verify the earlier English edition. Run at the repository root with PyMuPDF."""
import csv
import io
import json
from pathlib import Path
import re
import sys
import unicodedata
import fitz


def tidy(value):
    return ' '.join(unicodedata.normalize('NFKC', value).split())


def words(value):
    return ''.join(c for c in tidy(value).lower() if c.isalnum())


def data(name):
    return json.loads(Path('sito', name+'.js').read_text().split(' = ', 1)[1].strip().rstrip(';'))


def ref(page):
    return tidy(page.get_text().split('Sources\n')[-1]).split('Trigonometry and Fractals, ')[1].split(' (81-page')[0].split('. •')[0].rstrip('.')


here = Path(__file__).resolve().parent
book = data('catalogo')['modules']
pairs = data('verifiche')
guide = Path('archivio/README.md').read_text()
anchors = set(s.lower() for s in re.findall(r'^## (\w+)$', guide, re.M))
assert anchors == set('numbers rates linear substitutions systems transforms chains withdrawal'.split())
target = 'Ars_Modellandi_Mathematica_Lectiones/'
files = {m[k]: len(m['titles']) for m in book for k in ('pdf', 'notes')}
out = io.StringIO()
writer = csv.writer(out, lineterminator='\n')
writer.writerow(['module','page','heading','study_codes','note_sources'])
labels = set()
total = local = 0
with fitz.open('Corso/01/Slide/Modulo_01/Modulo_01_notes_en.pdf') as current:
    for m in book:
        num = m['id']
        with fitz.open(m['pdf']) as slides, fitz.open(m['notes']) as notes:
            assert slides.get_toc() == notes.get_toc()
            assert [r[2] for r in notes.get_toc()] == list(range(1, len(slides)+1))
            for n,(p,q,title) in enumerate(zip(slides,notes,m['titles'],strict=True),1):
                total += 1
                codes = [t['id'] for part in m['parts'] for t in part['lessons'] if t['start'] <= n <= t['end']]
                assert all(len(pairs[code])==2 and all(pairs[code]) for code in codes)
                labels.update(codes)
                source = tidy(q.get_text().split('Sources\n')[-1])
                assert source and not title.endswith('?')
                writer.writerow([num,n,title,' '.join(codes),source])
                if num==1:
                    assert ref(q) == ref(current[n-1]), (n,ref(q),ref(current[n-1]))
                    assert any(l.get('uri','').endswith(f"{m['pdf']}#page={n}") for l in current[n-1].get_links())
                for page in [p,q]:
                    for link in page.get_links():
                        uri = link.get('uri','')
                        assert 'Advanced_calculus_and_stochastic_processes' not in uri, uri
                        if target not in uri:
                            continue
                        address = uri.split(target)[1]
                        if address.startswith('blob/main/archivio/README.md#'):
                            assert address.split('#')[1] in anchors
                            local += 1
                        if address.startswith('Slide/') and '#page=' in address:
                            path, number = address.split('#page=')
                            assert 1 <= int(number) <= files[path]
                            local += 1
            if num == 7:
                for i in range(1,63):
                    first = 2 if i==1 else 2*i+1
                    for offset, text in enumerate(pairs[f'M7.{i:02}']):
                        assert words(text) in words(notes[first-1+offset].get_text()), (i,offset)
assert total==693 and len(labels)==325 and labels==set(pairs)
table = Path('Corso/05/Sorgenti/README.md').read_text()
rows = [s for s in table.splitlines() if s.startswith('| ') and '/Slide/Modulo_06/Modulo_06_en.pdf#page=' in s]
for i,(row,old,new) in enumerate(zip(rows,[35,43,55,33,39,41,51,47,53,52,37,45,49],
                                    [43,53,69,41,49,51,65,57,67,66,47,55,59],strict=True),1):
    original = {1:'27–28',2:'29–30',3:'31–33'}.get(i,str(i+30))
    assert row.startswith(f'| {i} | {original} |')
    assert list(map(int,re.findall('#page=(\\d+)',row))) == [old,new,3+(i-1)//2,3+(i-1)//2]
report = here/'pages.csv'
if '--write' in sys.argv:
    report.write_text(out.getvalue(), encoding='utf-8')
assert report.read_text(encoding='utf-8') == out.getvalue()
print(total,'page pairs,',len(labels),'topics,',local,'source and page links, 85 cross-edition references, 13 example rows and 62 questions with answers.')
