"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/05'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(6000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E5.13')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E5.13')")
    assert not page.is_visible('#figure')
    page.click('#reveal summary')
    page.wait_for_selector('#figure',state="visible")
    for n in (1,3,10,17,25,40):
        page.fill('#search',f'Exercise {n}')
        assert page.evaluate('(n)=>list().length>0 && list().every(t=>t.exercise===n)',n)
    page.fill('#search','disjoint-unmatched-phrase')
    assert page.evaluate('list().length===0')
    page.fill('#search','')
    print("Opening the study questions")
    board=page.evaluate("""async () => {
      let n=0;
      for(const t of topics){
        history.replaceState(null,'',route(t));show(false);
        const fig=byId('figure'),details=byId('reveal');
        await Promise.race([fig.decode(),new Promise((_,no)=>setTimeout(()=>no(Error(t.id)),2000))]);
        if(fig.naturalWidth!==184 || fig.naturalHeight!==151 || details.open ||
           fig.parentElement.hidden!==(t.group===6))throw Error(t.id);
        details.open=true; problemFigure();
        if(!fig.offsetWidth || document.documentElement.scrollWidth>320)throw Error(t.id+' overflow');
        if(t.group===6)n++;
      }
      return n;
    }""")
    assert board==16
    print("Comparing the laboratory formulas")
    cases=page.evaluate("""() => {
      const current=id=>Number(byId(id).textContent.replaceAll(',',''));
      const compare=(id,y)=>{if(!(Math.abs(current(id)-y)<=.0050001))throw Error([id,current(id),y])};
      const close=(x,y)=>{if(!(Math.abs(x-y)<1e-8))throw Error([x,y])};
      let counts=[0,0,0,0,0];
      for(const volume of [100,200])for(let q=0;q<=25;q++){
        byId('volume').value=volume;byId('pump').value=q;
        for(let i=0;i<=600;i++){
          const t=i/10;byId('minutes').value=t;tanks();
          const transferred=(8/100-2/volume)*(-Math.expm1(-q*t*(.01+1/volume)))/(.01+1/volume);
          compare('xa',8-transferred);compare('xb',2+transferred);
          compare('va',q*((2+transferred)/volume-(8-transferred)/100));
          counts[0]++;
        }
      }
      for(const b of document.querySelectorAll('[data-trial]')){
        b.click();
        const [x0,v0]=b.dataset.trial.split(',').map(Number);
        for(let i=0;i<=32;i++){
          byId('clock').value=i/8;response();
          const t=Math.PI*i/8, s=Math.sin(2*t),c=Math.cos(2*t);
          compare('position',x0*c+(v0/2+t/4)*s);
          compare('speed',(v0+t/2)*c+(.25-2*x0)*s);
          counts[1]++;
        }
      }
      for(let j=190;j<=300;j++){
        const w=j/100,a=w-2;
        byId('weight').value=w;
        for(const t of [0,10,46.1,60]){
          byId('windowEnd').value=t;recordWindow();
          compare('finite',a===0?t:(1-Math.exp(-a*t))/a);
          if(a>0)compare('limit',1/a);
          else if(byId('limit').textContent!=='Diverges')throw Error('limit');
          counts[2]++;
        }
      }
      for(let j=-500;j<=1000;j++){
        const d=j/1000;byId('gap').value=d;
        for(const t of [0,1,6]){
          byId('elapsed').value=t;rates();
          compare('actual',d?(Math.exp(-t)-Math.exp(-(1+d)*t))/d:t*Math.exp(-t));
          compare('peak',d?Math.log(1+d)/d:1);
          counts[3]++;
        }
      }
      for(const T of [0,1,2,3,3.5,3.51,4,10]){
        byId('census').value=T;survey();
        for(const m of [0,.095,.1,.2,.3]){
          byId('loss').value=m;
          for(const d of [0,T/2,T]){
            byId('delay').value=d;survey();
            const r=Number(byId('delay').value),v=T-r;
            const h=u=>Math.exp(-.2*u)-Math.exp(-.6*u);
            const G=u=>5*(1-Math.exp(-.2*u))-(1-Math.exp(-.6*u))/.6;
            compare('batch',600*h(T));compare('stream',300*(G(T)-G(Math.max(0,T-2))));
            compare('later',600*Math.exp(-m*r)*h(v));
            compare('after',600*Math.exp(-m*r)*G(v));
            if(T===4&&!byId('threshold').textContent.includes('0.09881'))throw Error('threshold');
            if(T===0&&byId('bestnote').textContent.includes('NaN'))throw Error('origin');
            counts[4]++;
          }
        }
      }
      return counts;
    }""")
    assert cases==[31252,99,444,4503,120],cases
    assert not errors,errors
    browser.close()
    print('80 topics, 16 hidden solutions. Tanks, springs, records, rate pairs and censuses passed',cases)
