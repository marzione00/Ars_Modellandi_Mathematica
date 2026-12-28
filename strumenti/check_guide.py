"""Verify the current classroom route without installing a browser or TeX."""
import json
from pathlib import Path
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
    assert len(set(m['date'] for m in meetings)) == 15
    minutes = 0
    exercise_count = 0
    for i, session in enumerate(meetings,1):
        m = modules[session['m']-1]
        assert all(session[k] for k in ('title','question','check','answer','bridge'))
        assert '#session/'+str(i)+'"' in (ROOT / m['root'] / 'index.html').read_text(encoding='utf-8')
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
    for name in ['Teaching_guide','Problems','Marking_guide']:
        assert (GUIDE / (name+'.pdf')).read_bytes().startswith(b'%PDF')
    assert ET.parse(GUIDE/'lake.svg').getroot().tag.endswith('svg')
    assert '<image ' not in (GUIDE/'lake.svg').read_text(encoding='utf-8')
    subprocess.run([sys.executable,str(GUIDE/'compare.py'),'--check'],check=True)
    print(f'{len(meetings)} meetings, {minutes//60} hours and {exercise_count} exercise references checked.')


if __name__ == '__main__':
    check()
