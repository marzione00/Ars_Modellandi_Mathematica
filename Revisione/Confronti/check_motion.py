"""Follow the resonant response, initial motion and numerical energy through M03–M06."""
from cmath import exp
from math import asin, cos, pi, sin, sqrt
from pathlib import Path
import os
import re
import runpy
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
course = root/'Corso'
m3 = runpy.run_path(str(course/'03/Laboratorio/oscillations.py'))
m4 = runpy.run_path(str(course/'04/Laboratorio/systems.py'))
m5 = runpy.run_path(str(course/'05/Laboratorio/laplace.py'))


def compare(values, targets, digits, case):
    if len(values)!=len(targets) or not all(abs(float(x)-y)<=.501*10**(-digits)
                                            for x,y in zip(values,targets)):
        raise AssertionError((case,values,targets))


def from_rest(t, nu=2):
    if nu==2:
        x = t*sin(2*t)/4
        v = (sin(2*t)+2*t*cos(2*t))/4
    else:
        x = (cos(nu*t)-cos(2*t))/(4-nu**2)
        v = (2*sin(2*t)-nu*sin(nu*t))/(4-nu**2)
    return x,v,2*x*x+.5*v*v


def drives(page):
    page.goto((course/'03/index.html').as_uri())
    for i in range(100,301):
        nu = i/100
        values = page.evaluate("""nu => {
            const node=id=>document.getElementById(id);
            const set=(id,x)=>{
                node(id).value=x;
                node(id).dispatchEvent(new Event('input'));
                if (+node(id).value!==x) throw Error(id+' rejected '+x);
            };
            set('nu',nu);
            return Array.from({length:401},(_,j)=>{
                set('periods',j/20);
                return ['x1','v1','e1','x2','v2','e2'].map(id=>Number(node(id).textContent));
            });
        }""",nu)
        for j,row in enumerate(values):
            t = (j/20)*pi
            driven = from_rest(t,nu)
            compare(m3['driven'](t,nu),driven,9,(t,nu))
            compare(row,driven+from_rest(t),3,(t,nu))


def sampled(page):
    page.goto((course/'04/index.html').as_uri()+'#samples')
    for shift in (0,1):
        page.select_option('#shift',str(shift))
        for start in range(17):
            page.locator('#index').fill(str(start))
            rows=page.locator('#record tr').evaluate_all(
                'rows=>rows.map(r=>Array.from(r.cells,c=>Number(c.textContent)))')
            if len(rows)!=5:
                raise AssertionError(rows)
            for n,row in enumerate(rows,start):
                t = (n/2+shift/4)*pi
                x,v,e = m4['response'](t)
                a,b = ((-1)**n*t/4,(-1)**n/4) if shift else (0,(-1)**n*t/2)
                compare((x,v),(a,b),11,(n,shift))
                compare(m4['response'](t),from_rest(t),11,(n,shift))
                compare(row,(n,t/pi,x,v,e),3,(n,shift))


def initial_data(page):
    page.goto((course/'05/index.html').as_uri()+'#spring')
    for x0 in (0,1):
        for j in range(-12,13):
            v0=j/4
            series = page.evaluate("""([position,velocity])=>{
                const node=id=>document.getElementById(id);
                const set=(id,x)=>{
                    node(id).value=x;
                    node(id).dispatchEvent(new Event('input'));
                    if (+node(id).value!==x) throw Error(id+' rejected '+x);
                };
                set('start',position); set('velocity',velocity);
                return Array.from({length:33},(_,i)=>{
                    set('clock',i/8);
                    return ['free','forced','position','speed'].map(id=>Number(node(id).textContent));
                });
            }""",[x0,v0])
            for i,values in enumerate(series):
                t = pi*i/8
                # Rotate x + iv/2 to recover the free motion.
                z = complex(x0,v0/2)*complex(cos(2*t),-sin(2*t))
                x,v = z.real,2*z.imag
                p,q,_ = from_rest(t)
                case = (x0,v0,t)
                compare(m5['spring'](t,x0,v0),(x,p,v,q),11,case)
                compare(values,(x,p,x+p,v+q),4,case)


