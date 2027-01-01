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
unit=root/'Corso/06'
docs=unit/'Slide/Modulo_06'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    pages=(here.parent/'E06/pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,107))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[5]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==56
    register=(here.parent/'E06/topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].strip() and t['question'].count('|')%2==0,key
        assert f"{public}Corso/06/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        assert t['answer'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_06_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_06_Practice.pdf') as tasks,fitz.open(docs/'AMM_06_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert '17.8658' in key[10].get_text()


def sources():
    tex=(unit/'Sorgenti/Modulo_06_en.tex').read_text()
    frames=re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S)
    assert 'Euler Steps, Error and Stability' not in tex
    assert len(re.findall(r'Euler Steps and Stability\}, Lecture 11, pp?\.',tex))==43
    with fitz.open(docs/'Modulo_06_notes_en.pdf') as notes:
        assert len(frames)==len(notes)==106
        for start,end,folder,num,target in [
            (13,13,'','02',23),(53,53,'Corso/04/','04',88),(49,50,'Corso/05/','05',85),
            (51,54,'Corso/05/','05',75),(55,56,'Corso/05/','05',79),
            (59,62,'Corso/04/','04',79)]:
            path=folder+f'Slide/Modulo_{num}/Modulo_{num}_en.pdf'
            with fitz.open(root/path) as d:
                assert d[target-1].get_text().strip()
            for page in range(start,end+1):
                assert public+path+f'#page={target}' in addresses(notes[page-1]),page
    s=(unit/'Sorgenti/comune/steps.tex').read_text()
    graphs=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==84
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))
    for k,n in [(82,12),(83,19),(84,9)]:
        assert r'\def\explot{s%d}\Problem{%d}'%(k,n) in ex
    assert '0.6(180-N(1))=8.4384' in ex and 'e_n=Y_n-y(t_n)' in tex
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
        assert frame.count(text[4])==1,n
        assert f'Exercise {n}, lecture slide {text[5]}.' in frame

def teaching():
    plan=read(guide/'meetings.js')[10]
    sheet=read(guide/'workbook.js')[10]
    assert not any(block[3] for block in plan["blocks"])
    assert {87,91} <= {p for block in plan["blocks"] for p in block[2]}
    assert [p['value'] for p in read(guide/'revision.js')['W11']['parts']]==[340,292]
    assert plan['m']==6 and sum(b[0] for b in plan['blocks'])==120
    assert sheet['page']==37 and 'computed minus exact' in sheet['given']
    assert 'opposite order' not in plan['answer']
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        page=d[11]
        assert public+'#session/11' in addresses(page)
        text=' '.join(page.get_text().split())
        for _,what,slides,ex in plan['blocks']:
            assert what in text,what
            for n in slides:
                assert public+f'Corso/06/Slide/Modulo_06/Modulo_06_en.pdf#page={n}' in addresses(page),n
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        assert 'computed minus exact' in ' '.join(d[10].get_text().split())
        assert 'Dₙ = Yₙ − 300' in ' '.join(k[3].get_text().split())


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'euler.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/06/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/steps.tex','Sorgenti/euler_figures.py',
                     'Laboratorio/euler.py','sito/topics.json','sito/study.js'):
            assert 'Corso/06/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('128 page pairs, 56 topics, 84 drawings, board problems, meeting 11, lab and archive passed.')
