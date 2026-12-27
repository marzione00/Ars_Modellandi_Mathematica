"""Check the offline course, teaching notes, lab outputs and source distribution."""
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def data(name, assignment):
    raw = (ROOT / 'sito' / name).read_text(encoding='utf-8').strip()
    assert raw.startswith(assignment) and raw.endswith(';')
    return json.loads(raw[len(assignment):-1])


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
        for name in archive.namelist():
            assert archive.read(name) == (ROOT/name).read_bytes(), name
        assert all(m['source'] in archive.namelist() for m in course['modules'])
    print(f"{len(ids)} lessons with solutions, {sum(counts.values())//2} slides, "
          f"{len(course['readings'])} reading links. Local resources and lab calculations verified.")


if __name__ == '__main__':
    main()
