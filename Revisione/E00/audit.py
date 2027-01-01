"""Locate passages for a second reading. Never change teaching material."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from html import unescape
from pathlib import Path
import csv
import json
import re

DEFAULT = Path(__file__).resolve().parents[2]
FIELDS = ('area', 'file', 'location', 'code', 'excerpt')
PATTERNS = {
    'summary': r"\b(?:the (?:key |main |real |central )?(?:takeaway|point here|point of (?:this|the) (?:slide|example|argument|exercise|story)|message here)|the bottom line|in a nutshell|what (?:this|that) leaves us with|what to remember|to sum up|in conclusion|che cosa (?:ci )?lascia|il punto della questione)\b",
    'lead': r"\b(?:what (?:remains|changes|survives|is left|do we gain|does this (?:mean|tell|show|give|leave)|can we (?:learn|take|conclude))|where does this leave|why (?:it|this) matters|the (?:real |next |natural )?question is|the point is(?!\s*(?:\$|\(|at |on )))\b",
    'emphasis': r"\b(?:clearly|obviously|simply|of course|as we have seen|as (?:you|we) can see|it is (?:worth|important to) (?:noting|remembering|note|stress)|it turns out|let us now|let.s (?:now |dive|explore)|plays? a (?:crucial|key|pivotal) role|powerful tool)\b",
    'contrast': r"\b(?:not (?:only|just|merely)\b.{1,95}?\bbut\b|is not (?:about |a question of ).{1,68}?\b(?:it|but)\b)",
    'usage': r"\b(?:percent|behavior|(?<!\\)color|(?<![=\\])center|modeling|modeled|analyze|optimization|normalization|maximize|minimize|summarize|generalize|discretization)\b",
}
RULES = {k: re.compile(v, re.I) for k, v in PATTERNS.items()}
FRAME = re.compile(r'\\begin\{frame\}(.*?)\\end\{frame\}', re.S)
NOTE = re.compile(r'\\(?:[A-Za-z]*Note|note)\s*\{')
COMPLEX_NOTE = re.compile(r'\\(?:TeachingNote|WorkshopNote)(?:\[[^\]]*\])?\s*\{')
SPLIT = re.compile(r'(?<=[.!?])\s+|[{}]|\n')
WORD = re.compile(r"[^\W\d_]+(?:[’'-][^\W\d_]+)?", re.UNICODE)


def strings(obj, key):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings(v, key + '/' + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj, 1):
            yield from strings(v, key + '/' + str(i))
    elif isinstance(obj, str):
        yield key, obj


def records(p):
    s = p.read_text(encoding='utf-8')
    if p.match('Modulo_*_en.tex'):
        for i, part in enumerate(FRAME.findall(s), 1):
            title, _, tail = part.strip().partition('\n')
            raw = title.strip().strip('{}')
            yield f'p{i}/title', raw
            pattern = COMPLEX_NOTE if p.name=='Modulo_01_en.tex' else NOTE
            chunks = pattern.split(tail, 1)
            yield f'p{i}/body', chunks[0]
            if len(chunks) == 2:
                yield f'p{i}/note', chunks[1]
    elif p.name == 'topics.json':
        for item in json.loads(s):
            for key in ('title','question','answer'):
                yield item['id'] + '/' + key, item[key]
    elif p.suffix == '.js' and (p.parent.name == 'Guide' or p.name == 'verifiche.js'):
        data = json.loads(s.split(' = ', 1)[1].strip().rstrip(';'))
        yield from strings(data, p.stem)
    else:
        for i, line in enumerate(s.splitlines(), 1):
            if p.suffix == '.tex' and line.lstrip().startswith('%'):
                continue
            if p.suffix in ('.js','.py','.R','.html'):
                line = unescape(re.sub(r'<[^<>]*?>', ' ', line))
                if p.suffix != '.html':
                    line = ' '.join(re.findall(r"""["'`]([^"'`\n]{8,})["'`]""", line))
            if line.strip():
                yield 'L'+str(i), line


def inputs(root):
    for p in sorted(root.rglob('*')):
        r = p.relative_to(root)
        if r.parts[0] in ('Revisione','strumenti','.git','.github') or p.name in (
                'catalogo.js','course_index.js','topics.js','check_site.py','verify.py'):
            continue
        if p.suffix not in ('.tex','.md','.html','.js','.py','.R') and p.name!='topics.json':
            continue
        if r.parts[0]=='Corso' and r.parts[1].isdigit():
            area='M'+r.parts[1]
        elif 'Guide' in r.parts:
            area='Guide'
        elif r.parts[0] in ('Sorgenti','Slide','Laboratorio','archivio') or p.name=='verifiche.js':
            area='Earlier'
        else:
            area='Portal'
        yield area, r.as_posix(), p


def scan(root):
    found, sentences = set(), defaultdict(set)
    checked = Counter()
    for area, name, p in inputs(root):
        checked[area] += 1
        for location, raw in records(p):
            addr = (area, name, location)
            raw = re.sub(r'(?m)(?<!\\)%.*$', '', raw) if p.suffix=='.tex' else raw
            if location.endswith('/title') and raw.endswith('?'):
                found.add((*addr, 'heading', raw))
            for sentence in SPLIT.split(raw):
                s = ' '.join(sentence.split())
                if len(s)<5 or s.startswith(('\\node[','[x=1pt','\\definecolor')):
                    continue
                for code, pattern in RULES.items():
                    m = pattern.search(s)
                    if m:
                        found.add((*addr, code, s[max(0,m.start()-64):m.end()+78]))
                if not (p.match('Modulo_*_en.tex') or p.name in ('problems.tex','book.tex','topics.json','verifiche.js') or (area=='Guide' and p.suffix=='.js')):
                    continue
                if len(WORD.findall(s)) >= 7 and not re.search(r'http|\\|^M?\.? ?De Corato|^©|^Aldous and Fill|^\[|^\||\.md|^Module \d+, Part',s):
                    sentences[s].add(addr)
    for s, addresses in sentences.items():
        if len(addresses) >= 3 and (len(WORD.findall(s)) >= 9 or len(addresses)>=5):
            for a in addresses:
                found.add((*a, 'repeat', s[:200]))
    return sorted(found), checked


def exercises(problems):
    for n, body in re.findall(r'\\Problem\{(\d+)\}(.+)', problems):
        parts, depth = [], 0
        for i,c in enumerate(body):
            if c=='{' and body[i-1:i]!='\\':
                if not depth:
                    start=i+1
                depth+=1
            if c=='}' and body[i-1:i]!='\\':
                depth-=1
                if not depth:
                    parts.append(body[start:i])
        assert len(parts)==7 and depth==0, n
        yield n, parts


def verify_pilot(root):
    module = root/'Corso/05'
    src = (module/'Sorgenti/Modulo_05_en.tex').read_text(encoding='utf-8')
    frames = FRAME.findall(src)
    topics = json.loads((module/'sito/topics.json').read_text(encoding='utf-8'))
    assert len(frames)==153 and len(topics)==80
    for topic in topics:
        key, title = topic['id'], topic['title']
        assert '% '+key+' '+title+'\n' in src, (key, title)
        assert any(line.startswith(r'\VoceIndice{') and line.endswith(
            '{'+title+'}{'+str(topic['page']).zfill(2)+'}') for line in src.splitlines()), key
    problems = (module/'Sorgenti/comune/problems.tex').read_text(encoding='utf-8')
    paired = 0
    for n, parts in exercises(problems):
        if parts[-1]=='CLASS':
            board = [f for f in frames[130:146] if 'Exercise '+n+'.}' in f]
            assert len(board)==1 and all(v in board[0] for v in parts[:5]), n
            paired+=1
    assert paired==16


def verify_complex(root):
    module = root/'Corso/01'
    src = (module/'Sorgenti/Modulo_01_en.tex').read_text(encoding='utf-8')
    topics = json.loads((module/'sito/topics.json').read_text(encoding='utf-8'))
    data = (root/'Corso/catalogo.js').read_text(encoding='utf-8').split(' = ',1)[1]
    slides = json.loads(data.strip().rstrip(';'))[0]['slides']
    frames = FRAME.findall(src)
    assert len(frames)==len(slides)==106 and len(topics)==49
    markers = re.findall(r'\\pdfbookmark\[\d+\]\{(.*?)\}\{',src)
    assert markers==[s if isinstance(s,str) else s[0] for s in slides]
    index = [line for line in src.splitlines() if line.startswith(r'\VoceIndice{')]
    assert len(index)==48
    for topic in topics:
        start, *rest = map(int,topic['range'].split('–'))
        end = rest[0] if rest else start
        assert topic['page']==start and start<=end<=len(slides)
        for slide in slides[start-1:end]:
            assert slide[1:]==[topic['id'],topic['title']], topic['id']
        if start>2:
            assert any('{page'+str(start)+'}' in line and '{'+topic['title']+'}' in line
                       for line in index),topic['id']
    problems = (module/'Sorgenti/comune/problems.tex').read_text(encoding='utf-8')
    numbered = re.findall(r'\\Problem\{(\d+)\}(.+)',problems)
    assert [int(n) for n,_ in numbered]==list(range(1,65))
    assigned = {int(n):int(re.search(r'\{(\d+)\}\{(?:CLASS|PRACTICE|EXTENSION)\}',body)[1])
                for n,body in numbered}
    # Seven practice or extension drawings supplement the ten class problems.
    board = {int(n):i for i,f in enumerate(frames[85:105],86)
             for n in re.findall(r'\\AMMdiagram\{(\d+)\}',f) if int(n)<=64}
    assert len(board)==17 and all(assigned[n]==i for n,i in board.items())
    assert all(int(n) in board for n,body in numbered if '{CLASS}' in body)


def verify_first_order(root):
    module = root/'Corso/02'
    src = (module/'Sorgenti/Modulo_02_en.tex').read_text(encoding='utf-8')
    topics = json.loads((module/'sito/topics.json').read_text(encoding='utf-8'))
    data = (root/'Corso/catalogo.js').read_text(encoding='utf-8').split(' = ',1)[1]
    slides = json.loads(data.strip().rstrip(';'))[1]['slides']
    frames = FRAME.findall(src)
    assert len(frames)==len(slides)==134 and len(topics)==70
    markers = re.findall(r'\\pdfbookmark\[\d+\]\{(.*?)\}\{',src)
    assert markers==[s if isinstance(s,str) else s[0] for s in slides]
    index = [line for line in src.splitlines() if line.startswith(r'\VoceIndice{')]
    assert len(index)==70
    for topic in topics:
        start, end = topic['page'], topic['end']
        assert 3<=start<=end<=127
        assert any('{page'+str(start)+'}' in line and '{'+topic['title']+'}' in line
                   for line in index),topic['id']
        for slide in slides[start-1:end]:
            assert slide[1:]==[topic['id'],topic['title']],topic['id']
    problems = (module/'Sorgenti/comune/problems.tex').read_text(encoding='utf-8')
    rows = list(exercises(problems))
    assert [int(n) for n,_ in rows]==list(range(1,41))
    counts = 0
    for n, parts in rows:
        if parts[-1]=='CLASS':
            board = [f for f in frames[111:127] if 'Exercise '+n+'.}' in f]
            assert len(board)==1 and all(v in board[0] for v in parts[:5]),n
            counts+=1
    assert counts==16


def verify_riccati(root):
    module = root/'Corso/03'
    src = (module/'Sorgenti/Modulo_03_en.tex').read_text(encoding='utf-8')
    topics = json.loads((module/'sito/topics.json').read_text(encoding='utf-8'))
    data = (root/'Corso/catalogo.js').read_text(encoding='utf-8').split(' = ',1)[1]
    slides = json.loads(data.strip().rstrip(';'))[2]['slides']
    frames = FRAME.findall(src)
    assert len(frames)==len(slides)==141 and len(topics)==76
    markers = re.findall(r'\\pdfbookmark\[\d+\]\{(.*?)\}\{',src)
    assert markers==[s if isinstance(s,str) else s[0] for s in slides]
    index = [line for line in src.splitlines() if line.startswith(r'\VoceIndice{')]
    assert len(index)==76
    for topic in topics:
        start, end = topic['page'], topic['end']
        assert 3<=start<=end<=134
        assert any('{page'+str(start)+'}' in line and '{'+topic['title']+'}' in line
                   for line in index),topic['id']
        for slide in slides[start-1:end]:
            assert slide[1:]==[topic['id'],topic['title']],topic['id']
    problems = (module/'Sorgenti/comune/problems.tex').read_text(encoding='utf-8')
    rows = list(exercises(problems))
    assert [int(n) for n,_ in rows]==list(range(1,41))
    counts = 0
    for n, parts in rows:
        if parts[-1]=='CLASS':
            board = [f for f in frames[118:134] if 'Exercise '+n+'.}' in f]
            assert len(board)==1 and all(v in board[0] for v in parts[:5]),n
            counts+=1
    assert counts==16


def verify_indexed_unit(root, number, length, records, board_start):
    module = root/f'Corso/{number:02}'
    src = (module/f'Sorgenti/Modulo_{number:02}_en.tex').read_text(encoding='utf-8')
    topics = json.loads((module/'sito/topics.json').read_text(encoding='utf-8'))
    data = (root/'Corso/catalogo.js').read_text(encoding='utf-8').split(' = ',1)[1]
    slides = json.loads(data.strip().rstrip(';'))[number-1]['slides']
    frames = FRAME.findall(src)
    assert len(frames)==len(slides)==length and len(topics)==records
    markers = re.findall(r'\\pdfbookmark\[\d+\]\{(.*?)\}\{',src)
    assert markers==[s if isinstance(s,str) else s[0] for s in slides]
    index = [line for line in src.splitlines() if line.startswith(r'\VoceIndice{')]
    assert len(index)==records
    for topic in topics:
        start, end = topic['page'], topic['end']
        assert 3<=start<=end<=board_start+16
        assert any('{page'+str(start)+'}' in line and '{'+topic['title']+'}' in line
                   for line in index),topic['id']
        for slide in slides[start-1:end]:
            assert slide[1:]==[topic['id'],topic['title']],topic['id']
    problems = (module/'Sorgenti/comune/problems.tex').read_text(encoding='utf-8')
    rows = list(exercises(problems))
    assert [int(n) for n,_ in rows]==list(range(1,41))
    counts = 0
    for n, parts in rows:
        if parts[-1]=='CLASS':
            board = [f for f in frames[board_start:board_start+16] if 'Exercise '+n+'.}' in f]
            assert len(board)==1 and all(v in board[0] for v in parts[:5]),n
            counts+=1
    assert counts==16


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=DEFAULT)
    parser.add_argument('--write', type=Path)
    parser.add_argument('--check', action='store_true')
    args=parser.parse_args()
    rows, counts = scan(args.root)
    print(sum(counts.values()), 'inputs.', dict(sorted(counts.items())))
    print('Reading prompts by type', dict(Counter(r[3] for r in rows)))
    if args.write:
        with args.write.open('w', newline='', encoding='utf-8') as f:
            writer=csv.writer(f,lineterminator='\n')
            writer.writerow(FIELDS)
            writer.writerows(rows)
    if args.check:
        verify_pilot(args.root)
        verify_complex(args.root)
        verify_first_order(args.root)
        verify_riccati(args.root)
        verify_indexed_unit(args.root, 4, 155, 81, 132)
        verify_indexed_unit(args.root, 6, 106, 56, 83)
        verify_indexed_unit(args.root, 7, 106, 56, 83)
        verify_indexed_unit(args.root, 8, 106, 56, 83)
        verify_indexed_unit(args.root, 9, 106, 56, 83)
        verify_indexed_unit(args.root, 10, 106, 56, 83)
        home=Path(__file__).resolve().parent
        with (home/'baseline.csv').open(encoding='utf-8') as f:
            history = {tuple(row) for row in list(csv.reader(f))[1:] if row[0] not in ('M01','M02','M03','M04','M05','M06','M07','M08','M09','M10','Earlier','Portal')}
        for lot in ('E01','E02','E03','E04','E05','E06','E07','E08','E09','E10','E15'):
            with (home.parent/lot/'retained.csv').open(encoding='utf-8') as f:
                for entry in csv.DictReader(f):
                    assert entry['decision'].strip()
                    history.add(tuple(entry[k] for k in FIELDS))
        added = sorted(set(rows)-history)
        for area,name,loc,tag,s in added[:20]:
            print(f'::warning file={name}::{area} {loc} [{tag}] {s}')
        print(len(added),'new passages for editorial review. The board and topic indexes agree.')


if __name__ == '__main__':
    main()
