"""Optional offline checks for the written problems with Playwright and Chromium."""
import json
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
url = (root / 'index.html').as_uri()
errors = []
note = 'ln(3) ≈ 1.099\n<img src=x onerror="alert(1)"> & ε'
revision = 'Keep the sign when changing units.'


def fresh(blocked=False):
    p = browser.new_page(offline=True)
    p.set_default_timeout(5000)
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('requestfailed',lambda r: errors.append(r.url))
    if blocked:
        p.add_init_script("Object.defineProperty(window,'sessionStorage',{get(){throw Error('disabled')}})")
    p.goto(url+'#assessment')
    assert p.locator('.paper-row').count()==12
    return p


def go(route):
    page.evaluate("k=>{history.replaceState(null,'','#'+k);render()}",route)


def fit():
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), (page.url,width)


def download(btn):
    with page.expect_download() as waiting:
        page.click(btn)
    return waiting.value.path().read_bytes()


def pick(data):
    page.set_input_files('#progress-file',dict(name='progress.json',mimeType='application/json',buffer=data))
    page.wait_for_selector('#file-preview')


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                                 args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page = fresh()
    review = page.evaluate('window.AMM_REVIEW')
    tasks = page.evaluate('window.AMM_TASKS')
    assert len(review)==12
    for width in (1280,360,768,940,960,320):
        page.set_viewport_size(dict(width=width,height=920))
        for route in ['assessment','notebook','calendar','workbook','lab']+['session/'+str(i) for i in range(1,16)]:
            go(route)
            fit()
        for code,info in review.items():
            case = 'ABC'.index(code[0])
            route = 'assessment/'+code[0]+'/'+code[1]
            go('session/'+str(info['meeting']))
            assert page.locator(f'main a[href="#{route}"]').count()==1
            go(route)
            fit()
            points,prompt,answer,_ = tasks[case]['items'][int(code[1])-1]
            assert page.locator('header a[aria-current=page]').get_attribute('href')=='#assessment'
            assert page.locator('.paper-step').count()==points
            assert page.locator('.paper-prompt').inner_text()==prompt
            assert page.locator('.paper-jump a[aria-current]').inner_text()==code
            assert page.locator(f'main a[href$="Problems.pdf#page={case+1}"]').count()==1
            assert page.locator(f'main a[href$="#page={info["page"]}"]').count()==1
            assert answer not in page.inner_text('main') and info['answer'] not in page.inner_text('main')
            page.evaluate("document.querySelectorAll('main details').forEach(d=>d.open=true)")
            assert answer in page.inner_text('main') and info['answer'] in page.inner_text('main')
            fit()
            if width==1280:
                page.fill('#paper-work',note+code)
                page.fill('#paper-revision',revision)
                for k in range(points):
                    choice='no' if k==0 else 'yes'
                    page.check(f'input[name=step{k}][value={choice}]')
                assert page.inner_text('#paper-score')==f'Self-assessment {points-1} / {points}'
            else:
                assert page.input_value('#paper-work')==note+code
        print('Assessment width',width,'passed',flush=True)
    go('assessment')
    assert 'Self-assessment 18 / 30' in page.inner_text('.paper-strip')
    assert page.locator('.paper-revisit a').count()==12
    page.click('.paper-revisit a[href="#assessment/A/2"]')
    page.fill('#paper-work','A different derivation')
    assert 'cleared' in page.inner_text('#paper-change')
    assert page.locator('.paper-step :checked').count()==0
    assert page.input_value('#paper-revision')==revision
    go('assessment')
    assert '27 of 30 steps reviewed' in page.inner_text('.paper-strip')
    assert page.locator('.paper-revisit a').count()==11
    page.click('.paper-strip a[href="#assessment/A/2"]')
    page.click('#paper-review summary')
    page.check('input[name=step0][value=yes]')
    page.click('#clear-checks')
    assert page.locator('.paper-step :checked').count()==0
    text=download('#paper-export').decode()
    assert note+'C4' in text and revision in text and tasks[0]['items'][0][2] not in text
    go('workbook/13')
    page.fill('#work-0','A meeting draft.')
    go('lab/13')
    page.click('#guided')
    go('notebook')
    assert page.locator('.work-summary b').all_inner_texts()==['1 / 15','1 / 15']
    progress=download('#save-progress')
    assert len(json.loads(progress)['items'])==14
    page.close()

    page=fresh()
    go('notebook')
    pick(progress)
    assert page.locator('#preview-list :checked').count()==14
    assert not page.locator('#preview-list img').count()
    page.click('#apply-progress')
    page.reload()
    assert json.loads(download('#save-progress'))==json.loads(progress)
    go('assessment/C/4')
    assert page.input_value('#paper-work')==note+'C4'
    assert page.input_value('#paper-revision')==revision
    assert page.locator('.paper-step :checked').count()==2
    assert tasks[2]['items'][3][2] not in page.inner_text('main')
    page.fill('#paper-work','Revised draft')
    go('notebook')
    pick(progress)
    assert page.locator('#preview-list input').count()==1
    assert page.is_disabled('#apply-progress')
    page.click('#preview-list summary')
    assert 'Revised draft' in page.inner_text('#preview-list')
    page.check('#preview-list input')
    page.click('#apply-progress')
    assert json.loads(download('#save-progress'))==json.loads(progress)
    page.close()

    page=fresh(blocked=True)
    go('assessment/B/1')
    page.fill('#paper-work',note)
    assert 'unavailable' in page.inner_text('#paper-storage')
    go('notebook')
    assert json.loads(download('#save-progress'))['items'][0]['value']['work']==note
    assert not errors,errors[:5]
    browser.close()
    print('All questions, hidden solutions, marks, file transfers and conflicts passed.')
