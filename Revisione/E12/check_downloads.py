"""Download both full-precision tables from the portal and Module 08, offline."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit = root/'Corso/08'


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def download(page):
    require(page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),page.url)
    for name in ('predictions.csv','errors.csv'):
        link = page.locator(f'a[download][href$="/{name}"]')
        require(link.count()==1 and link.is_visible(),name)
        with page.expect_download() as job:
            link.click()
        require(job.value.suggested_filename==name,name)
        require(job.value.path().read_bytes()==(unit/'Laboratorio'/name).read_bytes(),name)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
    for width in (320,768,1280):
        page = browser.new_page(offline=True,viewport=dict(width=width,height=820))
        page.set_default_timeout(6500)
        page.goto((root/'index.html').as_uri()+'#inverse')
        page.wait_for_selector('#prediction')
        require('432' not in page.inner_text('main'),'early answer')
        page.fill('#prediction','420')
        page.click('#guess button')
        require('421.87' in page.inner_text('#comparison') and
                '421.79' in page.inner_text('#comparison'),'free estimate')
        download(page)
        page.select_option('#omit','3')
        require(not page.locator('a[download][href$="predictions.csv"]').count(),'stale download')
        require('518' not in page.inner_text('main'),'year three disclosed')
        page.goto((unit/'index.html').as_uri()+'#laboratory')
        download(page)
        page.close()
    browser.close()
print('Twelve copies agree at 320, 768 and 1,280 pixels. The reveal resets on a change of year.')
