"""Replay each original response against the reordered printed and online choices."""
import os
from pathlib import Path
import sys
import json
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
work = json.loads((root/'Corso/Guide/workbook.js').read_text().split(' = ',1)[1].strip()[:-1])
key = 'BCAACBCABCBBAAC'
original = [1,2,0,2,1,0,1,2,0,2,1,0,1,2,0]


def require(test, *args):
    if not test:
        raise AssertionError(args)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
    page = browser.new_page(offline=True,viewport=dict(width=320,height=810))
    page.set_default_timeout(6000)
    page.goto((root/'index.html').as_uri()+'#calendar')
    go = lambda route: page.evaluate("k=>{history.replaceState(null,'','#'+k);render()}",route)
    for i in range(1,16):
        go('session/'+str(i))
        screen = page.inner_text('main').lower()
        kind = 'demonstration' if i>11 else 'lecture' if i%2 else 'problem class'
        room = 'g.052' if i in (1,3,5,7,9,11,13) else 'sa.115 paolo vi'
        require(kind in screen and room in screen,i,screen[:110])
    for option in range(3):
        items = [dict(kind='worksheet',meeting=i,value=dict(notes=['draft',''],choice=option,checked=True))
                 for i in range(1,16)]
        restored = page.evaluate("""items=>{
            const book=window.AMM_NOTEBOOK;
            const old={format:'amm-coursework',version:1,items};
            const entries=book.preview(JSON.stringify(old));
            book.restore(entries.map(e=>e.incoming));
            return book.snapshot().items;
        }""",items)
        require(restored==items,'progress export',option)
        for i,w in enumerate(work,1):
            go('workbook/'+str(i))
            require(page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),i)
            require(page.locator('.choice span').all_text_contents()==
                    [w['options'][k][0] for k in w['order']],i,'order')
            letter = 'ABC'[w['order'].index(option)]
            require((letter==key[i-1])==(option==original[i-1]),i,letter)
            require(page.locator('input[name=choice]:checked').input_value()==str(option),i,option)
            expected = ('Correct. ' if option==original[i-1] else 'Try again. ')+w['options'][option][1]
            require(page.locator('#reason').text_content()==expected,i,expected)
            note = page.evaluate('i=>AMM_NOTEBOOK.notes([AMM_NOTEBOOK.snapshot().items[i-1]])',i)
            require('My choice  '+letter+' · '+w['options'][option][0] in note,i,'notes')
            with page.expect_download() as job:
                page.click('#save-work')
            text = job.value.path().read_text()
            require('My choice   '+letter in text and letter+'   '+w['options'][option][0] in text,i,letter)
            # Changing a response first hides the previous worked answer.
            page.locator('input[name=choice]').nth(('ABC'.index(letter)+1)%3).check()
            require(page.is_hidden('#worked'),i,'stale solution')
            page.locator(f'input[name=choice][value="{option}"]').check()
            page.click('#self-check button')
            require(page.locator('#reason').text_content()==expected,i,'new choice')
    browser.close()
print('15 meeting labels, 45 legacy imports, checked responses, notebook entries and TXT downloads passed.')
