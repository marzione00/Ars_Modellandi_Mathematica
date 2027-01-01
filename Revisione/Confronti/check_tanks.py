"""Independent check of the dye balances and the pump inference in M04–M06."""
from math import exp, log
from pathlib import Path
import os
import re
import runpy
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
course = root/'Corso'
models = runpy.run_path(str(course/'04/Laboratorio/systems.py'))


def close(got, target, places, case):
    if not abs(float(got)-target) <= .501*10**(-places):
        raise AssertionError((case, got, target, places))


def exchange(page, module):
    """Use concentration difference as the state. Check every reachable reading."""
    page.goto((course/module/'index.html').as_uri()+'#tanks')
    count = 0
    for volume in (100,200):
        page.select_option('#volume',str(volume))
        for pump in range(31 if module=='04' else 26):
            data = page.evaluate("""q => {
                const node=id=>document.getElementById(id);
                const set=(id,x)=>{
                    node(id).value=x;
                    node(id).dispatchEvent(new Event('input'));
                    if (+node(id).value!==x) throw Error(id+' rejected '+x);
                };
                set('pump',q);
                const series=[];
                for(let i=0;i<=600;i++){
                    set('minutes',i/10);
                    series.push(['xa','xb','ca','cb','va','vb'].map(id=>Number(node(id).textContent)));
                }
                return [node('tanknote').textContent, series];
            }""",pump)
            note,series=data
            k=pump*(1/100+1/volume)
            if k:
                equilibrium,half = re.findall(r'\d+\.\d+',note)
                close(equilibrium,1000/(100+volume),3,note)
                close(half,log(2)/k,3,note)
            elif 'off' not in note:
                raise AssertionError(note)
            if len(series)!=601:
                raise AssertionError(len(series))
            for j,values in enumerate(series):
                t=j/10
                gap=(8/100-2/volume)*exp(-k*t)
                cb=(10-100*gap)/(100+volume)
                ca=cb+gap
                flow=pump*gap
                case=(module,volume,pump,t)
                expected=(100*ca,volume*cb,ca,cb,-flow,flow)
                for x,y,n in zip(values,expected,(4,4,5,5,4,4)):
                    close(x,y,n,case)
                masses = models['tanks'](t,pump/100,pump/volume)
                for x,y in zip(masses,expected[:2]):
                    close(x,y,11,case)
                count+=1
    return count


def balance(page):
    page.goto((course/'06/index.html').as_uri()+'#tanks')
    for j in range(25):
        step=j/2
        page.locator('#tankH').fill(format(step,'g'))
        rows=page.locator('#massRows tr').evaluate_all(
            'rows=>rows.map(r=>Array.from(r.cells,c=>Number(c.textContent)).slice(1))')
        exact=models['tanks'](step)
        simultaneous=(8-.6*step,2+.6*step)
        overwritten=(simultaneous[0],simultaneous[1]-.06*step**2)
        if len(rows)!=3:
            raise AssertionError(rows)
        for row,expected in zip(rows,(exact,simultaneous,overwritten)):
            for x,y in zip(row,(*expected,sum(expected))):
                close(x,y,4,(step,row))
        note=page.locator('#massNote').text_content()
        lost,factor=re.findall(r'-?\d+\.\d+',note)
        close(lost,.06*step**2,4,note)
        close(factor,1-.2*step,2,note)


def infer(page):
    for volume in (100,200):
        page.select_option('#commonVolume',str(volume))
        for j in range(2,25):
            half=j/2
            page.locator('#halfLife').fill(format(half,"g"))
            report=page.locator('#inferred').text_content()
            rate,flow=re.findall(r'\d+\.\d+',report)
            k=log(2)/(2*half)
            close(rate,k,5,report)
            close(flow,k*volume,4,report)
            close(models['pump_from_half_life'](half,volume),k*volume,11,report)
            a,b=models['tanks'](half,k,k)
            close(a-b,3,11,report)


if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                                    args=['--disable-gpu','--disable-dev-shm-usage'])
        page=browser.new_page(offline=True)
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        m4=exchange(page,'04')
        infer(page)
        m5=exchange(page,'05')
        balance(page)
        if errors:
            raise AssertionError(errors)
        browser.close()
    print(f'M04 {m4:,} and M05 {m5:,} tank readings, 46 inverse calculations and 25 M06 updates passed.')
