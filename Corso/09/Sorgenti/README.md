# Building Module 09

For viewing, use the four PDFs and the offline home page directly. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

From the extracted module directory run

```sh
bash build.sh 09
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_09_en.tex](Modulo_09_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Shared command for placing a named TikZ diagram. |
| [comune/qubit.tex](comune/qubit.tex) | 113 TikZ drawings and tables. The exercise books share eight lecture drawings and use 32 further drawings. |
| [qubit_figures.py](qubit_figures.py) | Generator for all 113 drawings. Running this overwrites the preceding file. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_09_Practice.tex](AMM_09_Practice.tex) and [AMM_09_Solutions.tex](AMM_09_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_09/verify.py) records the current structure. The notes inherit the lecture outline during the web export.


## Finding an earlier example

The main source is Marzio De Corato, *From a Bit to a Qubit*, Lecture 14 (CC BY-NC 4.0). The common design and circuit conventions follow Marzio De Corato and Danilo Bruschi, *Ars Computandi Quantica*. The AMM material retains its course licence and the original source attributions.

| Source | Revised pages | Exercises |
| --- | --- | --- |
| Lecture 14, pp. 3–8, 11–12 and [ACQ 02](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/tree/main/Slide/Modulo_02), pp. 319–324, 396–397 | [3–18](../Slide/Modulo_09/Modulo_09_en.pdf#page=3) | 1–8 |
| Lecture 14, pp. 9–10, 12 and ACQ 02, pp. 410–411, 416 | [19–34](../Slide/Modulo_09/Modulo_09_en.pdf#page=19) | 9–16 |
| Lecture 14, pp. 13–16, 19, ACQ 02, pp. 354–366 and [ACQ 03](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/tree/main/Slide/Modulo_03), pp. 4, 28–29, 32 | [35–50](../Slide/Modulo_09/Modulo_09_en.pdf#page=35) | 17–24 |
| Lecture 14, pp. 17–21, ACQ 03, pp. 19, 35, 39–45 | [51–67](../Slide/Modulo_09/Modulo_09_en.pdf#page=51) | 25–32 |
| ACQ 02, pp. 323–326, 429, 462–464 and [the counts in AMM 08](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/08/Slide/Modulo_08/Modulo_08_en.pdf#page=3) | [68–83](../Slide/Modulo_09/Modulo_09_en.pdf#page=68) | 33–40 |

Slide 20 links to all three experimental protocols and a comparison. The four target pages link back to the menu. The last part extends the lecture with an inverse phase problem, three detector settings, and a calculation of the number of preparations needed for a population estimate.

To regenerate the mathematical drawings, run `python3 Sorgenti/qubit_figures.py` from the module directory before the build. The generator imports [qubit.py](../Laboratorio/qubit.py) for the numerical examples. Edit the generator to keep later rebuilds consistent.
