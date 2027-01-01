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
unit=root/'Corso/09'
docs=unit/'Slide/Modulo_09'
guide=root/'Corso/Guide'
public='https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def read(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ',1)[1].strip().rstrip(';'))


def addresses(page):
    return {link['uri'] for link in page.get_links() if 'uri' in link}


def coverage():
    pages=(here.parent/'E09/pages.md').read_text(encoding='utf-8')
    claims=re.findall(r'^\| (\d+) \|',pages,re.M)
    assert list(map(int,claims))==list(range(1,107))+list(range(1,23))
    catalogue=read(root/'Corso/catalogo.js')[8]
    topics=json.loads((unit/'sito/topics.json').read_text())
    export=(unit/'sito/topics.js').read_text().split(' = ',1)[1]
    assert json.JSONDecoder().raw_decode(export)[0]==topics and len(topics)==56
    register=(here.parent/'E09/topics.md').read_text()
    directory=(docs/'README.md').read_text()
    for i,slide in enumerate(catalogue['slides'],1):
        title=slide if isinstance(slide,str) else slide[0]
        assert f'| {i} | {title.replace("|",chr(92)+"|")} |' in pages
    for t in topics:
        key=t['id']
        n=t['exercise']
        page=3+(n-1)//2
        assert t['question'].strip() and t['question'].count('|')%2==0,key
        assert f"{public}Corso/09/index.html#lezione/{key}) | {t['range']} | {t['figure']} | E{n} |" in register
        assert t['question'].replace('|',r'\|') in register
        for slide in catalogue['slides'][t['page']-1:t['end']]:
            assert slide[1:]==[t['id'],t['title']],(key,slide)
        line=next(s for s in directory.splitlines() if s.startswith('| ['+key+']'))
        assert t['title'] in line
        for stem in ('Practice','Solutions'):
            assert f'[{n}](AMM_09_{stem}.pdf#page={page})' in line
        assert (unit/'sito/figures'/(key+'.svg')).is_file()
    with fitz.open(docs/'AMM_09_Practice.pdf') as tasks,fitz.open(docs/'AMM_09_Solutions.pdf') as key:
        for i in range(2,22):
            text=tasks[i].get_text()
            assert 'METHOD' not in text and 'PITFALL' not in text
            for n in (2*i-3,2*i-2):
                assert f'Exercise {n}' in key[i].get_text(),n
        assert '112.5' in key[21].get_text()


def sources():
    tex=(unit/'Sorgenti/Modulo_09_en.tex').read_text()
    frames=re.findall(r'\\begin{frame}.*?\\end{frame}',tex,re.S)
    with fitz.open(docs/'Modulo_09_notes_en.pdf') as notes:
        assert len(frames)==len(notes)==106
        acq='https://marzione00.github.io/Ars_Computandi_Quantica_Lectiones/Slide/'
        targets=[]
        for i,frame in enumerate(frames):
            links={u for u in addresses(notes[i]) if u.startswith(acq)}
            expected={acq+f'Modulo_{m}/Modulo_{m}_en.pdf#page={n}'
                      for m,n in re.findall(r'ACQ (0[23]), slide (\d+)',frame)}
            assert links==expected,i+1
            targets.extend(links)
        assert len(targets)==65 and len(set(targets))==36
        for i,n in [(34,68),(78,3),(79,3),(82,19),(83,19)]:
            link=public+f'Corso/08/Slide/Modulo_08/Modulo_08_en.pdf#page={n}'
            assert link in addresses(notes[i-1])
        assert 'Select a title to revisit' not in tex
    with fitz.open(docs/'Modulo_09_en.pdf') as d:
        for i,text in [(4,'Source A'),(74,'1.0052'),(83,'112.5')]:
            assert text in d[i-1].get_text(),i

    s=(unit/'Sorgenti/comune/qubit.tex').read_text()
    graphs=re.findall(r'\\csname grafico@(\w+)\\endcsname',s)
    assert len(set(graphs))==len(graphs)==113
    ex=(unit/"Sorgenti/comune/problems.tex").read_text()
    assert set(graphs)==set(re.findall(r'\\Grafico{(\w+)}',tex)) | set(re.findall(r"\\explot{(\w+)}",ex))
    generated=[int(k) for k in re.findall(r"\\explot\{s(\d+)\}",ex) if int(k)>81]
    assert generated==list(range(82,114))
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
    plan=read(guide/'meetings.js')[13]
    sheet=read(guide/'workbook.js')[13]
    assert plan['m']==9 and sum(b[0] for b in plan['blocks'])==180
    assert sheet['page']==54 and 'Prepare ket zero afresh' in sheet['given']
    assert '0, 1 and 1/2' in plan['answer']
    with fitz.open(guide/'Teaching_guide.pdf') as d:
        page=d[14]
        assert public+'#session/14' in addresses(page)
        text=' '.join(page.get_text().split())
        for _,what,slides,ex in plan['blocks']:
            assert what in text,what
            for n in slides:
                assert public+f'Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page={n}' in addresses(page),n
    with fitz.open(guide/'Student_workbook.pdf') as d,fitz.open(guide/'Workbook_key.pdf') as k:
        assert 'Prepare ket zero afresh' in ' '.join(d[13].get_text().split())
        assert 'A meter between two gates' in ' '.join(k[4].get_text().split())
    for name in ('Marking_guide','Problems'):
        with fitz.open(guide/(name+'.pdf')) as exam:
            assert 'HH, HZH and HMH' in ' '.join(exam[2].get_text().split())


def package():
    lab=unit/'Laboratorio'
    with tempfile.TemporaryDirectory() as temp:
        result=subprocess.check_output([sys.executable,str(lab/'qubit.py')],cwd=temp,text=True)
    assert result.splitlines()==(lab/'results.txt').read_text().splitlines()
    with ZipFile(root/'Sorgenti.zip') as archive:
        for file in archive.namelist():
            if file.startswith(('Corso/09/','Corso/Guide/')) or file=='Corso/catalogo.js':
                assert archive.read(file)==(root/file).read_bytes(),file
        for file in ('Sorgenti/comune/grafici.tex','Sorgenti/comune/qubit.tex','Sorgenti/qubit_figures.py',
                     'Laboratorio/qubit.py','sito/topics.json','sito/study.js'):
            assert 'Corso/09/'+file in archive.namelist()


if __name__=='__main__':
    coverage()
    sources()
    teaching()
    package()
    print('128 page pairs, 56 topics, 113 drawings, board problems, meeting 14, lab and archive passed.')
