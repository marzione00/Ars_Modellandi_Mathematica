"""Read the search dialog as a student would, with each edition selected separately."""
from collections import Counter
import fitz
import json
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]


def data(name):
    s = (root/name).read_text(encoding='utf-8')
    return json.JSONDecoder().raw_decode(s.split('=',1)[1].strip())[0]


def check(ok,*args):
    if not ok:
        raise AssertionError(args)


def address(filename,n):
    return filename+'#page='+str(n)


def editions():
    current,old = {},{}
    for module in data('Corso/catalogo.js'):
        path = module['root']
        for topic in data(path+'sito/topics.js'):
            code = topic['id']
            doc = module['pdf']
            study = path+'index.html#lezione/'+code
            matches = [i for i,row in enumerate(module['slides'],1)
                       if isinstance(row,list) and row[1]==code]
            check(matches and matches[0]==topic['page'],code,matches)
            current[code] = (study,doc,doc.replace('_en.','_notes_en.'),matches)
    for module in data('sito/catalogo.js')['modules']:
        for section in module['parts']:
            for topic in section['lessons']:
                code = topic['id']
                span = list(range(topic['start'],topic['end']+1))
                old[code] = ('#lezione/'+code,module['pdf'],module['notes'],span)
    check((len(current),len(old),len(current.keys() & old.keys()))==(636,325,235),'catalogues')
    return current,old


def verify(page,scope,codes):
    # Read actual anchors and the visible edition labels, independent of the search API.
    return page.evaluate("""([scope,codes])=>{
        const q=document.querySelector('#query'), s=document.querySelector('#scope');
        s.value=scope;
        s.dispatchEvent(new Event('change'));
        if(s.value!==scope)throw Error('missing search scope '+scope);
        return codes.map(code=>{
            q.value=code.toLowerCase();
            q.dispatchEvent(new Event('input'));
            const notice=document.querySelector('#editions');
            const rows=Array.from(document.querySelectorAll('.find-row'),row=>[
                row.querySelector('small').textContent,
                row.querySelector('.find-main').getAttribute('href'),
                ...Array.from(row.querySelectorAll('.find-links a'),a=>a.getAttribute('href'))
            ]);
            return [rows,notice.hidden ? '' : notice.firstChild.textContent.trim(),
                    Boolean(notice.querySelector('button'))];
        });
    }""",[scope,codes])


def label(record):
    _,filename,_,span=record
    module=filename.split('Modulo_')[1][:2]
    pages=f'p. {span[0]}' if len(span)==1 else f'pp. {span[0]}–{span[-1]}'
    return f'M{module} · {pages}'


def examine(page,current,old):
    checked = Counter()
    for scope in ('all','earlier','slide','topic'):
        codes = sorted(current.keys() | old.keys()) if scope=='all' else sorted(current.keys() & old.keys())
        for code,(rows,notice,reset) in zip(codes,verify(page,scope,codes),strict=True):
            shared = code in current and code in old
            expected = ('Current '+label(current[code])+' / Earlier '+label(old[code])) if shared else ''
            check(' '.join(notice.split())==expected,code,notice,expected)
            check(reset==(shared and scope!='all'),code,scope,'return to both editions')
            want = []
            if scope in ('all','topic') and code in current:
                study,doc,notes,span = current[code]
                want.append((False,study,address(notes,span[0]),address(doc,span[0])))
            if scope in ('all','slide') and code in current:
                study,doc,notes,span = current[code]
                want.extend((False,address(doc,n),address(notes,n),study) for n in span)
            if scope in ('all','earlier') and code in old:
                study,doc,notes,span = old[code]
                want.extend((True,address(doc,n),address(notes,n),study) for n in span)
            check(len(want)==len(rows),scope,code,rows,want)
            for (name,url,*extra),(earlier,primary,notes,other) in zip(rows,want):
                check(code in name and ('Earlier' in name)==earlier,scope,code,name)
                check(url==primary and notes in extra and other in extra,scope,code,url,extra,primary,notes,other)
            checked[scope]+=len(rows)
    return dict(checked)


def by_exercise(page):
    # Compare both routes with the actual titles on each practice and solution page.
    exercises = data('Corso/Guide/course_index.js')
    lookup = [(n,j,title) for n,entry in enumerate(exercises,1)
              for j,title in enumerate(entry['exercises'],1)]
    check(len(lookup)==424,'exercise count')
    queries = [f'ex {n}:{j}' for n,j,_ in lookup]
    found = verify(page,'exercise',queries)
    for (n,j,title),(rows,notice,reset) in zip(lookup,found,strict=True):
        check(len(rows)==1 and not (notice or reset),n,j,rows,notice)
        home = f'Corso/{n:02}/'
        practice,solution = destinations(n,j)
        check(rows[0][1]==home+practice and home+solution in rows[0][2:],n,j,rows)
    no_topic = 0
    for n,entry in enumerate(exercises,1):
        home = root/f'Corso/{n:02}'
        page.goto((home/'index.html').as_uri())
        titles = entry['exercises']
        bare = page.evaluate("""size=>{
            const input=document.querySelector('#search'), results=[];
            for(let i=1;i<=size;i++){
                input.value='E'+i;
                input.dispatchEvent(new Event('input'));
                const links=Array.from(document.querySelectorAll('#exercise-links a'),
                    a=>[a.textContent,a.getAttribute('href')]);
                results.push([links, document.querySelectorAll('#catalogue .row').length]);
            }
            return results;
        }""",len(titles))
        for j,(links,count) in enumerate(bare,1):
            practice,solution = destinations(n,j)
            check(links==[[f'Exercise {j}',practice],[f'Solution {j}',solution]],n,j,links)
            no_topic += count==0
        for book in ('Practice','Solutions'):
            with fitz.open(home/f'Slide/Modulo_{n:02}/AMM_{n:02}_{book}.pdf') as pdf:
                check(len(pdf)==2+len(titles)//2,n,book,len(pdf))
                for i,p in enumerate(list(pdf)[2:]):
                    # Only normalise the typeset apostrophe and word spacing.
                    clean = lambda text: ''.join(text.split()).replace('’',"'")
                    text = clean(p.get_text())
                    for j in (2*i+1,2*i+2):
                        check(clean(str(j)+titles[j-1]) in text,n,book,j,titles[j-1])
    print(f'424 pairs of exercise links, including {no_topic} without a related topic, '
          'and all 848 printed exercise titles passed.')


def destinations(n,j):
    base = f'Slide/Modulo_{n:02}/AMM_{n:02}_'
    return tuple(address(base+kind+'.pdf',3+(j-1)//2) for kind in ('Practice','Solutions'))


if __name__=='__main__':
    current,old=editions()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        page = browser.new_page(offline=True,viewport=dict(width=360,height=800))
        page.set_default_timeout(6500)
        page.goto((root/'index.html').as_uri())
        page.click('#cerca')
        print(examine(page,current,old))
        by_exercise(page)
        browser.close()
    print('726 full codes and all 235 shared codes under three additional filters passed.')
