"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/03'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(6000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E3.06')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E3.06')")
    assert not page.is_visible('#figure')
    page.click('#reveal summary')
    page.wait_for_selector('#figure',state="visible")
    for n in (1,21,28,36):
        page.fill('#search',f'Exercise {n}')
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
            await new Promise(resolve=>{details.addEventListener('toggle',resolve,{once:true});details.open=true;});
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
      let lakes=0,drives=0;
      // Use the time from depletion and the reciprocal logistic solution.
      for(let n=0;n<=600;n++){
        const end=n>=200?Infinity:5*Math.log((400-n)/(400-2*n));
        const count=t=>{
          if(t>=end)return 0;
          if(n<200){let z=Math.exp(.2*(t-end));return 400*(1-z)/(2-z)}
          return n===200?200:200+200/(1+(400-n)/(n-200)*Math.exp(-.2*t));
        };
        byId('stock').value=n;
        for(let i=0;i<=300;i++){
          let t=i/10;
          const y=count(t),p=n?280/(1+(280/n-1)*Math.exp(-.28*t)):0;
          const model=survey(n,t);
          close(model[0],y);close(model[1],p);lakes++;
          if(i%75===0 && (n%50===0||Math.abs(n-200)<2)){
            byId('years').value=t;lake();
            compare('remaining',y);compare('altCount',p);
            compare('altCatch',.32*p);compare('quotaCatch',y>0?80:0);
          }
        }
      }
      for(let j=100;j<=300;j++){
        const u=j/100;
        for(let k=0;k<=400;k++){
          let t=k*Math.PI/20;
          const [x,v,e]=driven(t,u);
          const X=u===2?t*Math.sin(2*t)/4:(Math.cos(u*t)-Math.cos(2*t))/(4-u*u);
          const V=u===2?Math.sin(2*t)/4+t*Math.cos(2*t)/2:(2*Math.sin(2*t)-u*Math.sin(u*t))/(4-u*u);
          close(x,X);close(v,V);close(e,.5*V*V+2*X*X);drives++;
        }
      }
      for(let k=1;k<=50;k++){
        const g=k/20;
        byId('gamma').value=g;response();
        compare('peak',g>=Math.SQRT2?0:Math.sqrt(4-2*g*g));
        compare('gain',g>=Math.SQRT2?.25:1/(2*g*Math.sqrt(4-g*g)));
        if(g<2) compare('free',Math.sqrt(4-g*g));
        else if(byId('free').textContent!=='No cycles')throw Error('damping');
      }
      const z=Math.E/3,fix=100*(2+4*z)/(1+z),pr=280/(1+.12*Math.exp(-1.4));
      for(let n=250;n<=315;n++)for(let b=0;b<=30;b++){
        const [f,p]=assessSurvey(n,b);
        if(f!==(fix>=n-b&&fix<=n+b)||p!==(pr>=n-b&&pr<=n+b))throw Error([n,b]);
      }
      for(let i=0;i<=100;i++){
        const k=i/100,[t,m,a,e]=seedPeak(k);
        if(!k){
          if(t!==Infinity||m!==750||a!==0||e!==0)throw Error('limit');
        }else{
          const T=k===.4?2.5:Math.log(k/.4)/(k-.4);
          close(t,T);close(m,300*Math.exp(-.4*T)/k);close(a,e);close(e,k*m);
        }
      }
      return [lakes,drives];
    }""")
    print("Checking the worksheet controls")
    assert cases==[601*301,201*401]
    for button,x,v in [('half','0.000','-0.785'),('shift','-0.589','-0.250'),('beat','0.000','15.708')]:
        page.click('#'+button)
        assert page.inner_text('#x2')==x and page.inner_text('#v2')==v,button
    page.click('#later')
    assert page.inner_text('#x2')=='8.050'
    for b,label in [('sample','Only the proportional'),('narrow','Only the fixed-quota'),('wide','Both forecasts')]:
        page.click('#'+b)
        assert page.inner_text('#fit').startswith(label)
    page.eval_on_selector('#tolerance',"(e)=>{e.value=10;e.dispatchEvent(new Event('input'))}")
    assert page.inner_text('#fit').startswith('Neither')
    for k,t,n in [('0','No peak','Limit 750'),('0.4','2.50','275.91'),('0.6','2.03','222.22')]:
        page.click(f'[data-rate="{k}"]')
        assert page.inner_text('#peakTime')==t and page.inner_text('#seedCount')==n
        assert page.inner_text('#arrivals')==page.inner_text('#exits')
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    browser.close()
    print('76 topics and 16 hidden solutions at four widths, 2046 survey bands, 101 exit rates, 180901 lake cases, 80601 oscillator cases, 50 damping values and W06 passed.')
