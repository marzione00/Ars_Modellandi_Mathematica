"""Take a complete set of 69 synthetic drafts between two offline browser profiles."""
import json
import os
from pathlib import Path
import sys
import time
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]


def check(ok, *why):
    if not ok:
        raise AssertionError(why)


def opened(browser, source, width, blocked=False):
    p = browser.new_page(offline=True,viewport=dict(width=width,height=820))
    p.set_default_timeout(7000)
    if blocked:
        p.add_init_script("Object.defineProperty(window,'sessionStorage',{get(){throw Error('disabled')}})")
    p.goto((source/'index.html').as_uri()+'#notebook')
    p.wait_for_selector('#save-progress')
    check(p.is_disabled('#save-progress'),'new browser profile')
    return p


def take(page, button):
    time.sleep(.2)
    with page.expect_download() as job:
        page.click(button)
    return job.value.path().read_bytes()


def pick(p, raw):
    p.set_input_files('#progress-file',dict(name='progress.json',mimeType='application/json',buffer=raw))
    p.wait_for_selector('#file-preview')
    check(p.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),'file preview width')


def prompts(p):
    return p.evaluate('AMM_COMPARISONS.cases.map(item => item.question)')


def expected_notes(text, old, new):
    """Only the two revised experiment prompts may change in the E14 to E15 export."""
    for i, (before, after) in enumerate(zip(old, new, strict=True), 1):
        if before == after:
            continue
        check(i in (5, 14), 'unexpected prompt change', i)
        marker = f'\nExperiment {i:02d}\n'
        check(text.count(marker) == 1, 'experiment heading', i)
        prefix, section = text.split(marker)
        title, question, rest = section.split('\n', 2)
        check(question == before, 'source prompt', i)
        text = prefix + marker + title + '\n' + after + '\n' + rest
    return text


def transfer(source, destination):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        p = opened(browser,source,1280)
        # Fill through the four writing interfaces. The file itself comes from a download.
        p.evaluate("""()=>{
            for(let i=1;i<=15;i++){
                AMM_NOTEBOOK.saveWorksheet(i,{notes:['Work ⟨'+i+'⟩','π / 2\\nβ'],choice:i%3,checked:i%2===0});
                const {a,b}=AMM_COMPARISONS.cases[i-1];
                AMM_COMPARISONS.save(i,{base:a,current:b,prediction:'Predict ⟨'+i+'⟩',reflection:'−1/2'});
            }
            for(const [id,item] of Object.entries(AMM_REVIEW)){
                AMM_PAPER.save(id,{work:'Answer ⟨'+id+'⟩',checks:item.criteria.map((_,k)=>[false,null,true][k]),
                    revision:'Revisit '+id});
            }
            for(const id of Object.keys(AMM_REVISION_TASKS)){
                AMM_REVISION.save(id,{entries:['−0,25','1/3'],checked:[true,false]});
            }
            render();
        }""")
        raw = take(p,'#save-progress')
        original = json.loads(raw)
        notes = take(p,'#save-notes').decode('utf-8-sig')
        old = prompts(p)
        check(original['version']==3 and len(original['items'])==69,'full notebook')
        for k in range(1,16):
            check(f'Work ⟨{k}⟩' in notes and f'Predict ⟨{k}⟩' in notes,k)
        check(notes.count('Answer ⟨')==12 and notes.count('−0,25')==27,'all answers and practice')
        p.close()
        for blocked in (False,True):
            p = opened(browser,destination,320,blocked)
            pick(p,raw)
            check(p.locator('#preview-list input:checked').count()==69,'initial selection')
            p.click('#apply-progress')
            if not blocked:
                p.reload()
            check(json.loads(take(p,'#save-progress'))==original,'changed draft content')
            expected = expected_notes(notes, old, prompts(p))
            check(take(p,'#save-notes').decode('utf-8-sig')==expected,'changed notes')
            # Keep current drafts by default. Import just one of the proposed replacements.
            alternate = json.loads(raw)
            for item in alternate['items']:
                v = item['value']
                if item['kind']=='worksheet':
                    v['notes'][0]='New work'
                elif item['kind']=='experiment':
                    v['reflection']='New reflection'
                elif item['kind']=='revision':
                    v['entries'][1]='2/3'
                else:
                    v['revision']='New revision'
            pick(p,json.dumps(alternate).encode())
            boxes = p.locator('#preview-list input')
            check(boxes.count()==69 and p.locator('#preview-list input:checked').count()==0,
                  'the existing drafts should be protected')
            check(p.is_disabled('#apply-progress'),'no replacements selected')
            boxes.first.check()
            p.click('#apply-progress')
            final = json.loads(take(p,'#save-progress'))
            check(final['items'][0]==alternate['items'][0] and final['items'][1:]==original['items'][1:],
                  'unexpected replacements')
            p.close()
        browser.close()
    print('69 entries, JSON and text, normal and blocked tab storage, two single replacements passed.')


if __name__=='__main__':
    transfer(Path(sys.argv[2]).resolve() if len(sys.argv)>2 else root,root)
