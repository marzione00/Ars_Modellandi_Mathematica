"""Check the supplied historical archive locally without extracting or running it."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZipFile

import fitz


def check(row, bundle):
    path = row["path"]
    entry, = [info for info in bundle.infolist() if info.filename == path]
    if entry.file_size != int(row["bytes"]):
        raise ValueError(f"{path}: size differs from the earlier inventory")
    data = bundle.read(entry)
    if sha256(data).hexdigest() != row["review_sha256"]:
        raise ValueError(f"{path}: content differs from the copy examined in E15")
    expected = int(row["pages_or_lines"])
    if path.endswith(".tex"):
        headings = re.findall(rb"\\section\*\{Exercise (\d+)\b", data)
        if len(data.splitlines()) != expected or list(map(int, headings)) != list(range(1, 61)):
            raise ValueError(f"{path}: unexpected line count or exercise sequence")
        return 0, len(headings)
    with fitz.open(stream=data, filetype="pdf") as doc:
        texts = [p.get_text().strip() for p in doc]
        chars = sum(map(len, texts))
        if len(doc) != expected or chars != int(row["pdf_characters"]):
            raise ValueError(f"{path}: measured {len(doc)} pages, {chars} characters "
                             f"with PyMuPDF {fitz.VersionBind}. E15 used 1.26.6.")
        # The Laplace file consistently prints a stale total of 57.
        laplace = path.endswith("/lapalce_mod.pdf")
        for page, text in enumerate(texts, 1):
            footer = re.search(r"(\d+)\s*/\s*(\d+)$", text)
            if not footer or tuple(map(int, footer.groups())) != (page, 57 if laplace else len(doc)):
                raise ValueError(f"{path}: inspect the footer on physical p. {page}")
        if laplace:
            starts = [27, 29, 31, *range(34, 44)]
            for number, page in enumerate(starts, 1):
                if not re.search(rf"Example\s+{number}\b", texts[page - 1]):
                    raise ValueError(f"Missing example {number} on p. {page}")
        return len(doc), 0


def compare_folders(report, bundle, selected):
    """Broader metadata comparison if a reader also holds the earlier Markdown report."""
    from io import BytesIO
    from PIL import Image

    folders = {r["path"].split("/")[0] for r in selected}
    entries = [e for e in bundle.infolist() if not e.is_dir() and e.filename.split("/")[0] in folders]
    sizes = {e.filename: e.file_size for e in entries}
    rows = {}
    for line in report.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| \x60"):
            continue
        columns = line.split(" | ")
        name = columns[0][3:-1]
        if name.split("/")[0] in folders:
            if name in rows:
                raise ValueError(f"{name}: duplicate inventory entry")
            rows[name] = (int(columns[2]), columns[3])
    if len(entries) != len(sizes) or len(rows) != 528 or rows.keys() != sizes.keys():
        raise ValueError("Check file lists for the six historical folders")
    normalised = pdfs = pages = images = sources = 0
    for name, (size, description) in rows.items():
        if size != sizes[name]:
            if len(bundle.read(name).replace(b"\r\n", b"\n")) != size:
                raise ValueError(f"{name}: size mismatch even after normalising line endings")
            normalised += 1
        if name.lower().endswith(".pdf"):
            record = re.match(r"(\d+) pp\.; ([\d.]+) caratteri", description)
            with fitz.open(filetype="pdf", stream=bundle.read(name)) as doc:
                chars = sum(len(p.get_text().strip()) for p in doc)
                if not record or (len(doc), chars) != (int(record[1]), int(record[2].replace(".", ""))):
                    raise ValueError(f"{name}: page or text count differs")
                pdfs += 1
                pages += len(doc)
        elif name.lower().endswith((".png", ".jpeg", ".webp")):
            record = re.match(r"(\d+)×(\d+) px", description)
            with Image.open(BytesIO(bundle.read(name))) as image:
                image.load()
                if not record or image.size != tuple(map(int, record.groups())):
                    raise ValueError(f"{name}: unexpected dimensions")
                images += 1
        elif name.lower().endswith((".tex", ".py")):
            count = len(bundle.read(name).decode("utf-8").splitlines())
            if count != int(description.split()[0]):
                raise ValueError(f"{name}: unexpected line count")
            sources += 1
    print(f"{len(rows)} files, {normalised} sizes matched after CRLF conversion. "
          f"{pdfs} PDFs, {pages} pages, {images} images and {sources} source files checked.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_zip")
    parser.add_argument("--report", type=Path, help="Original Markdown inventory of 27 December 2026")
    args = parser.parse_args()
    pages = exercises = 0
    with Path(__file__).with_name("inventory.csv").open(encoding="utf-8", newline="") as stream:
        records = list(csv.DictReader(stream))
    if len({r["path"] for r in records}) != len(records) or len(records) != 7:
        raise ValueError("Expected seven distinct inventory entries")
    with ZipFile(args.archive_zip) as bundle:
        for record in records:
            n, m = check(record, bundle)
            pages += n
            exercises += m
            print(f'Inventory line {record["record_line"]} OK  {record["path"]}')
        if args.report:
            compare_folders(args.report, bundle, records)
    print(f"{pages} PDF pages and {exercises} TeX exercise headings agree with the E15 copy.")


if __name__ == "__main__":
    main()
