"""Check the Beamer and notes PDFs from the project root using PyMuPDF."""
from pathlib import Path
import fitz, re
root=Path(__file__).resolve().parents[2]
doc=fitz.open(root/'Slide/Modulo_02/Modulo_02_en.pdf')
notes=fitz.open(root/'Slide/Modulo_02/Modulo_02_notes_en.pdf')
sources=(root/'Sorgenti/Modulo_02_en.tex').read_text()
assert len(doc)==len(notes)==78
assert [x[2] for x in doc.get_toc()]==list(range(1,79))
assert len(set(re.findall(r'% SLIDE \[([^\]]+)\]',sources)))==78
assert sources.count(r'\Grafico{m02:')==70
topics=[[5, 7, 9, 10, 12, 14, 15, 16, 19, 20, 22, 23], [25, 26, 27, 29, 30, 32, 34, 36, 39, 41, 43, 45], [47, 49, 50, 52, 55, 57, 59, 61, 63, 65, 67, 68, 70, 71]]
history=[[5, 25, 10, 6, 12, 11, 14, 11, 47], [15, 13, 49, 48, 14, 20, 21, 22]]
total=0
for n,p in enumerate(doc,1):
    note=notes[n-1]
    assert 'ARS MODELLANDI MATHEMATICA' in p.get_text()
    assert 'Sources' in note.get_text() and 'Notes' in note.get_text()
    assert all(w in note.get_text() for w in ['MODULE 02',f'{n:02d}'])
    for item in (p,note):
        assert not item.get_images()
        assert all(item.rect.contains(fitz.Rect(w[:4])) for w in item.get_text('words'))
        assert abs(item.rect.width/item.rect.height-16/9)<0.001
        assert all(0<=k.get('page',-1)<78 or k.get('uri','').startswith('https://') for k in item.get_links())
    links=[k['page']+1 for k in p.get_links() if k.get('nameddest')]
    target=2 if n<=4 else 73 if n<25 else 74 if n<47 else 75 if n<73 else [5,25,47][n-73] if n<76 else 78
    want=[4] if n==1 else [1,4,target,76]
    if n==4:want+=[5,5,73,25,25,74,47,47,75]
    if 73<=n<=75:want+=[i for i in topics[n-73] for _ in range(3)]
    if 76<=n<=77:
        want+=history[n-76]+[n+1]
        sources=[k['uri'] for k in p.get_links() if k.get('uri') and 'creativecommons' not in k['uri']]
        assert len(sources)==len(history[n-76])
        for url,page in zip(sources,history[n-76]):
            assert url in [k.get('uri') for k in notes[page-1].get_links()],(page,url)
    if n==78:want+=[76,77]
    assert links==want,(n,links,want)
    total+=len(links)
print(len(doc),'slides and',len(notes),'teaching notes checked')
print(total,'internal links point to the intended pages')
print('Source links match the corresponding teaching notes. Both PDFs are vector documents.')
