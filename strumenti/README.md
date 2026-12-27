# Preparing a release

[Course](../README.md) · [Lecture sources](../Sorgenti/README.md) · [Study page](../sito/README.md) · [Publication workflow](../.github/workflows/pubblica.yml)

Run the commands below from the repository root.

| Task | Command | Result |
| --- | --- | --- |
| Compile a module | `bash build.sh 06` | Slides and teaching notes in [Modulo_06](../Slide/Modulo_06/) |
| Refresh the source distribution | `python3 strumenti/pacchetto.py` | [Sorgenti.zip](../Sorgenti.zip), including the numerical lab |
| Render the web graphics | `bash strumenti/grafica.sh` | Banner, preview of four slides and six interactive plots |
| Check the course | `python3 strumenti/controlla.py --pdf` | Catalogue, links, Python results, archive, lecture and note checks |
| Prepare the site | `python3 strumenti/prepara_sito.py _sito` | A new directory containing only files used by the website |

## Illustrations

The [banner](../sito/grafica/testata.tex) shows six trajectories of a stable focus. The [preview](../sito/grafica/anteprima.tex) places four published PDF pages on a single sheet. The [plots](../sito/grafica/esperimenti.tex) use the same scales as the [interactive controls](../sito/esperimenti.js). Run [grafica.sh](grafica.sh) with XeLaTeX, TikZ, the standalone class and Poppler’s `pdftocairo`. The build uses the course fonts.

The [complex dynamics](contours.py), [linear equations](lineari.py), [substitutions](sostituzioni.py), [systems](sistemi.py) and [Laplace transforms](laplace.py) programs prepare data for the drawings in the lectures. See the [build guide](../Sorgenti/README.md) for individual modules.

## Publication

The [checks](controlla.py) use the Python standard library. The optional `--pdf` tests require PyMuPDF. The [site builder](prepara_sito.py) expects a new output directory. To preview that directory locally, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory _sito`.

GitHub Actions runs the checks on pushes to `main`, prepares the site and publishes it to [GitHub Pages](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/). The PDF files come from the release committed to the repository. The workflow does not compile TeX.
