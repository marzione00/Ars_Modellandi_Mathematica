# Beamer sources

[Course](../README.md) · [All modules](../Slide/README.md) · [Source archive](../Sorgenti.zip) · [Course mark](comune/marchio.tex) · [Fonts](comune/fonts/)

| Module | Beamer document | TikZ figures | PDF checks |
| --- | --- | --- | --- |
| [Module 01 · Complex numbers](../Slide/Modulo_01/README.md) | [Modulo_01_en.tex](Modulo_01_en.tex) | [grafici.tex](comune/grafici.tex) | [Verify](../Slide/Modulo_01/verify.py) |
| [Module 02 · Ordinary differential equations](../Slide/Modulo_02/README.md) | [Modulo_02_en.tex](Modulo_02_en.tex) | [grafici.tex](comune/grafici.tex) | [Verify](../Slide/Modulo_02/verify.py) |
| [Module 03 · Linear differential equations](../Slide/Modulo_03/README.md) | [Modulo_03_en.tex](Modulo_03_en.tex) | [lineari.tex](comune/lineari.tex) | [Verify](../Slide/Modulo_03/verify.py) |
| [Module 04 · Bernoulli, Riccati and homogeneous equations](../Slide/Modulo_04/README.md) | [Modulo_04_en.tex](Modulo_04_en.tex) | [sostituzioni.tex](comune/sostituzioni.tex) | [Verify](../Slide/Modulo_04/verify.py) |
| [Module 05 · Linear systems and population dynamics](../Slide/Modulo_05/README.md) | [Modulo_05_en.tex](Modulo_05_en.tex) | [sistemi.tex](comune/sistemi.tex) | [Verify](../Slide/Modulo_05/verify.py) |
| [Module 06 · Laplace transforms and differential equations](../Slide/Modulo_06/README.md) | [Modulo_06_en.tex](Modulo_06_en.tex) | [laplace.tex](comune/laplace.tex) | [Verify](../Slide/Modulo_06/verify.py) |
| [Module 07 · Graphs, random walks and Markov chains](../Slide/Modulo_07/README.md) | [Modulo_07_en.tex](Modulo_07_en.tex) | [reti.tex](comune/reti.tex) | [Verify](../Slide/Modulo_07/verify.py) |

The seven English documents contain the slide text, mathematical derivations and the matching teaching notes. Compile in the current directory with XeLaTeX. For example, run `latexmk Modulo_02_en.tex`. In Overleaf, upload the contents of this directory, choose the module as the main document and set the compiler to XeLaTeX. Keep the `comune` directory intact.

## Building from the source archive

Extract `Sorgenti.zip` into an empty directory. From its root, `bash build.sh corso 01` builds the current complex numbers module. The command accepts 01 to 10. Run `bash build.sh corso all` for the teaching edition and `python3 Corso/Guide/print.py` for the eight handouts. The guide requires ReportLab, PyMuPDF and DejaVu Sans. Each module lists its additional laboratory dependencies in its own build guide.

The source package contains two reference PDFs. The current Module 01 links to the earlier complex numbers lecture. Module 09 links to the current one. Either module can therefore be built first. For the entire offline website with all figures and documents already compiled, extract the full repository.

## Rebuild the earlier teaching notes and slides

Run the following commands at the repository root.

```sh
bash build.sh
python3 Laboratorio/complex_numbers.py
python3 Laboratorio/ode.py
python3 Laboratorio/linear.py
python3 Laboratorio/substitutions.py
python3 Laboratorio/systems.py
python3 Laboratorio/laplace.py
python3 Laboratorio/markov.py
python3 Slide/Modulo_01/verify.py
python3 Slide/Modulo_02/verify.py
python3 Slide/Modulo_03/verify.py
python3 Slide/Modulo_04/verify.py
python3 Slide/Modulo_05/verify.py
python3 Slide/Modulo_06/verify.py
python3 Slide/Modulo_07/verify.py
```

Use `bash build.sh 03` to build Module 03 alone. The same command accepts 01, 02, 04, 05, 06 or 07. Without an argument it builds all seven modules. It runs XeLaTeX three times for each lecture and once for its teaching notes. The temporary build directory is removed after the files are copied to the corresponding module folder under `Slide/`. It requires a TeX distribution with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox, ragged2e, booktabs, tabularx and colortbl. To work in a LaTeX editor, select XeLaTeX and compile the module from `Sorgenti/`. The repository build uses Python 3 and PyMuPDF to copy the lecture outline into the matching notes. The PDF checks also use PyMuPDF.

Chakra Petch, IBM Plex Sans and IBM Plex Mono are bundled with their licences. The Laplacian course mark is defined in [comune/marchio.tex](comune/marchio.tex). The slides use the corresponding vector PDF. To rebuild the mark separately, run `xelatex marchio.tex` in `comune/` with the standalone class installed.

### Numerical figures in Module 01

The numerical paths are already embedded in the TikZ source. To resample the escape bands, Newton basins and fern, run `python3 strumenti/contours.py` from the project root with NumPy and contourpy available, then rebuild the PDFs. The script updates only the marked data sections in the drawing archive. Each sampled contour uses the PGF vector path protocol for the XeLaTeX PDF backend.

Escape diagrams use up to 80 steps. A sample that has not escaped is unresolved at that budget. Newton diagrams classify the last iterate by distance to a known root, with a tolerance of 0.000001 and a limit of 36 updates. The fern uses a fixed random seed of 42. The box counts on page 80 are illustrative. No field data are presented.

### Module 03

The [editable lecture](Modulo_03_en.tex) includes the 108 teaching notes. Compile directly with the supplied [TikZ drawings](comune/lineari.tex). To change the graphs, edit `strumenti/lineari.py` in the repository or source archive and run it with Python 3. It replaces the figure file and `Laboratorio/essex_fits.csv`. The two earlier lectures retain their original drawing file.

### Module 04

The [lecture](Modulo_04_en.tex) contains all 78 teaching notes. Compile it with the supplied [TikZ figures](comune/sostituzioni.tex). To change a curve or a label, edit `strumenti/sostituzioni.py` and run `python3 strumenti/sostituzioni.py` from the project root. This regenerates all 70 drawings. Run `bash build.sh 04` to rebuild the PDFs.

### Module 05

The [lecture](Modulo_05_en.tex) includes the 104 teaching notes. Compile directly with the supplied [TikZ drawings](comune/sistemi.tex). Run `python3 strumenti/sistemi.py` in the repository root to regenerate the drawings from the model functions in `Laboratorio/systems.py`. Then run `bash build.sh 05`. Python 3.8 or later suffices for both scripts.

### Module 06

The [lecture](Modulo_06_en.tex) contains 104 slides and the matching teaching notes. Compile with the supplied [96 TikZ drawings](comune/laplace.tex). To regenerate the plots, run `python3 strumenti/laplace.py` from the repository root. The generator imports the cohort functions from the laboratory. When the website sources are present, it also writes the TikZ curves for the interactive comparison. Run `bash build.sh 06` to rebuild the PDFs and `python3 Slide/Modulo_06/verify.py` to check page numbers, links and topic indexes.

### Module 07

The [lecture](Modulo_07_en.tex) includes the notes for all 136 pages. The [124 TikZ figures](comune/reti.tex) are ready to compile. To regenerate them, run `python3 strumenti/reti.py` from the repository root. The generator reads [the diagram specifications](../strumenti/reti.json) and imports the numerical functions in [markov.py](../Laboratorio/markov.py). It requires Python 3.8 or later.
