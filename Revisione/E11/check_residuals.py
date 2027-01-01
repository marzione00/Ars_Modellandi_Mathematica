"""Trace value and rate errors from M02 to the annual lake and the portal."""
from math import exp, sin, cos, pi
from pathlib import Path
import os
import re
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]


def close(got,want,d):
    if abs(float(got)-want)>.501*10**(-d):raise AssertionError((got,want,d))


def values(s):
    return re.findall(r'-?\d+\.\d+',s.replace('−','-'))


def reference(t,mode):
    u=1/(1+3*exp(-t))
    du=u*(1-u)
    if mode=='zero':v,dv=0,0
    elif mode=='one':v,dv=1,0
    elif mode=='exact':v,dv=u,du
    elif mode=='sine':v,dv=u+.032*sin(pi*t),du+.032*pi*cos(pi*t)
    else:
        w=pi if mode=='square' else 10*pi
        v,dv=u+.02*sin(w*t)**2,du+.04*w*sin(w*t)*cos(w*t)
    return 600*(v-u),dv-v*(1-v),dv-du,v*(1-v)-du


def annual(page):
    page.goto((root/'Corso/06/index.html').as_uri())
    for name in ('zero','one','exact','sine','square'):
        page.select_option('#wave',name)
        tests=page.locator('#trialRows tr').evaluate_all('rows=>rows.map(r=>Array.from(r.cells,x=>x.textContent))')
        assert len(tests)==3
        for n,(_,error,mean) in zip((5,20,400),tests):
            stock,residual,*_=zip(*(reference(i if n==5 else 4*(i+.5)/n,name) for i in range(n)))
            mse=sum(x*x for x in residual)/n
            close(error,max(map(abs,stock)),4)
            close(mean,mse,8)
            if n==20:
                initial,total=values(page.inner_text('#initial'))
                discrepancy=(reference(0,name)[0]/600)**2
                close(initial,discrepancy,5)
                close(total,discrepancy+mse,8)


def compare(page,portal):
    page.goto((root/'index.html').as_uri()+'#network' if portal else (root/'Corso/07/index.html').as_uri())
    slider=page.locator('#probe')
    rows=slider.evaluate("""(el,portal)=>{
      const read=id=>document.getElementById(id).textContent;
      const records=[];
      for(let j=0;j<=200*(+el.max);j++){
        el.value=j/200;el.dispatchEvent(new Event('input'));
        if(+el.value!==j/200)throw Error('rejected time '+j);
        records.push(portal?[read('probe-out'),read('probe-rates')]:[read('seen'),read('slopeGap')]);
      }
      return records;
    }""",portal)
    assert len(rows)==(801 if portal else 41)
    counts={}
    for i,(first,last) in enumerate(rows):
        name='Initial date' if i==0 else 'Training date' if i in range(20,800,40) else 'Reserved date' if i in range(1,800,2) else 'Additional probe'
        assert (last if portal else first).startswith(name),(i,name)
        counts[name]=counts.get(name,0)+1
        targets=reference(i/200,'fast')
        observed=values(first)+values(last)
        assert len(observed)==4
        for x,y,d in zip(observed,targets,(2,5,5,5) if portal else (4,6,6,6)):close(x,y,d)
    if portal:assert list(sorted(counts.values()))==[1,20,380,400]
    return len(rows)


def picard():
    # Integrate R(s) exp(t-s) by Simpson's rule, with R(s) = -s³/6.
    for t in (.05,.5,1,2):
        n=2000
        h=t/n
        integral=sum((1 if j in (0,n) else 4 if j%2 else 2)*(-(j*h)**3/6)*exp(t-j*h)
                     for j in range(n+1))*h/3
        close(integral,1+t+t*t/2+t**3/6-exp(t),11)


if __name__=='__main__':
    picard()
    errors=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                                   args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
        page=browser.new_page(offline=True,viewport={'width':320,'height':800})
        page.set_default_timeout(6000)
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('requestfailed',lambda r: errors.append(r.url))
        annual(page)
        short=compare(page,False)
        full=compare(page,True)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors,errors
        browser.close()
    print(f'4 integrated defects, 15 M06 grid rows, {short} M07 probes and {full} portal probes passed.')
