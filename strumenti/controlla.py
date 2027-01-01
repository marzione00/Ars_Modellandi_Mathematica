"""Check the offline course, teaching notes, lab outputs and source distribution."""
import json
from pathlib import Path
import re
from shutil import which
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def data(name, assignment):
    raw = (ROOT / 'sito' / name).read_text(encoding='utf-8').strip()
    assert raw.startswith(assignment) and raw.endswith(';')
    return json.loads(raw[len(assignment):-1])


SITE = 'https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'


def check_study_links(course, ids, counts):
    routes = {'corso', 'moduli', 'sorgenti', 'esercizi', 'libri'}
    routes.update({'lab','notebook','workbook','calendar','assessment','further','problems','economics','archive','archive-readings',
                   'archive-sources','archive-labs','lake','starts','network','inverse','oscillator','interference'})
    routes.update({'map','map/modules','revision'})
    routes.update('path/'+p['id'] for p in data('../Corso/Guide/paths.js','window.AMM_PATHS = '))
    routes.update(f'revision/W{i:02}' for i in range(1,16))
    routes.update(f'revision/{case}{q}' for case in 'ABC' for q in range(1,5))
    routes.update(f'assessment/{case}/{q}' for case in 'ABC' for q in range(1,5))
    routes.update(f'lab/{i}' for i in range(1,16))
    routes.update(f'workbook/{i}' for i in range(1,16))
    routes.update(f'session/{i}' for i in range(1,16))
    routes.update('lezione/' + key for key in ids)
    for module in course['modules']:
        number = module['id']
        routes.add(f'modulo/{number}')
        routes.update(f'modulo/{number}/{i}' for i in range(len(module['parts'])))
        guide = ROOT / 'Slide' / f'Modulo_{number:02}' / 'README.md'
        rows = [row for row in guide.read_text(encoding='utf-8').splitlines() if row.startswith('| [M')]
        lessons = [l for part in module['parts'] for l in part['lessons']]
        assert len(rows) == len(lessons), guide
        for row, lesson in zip(rows, lessons):
            key = lesson['id']
            assert f'[{key}]({SITE}#lezione/{key})' in row, (guide, key)
            for field in ('pdf', 'notes'):
                assert f"({Path(module[field]).name}#page={lesson['start']})" in row, (guide, key, field)
    for md in ROOT.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
            if not link.startswith(SITE):
                continue
            path, _, fragment = link[len(SITE):].partition('#')
            if path:
                assert (ROOT / path).is_file(), (md, link)
                if fragment.startswith('page='):
                    assert 1 <= int(fragment[5:]) <= counts[path], (md, link)
            elif fragment:
                assert fragment in routes, (md, link)
    for asset in ('testata.svg', 'anteprima.png'):
        assert (ROOT / 'sito' / asset).stat().st_size > 0, asset
    script = (ROOT / 'sito/esperimenti.js').read_text(encoding='utf-8')
    script += (ROOT / 'sito/markov.js').read_text(encoding='utf-8')
    for path in ('Laboratorio/markov.R', 'Laboratorio/channels.csv',
                 'sito/figure/experiment8.svg', 'sito/figure/experiment9.svg',
                 'sito/figure/net81.svg', 'sito/figure/net82.svg', 'sito/figure/net114.svg'):
        assert (ROOT / path).is_file(), path
    for key in re.findall(r"\bid:\s*'(M\d+\.\d+)'", script):
        assert key in ids, key
        number = key[1:].split('.')[0]
        assert (ROOT / f'sito/figure/experiment{number}.svg').is_file(), key


