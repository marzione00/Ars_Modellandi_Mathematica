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
unit=root/'Corso/08'
docs=unit/'Slide/Modulo_08'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    pages=(here.parent/'E08/pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,107))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[7]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==56
    register=(here.parent/'E08/topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].strip() and t['question'].count('|')%2==0,key
        assert f"{public}Corso/08/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_08_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_08_Practice.pdf') as tasks,fitz.open(docs/'AMM_08_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert '1782.89' in key[21].get_text()


def sources():
    tex=(unit/'Sorgenti/Modulo_08_en.tex').read_text()
    frames=re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S)
    with fitz.open(docs/'Modulo_08_notes_en.pdf') as notes:
        assert len(frames)==len(notes)==106
        assert '0.980407' in notes[25].get_text()
        for previous,links in [('07',[(1,81),(3,81),(4,82),(35,20),(36,61),(37,35),(38,23)]),
                               ('02',[(74,100),(75,101),(76,101),(77,103),(78,103),(79,101),(80,102),(81,105)])]:
            path=f'Corso/{previous}/Slide/Modulo_{previous}/Modulo_{previous}_en.pdf'
            with fitz.open(root/path) as d:
                for page,target in links:
                    assert d[target-1].get_text().strip()
                    assert public+path+f'#page={target}' in addresses(notes[page-1]),page
        assert '1.358224' in notes[58].get_text()
        assert '80.00000007' in notes[59].get_text()
        assert '79.997560' in notes[105].get_text()
        assert 'Select a title to revisit' not in tex
    with fitz.open(docs/'Modulo_08_en.pdf') as d:
        assert '79.99737434' in d[59].get_text()
        assert '421.79137' in d[63].get_text()

    s=(unit/'Sorgenti/comune/inverse.tex').read_text()
    graphs=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==98
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))
    for k,n in enumerate([1,5,6,9,12,18,19,21,23,25,28,29,30,31,32,36,39],82):
        assert r'\def\explot{s%d}\Problem{%d}'%(k,n) in ex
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
    plan=read(guide/'meetings.js')[12]
    sheet=read(guide/'workbook.js')[12]
    assert plan['m']==8 and sum(b[0] for b in plan['blocks'])==120
    assert sheet['page']==26 and 'Leave the intercept free' in sheet['given']
    assert '421.79' in plan['answer'] and '421.87' in plan['answer']
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        page=d[13]
        assert public+'#session/13' in addresses(page)
        text=' '.join(page.get_text().split())
        for _,what,slides,ex in plan['blocks']:
            assert what in text,what
            for n in slides:
                assert public+f'Corso/08/Slide/Modulo_08/Modulo_08_en.pdf#page={n}' in addresses(page),n
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        assert 'Leave the intercept free' in ' '.join(d[12].get_text().split())
        assert '0.980407' in k[4].get_text()


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'inverse.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/08/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/inverse.tex','Sorgenti/inverse_figures.py',
                     'Laboratorio/inverse.py','sito/topics.json','sito/study.js'):
            assert 'Corso/08/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('128 page pairs, 56 topics, 98 drawings, board problems, meeting 13, lab and archive passed.')
