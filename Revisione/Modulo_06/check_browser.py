"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/06'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(15000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E6.03')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E6.03')")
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
    for width in (320,390,768,1280):
      page.set_viewport_size({'width':width,'height':820})
      board=page.evaluate("""async () => {
      let n=0;
      for(const t of topics){
        history.replaceState(null,'',route(t));show(false);
        const fig=byId('figure'),details=byId('reveal');
        await Promise.race([fig.decode(),new Promise((_,no)=>setTimeout(()=>no(Error(t.id)),2000))]);
        if(fig.naturalWidth!==184 || fig.naturalHeight!==151 || details.open ||
           fig.parentElement.hidden!==(t.group===6))throw Error(t.id);
        details.open=true; problemFigure();
        if(!fig.offsetWidth || document.documentElement.scrollWidth>innerWidth)throw Error(t.id+' overflow');
        if(t.group===6)n++;
      }
      return n;
    }""")
      assert board==16
    page.set_viewport_size({'width':320,'height':820})
    page.locator('#secondLake > summary').click()
    page.locator('#secondLake details > summary').click()
    assert page.locator('#secondRows tr').all_text_contents()==['0.5649.53125+1.02486','1.5242.50000-6.00639']
    page.locator('#boundary > summary').click()
    pairs=page.evaluate('''() => {
      for(let j=80;j<=120;j++){
        const s=byId('startFraction'), d=j/100-1;
        s.value=j/100;
        s.dispatchEvent(new Event('input'));
        const value=(i,k)=>Number(byId('returnRows').rows[i].cells[k+1].textContent);
        const exact=[[1+d,1-d,1+d],[1+d,1-d-2*d*d,1+d-8*d**3*(1+d)]];
        for(let i=0;i<2;i++)for(let k=0;k<3;k++){
          if(Math.abs(value(i,k)-exact[i][k])>5.001e-6)throw Error([i,j,k]);
        }
        if(document.documentElement.scrollWidth>innerWidth)throw Error('return rows overflow');
      }
      return 41;
    }''')
    print("Checking the seven experiments")
    counts=page.evaluate("""() => {
      const num=(id,row,col)=>Number(byId(id+'Rows').rows[row].cells[col].textContent);
      const eq=(x,y,n)=>{if(!(Math.abs(x-y)<=.5001*10**(-n)))throw Error([x,y,n])};
      const check=()=>{if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow')};
      const vals=id=>Array.from(byId(id).options,o=>o.value);
      const count=[0,0,0,0,0,0,0];
      for(const h of [1,4,5,6]){
        clocks(h);
        let y=100;
        for(let i=1;i<=2;i++){
          y+=h*(120-.4*y);
          const err=y-lake(i*h);
          eq(num('lake',i,3),err,2);
          if(i===2 && !byId('budget').textContent.includes(err.toFixed(4)))throw Error('error split');
        }
        check();count[0]++;
      }
      for(const d of vals('refStep')){
        byId('refStep').value=d;refinement();
        for(let i=0;i<5;i++){
          eq(num('ref',i,1)-lake(4),num('ref',i,2),4);
          eq(Math.abs(num('ref',i,2)),num('ref',i,3),5);
        }
        check();count[1]++;
      }
      for(let j=0;j<=24;j++){
        byId('tankH').value=j/2;tanks();
        eq(num('mass',1,3),10,4);eq(num('mass',2,3),10-.06*(j/2)**2,4);
        check();count[2]++;
      }
      for(const h of vals('springH')){
        byId('springH').value=h;spring();
        eq(num('spring',1,2),(1+4*h*h)**(5/h),5);
        if(!byId('energy').textContent.includes('4.000000'))throw Error('Q');
        check();count[3]++;
      }
      for(const tau of vals('tau'))for(const m of vals('resolution')){
        byId('tau').value=tau;byId('resolution').value=m;delayed();
        for(let j=0;j<2;j++){
          const n=m*(j+1), samples=[.9];
          for(let k=0;k<36*n;k++)samples.push(samples[k]*(1+.6/n*(1-(samples[k-tau*n]??.9))));
          eq(num('delay',j,3),samples.at(-1),6);
        }
        check();count[4]++;
      }
      for(const h of vals('logH')){
        byId('logH').value=h;logistic();
        for(let j=0;j<2;j++){
          let x=.2;
          for(let i=0;i<2*(j+1)/h;i++)x+=h*Math.log(2)*x*(1-x);
          eq(num('week',j,1),100*x,6);
        }
        check();count[5]++;
      }
      for(const w of vals('wave')){
        byId('wave').value=w;trial();
        eq(num('trial',2,2),({sine:.00502189,square:.00196761})[w]||0,8);
        if(w==='square')eq(num('trial',0,2),0,8);
        check();count[6]++;
      }
      return count;
    }""")
    for anchor in ('boundary','secondLake'):
        page.evaluate('(id)=>{byId(id).open=false}',anchor)
        page.goto((unit/'index.html').as_uri()+'#'+anchor)
        page.wait_for_function("(id)=>byId(id).open",arg=anchor)
        assert page.locator('#'+anchor+' > p').first.is_visible()
    assert not errors,errors
    print('56 topics at four widths, 16 delayed diagrams, 41 paired returns, experiment cases', counts)
    browser.close()