def numerical_energy(page):
    page.goto((course/'06/index.html').as_uri()+'#spring')
    for h in (.2,.1,.05,.025,.0125):
        page.select_option('#springH',str(h))
        n = round(5/h)
        forward = complex(1,-2*h)**n
        scale = sqrt(1-h*h)
        phase = 2*n*asin(h)
        x = cos(phase)-h*sin(phase)/scale
        v = -2*sin(phase)/scale
        compare((m4['energy_ratio'](5,n),),((1+4*h*h)**n,),10,h)
        rows = page.locator('#springRows tr').evaluate_all(
            'rows=>rows.map(r=>Array.from(r.cells,c=>c.textContent).slice(1)).flat()')
        compare(rows,(cos(10),1,forward.real,abs(forward)**2,x,x*x+v*v/4),5,h)
        compare((v*v+4*x*x-4*h*x*v,),(4,),11,h)
        report = page.locator('#energy').text_content()
        compare(re.findall(r'\d+\.\d+',report),(4,),6,h)


def readings(case,n,m):
    a,b,force = [(0,0,1),(1,-1,1),(1,0,1),(1,0,0)][case]
    h = pi/(2*m)
    sign = (-1)**n
    # z = x + iv/2. Sum the positive and negative frequency contributions separately.
    multiplier = 1-2j*h
    scale = multiplier**(n*m)
    drive = sum((scale-sign)/(multiplier-exp(k*2j*h)) for k in (-1,1))
    z = complex(a,b/2)*scale+1j*h*force*drive/4
    gain = force*n*pi/4
    initial = 2*a*a+b*b/2
    work = gain*(b+gain/2)
    exact = (sign*a, sign*(b+gain),initial+work)
    computed = (z.real,2*z.imag,2*abs(z)**2)
    return [x for e,u in zip(exact,computed) for x in (e,u,u-e)]+[h,initial,work,computed[2]-exact[2]]


def check_portal(page):
    page.goto((root/'index.html').as_uri()+'#oscillator')
    page.locator('#spring-results td').first.wait_for(timeout=5000)
    rows=page.evaluate("""()=>{
        const set=(id,x)=>{
            const el=document.getElementById('spring-'+id);
            el.value=x;
            el.dispatchEvent(new Event('input'));
            if (+el.value!==x) throw Error(id+' rejected '+x);
        };
        const results=document.getElementById('spring-results'), output=[];
        for(let model=0;model<4;model++){
            set('case',model);
            for(let sample=0;sample<=6;sample++){
                set('sample',sample);
                for(const m of [16,32,64,128,256]){
                    set('steps',m);
                    const cells=Array.from(results.querySelectorAll('td'),x=>x.textContent);
                    output.push([model,sample,m,cells.join(' ')+' '+results.querySelector('p').textContent]);
                }
            }
        }
        return output;
    }""")
    for model,n,m,line in rows:
        values=list(map(float,re.findall(r'-?\d+\.\d+',line.replace('−','-'))))
        targets=readings(model,n,m)
        if len(values)!=len(targets) or not all(abs(v-y)<5.01e-6 for v,y in zip(values,targets)):
            raise AssertionError((model,n,m,line,targets))
    return len(rows)


if __name__=='__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                                     args=['--disable-gpu','--disable-dev-shm-usage'])
        page = browser.new_page(offline=True)
        errors = []
        page.on('pageerror',lambda e: errors.append(str(e)))
        drives(page)
        sampled(page)
        initial_data(page)
        numerical_energy(page)
        portal = check_portal(page)
        if errors:
            raise AssertionError(errors)
        browser.close()
    print(f'80,601 drive settings, 170 sampled rows, 1,650 initial-state trials, 5 energy checks and {portal} portal settings passed.')
