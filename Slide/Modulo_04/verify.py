"""Verify the correspondence between lecture, notes, indexes and source links."""
import re
from pathlib import Path
import fitz

root = Path(__file__).resolve().parents[2]
src = (root / "Sorgenti/Modulo_04_en.tex").read_text(encoding="utf-8")
drawings = (root / "Sorgenti/comune/sostituzioni.tex").read_text(encoding="utf-8")
lecture = fitz.open(Path(__file__).with_name("Modulo_04_en.pdf"))
notes = fitz.open(Path(__file__).with_name("Modulo_04_notes_en.pdf"))
assert len(lecture) == len(notes) == 78
assert [x[2] for x in lecture.get_toc()] == list(range(1,79))
assert [int(i) for i in re.findall(r"% SLIDE \[m04:(\d+)\]",src)] == list(range(1,79))
pages = [2,3,*range(5,73)]
assert [int(i) for i in re.findall(r"\\Grafico\{(\d+)\}",src)] == pages
assert sorted(int(i) for i in re.findall(r"\\csname grafico@(\d+)",drawings)) == pages
topics = [[2, 5, 7, 9, 10, 12, 13, 15, 17, 19, 20, 22, 23, 25], [27, 29, 31, 32, 34, 36, 37, 39, 40, 42, 44, 45, 47, 49], [51, 53, 55, 56, 58, 60, 61, 63, 64, 66, 67, 69, 71]]
sources = [[2,5,13,23,40,51,77,77],[6,7,27,52,53,23,47,78],[5,13,20,27,40,51,61,2]]
total = 0
for n,p in enumerate(lecture,1):
    note = notes[n-1]
    assert "ARS MODELLANDI MATHEMATICA" in p.get_text()
    assert all(w in note.get_text() for w in ("Notes","Sources","MODULE 04",f"{n:02d}"))
    for page in (p,note):
        assert not page.get_images() and "\ufffd" not in page.get_text()
        assert abs(page.rect.width / page.rect.height - 16/9) < 0.001
        assert all(page.rect.contains(fitz.Rect(w[:4])) for w in page.get_text("words")), n
        assert all(0 <= l.get("page",-1) < 78 or l.get("uri","").startswith("https://")
                   for l in page.get_links()), n
    links = [l["page"]+1 for l in p.get_links() if l.get("nameddest")]
    dest = 73 if n<27 else 74 if n<51 else 75 if n<73 else [5,27,51,77,78,76][n-73]
    want = [4] if n==1 else [1,4,2 if n==4 else dest,76]
    if n==4:
        want.extend([5,5,73,27,27,74,51,51,75])
    if 73<=n<=75:
        want.extend(i for i in topics[n-73] for _ in range(3))
    if n>=76:
        want.extend(sources[n-76])
    if n==76:
        urls=[l["uri"] for l in p.get_links() if "uri" in l and "creativecommons" not in l["uri"]]
        assert len(urls)==6
        for url,i in zip(urls,sources[0]):
            assert url in [l.get("uri") for l in notes[i-1].get_links()], (i,url)
    assert links == want,(n,links,want)
    total += len(links)
print("Module 04 verified, 78 lecture pages, 78 notes, 70 TikZ figures,",
      total,"internal destinations and 41 topics.")
