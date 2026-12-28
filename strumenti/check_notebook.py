"""Optional offline Chromium checks for the student notebook. Run from the repository root."""
import json
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
url = (root / 'index.html').as_uri()
errors = []
note = 'ln(3) ≈ 1.099\n<img src=x onerror="alert(1)"> & ε'
prediction = 'The fitted slope may change.'
reflection = 'Only one fit depends on the initial count.'


def fresh(blocked=False):
    page = browser.new_page(offline=True)
    page.set_default_timeout(5000)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: errors.append(r.url) if r.url.startswith(('http:', 'https:')) else None)
    if blocked:
        page.add_init_script("Object.defineProperty(window,'sessionStorage',{get(){throw Error('disabled')}})")
    page.goto(url+'#notebook')
    assert page.locator('.work-index li').count() == 15
    assert page.is_disabled('#save-progress')
    assert page.is_disabled('#save-notes')
    return page


def go(route):
    page.evaluate("k=>{history.replaceState(null,'','#'+k);render()}",route)


def download(button):
    with page.expect_download() as waiting:
        page.click(button)
    return waiting.value.path().read_bytes()


def pick(data, selector):
    with page.expect_file_chooser() as picker:
        page.click('#open-progress')
    picker.value.set_files(dict(name='AMM_progress.json', mimeType='application/json', buffer=data))
    page.wait_for_selector(selector)


def check_width():
    for width in (320, 360, 768, 940, 960, 1280):
        page.set_viewport_size(dict(width=width,height=920))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), (page.url,width)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),
                                 args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page = fresh()
    check_width()
    page.click('.work-index a[href="#workbook/13"]')
    page.fill('#work-0',note)
    page.fill('#work-1','Interpolation')
    page.check('#self-check input[value="0"]')
    page.click('#self-check button')
    page.click('main a[href="#notebook"]')
    page.click('[data-filter=review]')
    assert page.locator('.work-index li:visible').count() == 1
    assert page.locator('.work-retry a').first.get_attribute('href').endswith('#page=26')
    page.click('.work-index a[href="#lab/13"]')
    page.click('#guided')
    page.fill('#lab-prediction',prediction)
    page.click('#calculate')
    page.fill('#lab-reflection',reflection)
    page.click('main a[href="#notebook"]')
    page.click('[data-filter=started]')
    assert page.locator('.work-index li:visible').count() == 1
    check_width()
    progress = download('#save-progress')
    text = download('#save-notes').decode()
    assert all(t in text for t in (note,prediction,reflection))
    assert '432' not in text and '432' not in progress.decode()
    assert len(json.loads(progress)['items']) == 2
    page.close()

    page = fresh()
    pick(progress,'#file-preview')
    assert page.locator('#preview-list :checked').count() == 2
    page.locator('#preview-list summary').first.click()
    assert note in page.locator('#preview-list pre').first.text_content()
    assert page.locator('#preview-list img').count() == 0
    check_width()
    page.click('#cancel-progress')
    assert page.is_disabled('#save-progress')
    bad = json.loads(progress)
    bad['items'][-1]['value']['base'] = [-1]
    pick(json.dumps(bad).encode(),'#file-status:text("Cannot read")')
    assert page.is_disabled('#save-progress')
    pick(progress,'#file-preview')
    page.click('#apply-progress')
    page.reload()
    assert json.loads(download('#save-progress')) == json.loads(progress)
    pick(progress,'#file-status:text("already contains")')
    assert page.is_hidden('#file-preview')
    go('workbook/13')
    assert page.input_value('#work-0') == note and page.is_checked('input[value="0"]')
    assert 'Try again' in page.inner_text('#reason')
    page.fill('#work-0','A later draft')
    go('lab/13')
    assert page.input_value('#lab-prediction') == prediction
    assert page.get_attribute('#guided','aria-pressed') == 'true'
    assert page.is_hidden('#observations') and '432' not in page.inner_text('main')
    page.click('#calculate')
    assert '432' in page.inner_text('main') and page.input_value('#lab-reflection') == reflection
    go('workbook/1')
    page.fill('#work-1','Keep this unrelated draft.')
    go('notebook')
    pick(progress,'#file-preview')
    assert page.locator('#preview-list input').count() == 1 and page.is_disabled('#apply-progress')
    page.click('#preview-list summary')
    assert 'A later draft' in page.inner_text('#preview-list') and note in page.inner_text('#preview-list')
    check_width()
    page.click('#cancel-progress')
    go('workbook/13')
    assert page.input_value('#work-0') == 'A later draft'
    go('notebook')
    pick(progress,'#file-preview')
    page.check('#preview-list input')
    page.click('#apply-progress')
    go('workbook/13')
    assert page.input_value('#work-0') == note
    go('workbook/1')
    assert page.input_value('#work-1') == 'Keep this unrelated draft.'
    page.close()

    page = fresh(blocked=True)
    pick(progress,'#file-preview')
    page.click('#apply-progress')
    assert 'storage is unavailable' in page.inner_text('#file-status')
    go('workbook/13')
    assert page.input_value('#work-0') == note
    go('notebook')
    assert json.loads(download('#save-progress')) == json.loads(progress)
    assert not errors, errors
    browser.close()
    print('Notebook passed across fresh browser contexts, including conflict review and blocked storage.')
