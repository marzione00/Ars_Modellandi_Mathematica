"""Verify the correspondence between lecture, notes, indexes and source links."""
import re
from pathlib import Path
import fitz

root = Path(__file__).resolve().parents[2]
src = (root / "Sorgenti/Modulo_05_en.tex").read_text(encoding="utf-8")
drawings = (root / "Sorgenti/comune/sistemi.tex").read_text(encoding="utf-8")
lecture = fitz.open(Path(__file__).with_name("Modulo_05_en.pdf"))
notes = fitz.open(Path(__file__).with_name("Modulo_05_notes_en.pdf"))
assert len(lecture) == len(notes) == 104
assert [x[2] for x in lecture.get_toc()] == list(range(1,105))
assert [int(i) for i in re.findall(r"% SLIDE \[m05:(\d+)\]",src)] == list(range(1,105))
pages = [2,3,*range(5,99)]
assert [int(i) for i in re.findall(r"\\Grafico\{(\d+)\}",src)] == pages
assert sorted(int(i) for i in re.findall(r"\\csname grafico@(\d+)",drawings)) == pages
topics = [[2, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33], [35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65], [67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97]]
sources = [[2,7,15,35,53,65,103,103],[15,27,25,67,51,33,87,104],[19,22,25,67,70,83,45,2]]
total = 0
for n,p in enumerate(lecture,1):
    note = notes[n-1]
    assert "ARS MODELLANDI MATHEMATICA" in p.get_text()
    assert all(w in note.get_text() for w in ("Notes","Sources","MODULE 05",f"{n:02d}"))
    for page in (p,note):
        assert not page.get_images() and "\ufffd" not in page.get_text()
        assert abs(page.rect.width / page.rect.height - 16/9) < 0.001
        assert all(page.rect.contains(fitz.Rect(w[:4])) for w in page.get_text("words")), n
        assert all(0 <= l.get("page",-1) < 104 or l.get("uri","").startswith("https://")
                   for l in page.get_links()), n
    links = [l["page"]+1 for l in p.get_links() if l.get("nameddest")]
    dest = 99 if n<35 else 100 if n<67 else 101 if n<99 else [5,35,67,103,104,102][n-99]
    want = [4] if n==1 else [1,4,2 if n==4 else dest,102]
    if n==4:
        want.extend([5,5,99,35,35,100,67,67,101])
    if 99<=n<=101:
        want.extend(i for i in topics[n-99] for _ in range(3))
    if n>=102:
        want.extend(sources[n-102])
    if n==102:
        urls=[l["uri"] for l in p.get_links() if "uri" in l and "creativecommons" not in l["uri"]]
        assert len(urls)==6
        for url,i in zip(urls,sources[0]):
            assert url in [l.get("uri") for l in notes[i-1].get_links()], (i,url)
    assert links == want,(n,links,want)
    total += len(links)
print("Module 05 verified, 104 lecture pages, 104 notes, 96 TikZ figures,",
      total,"internal destinations and 48 topics.")
