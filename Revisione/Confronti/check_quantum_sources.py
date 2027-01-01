"""Verify the ACQ page addresses of the AMM 09 notes against the English PDFs."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import fitz

ROOT = Path(__file__).resolve().parents[2]
# ACQ revision 84cb73c4a2787d61fad389d5b9d7a6a071821694
EDITION = {
    2: (514, 'c5204dc98d050e867d59ca47b4530339405c64dc9bf4c239a0446daa808d01be'),
    3: (177, '711b136d2c73936bafb720856a9a57dfe6db05c5e4751ab493c0a53f6dacc974'),
}
MORE = {2: [242, 243, 244, 251, 252, 319, 320, 321, 322, 323, 324, 325,
            326, 356, 362, 363, 396, 397, 410, 411, 416, 417, 418, 419,
            429, 462, 463, 464],
        3: [3, 26, 28, 29, 32, 33, 34, 35, 36, 38, 39, 40, 42, 43, 44]}
URL = re.compile(r'https://marzione00\.github\.io/Ars_Computandi_Quantica_Lectiones/'
                 r'Slide/Modulo_0([23])/Modulo_0\1_en\.pdf#page=(\d+)')


def note_links(root):
    m09 = root/'Corso/09'
    source = (m09/'Sorgenti/Modulo_09_en.tex').read_text(encoding='utf-8')
    frames = source.split(r'\begin{frame}')[1:]
    expected = {(n, int(m), int(p)) for n, frame in enumerate(frames, 1)
                for m, p in re.findall(r'ACQ 0([23]), slide (\d+)', frame)}
    actual = set()
    with fitz.open(m09/'Slide/Modulo_09/Modulo_09_notes_en.pdf') as notes:
        assert len(frames) == len(notes) == 106
        for n, page in enumerate(notes, 1):
            for link in page.get_links():
                url = link.get('uri', '')
                if 'Ars_Computandi_Quantica_Lectiones/Slide/' not in url:
                    continue
                match = URL.fullmatch(url)
                assert match, (n, url)
                actual.add((n, *map(int, match.groups())))
    assert actual and actual == expected, sorted(actual ^ expected)
    return actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('acq02', type=Path)
    parser.add_argument('acq03', type=Path)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    links = note_links(args.root)
    count = 0
    for m, pdf in [(2, args.acq02), (3, args.acq03)]:
        pages, digest = EDITION[m]
        assert sha256(pdf.read_bytes()).hexdigest() == digest, f'Check the edition of {pdf}'
        numbers = {n for _, module, n in links if module == m} | set(MORE[m])
        with fitz.open(pdf) as doc:
            assert len(doc) == pages
            for number in sorted(numbers):
                assert 1 <= number <= pages
                text = ' '.join(doc[number - 1].get_text().split())
                assert f'M0{m} p. {number:02d} ' in text, (m, number)
        count += len(numbers)
    print(f'{len(links)} note links to {len({x[1:] for x in links})} distinct ACQ pages. '
          f'{count} printed page labels checked including the additional readings.')


if __name__ == '__main__':
    main()
