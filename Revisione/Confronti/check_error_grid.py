"""Reconstruct the signed M08 stock errors at every date on the laboratory slider."""
from pathlib import Path
import csv
import math
import os
import re
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
module = root/'Corso/08'
with (module/'Laboratorio/runs.csv').open() as source:
    runs = list(csv.DictReader(source))


def require(ok, *info):
    if not ok:
        raise AssertionError(info)


def stocks(record, t):
    terms = [float(record['c'])]
    for j in ('1', '2', '3'):
        a, b, w = (float(record[key+j]) for key in 'abw')
        # Evaluate tanh using the two exponential weights.
        z = a*(t-2)/2+b
        h = math.expm1(2*z)
        terms.append(w*h/(h+2))
    def exact(rate):
        return 600*math.exp(rate*t)/(math.exp(rate*t)+3)
    return 600*math.fsum(terms), exact(float(record['rate'])), exact(1)


def components(n, law, ref):
    return n-law, law-ref, n-ref


def aggregate(rows):
    # Odd ticks through year four are reserved. Each tick is 0.005 years.
    grid = rows[1:800:2]
    def mean(xs):
        return math.fsum(xs)/len(grid)
    c, r, total = zip(*grid)
    avg = [mean(xs) for xs in (c,r,total)]
    rms = [math.sqrt(mean(x*x for x in xs)) for xs in (c,r,total)]
    cross = 2*mean(a*b for a,b in zip(c,r))
    require(len(grid)==400 and abs(avg[0]+avg[1]-avg[2])<1e-11, avg)
    require(abs(rms[0]**2+rms[1]**2+cross-rms[2]**2)<1e-10, rms, cross)
    return avg, rms, cross


def inspect(page, record):
    case, seed = record['case'], record['seed']
    page.select_option('#case', case)
    page.select_option('#seed', seed)
    output = page.evaluate("""() => {
        const d=document.getElementById('date'), out=[];
        if (+d.min!==0 || +d.max!==8 || +d.step!==.005) throw Error('date grid');
        for (let k=0; k<=1600; k++) {
            d.value=k/200;
            d.dispatchEvent(new Event('input',{bubbles:true}));
            out.push([document.getElementById('dateVal').textContent,
                ...Array.from(document.querySelectorAll('#split tr'),tr=>tr.cells[1].textContent),
                document.getElementById('decomp').textContent]);
        }
        return out;
    }""")
    require(len(output)==1601,case,seed)
    data = []
    for k,(date,n,f,g,text) in enumerate(output):
        t = k/200
        want = stocks(record,t)
        effects = components(*want)
        values = re.findall(r'(?:Curve effect|Rate effect|Total)\s+([+−.\d-]+)',text)
        labels = ('Beyond' if t>4 else 'Only the initial' if case=='forward' else
                  'After the last' if t>(2 if case=='omit3' else 3) else 'Within')
        require(text.startswith(labels) and float(date)==t, case,seed,date,text)
        require(len(values)==3, text)
        for actual, expected, digits in zip([n,f,g,*values], (*want,*effects), (5,5,5,6,6,6)):
            require(abs(float(actual.replace('−','-'))-expected)<=.5001*10**(-digits),
                    case,seed,date,actual,expected)
        data.append(effects)
    avg,rms,cross = aggregate(data)
    msg = page.locator('#metrics').text_content()
    score = float(re.search(r'RMS stock error ([\d.e+-]+)',msg)[1])
    require(math.isclose(score,rms[2],abs_tol=1e-10,rel_tol=5.1e-6), case,seed,msg,rms)
    if case=='joint' and seed=='23':
        require([round(v*1e6) for v in data[400]]==[1124408,233816,1358224],data[400])
        printed = components(*(round(x*1e6) for x in stocks(record,2)))
        require(printed==(1124408,233815,1358223),printed)
        print('Year two', data[400], 'printed, millionths',printed)
        print('Means',avg,'RMS',rms,'twice the mean product',cross)
        print('Grid dates with effects of opposite sign',sum(a*b<0 for a,b,_ in data[1:800:2]))
        print('Time 3.5',data[700])
    return len(data)


if __name__=='__main__':
    expected = {(c,str(s)) for c in ('joint','omit1','omit2','omit3','forward')
                for s in (11,23,37,47,59)}
    require(len(runs)==25 and {(r['case'],r['seed']) for r in runs}==expected,'archive')
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        page = browser.new_page(offline=True)
        page.goto((module/'index.html').as_uri()+'#audit')
        page.locator('#truth summary').click()
        total = sum(inspect(page,record) for record in runs)
        browser.close()
    print(f'{len(runs)} runs, {total:,} date readings and 25 RMS stock errors checked.')
