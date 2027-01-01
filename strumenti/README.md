# Preparing a release

[Course](../README.md) · [Lecture sources](../Sorgenti/README.md) · [Study page](../sito/README.md) · [Publication workflow](../.github/workflows/pubblica.yml)

Run the commands below from the repository root.

| Task | Command | Result |
| --- | --- | --- |
| Compile a current module | `bash build.sh corso 07` | Module 07 PINN slides, notes and problem books |
| Refresh the numerical comparisons | `python3 Corso/Guide/compare.py` | [Laboratory results](../Corso/Guide/results.js) |
| Refresh teaching and assessment PDFs | `python3 Corso/Guide/print.py` | [Meeting guide and written problems](../Corso/Guide/README.md) |
| Check the 38-hour calendar | `python3 strumenti/check_guide.py` | Module sequence, slide pages, exercises, timings and model comparisons |
| Compile an earlier module | `bash build.sh 07` | Slides and teaching notes in [Modulo_07](../Slide/Modulo_07/) |
| Regenerate the network diagrams | `python3 strumenti/reti.py` | [Module 07 TikZ](../Sorgenti/comune/reti.tex) |
| Refresh the source distribution | `python3 strumenti/pacchetto.py` | [Sorgenti.zip](../Sorgenti.zip), including the numerical lab |
| Render the web graphics | `bash strumenti/grafica.sh` | Banner, preview of four slides and nine sets of plot axes |
| Check the course | `python3 strumenti/controlla.py --pdf` | Catalogue, links, Python results, archive, lecture and note checks |
| Prepare the site | `python3 strumenti/prepara_sito.py _sito` | A new directory containing only files used by the website |

## Illustrations

The [banner](../sito/grafica/testata.tex) shows six trajectories of a stable focus. The [preview](../sito/grafica/anteprima.tex) places four published PDF pages on a single sheet. The [plots](../sito/grafica/esperimenti.tex) use the same scales as the [interactive controls](../sito/esperimenti.js). Run [grafica.sh](grafica.sh) with XeLaTeX, TikZ, the standalone class and Poppler’s `pdftocairo`. The build uses the course fonts.

The [complex dynamics](contours.py), [linear equations](lineari.py), [substitutions](sostituzioni.py), [systems](sistemi.py), [Laplace transforms](laplace.py) and [networks](reti.py) programs prepare data for the drawings in the lectures. See the [build guide](../Sorgenti/README.md) for individual modules.

## Publication

The [checks](controlla.py) use the Python standard library and run the offline Module 01 test when Node.js is installed. They require every cross-module reference from a module home page to be present in the source ZIP. See the [release checks](../Revisione/E16/README.md) for a clean build and an independent comparison with the public files. The optional `--pdf` tests require PyMuPDF. The [site builder](prepara_sito.py) expects a new output directory. To preview that directory locally, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory _sito`.

GitHub Actions runs the checks on pushes to `main`, prepares the site and publishes it to [GitHub Pages](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/). The PDF files come from the release committed to the repository. The workflow does not compile TeX.
