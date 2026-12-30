"""Rebuild web previews directly from the compiled TikZ pages and mirror the outline in the notes."""
from pathlib import Path
import fitz, json, os, csv
base=Path(__file__).resolve().parent
root=base.parent
folder=root/'Slide/Modulo_02'
data=json.loads((base/'topics.json').read_text(encoding='utf-8'))
with (root/'Laboratorio/essex.csv').open(encoding='utf-8',newline='') as csvfile:
    rows=list(csv.DictReader(csvfile))
    registers={row['year']:int(row['registers']) for row in rows}
    published={row['year']:int(row['formula_1838']) for row in rows}
(base/'topics.js').write_text('const topics = '+json.dumps(data,ensure_ascii=False,indent=1)+';\nconst registers = '+json.dumps(registers)+';\nconst published = '+json.dumps(published)+';\n',encoding='utf-8')
dst=base/'figures'
dst.mkdir(exist_ok=True)
with fitz.open(root/'Sorgenti/comune/marchio.pdf') as mark:
 (dst/'amm.svg').write_text(mark[0].get_svg_image(text_as_path=True),encoding='utf-8')
with fitz.open(folder/'Modulo_02_en.pdf') as d:
 npath=folder/'Modulo_02_notes_en.pdf'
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
  # The amber rule marks the start of the one- or two-line footer.
  rules=[item['rect'] for item in p.get_drawings()
         if 18<item['rect'].x0<19 and 217<item['rect'].y1<219]
  assert len(rules)==1, r['id']
  bottom=min(207,rules[0].y0-2)
  with fitz.open() as view:
   card=view.new_page(width=184,height=151)
   card.show_pdf_page(fitz.Rect(0,0,184,bottom-56),d,p.number,clip=fitz.Rect(258,56,442,bottom))
   svg=card.get_svg_image(text_as_path=True)
  (dst/(r['id']+'.svg')).write_text(svg,encoding='utf-8')
 print('Vector drawings and note bookmarks ready.',len(data),'study topics.')
