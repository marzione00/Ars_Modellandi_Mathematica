"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/10'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(15000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E10.02')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E10.02')")
    assert not page.is_visible('#figure')
    page.click('#reveal summary')
    page.wait_for_selector('#figure',state="visible")
    for n in range(1,41):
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
    page.fill('#search','The two phases have opposite sines')
    assert page.evaluate('list().length===0')
    page.fill('#search','')
    assert page.evaluate("""() => {
      function set(id,v){
        const el=byId(id);el.value=v;el.dispatchEvent(new Event('input'));
      }
      for(let n=0;n<=600;n++){
        set('stock',n);
        const angle=Number(byId('encoded').textContent.split('rotation ')[1].split('°')[0]);
        if(Math.abs(600*Math.sin(angle*Math.PI/360)**2-n)>.027)throw Error(n);
      }
      for(let j=0;j<=160;j++){
        set('week',j/40);
        let t=j/40, odds=2**t/4;
        const stock=100*odds/(1+odds);
        const row=byId('weekTable').rows[0];
        if(Math.abs(Number(row.cells[1].textContent)-stock)>5.01e-6)throw Error(t);
        if(byId('reserved').textContent.includes('beyond')!==(j>120))throw Error('forecast '+j);
      }
      return document.documentElement.scrollWidth<=320;
    }""")
    page.goto((root/'index.html').as_uri()+'#session/15')
    for route,text in [('session','Rank five annual runs'),('workbook','The target is 450 fish'),('lab','A census between scheduled counts')]:
        page.evaluate("k=>location.hash='#'+k+'/15'",route)
        page.wait_for_function('t=>document.body.innerText.includes(t)',arg=text)
    assert not errors,errors
    browser.close()
    print('56 diagrams, 40 numbered searches, 601 stocks, 161 weekly dates and meeting 15 passed.')
