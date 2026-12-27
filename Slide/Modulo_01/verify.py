"""Check the Beamer and notes PDFs from the project root using PyMuPDF."""
from pathlib import Path
import fitz, re
root=Path(__file__).resolve().parents[2]
doc=fitz.open(root/'Slide/Modulo_01/Modulo_01_en.pdf')
notes=fitz.open(root/'Slide/Modulo_01/Modulo_01_notes_en.pdf')
sources=(root/'Sorgenti/Modulo_01_en.tex').read_text()
assert len(doc)==len(notes)==85
assert [x[2] for x in doc.get_toc()]==list(range(1,86))
assert len(set(re.findall(r'% SLIDE \[([^\]]+)\]',sources)))==85
assert sources.count(r'\Grafico{m01:')==80
topics=[(5,6,7,9,11,14,16,19,21,23,25,27,29),(31,33,35,37,40,42,44,45,47,48,50,51),(53,54,57,58,61,64,67,69,71,74,76,78,81)]
total=0
for n,p in enumerate(doc,1):
    note=notes[n-1]
    assert 'ARS MODELLANDI MATHEMATICA' in p.get_text()
    assert 'Sources' in note.get_text() and 'Notes' in note.get_text()
    assert ('Lyubich' in note.get_text())==(n in {62,65,66,67,68})
    for item in (p,note):
        assert not item.get_images()
        assert all(item.rect.contains(fitz.Rect(w[:4])) for w in item.get_text('words'))
        assert abs(item.rect.width/item.rect.height-16/9)<0.001
        assert all(k.get('page',-1)>=0 or k.get('uri','').startswith('https://') for k in item.get_links())
    links=[k['page']+1 for k in p.get_links() if k.get('nameddest')]
    want=[4] if n==1 else [1,4,2 if n<=4 else 83 if n<=30 else 84 if n<=52 else 85 if n<=82 else [5,31,53][n-83]]
    if n==4:want+=[5,5,83,31,31,84,53,53,85]
    if n>=83:want+=[i for i in topics[n-83] for _ in range(3)]
    assert links==want,(n,links,want)
    total+=len(links)
print(len(doc),'slides and',len(notes),'teaching notes checked')
print(total,'internal links point to the intended pages')
print('Both documents are vector PDFs')
