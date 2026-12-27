"""Verify the correspondence between lecture, notes, indexes and source links."""
import re
from pathlib import Path
import fitz

root = Path(__file__).resolve().parents[2]
src = (root / "Sorgenti/Modulo_07_en.tex").read_text(encoding="utf-8")
drawings = (root / "Sorgenti/comune/reti.tex").read_text(encoding="utf-8")
lecture = fitz.open(Path(__file__).with_name("Modulo_07_en.pdf"))
notes = fitz.open(Path(__file__).with_name("Modulo_07_notes_en.pdf"))
assert len(lecture) == len(notes) == 136
assert [x[2] for x in lecture.get_toc()] == list(range(1,137))
assert [int(i) for i in re.findall(r"% SLIDE \[m07:(\d+)\]",src)] == list(range(1,137))
pages = [2,3,*range(5,127)]
assert [int(i) for i in re.findall(r"\\Grafico\{(\d+)\}",src)] == pages
assert sorted(int(i) for i in re.findall(r"\\csname grafico@(\d+)",drawings)) == pages
starts = [5,25,47,73,97,115]
topics = [list(range(a,b,2)) for a,b in zip(starts, starts[1:]+[127])]
topics[0].insert(0,2)
sources = [[75,121,5,19,23,107,2],[25,47,87,69,71,83,123],
           [2,5,13,19,97,105,23],[47,49,69,71,115,117,119]]
total = 0
for n,p in enumerate(lecture,1):
    note = notes[n-1]
    assert "ARS MODELLANDI MATHEMATICA" in p.get_text()
    assert all(w in note.get_text() for w in ("Notes","Sources","MODULE 07",f"{n:02d}"))
    for page in (p,note):
        assert not page.get_images() and "\ufffd" not in page.get_text()
        assert abs(page.rect.width / page.rect.height - 16/9) < 0.001
        assert all(page.rect.contains(fitz.Rect(w[:4])) for w in page.get_text("words")), n
        assert all(0 <= l.get("page",-1) < 136 or l.get("uri","").startswith("https://")
                   for l in page.get_links()), n
    links = [l["page"]+1 for l in p.get_links() if l.get("nameddest")]
    if n < 127:
        dest = 127 + sum(n>=a for a in starts[1:])
    elif n < 133:
        dest = starts[n-127]
    else:
        dest = 133+(n-132)%4
    want = [4] if n==1 else [1,4,2 if n==4 else dest,133]
    if n==4:
        for j,start in enumerate(starts):
            want.extend([start,start,127+j])
    if 127<=n<=132:
        want.extend(i for i in topics[n-127] for _ in range(3))
    if n>=133:
        want.extend(sources[n-133])
    assert links == want,(n,links,want)
    total += len(links)
print("Module 07 verified, 136 lecture pages, 136 notes, 124 TikZ figures,",
      total,"internal destinations and 62 topics.")
