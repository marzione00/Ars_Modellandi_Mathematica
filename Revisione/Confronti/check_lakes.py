"""Follow the weekly and annual populations through M02, M06, M07, M08 and M10."""
from math import asin, exp, log, log2, pi, sin, sqrt
from pathlib import Path
import csv
import os
import re
import runpy
import sys

from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
course = root/'Corso'
m6 = runpy.run_path(str(course/'06/Laboratorio/euler.py'))
m7 = runpy.run_path(str(course/'07/Laboratorio/pinn.py'))
m9 = runpy.run_path(str(course/'09/Laboratorio/qubit.py'))
m10 = runpy.run_path(str(course/'10/Laboratorio/circuit.py'))


def compare(x, expected, digits):
    if not abs(float(x)-expected) <= .501*10**(-digits):
        raise AssertionError((x, expected, digits))


def sample(page, module, control, grid, expression):
    page.goto((course/module/'index.html').as_uri())
    return page.evaluate("""([id,grid])=>{
        const get = id=>document.getElementById(id);
        const text = id=>get(id).textContent;
        const table = id=>Array.from(get(id).rows,r=>Array.from(r.cells,c=>c.textContent));
        return grid.map(x=>{
            get(id).value=x;
            get(id).dispatchEvent(new Event('input'));
            if (+get(id).value!==x) throw Error(id+' rejected '+x);
            return """+expression+""";
        });
    }""", [control,grid])


def annual(page):
    grid = [j/100 for j in range(401)]
    stock = sample(page,'02','time',grid,"[text('population'),text('slope')]")
    pin = sample(page,'07','year',grid[::5],"table('counts')[0]")
    for j,(count,slope) in enumerate(stock):
        x = 1/(1+3*exp(-grid[j]))
        compare(count,600*x,2)
        if '112.50 fish per year' not in slope:
            raise AssertionError(slope)
        if j%5==0:
            _,y,d = pin[j//5]
            compare(y,600*x,3)
            compare(d,600*x*(1-x),3)
    for law in ('constant','seasonal'):
        for h in m10['STEPS']:
            a,b = (mod['euler'](h,law) for mod in (m7,m10))
            for t in m10['TEST']:
                compare(a(t),b(t),12)
    return len(stock),len(pin)


def monthly(page):
    page.goto((course/'07/index.html').as_uri())
    weights = [1,0,.3,2,0,-.1,-1,0,-.2,.5]
    constrained = weights.copy()
    constrained[-1] += .25-m7['network'](0,weights)[0]
    for months, restore in [(1,False),(12,False),(12,True),(1,True)]:
        page.select_option('#units',str(months))
        page.locator('#restore').set_checked(restore)
        table = page.locator('#terms tr').evaluate_all(
            'rows=>rows.map(r=>Array.from(r.cells,c=>c.textContent))')
        if len(table)!=4:
            raise AssertionError(table)
        for (_,loss,start,total),w in zip(table,[weights,constrained,[0]*10,[0]*9+[1]]):
            eq,ic = m7['terms'](w,'constant')
            if not restore:
                eq /= months**2
            compare(loss,eq,6)
            compare(start,ic,6)
            compare(total,eq+ic,6)


def refinements(page):
    grid = [1/2**n for n in range(6)]
    rows = sample(page,'06','logH',grid,"[table('weekRows'),text('annual')]")
    for h,(weekly,annual_text) in zip(grid,rows):
        y = m6['euler'](lambda t,v:log(2)*v*(1-v/100),20,h,round(4/h))
        a,b = (m10['euler'](s,'weekly') for s in (h,h/2))
        for t,(_,value,exact,order) in zip((2,4),weekly):
            stock = 100/(1+4*2**(-t))
            compare(exact,stock,10)
            compare(y[round(t/h)],100*a(t),10)
            compare(value,100*a(t),6)
            compare(order,log2(abs((a(t)-stock/100)/(b(t)-stock/100))),4)
        f = m10['euler'](h,'constant')
        error = lambda t: 600*abs(f(t)-1/(1+3*exp(-t)))
        end,peak = re.findall(r'\d+\.\d+',annual_text)
        compare(end,error(4),6)
        compare(peak,max(map(error,m10['TEST'])),6)


def weekly_networks(page):
    with (course/'10/Laboratorio/runs.csv').open() as source:
        runs = {r['model']:[float(r[f'w{i}']) for i in range(1,8) if r[f'w{i}']]
                for r in csv.DictReader(source) if r['clock']=='weekly'}
    def circuit(t):
        w = runs['circuit']
        a,b,c = (w[i]*t/4+w[i+3] for i in range(3))
        state = m9['ZERO']
        for gate in (m9['ry'](a),m9['phase'](b),m9['ry'](c)):
            state = m9['apply'](gate,state)
        return m9['prob'](state)
    dates = [j/40 for j in range(161)]
    tables = sample(page,'10','week',dates,"[table('weekTable'),text('reserved')]")
    for t,(rows,scope) in zip(dates,tables):
        p = 1/(1+4*2**(-t))
        a0 = 2*asin(sqrt(.2))
        speed = (pi-2*a0)/4
        angle = a0+speed*t
        h = 1e-5
        outputs = [(p,log(2)*p*(1-p)),(sin(angle/2)**2,speed*sin(angle)/2),
                   m7['weekly'](t,runs['pinn']),(circuit(t),(circuit(t+h)-circuit(t-h))/(2*h))]
        if len(rows)!=4 or ('beyond' in scope)!=(t>3):
            raise AssertionError((t,scope))
        for (_,value,gain,error),(y,d) in zip(rows,outputs):
            compare(value,100*y,5)
            compare(gain,100*d,5)
            compare(error,100*(y-p),5)
    return len(tables)


def inverse(page):
    counts = list(range(21,100))
    data = sample(page,'08','week',counts,"[text('weekly'),text('reserved')]")
    for n,(report,check) in zip(counts,data):
        ratio,rate,prediction = re.findall(r'\d+\.\d+',report)
        factor = 4*n/(100-n)
        expected = 100*factor**2/(4+factor**2)
        compare(ratio,factor,5)
        compare(rate,log(factor)/2,6)
        compare(prediction,expected,4)
        compare(re.findall(r'-?\d+\.\d+',check)[0],expected-80,4)
    return len(counts)


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                                     args=['--disable-gpu','--disable-dev-shm-usage'])
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror',lambda e: errors.append(str(e)))
        stock,slopes = annual(page)
        monthly(page)
        refinements(page)
        forecasts = inverse(page)
        weeks = weekly_networks(page)
        if errors:
            raise AssertionError(errors)
        browser.close()
    print(f'{stock} stocks, {slopes} slopes, 16 weight checks, 6 refinements, 3,200 annual interpolations, '
          f'{forecasts} inverse forecasts and {weeks} weekly comparisons passed.')