def main():
    course = data('catalogo.js', 'window.CORSO = ')
    questions = data('verifiche.js', 'window.VERIFICHE = ')
    ids = set()
    counts = {}
    for module in course['modules']:
        n = len(module['titles'])
        assert all(module['titles'])
        counts[module['pdf']] = counts[module['notes']] = n
        for field in ('pdf', 'notes', 'source', 'lab'):
            assert (ROOT/module[field]).is_file(), module[field]
        for x in module['examples']:
            assert 1 <= x['page'] <= n and (ROOT/x['file']).is_file()
        covered = []
        for part in module['parts']:
            assert 1 <= part['index'] <= n
            for topic in part['lessons']:
                k = topic['id']
                assert k not in ids and k.startswith('M%d.' % module['id'])
                assert 1 <= topic['start'] <= topic['end'] <= n
                ids.add(k)
                covered.extend(range(topic['start'], topic['end']+1))
        assert covered == [2, 3] + list(range(5, module['parts'][0]['index']))
        subprocess.run([sys.executable, module['lab']], check=True, cwd=ROOT, stdout=subprocess.DEVNULL)
        if '--pdf' in sys.argv:
            subprocess.run([sys.executable, str((ROOT/module['pdf']).with_name('verify.py'))],
                           cwd=ROOT, check=True)
    revised = data('../Corso/catalogo.js', 'window.AMM_EDITION = ')
    for module in revised:
        number = str(module['id']).zfill(2)
        unit = ROOT / 'Corso' / number
        assert module['root'] == f'Corso/{number}/'
        assert (unit/'index.html').is_file() and (unit/'build.sh').is_file()
        slides = unit / 'Slide' / f'Modulo_{number}'
        topics = json.loads((unit/'sito/topics.json').read_text(encoding='utf-8'))
        assert len(topics) == module['topics'] == len(set(t['id'] for t in topics))
        for t in topics:
            assert 1 <= t['page'] <= t['figure'] <= len(module['slides'])
            assert (unit/'sito/figures'/(t['id']+'.svg')).is_file()
        for edition in ('en', 'notes_en'):
            file = slides/f'Modulo_{number}_{edition}.pdf'
            assert file.is_file()
            counts[file.relative_to(ROOT).as_posix()] = len(module['slides'])
        for edition in ('Practice', 'Solutions'):
            file = slides/f'AMM_{number}_{edition}.pdf'
            assert file.is_file()
            counts[file.relative_to(ROOT).as_posix()] = 2 + (int(module['exercises']) + 1)//2
        for program in (unit/'Laboratorio').glob('*.py'):
            subprocess.run([sys.executable, str(program)], check=True, cwd=unit, stdout=subprocess.DEVNULL)
        if '--pdf' in sys.argv:
            subprocess.run([sys.executable, str(slides/'verify.py')], check=True, cwd=unit)
    if which('node'):
        subprocess.run(['node', 'Corso/01/sito/test.cjs'], cwd=ROOT, check=True)
    subprocess.run([sys.executable,str(ROOT/'strumenti/check_guide.py'),*sys.argv[1:]],check=True)
    subprocess.run([sys.executable,str(ROOT/'Revisione/E00/audit.py'),'--check'],check=True)
    # Use one page count for both published and relative guide links.
    guide_pages = {'Course_map':7, 'Teaching_guide':16, 'Student_workbook':15, 'Workbook_key':5,
                   'Problems':3, 'Marking_guide':3, 'Revision':9, 'Revision_key':9}
    for name, length in guide_pages.items():
        relative = f'Corso/Guide/{name}.pdf'
        counts[relative] = length
        if '--pdf' in sys.argv:
            import fitz
            with fitz.open(ROOT/relative) as guide:
                assert len(guide) == length, relative
    check_study_links(course, ids, counts)
    print(f"{len(revised)} revised modules with {sum(len(m['slides']) for m in revised)} slides.")
    assert ids == set(questions)
    assert all(len(q) == 2 and all(q) for q in questions.values())
    for r in course['readings']:
        assert 1 <= r['page'] <= len(next(m for m in course['modules'] if m['id']==r.get('module',2))['titles'])
        assert r['url'].startswith('https://')
    for md in ROOT.rglob('*.md'):
        for url in re.findall(r'\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
            if url.startswith(('https://', '#')):
                continue
            link, _, frag = url.partition('#')
            path = (md.parent/link).resolve()
            assert path.exists(), (md, url)
            if frag.startswith('page='):
                assert 1 <= int(frag[5:]) <= counts[path.relative_to(ROOT).as_posix()]
    for path in re.findall(r'url\(([^)]+)\)', (ROOT/'sito/stile.css').read_text(encoding='utf-8')):
        assert (ROOT/'sito'/path).is_file()
    for path in re.findall(r'(?:href|src)="([^"]+)"', (ROOT/'index.html').read_text(encoding='utf-8')):
        if not path.startswith(('https://','#')):
            assert (ROOT/path).is_file()
    with zipfile.ZipFile(ROOT/'Sorgenti.zip') as archive:
        assert archive.testzip() is None
        for path in ('Laboratorio/markov.R', 'Laboratorio/markov.py', 'Laboratorio/R/LICENSE',
                     'Laboratorio/R/CodeGraphFIN.R', 'strumenti/reti.json', 'strumenti/reti.py'):
            assert path in archive.namelist(), path
        members = set(archive.namelist())
        assert len(members) == len(archive.namelist()), 'Duplicate archive entry'
        # A module can be the first to be built from a fresh source ZIP.
        for html in ROOT.glob('Corso/??/index.html'):
            for ref in re.findall(r'(?:href|src)="([^"]+)', html.read_text(encoding='utf-8')):
                if not ref.startswith('../'):
                    continue
                target = (html.parent/ref.split('#')[0]).resolve().relative_to(ROOT).as_posix()
                assert target in members, (html, ref, 'missing cross-module dependency')
        for name in archive.namelist():
            assert archive.read(name) == (ROOT/name).read_bytes(), name
        assert all(m['source'] in archive.namelist() for m in course['modules'])
    print(f"{len(ids)} lessons with solutions, {sum(len(m['titles']) for m in course['modules'])} slides, "
          f"{len(course['readings'])} reading links. Local resources and lab calculations verified.")


if __name__ == '__main__':
    main()
