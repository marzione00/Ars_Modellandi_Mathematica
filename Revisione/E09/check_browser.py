"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/09'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(15000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E9.03')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E9.03')")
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
    print("Checking repeated measurements, three samples and the stock target")
    assert page.evaluate("""() => {
      byId('trials').value='100';
      for(let i=0;i<=100;i++){
        byId('p').value=i/100;sample();
        const text=byId('variance').textContent;
        if(!text.includes((i*(100-i)).toFixed(4))||
           !text.includes((i*(100-i)/100).toFixed(4)))throw Error(text);
        byId('cx').value=i;byId('cy').value=50;byId('cz').value=50;
        counts();
        if(!byId('estimate').textContent.includes((i===0||i===100)?'On the sphere':'Inside'))throw Error(i);
      }
      for(const [x,y,z,s] of [[0,47,48,'1.0052'],[50,2,64,'1.0000'],[50,50,50,'0.0000']]){
        byId('cx').value=x;byId('cy').value=y;byId('cz').value=z;counts();
        if(!byId('estimate').textContent.includes(s))throw Error(s);
      }
      for(let k=0;k<=600;k++){
        byId('fish').value=k;lake();
        const m=Number(byId('target').textContent.match(/[0-9]+/)[0]);
        if(25*m<k*(600-k)||m<1||(m>1&&25*(m-1)>=k*(600-k)))throw Error(k);
      }
      byId('clear').click();
      for(const c of 'IHSX XDHI'.replace(' ',''))document.querySelector('[data-gate="'+c+'"]').click();
      if(!byId('sequence').textContent.includes('0.000000'))throw Error('Inverse order');
      return document.documentElement.scrollWidth<=320;
    }""")
    page.goto((root/'index.html').as_uri()+'#session/14')
    for route,text in [('session','Compare a repeat'),('workbook','Prepare ket zero afresh'),('lab','Interference with occasional measurements')]:
        page.evaluate("k=>location.hash='#'+k+'/14'",route)
        page.wait_for_function('t=>document.body.innerText.includes(t)',arg=text)
    assert not errors,errors
    browser.close()
    print('56 diagrams, 40 numbered searches, 101 variances, 104 triples, 601 sample sizes and meeting 14 passed.')
