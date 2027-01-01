"""Verify the current classroom route without installing a browser or TeX."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / 'Corso/Guide'


def read(filename):
    return json.loads((GUIDE / filename).read_text(encoding='utf-8').split(' = ',1)[1].strip()[:-1])


def check():
    meetings = read('meetings.js')
    modules = read('../catalogo.js')
    assert [s['m'] for s in meetings] == [1,1,2,2,3,3,4,4,5,5,6,7,8,9,10]
    assert [m['date'] for m in meetings] == [
        '8 Feb','9 Feb','15 Feb','16 Feb','22 Feb','23 Feb','1 Mar','2 Mar',
        '8 Mar','9 Mar','15 Mar','16 Mar','22 Mar','23 Mar','30 Mar']
    minutes = 0
    exercise_count = 0
    for i, session in enumerate(meetings,1):
        m = modules[session['m']-1]
        assert all(session[k] for k in ('title','question','check','answer','bridge'))
        module_html = (ROOT / m['root'] / 'index.html').read_text(encoding='utf-8')
        kind = 'Demonstration' if i>11 else 'Lecture' if i%2 else 'Problem class'
        assert f'#session/{i}">{kind} {i:02}<' in module_html, (m['id'],i,kind)
        for area in ('session','workbook','lab'):
            assert f'../../index.html#{area}/{i}"' in module_html, (m['id'],area,i)
        duration = sum(b[0] for b in session['blocks'])
        assert duration == (120 if i in (1,3,5,7,9,11,13) else 180)
        minutes += duration
        for mins, task, pages, exercises in session['blocks']:
            assert mins > 0 and task and pages
            assert all(1 <= p <= len(m['slides']) for p in pages + session['more'])
            assert bool(exercises) == (i <= 10 and i % 2 == 0)
            for x in exercises:
                assert 1 <= x <= int(m['exercises'])
                exercise_count += 1
        if i in (9,12,14,15):
            assert set({9:[27,28],12:[61,62],14:[51,54],15:[66,67]}[i]) <= {
                p for b in session['blocks'] for p in b[2]}
    assert minutes == 38*60
    tasks = read('problems.js')
    assert len(tasks) == 3 and all(sum(x[0] for x in a['items']) == 10 for a in tasks)
    assert [x[0] for x in tasks[0]['items']] == [3,3,2,2]
    review = read('review.js')
    assert list(review) == [f'{case}{j}' for case in 'ABC' for j in range(1,5)]
    for i, task in enumerate(tasks):
        for j, (points, prompt, answer, rubric) in enumerate(task['items'],1):
            entry = review['ABC'[i]+str(j)]
            assert len(set(entry['criteria'])) == len(entry['criteria']) == points
            assert all(entry['criteria']) and all((entry['title'],entry['prompt'],entry['answer']))
            assert 1 <= entry['meeting'] <= len(meetings)
            module = modules[meetings[entry['meeting']-1]['m']-1]
            assert 1 <= entry['page'] <= len(module['slides'])
    revision = read('revision.js')
    assert list(revision) == [f'W{i:02}' for i in range(1,16)]+list(review)
    for code,entry in revision.items():
        assert entry['title'] and entry['setup'] and len(entry['parts'])==2
        for part in entry['parts']:
            assert all(part[k] for k in ('question','quantity','hint','solution'))
            assert isinstance(part['value'],(int,float))
    subprocess.run([sys.executable,str(ROOT/'strumenti/course_index.py'),'--check'],check=True)
    paths = read('paths.js')
    assert len(set(p['id'] for p in paths)) == len(paths) == 7
    seen = set()
    for path in paths:
        assert len(path['steps'])==4 and path['figure'] in range(4)
        assert all(path[k] for k in ('title','question','task','answer','keywords','related'))
        assert not path['practice'] or path['practice'] in revision
        for n,p,i,action in path['steps']:
            assert 1<=i<=15 and meetings[i-1]['m']==n and action
            meeting=meetings[i-1]
            assert p in meeting['more'] or any(p in b[2] for b in meeting['blocks']),(path['id'],n,p,i)
            m = modules[n-1]
            assert 1<=p<=len(m['slides']) and isinstance(m['slides'][p-1],list)
            seen.add(i)
    assert seen==set(range(1,16)), seen
    portal = (ROOT/'index.html').read_text(encoding='utf-8')
    ordered = ['Corso/Guide/problems.js','Corso/Guide/review.js','Corso/Guide/revision.js','sito/practicals.js',
               'sito/comparisons.js','sito/assessment.js','sito/revision.js','sito/notebook.js',
               'Corso/Guide/course_index.js','Corso/Guide/paths.js','sito/course-map.js','sito/finder.js',
               'sito/teaching.js','sito/corso.js']
    positions = [portal.index(f'src="{name}"') for name in ordered]
    assert positions == sorted(positions)
    assert 'href="#notebook"' in portal
    if shutil.which('node'):
        subprocess.run(['node',str(ROOT/'strumenti/check_practicals.cjs')],check=True)
        subprocess.run(['node',str(ROOT/'strumenti/check_notebook.cjs')],check=True)
        subprocess.run(['node',str(ROOT/'strumenti/check_assessment.cjs')],check=True)
        subprocess.run(['node',str(ROOT/'strumenti/check_revision.cjs')],check=True)
        subprocess.run(['node',str(ROOT/'strumenti/check_map.cjs')],check=True)
    else:
        print('Node.js unavailable. Skipped interactive model tests.')
    worksheets = read('workbook.js')
    assert [w['meeting'] for w in worksheets] == list(range(1,16))
    for w,meeting in zip(worksheets,meetings):
        assert w['given'] and w['title'] and w['check']
        assert 1 <= w['page'] <= len(modules[meeting['m']-1]['slides'])
        assert len(w['tasks']) == 2 and len(w['options']) == 3
        assert all(len(pair) == 2 and all(pair) for pair in w['tasks']+w['options'])
        assert sorted(w['order']) == [0,1,2], w['meeting']
        assert len(set(q for q,r in w['options'])) == 3 and w['correct'] in range(3)
    # The hidden count must stay out of every prompt on worksheet 13.
    blind=worksheets[12]
    assert all('432' not in value for value in [blind['given'],blind['check'],
               *(q for q,_ in blind['tasks']+blind['options'])])
    assert '432' in blind['tasks'][1][1]
    assert 'src="Corso/Guide/workbook.js"' in (ROOT/'index.html').read_text(encoding='utf-8')
    for name in ['Course_map','Student_workbook','Workbook_key','Teaching_guide','Problems','Marking_guide','Revision','Revision_key']:
        assert (GUIDE / (name+'.pdf')).read_bytes().startswith(b'%PDF')
    if '--pdf' in sys.argv:
        import fitz
        with fitz.open(GUIDE/'Teaching_guide.pdf') as paper:
            assert len(paper)==len(meetings)+1
            for i,session in enumerate(meetings,1):
                links=paper[i].get_links()
                mod=modules[session['m']-1]
                expected = [n for block in session['blocks'] for n in block[3]]
                for book in ('Practice','Solutions'):
                    pages = [int(a['uri'].split('#page=')[1]) for a in links
                             if f"/AMM_{session['m']:02}_{book}.pdf#page=" in a['uri']]
                    assert pages == [3+(n-1)//2 for n in expected], (i,book,pages)
                for n in session['more']:
                    assert any(a.get('uri','').endswith(mod['pdf']+'#page='+str(n)) for a in links),(i,n)
                lab,=[a for a in links if a.get('uri','').endswith('#laboratory')]
                assert all(not a['from'].intersects(lab['from']) for a in links if a!=lab),i
        with fitz.open(GUIDE/'Course_map.pdf') as paper:
            assert len(paper)==len(paper.get_toc())==len(paths)
            for path,page in zip(paths,paper):
                text=' '.join(page.get_text().split())
                assert not page.get_images() and '\ufffd' not in text
                assert all(path[k] in text for k in ('title','question','task')),path['id']
                assert path['answer'][:35] not in text
                links={a['uri'] for a in page.get_links()}
                targets=['#path/'+path['id'], '#'+path['related'][0]]
                for n,p,i,action in path['steps']:
                    m=modules[n-1]
                    assert action in text
                    targets.extend([f'#session/{i}',m['pdf']+f'#page={p}',
                                    m['pdf'].replace('_en.','_notes_en.')+f'#page={p}',
                                    m['root']+'index.html#lezione/'+m['slides'][p-1][1]])
                for target in targets:
                    assert any(h.endswith(target) for h in links), (path['id'],target)
        sources = {f'W{i:02}':w for i,w in enumerate(worksheets,1)}
        sources.update(review)
        for name in ('Revision','Revision_key'):
            with fitz.open(GUIDE/(name+'.pdf')) as paper:
                assert len(paper)==9
                for i,page in enumerate(paper):
                    text=' '.join(page.get_text().split())
                    links={a['uri'] for a in page.get_links()}
                    assert not page.get_images() and '\ufffd' not in text
                    for code in list(revision)[3*i:3*i+3]:
                        entry=revision[code]
                        source=sources[code]
                        module=modules[meetings[source['meeting']-1]['m']-1]
                        target=module['pdf']+'#page='+str(source['page'])
                        assert any(h.endswith(target) for h in links)
                        assert any(h.endswith('#revision/'+code) for h in links)
                        assert entry['title'] in text
                        for part in entry['parts']:
                            assert (part['solution'][:32] in text)==(name=='Revision_key'),(name,code,part)
        for name in ('Problems','Marking_guide'):
            with fitz.open(GUIDE/(name+'.pdf')) as paper:
                assert len(paper)==3
                for i,page in enumerate(paper):
                    text=' '.join(page.get_text().split())
                    assert tasks[i]['title'] in text and not page.get_images()
                    links={a['uri'].split('#')[-1] for a in page.get_links()}
                    assert links=={'assessment',*(f"assessment/{chr(65+i)}/{q}" for q in range(1,5))}
                    if name=='Problems':
                        assert all(a[:36] not in text for _,_,a,_ in tasks[i]['items'])
        with fitz.open(GUIDE/'Student_workbook.pdf') as student, fitz.open(GUIDE/'Workbook_key.pdf') as key:
            assert len(student)==15 and len(key)==5
            for i,w in enumerate(worksheets):
                page=student[i]
                txt=' '.join(page.get_text().split())
                assert w['title'] in txt and w['title'] in ' '.join(key[i//3].get_text().split())
                assert not page.get_images() and not key[i//3].get_images()
                assert all(a[:36] not in txt for _,a in w['tasks'])
                assert any(a['uri'].endswith(f'#workbook/{i+1}') for a in page.get_links())
            assert '432' not in student[12].get_text()
    assert ET.parse(GUIDE/'lake.svg').getroot().tag.endswith('svg')
    assert '<image ' not in (GUIDE/'lake.svg').read_text(encoding='utf-8')
    subprocess.run([sys.executable,str(GUIDE/'compare.py'),'--check'],check=True)
    print(f'{len(meetings)} meetings, {minutes//60} hours and {exercise_count} exercise references checked.')


if __name__ == '__main__':
    check()
