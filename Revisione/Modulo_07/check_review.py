"""Verify the paired register, source pages, study data and distributed files."""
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
unit=root/'Corso/07'
docs=unit/'Slide/Modulo_07'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    pages=(here.parent/'E07/pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,107))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[6]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==56
    register=(here.parent/'E07/topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].strip() and t['question'].count('|')%2==0,key
        assert f"{public}Corso/07/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_07_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_07_Practice.pdf') as tasks,fitz.open(docs/'AMM_07_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert '0.005367' in key[21].get_text()


def sources():
    tex=(unit/'Sorgenti/Modulo_07_en.tex').read_text()
    frames=re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S)
    with fitz.open(docs/'Modulo_07_notes_en.pdf') as notes:
        assert len(frames)==len(notes)==106
        path='Corso/06/Slide/Modulo_06/Modulo_06_en.pdf'
        with fitz.open(root/path) as d:
            for page,target in ((3,78),(45,78),(46,78),(64,73)):
                assert d[target-1].get_text().strip()
                assert public+path+f'#page={target}' in addresses(notes[page-1]),page
        assert '79.997573' in notes[66].get_text()
        assert '79.997541' in notes[66].get_text()
        assert '0.04592240' in notes[82].get_text()
        assert 'Select a title to revisit' not in tex
        assert 'Half the gradient' in (unit/'Sorgenti/comune/networks.tex').read_text()
    with fitz.open(docs/'Modulo_07_en.pdf') as d:
        assert '79.997560' in d[66].get_text()
        assert '282, 432 and 518' in ' '.join(d[82].get_text().split())
    s=(unit/'Sorgenti/comune/networks.tex').read_text()
    graphs=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==93
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))
    for k,n in enumerate([2,7,9,11,13,16,20,21,23,30,35,37],82):
        assert r'\def\explot{s%d}\Problem{%d}'%(k,n) in ex
    assert r'\lambda_D J_D' in tex and r'\sin^2(10\pi t)' in tex
    assert '0.16' in frames[87] and '1.5' in frames[85]
    for i,frame in enumerate(frames[83:99],84):
        n=int(re.search(r'Exercise (\d+)\.',frame)[1])
        entry=next(l for l in ex.splitlines() if '\\Problem{'+str(n)+'}' in l)
        text=[]
        depth=0
        for j,c in enumerate(entry):
            if c=='{':
                if not depth:start=j+1
                depth+=1
            if c=='}':
                depth-=1
                if not depth:text.append(entry[start:j])
        assert r'\Grafico{'+text[0]+'}' in frame
        text=text[2:]
        assert len(text)==7 and all(x in frame for x in text[:5]),(i,n)
        assert f'Exercise {n}, lecture slide {text[5]}.' in frame

def teaching():
    plan=read(guide/'meetings.js')[11]
    sheet=read(guide/'workbook.js')[11]
    assert plan['m']==7 and sum(b[0] for b in plan['blocks'])==180
    assert sheet['page']==45 and '0.02 sin²(10πt)' in sheet['given']
    assert 'later counts zero weight' in plan['bridge']
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        page=d[12]
        assert public+'#session/12' in addresses(page)
        text=' '.join(page.get_text().split())
        for _,what,slides,ex in plan['blocks']:
            assert what in text,what
            for n in slides:
                assert public+f'Corso/07/Slide/Modulo_07/Modulo_07_en.pdf#page={n}' in addresses(page),n
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        assert '0.045' in d[11].get_text()
        assert '11.7063' in k[3].get_text()


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'pinn.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/07/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/networks.tex','Sorgenti/network_figures.py',
                     'Laboratorio/pinn.py','sito/topics.json','sito/study.js'):
            assert 'Corso/07/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('128 page pairs, 56 topics, 93 drawings, board problems, meeting 12, lab and archive passed.')
