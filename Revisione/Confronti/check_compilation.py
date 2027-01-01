"""Compare the fifteen supplied lecture PDFs with their single-volume edition."""
import argparse
from zipfile import ZipFile

import fitz


STARTS = (2, 103, 166, 193, 229, 252, 284, 307, 339, 360, 391, 411, 434, 456, 478)
PAGES = 502


def targets(page, offset, length):
    """Keep rectangles and resolved physical pages, irrespective of PDF link type."""
    for link in page.get_links():
        if link["kind"] == fitz.LINK_URI:
            dest = link["uri"]
        else:
            local = link.get("page", -1)
            if not 0 <= local < length:
                raise ValueError(f"Unresolved link on physical page {page.number + 1}")
            dest = local + offset + 1
        yield link["from"], dest


def compare(lecture, volume, start, end):
    if len(lecture) != end - start:
        raise ValueError(f"Incorrect number of pages at {start}")
    internal = external = 0
    for local in lecture:
        number = start + local.number
        combined = volume[number - 1]
        if local.rect != combined.rect or local.get_text() != combined.get_text():
            raise ValueError(f"Geometry or text differs on p. {number}")
        if local.get_pixmap(dpi=96).samples != combined.get_pixmap(dpi=96).samples:
            raise ValueError(f"Rendering differs on p. {number}")
        old = targets(local, start - 1, len(lecture))
        new = targets(combined, 0, len(volume))
        for (box, dest), (other, actual) in zip(old, new, strict=True):
            if actual != dest or max(abs(a - b) for a, b in zip(box, other)) > .001:
                raise ValueError(f"Link differs on p. {number}: {dest!r} vs {actual!r}")
            if isinstance(dest, int):
                internal += 1
            else:
                external += 1
    return internal, external


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lectures_zip")
    parser.add_argument("combined_pdf")
    args = parser.parse_args()
    pages = internal = external = 0
    with ZipFile(args.lectures_zip) as bundle, fitz.open(args.combined_pdf) as volume:
        index = [t for _, t in targets(volume[0], 0, len(volume)) if isinstance(t, int)]
        if len(volume) != PAGES or tuple(index) != STARTS:
            raise ValueError("Check volume length and contents destinations")
        for i, start in enumerate(STARTS, 1):
            prefix = f"Lectures/Lecture_{i:02d}_"
            name, = [f for f in bundle.namelist() if f.startswith(prefix) and f.endswith(".pdf")]
            end = STARTS[i] if i < len(STARTS) else PAGES + 1
            with fitz.open(stream=bundle.read(name), filetype="pdf") as lecture:
                n, m = compare(lecture, volume, start, end)
                internal += n
                external += m
                pages += len(lecture)
                print(f"{i:02d}   {start:3d}–{end-1:3d}   {n:2d} internal   {m:3d} external")
    print(f"{pages} pages agree. {internal} internal links, {external} URIs, {len(index)} contents links.")


if __name__ == "__main__":
    main()
