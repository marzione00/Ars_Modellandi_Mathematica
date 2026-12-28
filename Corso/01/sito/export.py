"""Rebuild web previews directly from the compiled TikZ pages and mirror the outline in the notes."""
from pathlib import Path
import fitz, json, os
base=Path(__file__).resolve().parent
root=base.parent
folder=root/'Slide/Modulo_01'
data=json.loads((base/'topics.json').read_text(encoding='utf-8'))
(base/'topics.js').write_text('const topics = '+json.dumps(data,ensure_ascii=False,indent=1)+';\n',encoding='utf-8')
dst=base/'figures'
dst.mkdir(exist_ok=True)
with fitz.open(root/'Sorgenti/comune/marchio.pdf') as mark:
 (dst/'amm.svg').write_text(mark[0].get_svg_image(text_as_path=True),encoding='utf-8')
with fitz.open(folder/'Modulo_01_en.pdf') as d:
 npath=folder/'Modulo_01_notes_en.pdf'
 with fitz.open(npath) as nd:
  assert len(d)==len(nd)
  new=nd.get_toc()!=d.get_toc()
  if new:
   nd.set_toc(d.get_toc())
   nd.save(folder/'notes.tmp.pdf',deflate=True,garbage=3)
 if new:
  os.replace(folder/'notes.tmp.pdf',npath)
 for r in data:
  p=d[r['figure']-1]
  assert not p.get_images()
  # Restrict the viewport to the right-hand drawing of the selected Beamer frame.
  p.set_cropbox(fitz.Rect(258,56,442,207))
  svg=p.get_svg_image(text_as_path=True)
  (dst/(r['id']+'.svg')).write_text(svg,encoding='utf-8')
 print('Vector drawings and note bookmarks ready.',len(data),'study topics.')
