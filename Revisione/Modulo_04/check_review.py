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
unit=root/'Corso/04'
docs=unit/'Slide/Modulo_04'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    pages=(here.parent/'E04/pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,156))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[3]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==81
    register=(here.parent/'E04/topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].endswith('?') and t['question'].count('|')%2==0,key
        assert f"{public}Corso/04/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        assert t['answer'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_04_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_04_Practice.pdf') as tasks,fitz.open(docs/'AMM_04_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert 'unit rates' in ' '.join(tasks[-1].get_text().split())


def sources():
    tex=(unit/'Sorgenti/Modulo_04_en.tex').read_text()
    assert 'Advanced_calculus_and_stochastic_processes' not in tex
    assert [tex.count(f'Lecture 0{m}, p') for m in (7,8)]==[30,31]
    docs_by_id={}
    for m in (5,):
        path=f'Slide/Modulo_0{m}/Modulo_0{m}_en.pdf'
        with fitz.open(root/path) as d:
            for i,page in enumerate(d,1):
                assert page.get_text().strip()
                docs_by_id[f'{m}{i:02}']=public+path+f'#page={i}'
    seen=set()
    frames=re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S)
    with fitz.open(docs/'Modulo_04_notes_en.pdf') as notes:
        assert len(frames)==len(notes)==155
        for i in range(3,133):
            key=re.search(r'\\Grafico\{(\w+)\}',frames[i-1])[1]
            links=addresses(notes[i-1])
            expected={docs_by_id[key]} if key.isdigit() else set()
            assert {u for u in links if u.startswith(public+'Slide/')}==expected,(i,key,links)
            if expected:seen.add(key)
        assert any('Corso/03/' in u and u.endswith('#page=22') for u in addresses(notes[104]))
        assert any('mathbio1.pdf#page=45' in u for u in addresses(notes[117]))
    assert len(seen)==96
    graphs=[]
    for name in ('grafici','balances'):
        s=(unit/f'Sorgenti/comune/{name}.tex').read_text()
        graphs+=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==133
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))
    assert r'\def\explot{544}\Problem{10}' in ex
    for n,graph in [(9,'cubic'),(11,'quarter'),(36,'endpoints')]:
        assert r'\def\explot{%s}\Problem{%d}'%(graph,n) in ex
    assert 'Growth of a breeding population' in ex
    for i,frame in enumerate(frames[132:148],133):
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
        assert frame.count(text[4])==1,(i,n)
        assert f'Exercise {n}, lecture slide {text[5]}.' in frame
    with fitz.open(docs/'Modulo_04_en.pdf') as d:
        assert any(u.endswith('/Corso/04/Laboratorio/systems.py') for u in addresses(d[-1]))

def teaching():
    meetings=read(guide/'meetings.js')
    sheets=read(guide/'workbook.js')
    assert [s['page'] for s in sheets[6:8]]==[41,125]
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        for j,total in ((7,120),(8,180)):
            plan=meetings[j-1]
            assert plan['m']==4 and sum(b[0] for b in plan['blocks'])==total
            assert public+f'#session/{j}' in addresses(d[j])
            text=' '.join(d[j].get_text().split())
            for _,what,slides,ex in plan['blocks']:
                assert what in text,(j,what)
                for p in slides:
                    assert public+f'Corso/04/Slide/Modulo_04/Modulo_04_en.pdf#page={p}' in addresses(d[j]),p
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        assert 'Change the matrix' in ' '.join(d[6].get_text().split())
        assert '1/3' in ' '.join(k[2].get_text().split())


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'systems.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/04/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/balances.tex','Sorgenti/balance_figures.py',
                     'Laboratorio/systems.py','sito/topics.json','sito/study.js'):
            assert 'Corso/04/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('177 page pairs, 81 topic records, 96 source mappings, 133 drawings, both meetings, lab run and archive passed.')
