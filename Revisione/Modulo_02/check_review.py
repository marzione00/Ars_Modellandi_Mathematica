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
unit=root/'Corso/02'
docs=unit/'Slide/Modulo_02'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    pages=(here.parent/'E02/pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,135))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[1]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==70
    register=(here.parent/'E02/topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].endswith('?') and t['question'].count('|')%2==0,key
        assert f"{public}Corso/02/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        assert t['answer'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_02_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_02_Practice.pdf') as tasks,fitz.open(docs/'AMM_02_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert 'negative capacity' not in tasks[-1].get_text().lower()


def sources():
    tex=(unit/'Sorgenti/Modulo_02_en.tex').read_text()
    assert 'Advanced_calculus_and_stochastic_processes' not in tex
    sources={}
    for m in (2,3,4):
        path=f'Slide/Modulo_0{m}/Modulo_0{m}_en.pdf'
        with fitz.open(root/path) as d:
            sources[m]=[public+path+f'#page={p}' for p in range(1,len(d)+1)]
    checked=0
    with fitz.open(docs/'Modulo_02_notes_en.pdf') as notes:
        for frame in re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S):
            graphic=re.search(r'\\Grafico{(\d{3})}',frame)
            if not graphic:
                continue
            p=int(re.search(r'\\hypertarget{page(\d+)}',frame)[1])
            if p>111:
                continue
            m,j=divmod(int(graphic[1]),100)
            assert j>0 and sources[m][j-1] in addresses(notes[p-1]),p
            checked+=1
    assert checked==90
    assert tex.count('Lecture 03, p')==35 and tex.count('Lecture 04, p')==11
    for suffix in ('en','notes_en'):
        with fitz.open(docs/f'Modulo_02_{suffix}.pdf') as pdf:
            assert 'Growth laws and the timing of a second census' in pdf.metadata['subject']
    with fitz.open(docs/'Modulo_02_en.pdf') as d:
        assert any(l.endswith('/Corso/02/Laboratorio/essex.csv') for l in addresses(d[-1]))
    graphs=[]
    for name in ('grafici','lake'):
        s=(unit/f'Sorgenti/comune/{name}.tex').read_text()
        graphs+=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==109
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))


def teaching():
    meetings=read(guide/'meetings.js')
    sheets=read(guide/'workbook.js')
    assert [s['page'] for s in sheets[2:4]]==[95,92]
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        for j,total in ((3,120),(4,180)):
            plan=meetings[j-1]
            assert plan['m']==2 and sum(b[0] for b in plan['blocks'])==total
            assert public+f'#session/{j}' in addresses(d[j])
            text=' '.join(d[j].get_text().split())
            for _,what,slides,ex in plan['blocks']:
                assert what in text,(j,what)
                for p in slides:
                    assert public+f'Corso/02/Slide/Modulo_02/Modulo_02_en.pdf#page={p}' in addresses(d[j]),p
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        for p in (d[2],k[0]):
            assert '300 with an error of at most 16' in ' '.join(p.get_text().split())


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'first_order.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/02/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/lake.tex','Sorgenti/lake_figures.py',
                     'Laboratorio/essex.csv','Laboratorio/first_order.py','sito/topics.json','sito/study.js'):
            assert 'Corso/02/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('156 page pairs, 70 topic records, 90 source mappings, 109 drawings, both meetings, lab run and archive passed.')
