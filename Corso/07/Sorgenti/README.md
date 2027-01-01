# Building Module 07

For viewing, use the four PDFs and the offline home page directly. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

From the extracted module directory run

```sh
bash build.sh 07
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_07_en.tex](Modulo_07_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Shared command for placing a named TikZ diagram. |
| [comune/networks.tex](comune/networks.tex) | 93 TikZ figures and tables, including twelve specific to exercises. |
| [network_figures.py](network_figures.py) | Generator for the 93 diagrams and tables. Running this overwrites the preceding file. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_07_Practice.tex](AMM_07_Practice.tex) and [AMM_07_Solutions.tex](AMM_07_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_07/verify.py) records the current structure. The notes inherit the lecture outline during the web export.


## Finding an earlier example

| Earlier source | Revised pages | Exercises |
| --- | --- | --- |
| [AMM 06, the lake and the two interpolants](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/06/Slide/Modulo_06/Modulo_06_en.pdf#page=78) | [3–4](../Slide/Modulo_07/Modulo_07_en.pdf#page=3), [11–12](../Slide/Modulo_07/Modulo_07_en.pdf#page=11) | 1, 5 |
| Marzio De Corato, Lecture 12, *Physics-Informed Neural Networks*, pp. 3–6, 10–16 and 18–20 | [5–10](../Slide/Modulo_07/Modulo_07_en.pdf#page=5), [33–36](../Slide/Modulo_07/Modulo_07_en.pdf#page=33), [67](../Slide/Modulo_07/Modulo_07_en.pdf#page=67) | 2–4, 16, 32 |
| Course plan 07.1 and 07.2, three units and two interpolants | [3–24](../Slide/Modulo_07/Modulo_07_en.pdf#page=3) | 1–11 |
| Course plan p. 5 and Lecture 12 p. 15, equation, initial and observation terms | [35–44](../Slide/Modulo_07/Modulo_07_en.pdf#page=35), [83](../Slide/Modulo_07/Modulo_07_en.pdf#page=83) | 17–21, 39–40 |
| Lecture 12, p. 21, the interval estimate | [47–50](../Slide/Modulo_07/Modulo_07_en.pdf#page=47) | 23–24 |
| AMM logistic experiment, forward runs | [57–66](../Slide/Modulo_07/Modulo_07_en.pdf#page=57), [68–77](../Slide/Modulo_07/Modulo_07_en.pdf#page=68) | 28–31, 33–37 |

Slide 20 contains four internal links to slides 21–24. Each target has a return link. Run `python3 Sorgenti/network_figures.py` from the module directory to regenerate the diagrams from the [stored fits](../Laboratorio/runs.csv). This requires the sibling [laboratory program](../Laboratorio/pinn.py). All original diagram sources are TikZ. The web previews come from the compiled pages.

Lecture 12 occupies PDF pages 411–433 in the complete course. Its slide numbers run from 1 to 23. The plan calls the lesson *From Population Data to a PINN*. The weekly fourth-week prediction comes from slide 20, after the rounded coefficients on slide 19. The laboratory recalculates the starting loss and tests the effect of rounding one bias. The full weekly vector in the lecture sources matches the [weekly forward record](../../10/Laboratorio/runs.csv) in Module 10. All fifteen archived fits use years. See the [experiment protocol](../Laboratorio/README.md) for the distinction between the equations, the initial datum and the validation values.
