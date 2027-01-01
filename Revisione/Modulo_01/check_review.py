"""Verify page coverage, edition links, review prompts and packaged sources."""
from pathlib import Path
import json
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile
import fitz

here=Path(__file__).resolve().parent
root=here.parents[1]
unit=root/'Corso/01'
docs=unit/'Slide/Modulo_01'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'
old='Slide/Modulo_01/Modulo_01_en.pdf'
template='https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/blob/7a9723aa740e248157c28226f346a4d023314423/Sorgenti/Modulo_02_en.tex'


def data(file):
    return json.loads(file.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def urls(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    current=here.parent/'E01'
    pages=(current/'pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,107))+list(range(1,35))
    topics=json.loads((unit/'sito/topics.json').read_text(encoding='utf-8'))
    assert topics==data(unit/'sito/topics.js') and len(topics)==49
    catalogue=data(root/'Corso/catalogo.js')[0]
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    register=(current/'topics.md').read_text(encoding='utf-8')
    for t in topics:
        ex='E'+str(t['exercise']) if t['exercise'] else '—'
        pair=' | '.join(t[k].replace('|',r'\|') for k in ('question','answer'))
        assert f"{public}Corso/01/index.html#lezione/{t['id']}) | {t['range']} | {t['figure']} | {ex} | {pair} |" in register
        assert (unit/'sito/figures'/(t['id']+'.svg')).is_file()
    with fitz.open(docs/'Modulo_01_notes_en.pdf') as notes, fitz.open(root/old) as archive:
        assert len(archive)==85 and len(notes)==106
        for i in range(85):
            links=urls(notes[i])
            assert public+old+f'#page={i+1}' in links and template in links,i+1
            if i+1 in (62,65,66,67,68):
                assert 'https://www.math.stonybrook.edu/~mlyubich/Archive/Selected/lectures.pdf' in links
    with fitz.open(docs/'AMM_01_Practice.pdf') as student, fitz.open(docs/'AMM_01_Solutions.pdf') as key:
        for i in range(2,34):
            text=student[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n


def meetings():
    plans=data(guide/'meetings.js')
    sheets=data(guide/'workbook.js')
    assert [s['page'] for s in sheets[:2]]==[13,57]
    with fitz.open(guide/'Teaching_guide.pdf') as pdf:
        for j,total in enumerate((120,180),1):
            plan=plans[j-1]
            assert plan['m']==1 and sum(b[0] for b in plan['blocks'])==total
            assert public+f'#session/{j}' in urls(pdf[j])
            text=' '.join(pdf[j].get_text().split())
            for _,what,slides,ex in plan['blocks']:
                assert what in text,(j,what)
    for name in ('Revision','Revision_key'):
        with fitz.open(guide/(name+'.pdf')) as pdf:
            for n in (13,57):
                assert public+'Corso/01/'+old+f'#page={n}' in urls(pdf[0]),(name,n)


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'complex_numbers.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/01/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for name in ['Corso/01/Sorgenti/comune/grafici.tex','Corso/01/Laboratorio/complex_numbers.py',
                     'Corso/Guide/workbook.js','Corso/Guide/meetings.js']:
            assert name in archive.namelist()


if __name__=='__main__':
    coverage()
    meetings()
    package()
    print('Page registers, topic records, earlier edition links, meetings, laboratory and archive passed.')
