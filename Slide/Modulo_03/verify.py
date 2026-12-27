"""Verify the correspondence between lecture, notes, indexes and source links."""
import re
from pathlib import Path
import fitz

root = Path(__file__).resolve().parents[2]
src = (root / "Sorgenti/Modulo_03_en.tex").read_text(encoding="utf-8")
drawings = (root / "Sorgenti/comune/lineari.tex").read_text(encoding="utf-8")
lecture = fitz.open(Path(__file__).with_name("Modulo_03_en.pdf"))
notes = fitz.open(Path(__file__).with_name("Modulo_03_notes_en.pdf"))
assert len(lecture) == len(notes) == 108
assert [x[2] for x in lecture.get_toc()] == list(range(1,109))
assert [int(i) for i in re.findall(r"% SLIDE \[m03:(\d+)\]",src)] == list(range(1,109))
pages = [2,3,*range(5,103)]
assert [int(i) for i in re.findall(r"\\Grafico\{(\d+)\}",src)] == pages
assert sorted(int(i) for i in re.findall(r"\\csname grafico@(\d+)",drawings)) == pages
topics = [[2, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35], [37, 39, 42, 44, 46, 48, 50, 52, 54, 56, 57, 59, 61, 63], [65, 66, 68, 70, 72, 75, 77, 79, 81, 84, 87, 90, 93, 95, 97, 99, 102]]
sources = [[2,38,99,80,90,23,107,107], [9,27,40,58,66,80,42,108], [5,37,50,65,68,33,91,2]]
total = 0
for n,p in enumerate(lecture,1):
    note = notes[n-1]
    assert "ARS MODELLANDI MATHEMATICA" in p.get_text()
    assert all(w in note.get_text() for w in ("Notes","Sources","MODULE 03",f"{n:02d}"))
    for page in (p,note):
        assert not page.get_images() and "\ufffd" not in page.get_text()
        assert abs(page.rect.width / page.rect.height - 16/9) < 0.001
        assert all(page.rect.contains(fitz.Rect(w[:4])) for w in page.get_text("words")), n
        assert all(0 <= l.get("page",-1) < 108 or l.get("uri","").startswith("https://")
                   for l in page.get_links()), n
    links = [l["page"]+1 for l in p.get_links() if l.get("nameddest")]
    dest = 103 if n<37 else 104 if n<65 else 105 if n<103 else [5,37,65,107,108,106][n-103]
    want = [4] if n==1 else [1,4,2 if n==4 else dest,106]
    if n==4:
        want.extend([5,5,103,37,37,104,65,65,105])
    if 103<=n<=105:
        want.extend(i for i in topics[n-103] for _ in range(3))
    if n>=106:
        want.extend(sources[n-106])
    if n==106:
        urls=[l["uri"] for l in p.get_links() if "uri" in l and "creativecommons" not in l["uri"]]
        assert len(urls)==6
        for url,i in zip(urls,sources[0]):
            assert url in [l.get("uri") for l in notes[i-1].get_links()], (i,url)
    assert links == want,(n,links,want)
    total += len(links)
print("Module 03 verified, 108 lecture pages, 108 notes, 100 TikZ figures,",
      total,"internal destinations and 48 topics.")
