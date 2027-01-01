"""Follow the course as a student with only the staged files, starting at the calendar."""
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
dates = ['8 Feb','9 Feb','15 Feb','16 Feb','22 Feb','23 Feb','1 Mar','2 Mar',
         '8 Mar','9 Mar','15 Mar','16 Mar','22 Mar','23 Mar','30 Mar']
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
    errors = []
    page = browser.new_page(offline=True, viewport=dict(width=375,height=820))
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('requestfailed', lambda r: errors.append(r.url))
    page.goto((root/'index.html').as_uri()+'#calendar')
    page.evaluate('document.fonts.ready')
    results = page.evaluate("""async dates=>{
      const rows=[];
      let i=0;
      const check=(v,m)=>{if(!v)throw Error(i+' '+m)};
      const content=()=>document.querySelector('main');
      const anchor=url=>Array.from(content().querySelectorAll('a[href]')).find(a=>a.getAttribute('href')===url);
      const follow=async url=>{
        const a=anchor(url);
        check(a,'missing '+url);
        const done=new Promise(resolve=>window.addEventListener('hashchange',resolve,{once:true}));
        a.click();await done;
        check(location.hash===url,'wrong destination '+url);
        check(document.documentElement.scrollWidth<=innerWidth+1,'width '+url);
      };
      const pdf=ending=>check(Array.from(content().querySelectorAll('a')).some(a=>a.href.endsWith(ending)),ending);
      await follow('#session/1');
      for(i=1;i<=15;i++){
        const s=AMM_MEETINGS[i-1],w=AMM_WORKBOOK[i-1],m=edition[s.m-1],n=String(s.m).padStart(2,'0');
        check(s.date===dates[i-1]&&w.meeting===i&&s.m===(i<=10?Math.ceil(i/2):i-5),'calendar');
        const minutes=s.blocks.reduce((v,r)=>v+r[0],0);
        const short=[1,3,5,7,9,11,13].includes(i);
        const room=short?'G.052':'SA.115 Paolo VI';
        const kind=i>11?'Demonstration':i%2?'Lecture':'Problem class';
        check(minutes===(short?120:180),'minutes');
        const text=content().textContent;
        for(const t of [s.title,s.date,s.question,s.check,s.answer,s.bridge,room,kind])check(text.includes(t),t);
        pdf('Teaching_guide.pdf#page='+(i+1));
        let exercises=0,slides=0;
        for(const [,task,pages,ex] of s.blocks){
          check(text.includes(task),task);
          const topic=m.slides[pages[0]-1][1];
          check(anchor(m.root+'index.html#lezione/'+topic),topic);
          pdf('Modulo_'+n+'_notes_en.pdf#page='+pages[0]);
          for(const k of pages){pdf(m.pdf+'#page='+k);slides++}
          for(const x of ex){
            exercises++;
            for(const type of ['Practice','Solutions'])pdf('AMM_'+n+'_'+type+'.pdf#page='+(3+Math.floor((x-1)/2)));
          }
        }
        for(const p of s.more)pdf(m.pdf+'#page='+p);
        await follow('#workbook/'+i);
        check(content().textContent.includes(w.given)&&content().textContent.includes(w.check),'sheet');
        check(content().querySelectorAll('textarea').length===2,'workings');
        pdf('Student_workbook.pdf#page='+i);
        await follow('#session/'+i);
        await follow('#lab/'+i);
        const guided=content().querySelector('#guided');
        check(guided&&content().textContent.includes(AMM_COMPARISONS.cases[i-1].question),'pair');
        guided.click();
        check(guided.getAttribute('aria-pressed')==='true','load comparison');
        await follow('#session/'+i);
        rows.push([i,s.date,s.m,minutes,s.blocks.length,slides,exercises,s.more.length]);
        await follow(i<15?'#session/'+(i+1):'#assessment');
      }
      return rows;
    }""", dates)
    browser.close()
    assert not errors, errors
    for row in results:
        print(*row)
    print('Meetings, minutes, blocks, slides, exercises and further pages',
          len(results), *(sum(a[i] for a in results) for i in range(3,8)))
