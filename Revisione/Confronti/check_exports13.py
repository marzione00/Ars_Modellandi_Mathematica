"""Check both experiment 13 export formats, including every ordered pair of inputs."""
import csv
from io import StringIO
import math
import os
from pathlib import Path
import sys
import time
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]


def require(ok, *info):
    if not ok:
        raise AssertionError(info)


def forecasts(start):
    # Work in odds, keeping unrounded counts until the final formatting step.
    a,b,z = (n/(600-n) for n in (282,518,start))
    free, fixed = (600*o/(1+o) for o in (math.sqrt(a*b),(z*a*b**3)**.2))
    return [str(start), *(f'{x:.2f}' for x in (free,free-432,fixed,fixed-432))]


def check(settings, raw, report):
    data = list(csv.reader(StringIO(raw)))
    headings = ['A','B'] if len(settings)==2 else ['Value']
    require(data[0]==['Experiment','Section','Quantity',*headings] and len(data)==6, data)
    expected = list(zip(*(forecasts(x) for x in settings)))
    for i,(row,values) in enumerate(zip(data[1:],expected)):
        require(row[:2]==['13','Input' if i==0 else 'Result'] and row[3:]==list(values),row,values)
        name = row[2]
        if i:
            kind = 'Free intercept' if i<3 else 'Fixed intercept'
            label = 'Year 2 (fish)' if i%2 else 'Prediction − 432 (fish)'
            require(name==kind+' · '+label, name)
        else:
            require(name=='Initial count in fish', name)
        lines = [line for line in report.splitlines() if line.startswith(name+' ')]
        require(len(lines)==1, settings, name, lines)
        actual = lines[0][len(name):].replace('−','-').split()
        goal = ['A',values[0],'B',values[1]] if len(settings)==2 else list(values)
        require(actual==goal, settings,actual,goal)
    require('Meeting 13 · Slide 26' in report and '∆13' in report and '∆13' not in raw, settings)


def download(page, selector, ext):
    time.sleep(.18)
    with page.expect_download() as job:
        page.click(selector)
    item = job.value
    require(item.suggested_filename=='AMM_Experiment_13.'+ext,item.suggested_filename)
    return item.path().read_text(encoding='utf-8-sig')


def trial(page, settings):
    require(page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),settings)
    check(settings,download(page,'#export-data','csv'),download(page,'#export-report','txt'))


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
    page = browser.new_page(offline=True,viewport=dict(width=320,height=810))
    page.set_default_timeout(7000)
    page.goto((root/'index.html').as_uri()+'#lab/13')
    page.wait_for_selector('#calculate')
    require('432' not in page.inner_text('main'),'early answer')
    page.fill('#lab-prediction','∆13, "two estimates"')
    page.click('#calculate')
    trial(page,[150])
    page.click('#guided')
    require('432' not in page.inner_text('main'),'early answer in guided pair')
    page.click('#calculate')
    trial(page,[150,170])
    page.click('#swap-ab')
    trial(page,[170,150])
    page.click('#drop-a')
    trial(page,[150])
    # Exercise the actual serialisers in batches, without writing thousands of files.
    for left in [None,*range(120,181)]:
        records = page.evaluate("""left=>{
            const c=window.AMM_COMPARISONS, result=[];
            for(let b=120;b<=180;b++){
                const rec=c.calculate(13,left===null?null:[left],[b]);
                result.push([c.csv(rec),c.report(rec,{prediction:'∆13'})]);
            }
            return result;
        }""",left)
        require(len(records)==61, left)
        for right,(raw,report) in enumerate(records,120):
            check([right] if left is None else [left,right],raw,report)
    browser.close()
print('61 single runs and 3,721 pairs in both formats, plus eight downloads at 320 pixels.')
