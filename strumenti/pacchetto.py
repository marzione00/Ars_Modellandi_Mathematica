"""Refresh Sorgenti.zip after changing a TeX source, a figure or a lab."""
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
files = [root/'build.sh', root/'LICENSE-QuantumComputing_CORSO.txt', root/'strumenti/outline.py', root/'strumenti/contours.py', root/'strumenti/lineari.py', root/'strumenti/sostituzioni.py', root/'strumenti/sistemi.py', root/'strumenti/laplace.py',
         root/'strumenti/reti.py', root/'strumenti/reti.json', root/'Laboratorio/R/LICENSE']
# A single-module build checks cross-edition links before the other lectures exist.
# M01 opens the earlier complex numbers lecture. M09 opens its teaching edition.
files += [root/'Slide/Modulo_01/Modulo_01_en.pdf',
          root/'Corso/01/Slide/Modulo_01/Modulo_01_en.pdf']
files += sorted((root/'Slide').glob('Modulo_*/verify.py'))
for directory in ['Sorgenti', 'Laboratorio']:
    for path in sorted((root/directory).rglob('*')):
        if path.is_file() and (path.name in {'latexmkrc', 'marchio.pdf'} or
                path.suffix in {'.py', '.md', '.tex', '.ttf', '.txt', '.csv', '.R'}):
            files.append(path)
# The revised course has independent builds, laboratory data and web sources.
for path in sorted((root/'Corso').rglob('*')):
    if path.is_file() and (path.name in {'latexmkrc','marchio.pdf','lake.svg'} or
            path.suffix in {'.py','.sh','.md','.tex','.ttf','.txt','.csv','.R',
                            '.cjs','.js','.json','.html','.css'}):
        files.append(path)
# Include the seven original TikZ previews used to print the course map.
def data(name):
    return json.loads((root/name).read_text(encoding='utf-8').split(' = ',1)[1].strip()[:-1])


modules = data('Corso/catalogo.js')
for path in data('Corso/Guide/paths.js'):
    n, page, _, _ = path['steps'][path['figure']]
    m = modules[n-1]
    files.append(root/m['root']/'sito/figures'/(m['slides'][page-1][1]+'.svg'))
for pattern in ('*.js','*.css','marchio.svg'):
    files.extend((root/'sito').glob(pattern))
for name in ['index.html','sito/teaching.css','sito/teaching.js','sito/corso.js',
             'strumenti/check_guide.py','strumenti/check_practicals.cjs',
             'strumenti/check_comparisons.py','strumenti/check_notebook.cjs','strumenti/check_notebook.py',
             'strumenti/check_assessment.cjs','strumenti/check_assessment.py',
             'strumenti/check_revision.cjs','strumenti/check_revision.py',
             'strumenti/course_index.py','strumenti/check_map.cjs','strumenti/check_map.py',
             'strumenti/pacchetto.py','strumenti/prepara_sito.py']:
    files.append(root/name)
files = sorted(set(files))
with ZipFile(root/'Sorgenti.zip', 'w', compression=ZIP_DEFLATED, compresslevel=9) as obj:
    for path in files:
        obj.write(path, path.relative_to(root))
print(f'Archived {len(files)} source and support files.')
