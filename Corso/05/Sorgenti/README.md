# Building Module 05

For viewing, use the four PDFs and the offline home page directly. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

From the extracted module directory run

```sh
bash build.sh 05
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_05_en.tex](Modulo_05_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Selected AMM drawings and the shared TikZ commands. |
| [comune/transforms.tex](comune/transforms.tex) | Thirty-three additional vector drawings. |
| [transform_figures.py](transform_figures.py) | Source for the additional diagrams. Run `python3 Sorgenti/transform_figures.py` before building if you change the drawings. Running this overwrites the preceding file. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_05_Practice.tex](AMM_05_Practice.tex) and [AMM_05_Solutions.tex](AMM_05_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_05/verify.py) records the current structure. The notes inherit the lecture outline during the web export.

## Original examples in the revised sequence

The supplied complete course contains Lecture 9 on PDF pages 339–359 and Lecture 10 on pages 360–390. Use these for the treatment of transforms, forcing and coupled systems. Lecture 10 has twelve exercises. Its numbering differs from the historical list below.

E15 checked all thirteen examples against the recovered [56-page lecture](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/blob/main/archivio/README.md#transforms) and the earlier English AMM edition. The original footer gives 57 as the total. The table counts physical pages.

The first thirteen exercise numbers follow Marzio De Corato’s original lecture (`95229f0fe9baa113973dedf54c30c4118c67eb3b/LaplaceTransform/lapalce_mod.pdf`, Advanced_calculus_and_stochastic_processes). Keep the numbers when moving from the lecture to the problem class. The page links below open the start of the corresponding calculation. Exercises 14–40 extend that sequence.

The earlier English AMM 06 covers Laplace transforms. The current Module 06 covers Euler’s method.

| Original example | Original pages | Earlier English AMM 06 | Revised lecture | Exercise | Solution |
| --- | --- | --- | --- | --- | --- |
| 1 | 27–28 | [35](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=35) | [43](../Slide/Modulo_05/Modulo_05_en.pdf#page=43) | [1](../Slide/Modulo_05/AMM_05_Practice.pdf#page=3) | [1](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=3) |
| 2 | 29–30 | [43](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=43) | [53](../Slide/Modulo_05/Modulo_05_en.pdf#page=53) | [2](../Slide/Modulo_05/AMM_05_Practice.pdf#page=3) | [2](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=3) |
| 3 | 31–33 | [55](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=55) | [69](../Slide/Modulo_05/Modulo_05_en.pdf#page=69) | [3](../Slide/Modulo_05/AMM_05_Practice.pdf#page=4) | [3](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=4) |
| 4 | 34 | [33](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=33) | [41](../Slide/Modulo_05/Modulo_05_en.pdf#page=41) | [4](../Slide/Modulo_05/AMM_05_Practice.pdf#page=4) | [4](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=4) |
| 5 | 35 | [39](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=39) | [49](../Slide/Modulo_05/Modulo_05_en.pdf#page=49) | [5](../Slide/Modulo_05/AMM_05_Practice.pdf#page=5) | [5](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=5) |
| 6 | 36 | [41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=41) | [51](../Slide/Modulo_05/Modulo_05_en.pdf#page=51) | [6](../Slide/Modulo_05/AMM_05_Practice.pdf#page=5) | [6](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=5) |
| 7 | 37 | [51](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=51) | [65](../Slide/Modulo_05/Modulo_05_en.pdf#page=65) | [7](../Slide/Modulo_05/AMM_05_Practice.pdf#page=6) | [7](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=6) |
| 8 | 38 | [47](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=47) | [57](../Slide/Modulo_05/Modulo_05_en.pdf#page=57) | [8](../Slide/Modulo_05/AMM_05_Practice.pdf#page=6) | [8](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=6) |
| 9 | 39 | [53](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=53) | [67](../Slide/Modulo_05/Modulo_05_en.pdf#page=67) | [9](../Slide/Modulo_05/AMM_05_Practice.pdf#page=7) | [9](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=7) |
| 10 | 40 | [52](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=52) | [66](../Slide/Modulo_05/Modulo_05_en.pdf#page=66) | [10](../Slide/Modulo_05/AMM_05_Practice.pdf#page=7) | [10](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=7) |
| 11 | 41 | [37](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=37) | [47](../Slide/Modulo_05/Modulo_05_en.pdf#page=47) | [11](../Slide/Modulo_05/AMM_05_Practice.pdf#page=8) | [11](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=8) |
| 12 | 42 | [45](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=45) | [55](../Slide/Modulo_05/Modulo_05_en.pdf#page=55) | [12](../Slide/Modulo_05/AMM_05_Practice.pdf#page=8) | [12](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=8) |
| 13 | 43 | [49](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf#page=49) | [59](../Slide/Modulo_05/Modulo_05_en.pdf#page=59) | [13](../Slide/Modulo_05/AMM_05_Practice.pdf#page=9) | [13](../Slide/Modulo_05/AMM_05_Solutions.pdf#page=9) |
