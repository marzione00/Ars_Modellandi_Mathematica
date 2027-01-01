"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/07'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(15000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E7.03')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E7.03')")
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
    scores=page.evaluate("""() => {
      const out=[];
      for (const weight of [0,1,10]) for(const omit of [0,1,2,3]){
        byId('lambda').value=weight;byId('omit').value=omit;terms();
        const errs=[282,432,518].map((n,i)=>{
          const s=(i+1)/2-1;
          return (.5+.5*Math.tanh(s)-.1*Math.tanh(2*s)-n/600)**2;
        }).filter((_,i)=>i+1!==omit);
        const score=errs.reduce((sum,z)=>sum+z,0)/errs.length;
        const text=byId('decomposition').textContent;
        const base=Number(text.split('J₀ = ')[1].split(' ')[0].slice(0,-1));
        const total=Number(text.split('J = ')[1].slice(0,-1));
        if(!text.includes(score.toFixed(8)) || Math.abs(base-.00738646)>1e-8 ||
           !Number.isFinite(total+base) || Math.abs(total-base-weight*score)>1.1e-8)throw Error(text);
        if (document.documentElement.scrollWidth>320)throw Error('overflow');
        out.push(total);
      }
      return out;
    }""")
    assert len(scores)==12 and len(set(scores[:4]))==1
    assert page.evaluate('''() => {
      for(let j=0;j<=40;j++){
        const t=j/200;
        byId('probe').value=t;probe();
        const u=1/(1+3*Math.exp(-t)),w=.02*Math.sin(10*Math.PI*t)**2;
        const v=.2*Math.PI*Math.sin(20*Math.PI*t),k=w*(1-2*u-w);
        const info=byId('slopeGap').textContent,res=byId('seen').textContent;
        const numbers=s=>s.match(/-?[0-9]+[.][0-9]+/g).map(Number);
        const [slope,change]=numbers(info),[fish,r]=numbers(res);
        if(![fish,r,slope,change].every(Number.isFinite) || Math.abs(fish-600*w)>.0000501 ||
           Math.max(Math.abs(slope-v),Math.abs(change-k),Math.abs(r-v+k))>5.01e-7 ||
           document.documentElement.scrollWidth>320) throw Error(t+info+res);
      }
      return true;
    }''')
    page.goto((root/'index.html').as_uri()+'#session/12')
    page.wait_for_function("document.body.innerText.includes('Keep the initial penalty separate')")
    for name in ['workbook','lab']:
        page.evaluate("k=>location.hash='#'+k+'/12'",name)
        phrase='0.045' if name=='workbook' else 'When a finer grid still misses the error'
        page.wait_for_function('t=>document.body.innerText.includes(t)',arg=phrase)
    assert not errors,errors
    browser.close()
    print('56 diagrams, 16 delayed answers, 12 scores and 41 slope checks at 320 px and all three meeting 12 routes passed.')
