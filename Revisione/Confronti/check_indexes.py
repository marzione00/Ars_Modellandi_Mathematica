"""Read the visible numbers and titles in all module topic indexes and follow both ways."""
import json
from pathlib import Path
import sys
import fitz

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]


def check(ok, *info):
    if not ok:
        raise AssertionError(info)


def compact(s):
    return ''.join(s.split()).replace("’","'")


def module(n):
    directory = root/f'Corso/{n:02}'
    js = (directory/'sito/topics.js').read_text(encoding='utf-8')
    data = json.JSONDecoder().raw_decode(js[js.index('['):])[0]
    # The first module has a separate opening problem and a separate class section.
    topics = [t for t in data if n!=1 or 5<=t['page']<83]
    base = directory/f'Slide/Modulo_{n:02}'
    with (fitz.open(base/f'Modulo_{n:02}_en.pdf') as slides,
          fitz.open(base/f'Modulo_{n:02}_notes_en.pdf') as notes):
        indexes = range(83,86) if n==1 else range(len(slides)-6,len(slides))
        offset = 4 if n==1 else 5
        position = 0
        returns = 0
        for number in indexes:
            page = slides[number-1]
            layer = page.get_textpage()
            links = page.get_links()[offset:]
            check(len(links)>0 and len(links)%3==0,n,number)
            start = topics[position]['page']
            for i in range(0,len(links),3):
                topic = topics[position]
                position += 1
                row = links[i:i+3]
                cells = [compact(page.get_textbox(link['from'],textpage=layer)) for link in row]
                target = topic['page']
                want = [f'{1+i//3:02}',compact(topic['title']),f'{target:02}']
                check(cells==want,n,number,cells,want)
                check(all(x.get('page')==target-1 for x in row),n,number,cells,row)
                back = [k for k in slides[target-1].get_links() if k.get('page')==number-1]
                check(back,n,target,'missing return',number)
                returns += 1
            if n>=7:
                text = notes[number-1].get_text()
                part = ('I','II','III','IV','V','VI')[number-100]
                end = topics[position-1]['end']
                citation = f'Module {n:02}, Part {part}, pages {start}–{end}.'
                task,heading,source = text.partition('Sources')
                check(heading and compact(citation) in compact(source),n,number,citation,source)
                check('Select a title to revisit' not in text and task.count('•')==2,
                      n,number,task)
                for k in range(start,end+1):
                    check(any(x.get('page')==number-1 for x in slides[k-1].get_links()),
                          n,number,'return from the cited section',k)
        check(position==len(topics),n,position,len(topics))
    print(f'M{n:02} · {len(indexes)} indexes, {position} headings and {returns} return links.')
    return len(indexes),position,returns


totals = list(map(sum,zip(*(module(n) for n in range(1,11)))))
print(totals[0],'indexes,',totals[1]*3,'linked labels and',totals[2],'return links checked.')
