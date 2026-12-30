"""Optional browser regression for the meeting experiments. Set CHROMIUM to a local binary."""
import csv
from io import StringIO
import os
from pathlib import Path
import sys
import time
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
url = (root / 'index.html').as_uri()
widths = (1280, 360, 768, 910, 390, 320)
errors = []


def visit(i):
    page.evaluate("i=>{history.replaceState(null,'','#lab/'+i);render()}",i)


def fit():
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), (page.url,width)


def download(btn):
    # Space the automated clicks to avoid the browser’s burst download limit.
    time.sleep(0.16)
    with page.expect_download() as waiting:
        page.click(btn)
    return waiting.value.path().read_text(encoding='utf-8')


def click(selector):
    page.locator(selector).evaluate('b=>b.click()')


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                                 args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page = browser.new_page(offline=True)
    page.set_default_timeout(5000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto(url)
    for width in widths:
        page.set_viewport_size(dict(width=width,height=920))
        for i in range(1,16):
            visit(i)
            click('#guided')
            assert page.locator('#observations').is_hidden()
            if i==13:
                assert '432' not in page.inner_text('main')
            fit()
            click('#calculate')
            assert page.locator('#paired-reading').is_visible()
            assert page.locator('#evidence table').count()==2
            cells=page.locator('#evidence td').all_text_contents()
            assert all(x not in ('undefined','NaN','Infinity','null') for x in cells), (i,cells)
            fit()
            if width==1280:
                if i==13:
                    assert '432' in page.inner_text('#interpretation')
                if i==12:
                    assert page.locator('#evidence tbody').last.locator('tr').nth(1).inner_text().endswith('12.00000\t6.00000')
                page.fill('#lab-prediction','Draft '+str(i)+' <b>π</b> = 3.14')
                page.fill('#lab-reflection','My second line\nReading '+str(i))
                raw=download('#export-data')
                rows=list(csv.reader(StringIO(raw)))
                assert rows[0]==['Experiment','Section','Quantity','A','B']
                assert all(len(row)==5 for row in rows)
                assert [r[:3] for r in rows[1:] if r[1]=='Result']
                assert 'Draft' not in raw and 'Reading '+str(i) not in raw
                if i==2:
                    assert ['2','Result','Step 3','2.0000',''] in rows
                if i==11:
                    assert any(r[2]=='Computed − exact' and r[3]=='160.3793' for r in rows)
                    assert any(r[2]=='Absolute error' and r[3]=='160.3793' for r in rows)
                report=download('#export-report')
                assert 'Draft '+str(i)+' <b>π</b>' in report and 'Reading '+str(i) in report
                assert 'Calculated values' in report
                click('#swap-ab')
                swapped=list(csv.reader(StringIO(download('#export-data'))))
                assert swapped[1:]==[r[:3]+[r[4],r[3]] for r in rows[1:]]
                click('#drop-a')
                assert page.locator('#evidence table').count()==1
                assert page.locator('#paired-reading').is_hidden()
                click('#keep-a')
                assert page.is_disabled('#swap-ab')
                click('[data-case="-1"]')
                assert page.locator('#base-settings').is_visible()
                click('#guided')
                assert page.is_hidden('#observations')
            if page.is_visible('#observations'):
                click('#calculate')
            assert page.is_hidden('#observations')
            fit()
        print('Width',width,'passed',flush=True)
    visit(13)
    page.reload()
    assert page.input_value('#lab-prediction')=='Draft 13 <b>π</b> = 3.14'
    assert page.input_value('#lab-reflection').endswith('Reading 13')
    assert page.input_value('#dial0')=='170'
    assert page.is_hidden('#observations')
    assert '432' not in page.inner_text('main')
    page.click('#calculate')
    assert page.is_visible('#paired-reading')
    page.click('#drop-a')
    page.click('#keep-a')
    page.focus('#dial0')
    page.keyboard.press('ArrowLeft')
    assert page.input_value('#dial0')=='169'
    assert '170' in page.inner_text('#base-settings')
    assert page.is_hidden('#paired-reading')
    assert '170' in page.inner_text('#evidence') and '169' in page.inner_text('#evidence')
    page.click('#calculate')
    assert '432' not in page.inner_text('main')
    assert not errors,errors[:5]
    browser.close()
    print('15 comparison pairs, CSV and text downloads, swaps, tab drafts and keyboard changes passed.')
