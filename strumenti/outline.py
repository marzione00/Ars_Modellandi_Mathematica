"""Give each earlier notes PDF the same bookmark tree as its lecture."""
from pathlib import Path
import sys
import fitz

def copy_outline(slides, notes):
    tmp = notes.with_suffix('.tmp.pdf')
    with fitz.open(slides) as source, fitz.open(notes) as target:
        outline = source.get_toc()
        if len(source) != len(target) or [item[2] for item in outline] != list(range(1, len(source)+1)):
            raise ValueError(f'Check pages in {slides} and {notes}')
        if outline == target.get_toc():
            return
        target.set_toc(outline)
        target.save(tmp, garbage=3, deflate=True)
    tmp.replace(notes)

if __name__ == '__main__':
    copy_outline(*map(Path,sys.argv[1:]))
