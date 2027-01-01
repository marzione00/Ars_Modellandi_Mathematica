"""Check visible labels, exact targets and paired lecture pages in the earlier edition."""
import json
from pathlib import Path
import sys
import unicodedata

import fitz


project = Path(__file__).resolve().parents[2]
root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else project


def load(name):
    data = (root / "sito" / (name + ".js")).read_text(encoding="utf-8")
    return json.loads(data.split(" = ", 1)[1].strip().rstrip(";"))


def compact(s):
    # The PDF uses a mathematical circle in the angle 15 degrees.
    text = unicodedata.normalize("NFKC", s).replace("∘", "°").replace("’", "'").replace("−", "-")
    return "".join(text.split())


def require(test, *context):
    if not test:
        raise ValueError(context)


def links(page):
    return [l for l in page.get_links() if l.get("page", -1) >= 0]


def check_module(m, slides, notes, questions):
    i = m["id"]
    # The study guides live in Git, outside the Pages distribution.
    rows = (project / m["pdf"]).with_name("README.md").read_text(encoding="utf-8").splitlines()
    require(slides.get_toc() == notes.get_toc(), i, "lecture and note bookmarks")
    require([entry[2] for entry in notes.get_toc()] == list(range(1, len(notes) + 1)), i, "pages")
    for j, (a, b, title) in enumerate(zip(slides, notes, m["titles"], strict=True), 1):
        require(compact(title) in compact(a.get_text()), i, j, "slide", title)
        require(compact(b.get_text()).startswith(compact(title)), i, j, "notes", title)
    printed = 0
    codes = []
    for part in m["parts"]:
        index = part["index"]
        page = slides[index - 1]
        topics = part["lessons"]
        require(any(l["page"] + 1 == index for l in links(slides[3])), i, "contents", index)
        for t in topics:
            code = t["id"]
            start, end = t["start"], t["end"]
            require(1 <= start <= end <= len(slides), code, start, end)
            require(code in questions and len(questions[code]) == 2 and all(questions[code]), code)
            codes.append(code)
            row, = [r for r in rows if r.startswith("| [" + code + "]")]
            require(f"#lezione/{code})" in row and t["name"] in row, code, row)
            span = f"{start}–{end}" if start != end else str(start)
            for key in ("pdf", "notes"):
                require(f"[{span}]({Path(m[key]).name}#page={start})" in row, code, key, row)
        if i <= 2 and topics[0]["start"] == 2:
            # Their opening problems have a dedicated link on the contents page.
            require(any(l["page"] == 1 for l in links(slides[3])), i, "opening")
            require(any(l["page"] == 3 for l in links(slides[1])), i, "return")
            topics = topics[1:]
        fields = links(page)[-3 * len(topics):]
        for j, t in enumerate(topics):
            seq = f"{j+1:02d}" if i <= 2 else t["id"][-2:]
            start = t["start"]
            expected = (seq, compact(t["name"]), f"{start:02d}")
            trio = fields[3*j:3*j + 3]
            labels = tuple(compact(page.get_textbox(l["from"] + (-.8, -1, .8, 1))) for l in trio)
            require(labels == expected, t["id"], labels, expected)
            require(all(l["page"] + 1 == start for l in trio), t["id"], "target", start)
            require(any(l["page"] + 1 == index for l in links(slides[start - 1])), t["id"], "return")
            printed += 1
    return codes, printed


def main():
    questions = load("verifiche")
    pages = indexes = printed = 0
    codes = []
    for m in load("catalogo")["modules"]:
        with fitz.open(root / m["pdf"]) as slides, fitz.open(root / m["notes"]) as notes:
            ids, count = check_module(m, slides, notes, questions)
            pages += len(slides)
            codes.extend(ids)
            printed += count
            indexes += len(m["parts"])
    require(set(codes) == set(questions) and len(codes) == len(questions), "question coverage")
    print(f"{pages} slide and note pairs, {len(codes)} study questions, {indexes} indexes, "
          f"{printed} rows with {3*printed} links, {len(codes)-printed} separate opening problems.")


if __name__ == "__main__":
    main()
