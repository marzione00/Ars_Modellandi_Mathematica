"""Independent checks for the spring comparison and the seven paths. Run with Playwright."""
from math import cos, sin, pi, log, exp
from pathlib import Path
import os
import sys
import json
import fitz
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
guide=root/'Corso/Guide'


def close(value,target,d=5):
    x=float(str(value).replace('−','-'))
    if abs(x-target)>.501*10**(-d):raise AssertionError((value,target))


def sample(case,n,m):
    a,b,forcing=[(0,0,1),(1,-1,1),(1,0,1),(1,0,0)][case]
    h=pi/(2*m)
    t=n*pi/2
    # Analytic response at the observation time.
    x=a*cos(2*t)+(b/2+forcing*t/4)*sin(2*t)
    v=(forcing/4-2*a)*sin(2*t)+(b+forcing*t/2)*cos(2*t)
    # Forward Euler in the coordinate x + iv/2, by a discrete convolution.
    z=complex(1,-2*h)
    k=n*m
    driven=sum(z**(k-j-1)*cos(2*j*h) for j in range(k)) if forcing else 0
    approx=z**k*complex(a,b/2)+.5j*h*driven
    energy=2*x*x+.5*v*v
    e0=2*a*a+.5*b*b
    return ((x,approx.real),(v,2*approx.imag),(energy,2*abs(approx)**2)),(h,e0,energy-e0,2*abs(approx)**2-energy)


def check_spring(page):
    page.goto((root/'index.html').as_uri()+'#oscillator')
    page.wait_for_selector('#spring-case')
    import re
    rows=page.evaluate("""()=>{
      const updates=[];
      const set=(id,x)=>{
        const el=document.getElementById(id);
        el.value=x;el.dispatchEvent(new Event('input'));
        if(+el.value!==x)throw Error(id);
      };
      for(let j=0;j<4;j++){
        set('spring-case',j);
        for(let n=0;n<=6;n++){
          set('spring-sample',n);
          for(const m of [16,32,64,128,256]){
            set('spring-steps',m);
            const el=document.getElementById('spring-results');
            updates.push([j,n,m,Array.from(el.querySelectorAll('td'),x=>x.textContent),el.querySelector('p').textContent]);
          }
        }
      }
      return updates;
    }""")
    assert len(rows)==140
    for j,n,m,got,words in rows:
        states,work=sample(j,n,m)
        assert len(got)==9
        for k,(x,y) in enumerate(states):
            for i,z in enumerate([x,y,y-x]):close(got[3*k+i],z)
        values=re.findall(r'[−-]?\d+\.\d+',words)
        assert len(values)==4
        for x,y in zip(values,work):close(x,y)
    page.evaluate("document.querySelectorAll('main details').forEach(t=>t.open=true)")
    for width in [320,390,768,1280]:
        page.set_viewport_size({'width':width,'height':860})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width


def read(name):
    data=(guide/name).read_text(encoding='utf-8')
    return json.loads(data.split(' = ',1)[1].strip().rstrip(';'))


def check_paths(page):
    meetings=read('meetings.js')
    paths=read('paths.js')
    count=0
    with fitz.open(guide/'Teaching_guide.pdf') as guide_pdf,fitz.open(guide/'Course_map.pdf') as mapping:
        for i,path in enumerate(paths):
            name=path['id']
            page.evaluate("s=>{history.replaceState(null,'','#path/'+s);render()}",name)
            for m,p,k,action in path['steps']:
                session=meetings[k-1]
                assert m==session['m']
                assert p in session['more'] or any(p in b[2] for b in session['blocks']),action
                dest=f'Corso/{m:02}/Slide/Modulo_{m:02}/Modulo_{m:02}_en.pdf#page={p}'
                for sheet in (guide_pdf[k],mapping[i]):
                    assert any(x['uri'].endswith(dest) for x in sheet.get_links()),(m,p,k)
                assert page.locator('main a[href="'+dest+'"]').count()>=1,dest
                count+=1
            if name=='transfer':
                for m in ['04','05','06']:
                    assert page.locator(f'main a[href="Corso/{m}/index.html#tanks"]').count()==1
                    assert 'id="tanks"' in (root/f'Corso/{m}/index.html').read_text()
    assert count==28


def path_answers():
    # Net recruitment, age at census, observation outside the original grid.
    for d,net in [(0,0),(40,-3.2)]:
        close(sum(.001*(x-200)*(400-x) for x in (200-d,200+d)),net)
    f=lambda t:600*(exp(-.2*t)-exp(-.6*t))
    peak=log(3)/.4
    close(5-peak,2.253,3)
    close(f(peak),231,0)
    close(f(5),191,0)
    close(5*pi/4*sin(5*pi/2)/4,5*pi/16)
    close(8+3*exp(-12*log(3)/6),8+1/3)
    close(15-6*(1-4*.2)**2,14.76)
    close(323.36-285.22-36,2.14)
    close(600*(2*sin(pi/6)**2+.5)/3,200)


if __name__=='__main__':
    path_answers()
    errors=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                        args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
        page=browser.new_page(offline=True)
        page.set_default_timeout(6000)
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('requestfailed',lambda r: errors.append(r.url))
        check_spring(page)
        check_paths(page)
        browser.close()
    assert not errors,errors
    print('140 spring settings at four initial state and force choices, 28 path steps and seven final calculations passed.')
