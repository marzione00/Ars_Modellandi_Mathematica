"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/04'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(6000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E4.06')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E4.06')")
    assert not page.is_visible('#figure')
    page.click('#reveal summary')
    page.wait_for_selector('#figure',state="visible")
    for n in (1,3,8,17,32,40):
        page.fill('#search',f'Exercise {n}')
        assert page.evaluate('(n)=>list().length>0 && list().every(t=>t.exercise===n)',n)
        page.fill('#search',f'E{n}')
        assert page.evaluate('(n)=>list().length>0 && list().every(t=>t.exercise===n)',n)
    page.fill('#search','disjoint-unmatched-phrase')
    assert page.evaluate('list().length===0')
    page.fill('#search','')
    print("Opening the study questions")
    for width in (320,360,768,1280):
        page.set_viewport_size(dict(width=width,height=820))
        board=page.evaluate("""async () => {
          let n=0;
          for(const t of topics){
            history.replaceState(null,'',route(t));show(false);
            const fig=byId('figure'),details=byId('reveal');
            await Promise.race([fig.decode(),new Promise((_,no)=>setTimeout(()=>no(Error(t.id)),2000))]);
            if(fig.naturalWidth!==184 || fig.naturalHeight!==151 || details.open ||
               fig.parentElement.hidden!==(t.group===6))throw Error(t.id);
            await new Promise((ok,fail)=>{
              const timer=setTimeout(()=>fail(Error(t.id+' toggle')),3000);
              details.addEventListener('toggle',()=>{clearTimeout(timer);ok()},{once:true});
              details.open=true;
            });
            if(!fig.offsetWidth || document.documentElement.scrollWidth>innerWidth)throw Error(t.id+' overflow');
            if(t.group===6)n++;
          }
          return n;
        }""")
        assert board==16
    page.set_viewport_size(dict(width=320,height=820))
    print("Comparing the laboratory formulas")
    cases=page.evaluate("""() => {
      const current=id=>Number(byId(id).textContent.replaceAll(',',''));
      const compare=(id,y)=>{if(!(Math.abs(current(id)-y)<=.0050001))throw Error([id,current(id),y])};
      const close=(x,y)=>{if(!(Math.abs(x-y)<1e-8))throw Error([x,y])};
      let counts=[0,0,0,0,0];
      for(const volume of [100,200])for(let q=0;q<=30;q++){
        byId('volume').value=volume;byId('pump').value=q;
        for(let i=0;i<=600;i++){
          const t=i/10;byId('minutes').value=t;tanks();
          const transferred=(8/100-2/volume)*(-Math.expm1(-q*t*(.01+1/volume)))/(.01+1/volume);
          compare('xa',8-transferred);compare('xb',2+transferred);
          compare('va',q*((2+transferred)/volume-(8-transferred)/100));
          counts[0]++;
        }
      }
      for(let k=0;k<2;k++)for(let n=0;n<=16;n++){
        byId('index').value=n;byId('shift').value=k;sensor();
        for(const row of byId('record').rows){
          const [i,t0,x,v,e]=Array.from(row.cells,c=>+c.textContent);
          const t=(i/2+k/4)*Math.PI;
          const a=k?(-1)**i*t/4:0, b=(-1)**i*(k?.25:t/2);
          if(Math.max(Math.abs(x-a),Math.abs(v-b),Math.abs(e-b*b/2-2*a*a))>.000501)throw Error('sample');
          counts[1]++;
        }
      }
      for(const m of [0,.2,.4]){
        byId('move').value=m;
        let stop=null;
        for(let j=0;j<=250;j++){
          byId('years').value=j/10;lakes();
          const a=current('fishA'),b=current('fishB'),t=current('stop');
          const d=50*Math.exp((.2-2*m)*t);
          if(t<j/10){
            if(stop===null)stop=t;
            close(stop,t);compare('fishA',0);
          }
          if(Math.abs(current('linearA')-(200-d))>.021)throw Error('clock');
          close(current('linearA')+current('linearB'),400);
          if(Math.abs(current('sumFish')-a-b)>.011 || a<0 || b<0)throw Error('stocks');
          if(Math.abs(current('meanLoss')-.001*((b-a)/2)**2)>.003)throw Error('loss');
          if(j===100 && m===.2){compare('fishA',155.435);compare('sumFish',328.532482)}
          counts[2]++;
        }
      }
      for(const h of ['0','.2'])for(let i=1;i<=40;i++){
        byId('harvest').value=h;byId('length').value=i/4;fisheries();
        compare('ry',1-Number(h));compare('rx',1);
        compare('rt',h==='0'?6.301712:7.076493);
        if(!byId('means').textContent.includes(byId('lx').textContent) ||
           !byId('means').textContent.includes(byId('ly').textContent))throw Error('endpoints');
        counts[3]++;
      }
      for(let i=0;i<=99;i++){
        byId('sus').value=i/100;peak();
        compare('sp',Math.min(.5,i/100));
        compare('ip',i<=50?.01:.01+i/100-.5-.5*Math.log(i/50));
        compare('rp',1-current('ip')-current('sp'));
        counts[4]++;
      }
      for(const volume of [100,200])for(let n=2;n<=24;n++){
        const H=n/2;
        byId('commonVolume').value=volume;byId('halfLife').value=H;inferFlow();
        const flow=Number(byId('inferred').textContent.split(' L/min')[0].split(' ').pop());
        if(Math.abs(Math.exp(-2*flow*H/volume)-.5)>.00001)throw Error('half-life');
      }
      for(let j=0;j<=40;j++){
        const t=j/10;
        byId('earlyYear').value=t;compareLakes();
        const r=Math.exp(.2*t);
        const shut=400+200*(r/(r+3)-r/(5-r));
        compare('shut',shut);compare('shortGain',2*t*t);
        if(Math.abs(current('openTotal')-current('shut')-current('netGain'))>.0011)throw Error('gain');
        if(j===10)compare('openTotal',395.397519);
      }
      return counts;
    }""")
    assert cases==[37262,170,753,80,100],cases
    for q,x in [(5,'6.8196'),(10,'6.1036'),(30,'5.1494')]:
        page.click(f'[data-pump="{q}"]')
        assert page.inner_text('#xa')==x
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    browser.close()
    print('81 topics at four widths, 16 hidden solutions, 46 flow fits, 41 lake comparisons. Tanks, sampled states, lakes, surveys and maxima passed',cases)
