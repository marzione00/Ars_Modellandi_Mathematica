"""Follow the portal shortcuts and the ten local topic and exercise searches."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]


def check(ok,*details):
    if not ok:
        raise AssertionError(details)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
    page = browser.new_page(offline=True,viewport=dict(width=320,height=810))
    page.set_default_timeout(5000)
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((root/'index.html').as_uri())
    page.click('#cerca')
    page.fill('#query','M4.41')
    check(page.inner_text('#editions')=='Current M03 · pp. 28–29 / Earlier M04 · pp. 71–72',
          page.inner_text('#editions'))
    page.select_option('#unit','4')
    check(page.locator('.find-row').count()==2,'archive filter')
    page.click('#editions button')
    check(page.input_value('#query')=='M4.41' and page.locator('.find-row').count()==5,'restore')
    check(page.evaluate("document.getElementById('finder').scrollWidth<=document.getElementById('finder').clientWidth+1"),'width')
    page.fill('#query','notes 2:60')
    check(page.locator('.find-main').first.get_attribute('href').endswith('Modulo_02_notes_en.pdf#page=60'),'notes')
    page.fill('#query','E13')
    check(page.locator('.find-main').count()==10,'exercise shortcut')
    page.fill('#query','revision W5')
    check(page.locator('.find-main').first.get_attribute('href')=='#revision/W05','revision')
    page.fill('#query','nearest cent')
    check(page.locator('.find-main[href="#assessment/A/3"]').count()==1,'written question text')
    page.fill('#query','')
    page.select_option('#scope','exercise')
    page.locator('.find-row').nth(29).locator('.find-main').focus()
    page.keyboard.press('ArrowDown')
    check(page.evaluate('document.activeElement.matches(".find-more")'),'last row')
    page.keyboard.press('ArrowUp')
    check(page.evaluate('document.activeElement===document.querySelectorAll(".find-main")[29]'),'return')
    page.keyboard.press('Escape')
    shared = page.evaluate("""()=>{
      const codes=new Map();
      for(const row of AMM_FIND.find('','slide').concat(AMM_FIND.find('','earlier'))){
        if(!row.topicId)continue;
        if(!codes.has(row.topicId))codes.set(row.topicId,{slide:[],earlier:[]});
        codes.get(row.topicId)[row.kind].push(row);
      }
      const search=document.getElementById('query');
      let checked=0;
      for(const [id,pages] of codes){
        if(!pages.slide.length||!pages.earlier.length)continue;
        const description=([first,...rest],kind)=>kind+' M'+String(first.ids[0]).padStart(2,'0')+
          (rest.length?' · pp. '+first.num+'–'+rest.at(-1).num:' · p. '+first.num);
        search.value=id.toLowerCase();
        document.getElementById('scope').value='all';
        search.dispatchEvent(new Event('input'));
        for(const rows of Object.values(pages))if(rows.some((r,i)=>r.num!==rows[0].num+i))throw Error(id);
        const label=document.getElementById('editions');
        if(label.hidden || label.textContent!==description(pages.slide,'Current')+'  /  '+description(pages.earlier,'Earlier'))throw Error(id);
        checked++;
      }
      return checked;
    }""")
    check(shared==235,shared)
    totals=[0,0,0]
    for n in range(1,11):
        module=root/f'Corso/{n:02}'
        page.goto((module/'index.html').as_uri()+'#topics')
        page.wait_for_selector('#catalogue a')
        found = page.evaluate("""([n,limit])=>{
          const input=document.getElementById('search');
          function query(q){
            input.value=q;
            input.dispatchEvent(new Event('input'));
            return Array.from(document.querySelectorAll('#catalogue a'),a=>a.hash.slice(9));
          }
          let bare=0;
          for(let k=1;k<=limit;k++){
            const expected=topics.filter(t=>t.exercise===k).map(t=>t.id);
            if(!expected.length)bare++;
            for(const q of ['E'+k,'ex '+k,'Exercise '+k]){
              if(query(q).join()!==expected.join())throw Error('topics '+q+' '+query(q)+' vs '+expected);
              const refs=Array.from(document.querySelectorAll('#exercise-links a'),a=>a.getAttribute('href'));
              const pad=String(n).padStart(2,'0');
              if(refs.length!==2)throw Error(q);
              for(const [j,label] of ['Practice','Solutions'].entries()){
                const path='Slide/Modulo_'+pad+'/AMM_'+pad+'_'+label+'.pdf#page='+(3+Math.floor((k-1)/2));
                if(refs[j]!==path)throw Error(refs[j]+' versus '+path);
              }
            }
          }
          for(const bad of ['E0','Exercise '+(limit+1)])
            if(query(bad).length||document.querySelector('#exercise-links a'))throw Error(bad);
          for(const t of topics){
            const ids=query(t.id.toLowerCase());
            if(ids.length!==1||ids[0]!==t.id)throw Error('topic '+t.id+' matched '+ids);
          }
          query('');
          return [topics.length,limit,bare];
        }""",[n,64 if n==1 else 40])
        totals=[a+b for a,b in zip(totals,found)]
        code=page.evaluate("topics.at(-1).id")
        page.goto((module/'index.html').as_uri()+'#lezione/'+code.lower())
        page.wait_for_function("id=>document.getElementById('code').textContent.startsWith(id)",arg=code)
        check(page.evaluate("document.activeElement.id==='study'"),code)
    check(totals==[636,424,44],totals)
    check(not errors,errors[:5])
    print('235 edition notices, 636 topic codes and three queries for each of 424 exercises passed.')
    print('All 44 exercises without a topic still lead to both PDFs. Keyboard focus passed in all ten modules.')
    browser.close()
