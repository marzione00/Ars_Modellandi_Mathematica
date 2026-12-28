"""Verify the paired handouts, study links, vector PDFs and navigation after a build."""
from pathlib import Path
import fitz, re, json, xml.etree.ElementTree as ET
here=Path(__file__).resolve().parent
root=here.parents[1]
src=(root/'Sorgenti/Modulo_06_en.tex').read_text(encoding="utf-8")
data=json.loads((root/'sito/topics.json').read_text(encoding="utf-8"))
assert len(data)==len(set(r['id'] for r in data))==56
assert sum(r['group']==6 for r in data)==16
assert [p for r in data for p in range(r['page'],r['end']+1)]==list(range(3,100))
assert all(r['answer'].strip() and r['question'].strip() for r in data)
docs=[fitz.open(here/(x+'.pdf')) for x in ['Modulo_06_en','Modulo_06_notes_en','AMM_06_Practice','AMM_06_Solutions']]
lecture,notes,practice,solutions=docs
assert [len(f) for f in docs]==[106,106,22,22]
assert lecture.get_toc()==notes.get_toc() and practice.get_toc()==solutions.get_toc()
links=0
for doc in docs:
 assert [r[2] for r in doc.get_toc()]==list(range(1,len(doc)+1))
 for p in doc:
  assert not p.get_images(),(doc.name,p.number)
  assert all(p.rect.contains(fitz.Rect(w[:4])) for w in p.get_text('words')),(doc.name,p.number)
  assert len(p.get_text())>22
  if len(doc)==106: assert abs(p.rect.width/p.rect.height-16/9)<.001
  for k in p.get_links():
   if k.get('uri'):
    assert k['uri'].startswith('https://')
    continue
   links+=1
   n=k.get('nameddest','')
   assert 0<=k['page']<len(doc),(n,p.number)
   if n.startswith('ex') and n[2:].isdigit():assert k['page']==2+(int(n[2:])-1)//2
   if n in ['contents','reference'] and len(doc)==22:assert k['page']==int(n=='reference')

   if n.startswith('page') and n[4:].isdigit():assert k['page']+1==int(n[4:])
   if n=='contents' and len(doc)==106:assert k['page']==1
starts=[3,19,35,51,68,84]
for n,p in enumerate(lecture,1):
 assert 'ARS MODELLANDI MATHEMATICA' in p.get_text()
 t=notes[n-1].get_text()
 for key in (('At the board','Common error','Independent check') if 84<=n<=99 else ('Sources','Notes')):
  assert key in t,(n,key)
 actual=[k['page']+1 for k in p.get_links() if k.get('nameddest')]
 if 100<=n<=105:
  want=[r['page'] for r in data if r['group']==n-99 for _ in range(3)]
  assert actual[4:]==want,(n,actual,want)
 elif 3<=n<=99:
  index=99+sum(n>=x for x in starts)
  expected=[1,2,index,106]
  if n==20:expected+=[21,22,23,24]
  if 21<=n<=24:expected.append(20)
  assert sorted(actual)==sorted(expected),(n,actual)
 elif n==2:
  assert actual[4:]==[x for i,page in enumerate(starts) for x in (page,page,100+i)]
 elif n==1:assert actual==[2]
for p in range(2,22):
 for b in [practice,solutions]:
  text=b[p].get_text()
  assert ('%02d–%02d'%(2*p-3,2*p-2)) in text,(b.name,p)
  assert text.count('METHOD')==(2 if b is solutions else 0)
  assert text.count('WORKING')==(0 if b is solutions else 2)
  assert text.count('PITFALL')==text.count('CHECK')==text.count('METHOD')
for r in data:
 assert 1<=r['page']<=r['figure']<=int(r['range'].split('–')[-1])<=99
 assert 1<=r['exercise']<=40
 f=root/'sito/figures'/(r['id']+'.svg')
 assert ET.parse(f).getroot().tag.endswith('svg')
 assert '<image ' not in f.read_text(encoding="utf-8")
for f in [root/'index.html',root/'sito/style.css']:
 for s in re.findall(r'(?:href="|src="|url\()([^"\)]+)',f.read_text(encoding='utf-8')):
  if not s.startswith(('https:','#')):assert (f.parent/s.split('#')[0]).is_file(),s
print(f'Verified {len(lecture)} lecture pages and {len(notes)} matching notes.')
print('Verified 40 exercises and their separate solutions on 22 matched pages per book.')
print(f'{links} internal links, {sum(map(len,docs))} vector pages, {len(data)} study topics.')
