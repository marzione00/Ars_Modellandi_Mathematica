"""Exercise the revision route offline. Use CHROMIUM for a local Playwright binary."""
import json
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
url = (root / 'index.html').as_uri()
errors = []


def fresh(blocked=False):
    p = browser.new_page(offline=True)
    p.set_default_timeout(5000)
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.on('requestfailed',lambda r: errors.append(r.url))
    if blocked:
        p.add_init_script("Object.defineProperty(window,'sessionStorage',{get(){throw Error('disabled')}})")
    p.goto(url+'#revision')
    assert p.locator('.revision-list li:visible').count()==27
    return p


def go(route):
    page.evaluate("k=>{history.replaceState(null,'','#'+k);render()}",route)


def fit():
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(page.url,width)


def enter(k,value):
    field=page.locator(f'#entry{k}')
    field.fill(value)
    field.press('Enter')


def pick(data):
    page.set_input_files('#progress-file',dict(name='progress.json',mimeType='application/json',buffer=data))
    page.wait_for_selector('#file-preview')


def download(selector):
    with page.expect_download() as waiting:
        page.click(selector)
    return waiting.value.path().read_bytes()


with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page=fresh()
    bank=page.evaluate('window.AMM_REVISION_TASKS')
    assert len(bank)==27
    page.click('[data-list=personal]')
    assert page.is_visible('#revision-empty')
    go('workbook/5')
    page.check('input[value="0"]')
    page.click('#self-check button')
    page.click('main a[href="#revision/W05"]')
    enter(0,'1/0')
    assert page.get_attribute('#entry0','aria-invalid')=='true'
    assert page.locator('.rev-solution:visible').count()==0
    enter(0,'1 / 5')
    enter(1,'0,01')
    assert 'Check the sign' in page.inner_text('#feedback1')
    enter(1,'−0,01')
    assert '2 / 2 correct' in page.inner_text('#rev-travel')
    go('assessment/A/2')
    page.fill('#paper-work','My first answer')
    page.click('#paper-review summary')
    page.check('[name=step1][value=no]')
    page.click('main a[href="#revision/A2"]')
    enter(0,'10')
    go('revision')
    assert page.locator('.revision-list li:visible').count()==2
    assert 'step 2' in page.inner_text('.revision-list')
    assert 'Return to the original' in page.inner_text('.revision-list')
    page.click('.revision-origin a[href="#workbook/5"]')
    assert page.is_checked('input[value="0"]')
    page.check('input[value="1"]')
    page.click('#self-check button')
    go('notebook')
    assert page.locator('.revision-strip').inner_text().count('1 to revisit')==1
    old=download('#save-progress')
    assert json.loads(old)['version']==3
    assert len(json.loads(old)['items'])==4
    page.close()
    page=fresh()
    go('notebook')
    pick(old)
    page.click('#apply-progress')
    page.reload()
    assert json.loads(download('#save-progress'))==json.loads(old)
    go('revision/W05')
    assert page.input_value('#entry1')=='−0,01'
    assert '2 / 2 correct' in page.inner_text('#rev-travel')
    page.fill('#entry1','<svg onload=alert(1)>')
    assert page.locator('.rev-solution:visible').count()==1
    go('notebook')
    pick(old)
    assert page.is_disabled('#apply-progress') and page.locator('#preview-list input').count()==1
    page.click('#preview-list summary')
    assert '<svg' in page.inner_text('#preview-list') and page.locator('#preview-list svg').count()==0
    page.check('#preview-list input')
    page.click('#apply-progress')
    go('assessment/A/2')
    assert page.input_value('#paper-work')=='My first answer'
    assert page.is_checked('[name=step1][value=no]')
    for width in (1280,360,768,940,960,320):
        page.set_viewport_size(dict(width=width,height=920))
        go('revision')
        page.click('[data-list=all]')
        fit()
        for j,(code,task) in enumerate(bank.items()):
            go('revision/'+code)
            assert page.inner_text('h1')==task['title']
            assert page.locator(f'a[href$="Revision.pdf#page={1+j//3}"]').count()==1
            fit()
            if width==1280:
                for k,part in enumerate(task['parts']):
                    assert part['solution'] not in page.inner_text('main')
                    enter(k,str(round(part['value'],2)))
                    assert page.inner_text(f'#feedback{k}')=='Correct.'
            page.evaluate("document.querySelectorAll('main details').forEach(e=>e.open=true)")
            for part in task['parts']:
                assert part['solution'] in page.inner_text('main')
            fit()
        go('notebook')
        fit()
        assert '54 / 54 correct' in page.inner_text('.revision-strip')
        print('Revision width',width,'passed',flush=True)
    text=download('#save-notes').decode()
    assert 'Revision W05' in text and 'Revision A2' in text
    assert all(part['solution'] not in text for task in bank.values() for part in task['parts'])
    page.close()
    page=fresh(blocked=True)
    go('revision/C3')
    enter(0,'1/4')
    assert 'unavailable' in page.inner_text('#rev-storage')
    go('notebook')
    assert len(json.loads(download('#save-progress'))['items'])==1
    assert not errors,errors[:5]
    browser.close()
    print('All revision routes, answer checks, links back to source questions and portable files passed.')
