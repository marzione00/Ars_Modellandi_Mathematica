"""Refresh Sorgenti.zip after changing a TeX source, a figure or a lab."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
files = [root/'build.sh', root/'LICENSE-QuantumComputing_CORSO.txt', root/'strumenti/contours.py', root/'strumenti/lineari.py', root/'strumenti/sostituzioni.py', root/'strumenti/sistemi.py', root/'strumenti/laplace.py',
         root/'strumenti/reti.py', root/'strumenti/reti.json', root/'Laboratorio/R/LICENSE']
files += sorted((root/'Slide').glob('Modulo_*/verify.py'))
for directory in ['Sorgenti', 'Laboratorio']:
    for path in sorted((root/directory).rglob('*')):
        if path.is_file() and (path.name in {'latexmkrc', 'marchio.pdf'} or
                path.suffix in {'.py', '.md', '.tex', '.ttf', '.txt', '.csv', '.R'}):
            files.append(path)
with ZipFile(root/'Sorgenti.zip', 'w', compression=ZIP_DEFLATED, compresslevel=9) as obj:
    for path in files:
        obj.write(path, path.relative_to(root))
print(f'Archived {len(files)} source and support files.')
