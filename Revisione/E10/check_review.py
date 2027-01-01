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
unit=root/'Corso/10'
docs=unit/'Slide/Modulo_10'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    pages=(here.parent/'E10/pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,107))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[9]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==56
    register=(here.parent/'E10/topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].strip() and t['question'].count('|')%2==0,key
        assert f"{public}Corso/10/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_10_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_10_Practice.pdf') as tasks,fitz.open(docs/'AMM_10_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert '315' in key[21].get_text()


def sources():
    tex=(unit/'Sorgenti/Modulo_10_en.tex').read_text()
    frames=re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S)
    with fitz.open(docs/'Modulo_10_notes_en.pdf') as notes:
        assert len(frames)==len(notes)==106
        targets=[]
        for i,frame in enumerate(frames):
            links={u for u in addresses(notes[i]) if '/Slide/' in u}
            expected=set()
            for m,n in re.findall(r'AMM (\d\d), slide (\d+)',frame):
                rel=f'Corso/{m}/Slide/Modulo_{m}/Modulo_{m}_en.pdf'
                expected.add(public+rel+f'#page={n}')
                with fitz.open(root/rel) as pdf:
                    assert 0<int(n)<=len(pdf)
            assert links==expected,i+1
            targets.extend(links)
        assert len(targets)==47 and len(set(targets))==21
        assert 'Select a title to revisit' not in tex
    with fitz.open(docs/'Modulo_10_en.pdf') as d:
        for i,text in [(83,'455.86'),(85,'16.08753'),(99,'181')]:
            assert text in d[i-1].get_text(),i

    s=(unit/'Sorgenti/comune/circuit.tex').read_text()
    graphs=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==107
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))
    generated=[int(k) for k in re.findall(r"\\explot\{s(\d+)\}",ex) if int(k)>81]
    assert generated==list(range(82,108))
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
    plan=read(guide/'meetings.js')[14]
    sheet=read(guide/'workbook.js')[14]
    assert plan['m']==10 and sum(b[0] for b in plan['blocks'])==180
    assert sheet['page']==83 and 'The target is 450 fish' in sheet['given']
    assert '2.197 and 2.320' in plan['answer']
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        page=d[15]
        assert public+'#session/15' in addresses(page)
        text=' '.join(page.get_text().split())
        for _,what,slides,ex in plan['blocks']:
            assert what in text,what
            for n in slides:
                assert public+f'Corso/10/Slide/Modulo_10/Modulo_10_en.pdf#page={n}' in addresses(page),n
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        assert 'The target is 450 fish' in ' '.join(d[14].get_text().split())
        assert 'range from 290 to 320' in ' '.join(k[4].get_text().split())
    for name in ('Marking_guide','Problems'):
        with fitz.open(guide/(name+'.pdf')) as exam:
            assert 'Circuit starts 59 and 37' in ' '.join(exam[2].get_text().split())


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'circuit.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/10/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/circuit.tex','Sorgenti/circuit_figures.py',
                     'Laboratorio/circuit.py','sito/topics.json','sito/study.js'):
            assert 'Corso/10/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('128 page pairs, 56 topics, 107 drawings, board problems, meeting 15, lab and archive passed.')
