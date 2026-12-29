"""Build the offline search data from the published topic lists and exercise book titles."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'Corso'
OUTPUT = COURSE / 'Guide' / 'course_index.js'


def load_data(path):
    return json.loads(path.read_text(encoding='utf-8').split(' = ', 1)[1].strip()[:-1])


def build():
    index = []
    for module in load_data(COURSE / 'catalogo.js'):
        home = ROOT / module['root']
        topics = json.loads((home / 'sito/topics.json').read_text(encoding='utf-8'))
        assert len(topics) == module['topics']
        assert len(set(t['page'] for t in topics)) == len(topics)
        # Each book places two exercises on the same page. Keep exact ordinal numbers.
        tex = (home / 'Sorgenti/comune/problems.tex').read_text(encoding='utf-8')
        titles = re.findall(r'\\Problem\{(\d+)\}\{([^{}]*)\}', tex)
        assert [int(n) for n, _ in titles] == list(range(1, int(module['exercises']) + 1)), home
        exercises = [title.replace('$-1$', '−1') for _, title in titles]
        assert all(not re.search(r'[\\$]', text) for text in exercises)
        for t in topics:
            assert module['slides'][t['page']-1][1] == t['id']
            assert 0 <= t['exercise'] <= len(titles)
            assert (home/'sito/figures'/(t['id']+'.svg')).is_file()
        # Titles and topic IDs already occur in catalogo.js. Keep other fields compact.
        index.append(dict(topics=[[t[k] for k in ('page','figure','exercise','tag','question')]
                                  for t in topics], exercises=exercises))
    return index


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    index = build()
    result = ('window.AMM_INDEX = [\n' + ',\n'.join(
        json.dumps(data, ensure_ascii=False, separators=(',', ':')) for data in index) + '\n];\n')
    if args.check:
        assert OUTPUT.read_text(encoding='utf-8') == result, 'Run python3 strumenti/course_index.py'
    else:
        OUTPUT.write_text(result, encoding='utf-8')
    print(sum(len(m['topics']) for m in index), 'study topics and',
          sum(len(m['exercises']) for m in index), 'exercise titles indexed.')


if __name__ == '__main__':
    main()
