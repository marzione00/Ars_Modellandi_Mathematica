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
unit=root/'Corso/05'
docs=unit/'Slide/Modulo_05'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    current=here.parent/'E05'
    pages=(current/'pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,154))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[4]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==80
    register=(current/'topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].strip() and t['question'].count('|')%2==0,key
        assert f"{public}Corso/05/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        assert t['answer'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_05_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_05_Practice.pdf') as tasks,fitz.open(docs/'AMM_05_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert 'costless holding' in ' '.join(tasks[-1].get_text().split())


def sources():
    tex=(unit/'Sorgenti/Modulo_05_en.tex').read_text()
    assert 'Advanced_calculus_and_stochastic_processes' not in tex
    docs_by_id={}
    for m in (6,):
        path=f'Slide/Modulo_0{m}/Modulo_0{m}_en.pdf'
        with fitz.open(root/path) as d:
            for i,page in enumerate(d,1):
                assert page.get_text().strip()
                docs_by_id[f'{m}{i:02}']=public+path+f'#page={i}'
    seen=set()
    frames=re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S)
    with fitz.open(docs/'Modulo_05_notes_en.pdf') as notes:
        assert len(frames)==len(notes)==153
        for i in range(3,131):
            key=re.search(r'\\Grafico\{(\w+)\}',frames[i-1])[1]
            links=addresses(notes[i-1])
            expected={docs_by_id[key]} if key.isdigit() else set()
            assert {u for u in links if u.startswith(public+'Slide/')}==expected,(i,key,links)
            if expected:seen.add(key)
        assert any('Corso/04/' in u and u.endswith('#page=83') for u in addresses(notes[74]))
        assert any('Corso/03/' in u and u.endswith('#page=92') for u in addresses(notes[2]))
    assert len(seen)==96
    graphs=[]
    for name in ('grafici','transforms'):
        s=(unit/f'Sorgenti/comune/{name}.tex').read_text()
        graphs+=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==129
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))
    assert r'\def\explot{seconddata}\Problem{16}' in ex
    assert r'\def\explot{ledger}' not in ex
    assert 's^2X-2s+3' in (unit/'Sorgenti/comune/transforms.tex').read_text()
    for i,frame in enumerate(frames[130:146],131):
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
    with fitz.open(docs/'Modulo_05_en.pdf') as d:
        assert any(u.endswith('/Corso/05/Laboratorio/laplace.py') for u in addresses(d[-1]))

def teaching():
    meetings=read(guide/'meetings.js')
    sheets=read(guide/'workbook.js')
    assert [s['page'] for s in sheets[8:10]]==[61,78]
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        for j,total in ((9,120),(10,180)):
            plan=meetings[j-1]
            assert plan['m']==5 and sum(b[0] for b in plan['blocks'])==total
            assert public+f'#session/{j}' in addresses(d[j])
            text=' '.join(d[j].get_text().split())
            for _,what,slides,ex in plan['blocks']:
                assert what in text,(j,what)
                for p in slides:
                    assert public+f'Corso/05/Slide/Modulo_05/Modulo_05_en.pdf#page={p}' in addresses(d[j]),p
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        assert 'slide 61' in ' '.join(d[8].get_text().split())
        assert 'ln(2)/4' in ' '.join(k[3].get_text().split())


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'laplace.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/05/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/transforms.tex','Sorgenti/transform_figures.py',
                     'Laboratorio/laplace.py','sito/topics.json','sito/study.js'):
            assert 'Corso/05/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('175 page pairs, 80 topic records, 96 source mappings, 129 drawings, both meetings, lab run and archive passed.')
