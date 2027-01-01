# Building Module 08

For viewing, use the four PDFs and the offline home page directly. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

From the extracted module directory run

```sh
bash build.sh 08
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_08_en.tex](Modulo_08_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Shared command for placing a named TikZ diagram. |
| [comune/inverse.tex](comune/inverse.tex) | 98 TikZ diagrams and tables, including 17 drawn for specific exercises. |
| [inverse_figures.py](inverse_figures.py) | Optional source for the new diagrams. Running this overwrites the preceding file. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_08_Practice.tex](AMM_08_Practice.tex) and [AMM_08_Solutions.tex](AMM_08_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_08/verify.py) records the current structure. The notes inherit the lecture outline during the web export.


## Finding an earlier example

| Earlier source | Revised pages | Exercises |
| --- | --- | --- |
| [AMM 07, the inverse question](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/07/Slide/Modulo_07/Modulo_07_en.pdf#page=83) | [3–4](../Slide/Modulo_08/Modulo_08_en.pdf#page=3), [19–34](../Slide/Modulo_08/Modulo_08_en.pdf#page=19) | 9–16 |
| Marzio De Corato, Lecture 13, *Learning a Growth Rate* | [5–18](../Slide/Modulo_08/Modulo_08_en.pdf#page=5) | 1–8 |
| Annual experiment, forward and inverse fits | [35–50](../Slide/Modulo_08/Modulo_08_en.pdf#page=35), [51–62](../Slide/Modulo_08/Modulo_08_en.pdf#page=51) | 17–30 |
| Annual experiment with each later count withheld in turn | [63–67](../Slide/Modulo_08/Modulo_08_en.pdf#page=63) | 31–32 |
| [AMM 02, Essex records](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/02/Slide/Modulo_02/Modulo_02_en.pdf#page=105) and the [transcription](../Laboratorio/essex.csv) | [68–83](../Slide/Modulo_08/Modulo_08_en.pdf#page=68) | 33–40 |

Lecture 13, pp. 17–18, gives the weekly neural prediction of 79.99737434. The E15 comparison recovered all eight parameters in the authoring record and reproduced this forecast by evaluating the week-two observation separately. Lecture 12 gives 79.997560 for the separate forward fit. The weekly analytic prediction of 80 can be calculated from the first two counts. The annual experiment uses a different time unit, population and network. The [laboratory guide](../Laboratorio/README.md) describes how to repeat those fits.
