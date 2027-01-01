"""Compare rebuilt and distributed books with PyMuPDF and Poppler's pdftoppm."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import fitz


def raster(path):
    """Hash the uncompressed 96 dpi PPM sequence without retaining whole books in RAM."""
    digest = sha256()
    command = ["pdftoppm", "-r", "96", str(path.resolve())]
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        magic = process.stdout.read(2)
        if magic != b"P6":
            process.kill()
            raise ValueError(f"No RGB image for {path}")
        digest.update(magic)
        for chunk in iter(lambda: process.stdout.read(1 << 20), b""):
            digest.update(chunk)
        if process.wait():
            raise ValueError(f"Poppler could not render {path}")
    return digest.digest()


def annotation(link):
    """Compare the active area and destination independently of PDF object numbers."""
    position = link.get("to")
    if isinstance(position, fitz.Point):
        position = tuple(position)
    return (tuple(link["from"]), link["kind"], link.get("page"), link.get("uri"),
            link.get("nameddest"), position, link.get("zoom"), link.get("file"))


def compare(path, release, compiled):
    def require(test, item):
        if not test:
            raise ValueError(f"{path}: {item}")

    links = outlines = 0
    with fitz.open(release / path) as expected, fitz.open(compiled / path) as actual:
        require(len(expected) == len(actual), "different lengths")
        require(expected.get_toc() == actual.get_toc(), "different bookmarks")
        outlines = len(actual.get_toc())
        for number, (a, b) in enumerate(zip(expected, actual, strict=True), 1):
            require(a.rect == b.rect and a.rotation == b.rotation, f"geometry on p. {number}")
            require(a.get_text() == b.get_text(), f"text on p. {number}")
            source = [annotation(l) for l in a.get_links()]
            require(source == [annotation(l) for l in b.get_links()], f"links on p. {number}")
            links += len(source)
            require(a.read_contents() == b.read_contents(), f"drawing instructions on p. {number}")
        require(raster(release / path) == raster(compiled / path), "rendering at 96 dpi")
        return len(actual), links, outlines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path, help="Prepared Pages directory")
    parser.add_argument("compiled", type=Path, help="Rebuilt tree from Sorgenti.zip")
    args = parser.parse_args()
    published = sorted(p.relative_to(args.release) for p in args.release.rglob("*.pdf"))
    if len(published) != 62:
        raise ValueError(f"Expected 62 distributed books, found {len(published)}")
    if args.release.resolve() == args.compiled.resolve():
        raise ValueError("Select two different trees")
    counts = []
    for path in published:
        if (args.release / path).samefile(args.compiled / path):
            raise ValueError(f"Rebuild {path} independently")
        numbers = compare(path, args.release, args.compiled)
        counts.append(numbers)
        print(path, *numbers, flush=True)
    pages, links, bookmarks = map(sum, zip(*counts))
    print(f"{len(counts)} files, {pages} pages, {links} links, {bookmarks} bookmarks match.")


if __name__ == "__main__":
    main()
