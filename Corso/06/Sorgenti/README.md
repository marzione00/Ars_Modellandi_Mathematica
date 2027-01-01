# Building Module 06

For viewing, use the four PDFs and the offline home page directly. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

From the extracted module directory run

```sh
bash build.sh 06
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_06_en.tex](Modulo_06_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Shared command for placing a named TikZ diagram. |
| [comune/steps.tex](comune/steps.tex) | 84 vector diagrams and tables. |
| [euler_figures.py](euler_figures.py) | Generates all 84 drawings, including the three extra exercise tables. The command replaces `steps.tex`. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_06_Practice.tex](AMM_06_Practice.tex) and [AMM_06_Solutions.tex](AMM_06_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_06/verify.py) records the current structure. The notes inherit the lecture outline during the web export.


## Finding an earlier example

| Earlier source | Revised pages | Exercise |
| --- | --- | --- |
| [AMM 02, M2.13](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_02/Modulo_02_en.pdf#page=23) | [13–14](../Slide/Modulo_06/Modulo_06_en.pdf#page=13) | 6 |
| Edwards, Penney and Calvis, section 2.4, Example 1 | [15–16](../Slide/Modulo_06/Modulo_06_en.pdf#page=15) | 7 |
| Course plan, numerical evidence, p. 16 | [19–26](../Slide/Modulo_06/Modulo_06_en.pdf#page=19) | 9–12 |
| Lecture 11, relaxation to 50 and accumulation of error | [29](../Slide/Modulo_06/Modulo_06_en.pdf#page=29) and [35–40](../Slide/Modulo_06/Modulo_06_en.pdf#page=35) | 14, 17–19 |
| AMM 05, tank balances | [51–56](../Slide/Modulo_06/Modulo_06_en.pdf#page=51) | 25–27 |
| Course plan, feedback delay, p. 18 | [63–65](../Slide/Modulo_06/Modulo_06_en.pdf#page=63) | 31 |
| Lecture 11, weekly logistic growth | [68–71](../Slide/Modulo_06/Modulo_06_en.pdf#page=68) | 33–34 |
| Course plan, residual experiment, p. 19 | [72–83](../Slide/Modulo_06/Modulo_06_en.pdf#page=72) | 35–40 |

Slide 20 contains four internal links to slides 21–24. Each target has a return link. Check these destinations if the sequence changes. The two extra site drawings for steps one and five are exported alongside the topic figures. Run `python3 Sorgenti/euler_figures.py` only when regenerating the TikZ source from the diagram program.

The laboratory includes equivalent checks in Python and R. The [exercise index](../Laboratorio/README.md) maps their functions to the booklet. The numerical results are calculated from the stated models.

The 84 TikZ drawings include separate tables for exercises 9, 12 and 19. The blue curve on slides 66–67 samples the level set through (1.2, 1) by bisection on rays from the centre. The amber line uses simultaneous Euler steps. Lecture 11, *Euler Steps and Stability*, is on PDF pp. 391–410 of the complete course. Internal pp. 5–10 cover relaxation to 50. Page 11 uses a different starting fraction. The stability disc appears on p. 12, the weekly logistic example on pp. 16–18 and the differential residual on p. 19. Page 13 subtracts the numerical step from the exact state. The signed defect in this edition has the opposite sign. The earlier English AMM 02 is available at the link above.
