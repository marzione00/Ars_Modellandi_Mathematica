"""Verify the paired handouts, study links, vector PDFs and navigation after a build."""
from pathlib import Path
import fitz, re, json, xml.etree.ElementTree as ET
here=Path(__file__).resolve().parent
root=here.parents[1]
src=(root/'Sorgenti/Modulo_01_en.tex').read_text(encoding="utf-8")
data=json.loads((root/'sito/topics.json').read_text(encoding="utf-8"))
assert len(data)==49
assert [r['id'] for r in data]==[f'M1.{i:02}' for i in range(1,50)]
assert len(set(re.findall(r'% SLIDE \[([^\]]+)\]',src)))==106
assert src.count(r'\begin{frame}')==106 and src.count(r'\WorkshopNote{')==21
assert len(re.findall(r'\\Problem\{[0-9]+\}',(root/'Sorgenti/comune/problems.tex').read_text(encoding='utf-8')))==64
docs=[fitz.open(here/(x+'.pdf')) for x in ['Modulo_01_en','Modulo_01_notes_en','AMM_01_Practice','AMM_01_Solutions']]
lecture,notes,practice,solutions=docs
assert [len(f) for f in docs]==[106,106,34,34]
assert lecture.get_toc()==notes.get_toc() and practice.get_toc()==solutions.get_toc()
links=0
for doc in docs:
 assert [r[2] for r in doc.get_toc()]==list(range(1,len(doc)+1))
 for p in doc:
  assert not p.get_images(),(doc.name,p.number)
  assert all(p.rect.contains(fitz.Rect(w[:4])) for w in p.get_text('words')),(doc.name,p.number)
  assert len(p.get_text())>34
  if len(doc)==106: assert abs(p.rect.width/p.rect.height-16/9)<.001
  for k in p.get_links():
   if k.get('uri'):
    assert k['uri'].startswith('https://')
    continue
   links+=1
   n=k.get('nameddest','')
   assert 0<=k['page']<len(doc),(n,p.number)
   if n.startswith('ex') and n[2:].isdigit():assert k['page']==2+(int(n[2:])-1)//2
   if n in ['contents','reference'] and len(doc)==34:assert k['page']==int(n=='reference')
parts={83:[5,6,7,9,11,14,16,19,21,23,25,27,29],84:[31,33,35,37,40,42,44,45,47,48,50,51],85:[53,54,57,58,61,64,67,69,71,74,76,78,81],106:list(range(86,106,2))}
for n,p in enumerate(lecture,1):
 assert 'ARS MODELLANDI MATHEMATICA' in p.get_text()
 t=notes[n-1].get_text()
 for key in (('Sources','Notes') if n<=85 else ('At the board','Common error','Independent check')):
  assert key in t,(n,key)
 assert ('Lyubich' in t)==(n in {62,65,66,67,68})
 actual=[k['page']+1 for k in p.get_links() if k.get('nameddest')]
 want=[4] if n==1 else [1,4,2 if n<=4 else 83 if n<=30 else 84 if n<=52 else 85 if n<=82 else {83:5,84:31,85:53,106:86}.get(n,106)]
 if n==4:want+=[5,5,83,31,31,84,53,53,85,86,86,106]
 if n in parts:want+=[j for j in parts[n] for _ in range(3)]
 assert actual==want,(n,actual,want)
for p in range(2,34):
 for b in [practice,solutions]:
  text=b[p].get_text()
  assert ('%02d–%02d'%(2*p-3,2*p-2)) in text,(b.name,p)
  assert text.count('METHOD')==(2 if b is solutions else 0)
  assert text.count('WORKING')==(0 if b is solutions else 2)
  assert text.count('PITFALL')==text.count('CHECK')==text.count('METHOD')
for r in data:
 assert 1<=r['page']<=r['figure']<=int(r['range'].split('–')[-1])<=105
 assert 0<=r['exercise']<=64
 f=root/'sito/figures'/(r['id']+'.svg')
 assert ET.parse(f).getroot().tag.endswith('svg')
 assert '<image ' not in f.read_text(encoding="utf-8")
assert [r['page'] for r in data]==[2]+sum(parts.values(),[])
for f in [root/'index.html',root/'sito/style.css']:
 for s in re.findall(r'(?:href="|src="|url\()([^"\)]+)',f.read_text(encoding='utf-8')):
  if not s.startswith(('https:','#')):assert (f.parent/s.split('#')[0]).is_file(),s
print(f'Verified {len(lecture)} lecture pages and {len(notes)} matching notes.')
print('Verified 64 exercises and their separate solutions on 34 matched pages per book.')
print(f'{links} internal links, {sum(map(len,docs))} vector pages, {len(data)} study topics.')
