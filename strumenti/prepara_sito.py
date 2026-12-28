"""Copy only the files served by the course website into a new directory."""
from pathlib import Path
from shutil import copyfile
import sys

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = (
    "index.html", "Sorgenti.zip", "LICENSE-QuantumComputing_CORSO.txt",
    "Slide/Modulo_*/Modulo_*.pdf", "Laboratorio/*.py", "Laboratorio/*.R", "Laboratorio/*.csv",
    "Sorgenti/Modulo_*_en.tex", "Sorgenti/comune/*.tex", "Sorgenti/comune/fonts/*.ttf",
    "Sorgenti/comune/fonts/*.txt", "sito/*.svg", "sito/*.css", "sito/*.js",
    "Corso/Guide/*.js", "Corso/Guide/*.pdf", "Corso/Guide/*.svg", "Corso/Guide/*.py", "Corso/Guide/*.tex",
    "Corso/catalogo.js", "Corso/??/index.html", "Corso/??/Slide/Modulo_*/*.pdf",
    "Corso/??/sito/*.css", "Corso/??/sito/*.js", "Corso/??/sito/figures/*.svg",
    "Corso/??/Sorgenti/comune/fonts/*.ttf", "Corso/??/Sorgenti/comune/fonts/*.txt",
    "Corso/??/Laboratorio/*.py", "Corso/??/Laboratorio/*.R", "Corso/??/Laboratorio/*.csv", "Corso/??/Laboratorio/*.txt",
    "sito/figure/*.svg", "sito/*.png",
)


def prepare(destination):
    destination.mkdir(parents=True, exist_ok=False)
    files = sorted({p for pattern in PUBLIC for p in ROOT.glob(pattern)})
    for path in files:
        if path.is_symlink() or path.resolve() != path or not path.is_file():
            raise ValueError(f"Expected a regular file in the course directory: {path}")
        target = destination / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(path, target)
    print(f"Copied {len(files)} files to {destination}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 strumenti/prepara_sito.py NEW_DIRECTORY")
    prepare(Path(sys.argv[1]))
