# Building Module 04

For viewing, use the four PDFs and the offline home page directly. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

From the extracted module directory run

```sh
bash build.sh 04
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_04_en.tex](Modulo_04_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Selected AMM drawings and the shared TikZ commands. |
| [comune/balances.tex](comune/balances.tex) | Thirty-seven additional vector drawings, including the exercise plots for E9, E11 and E36. |
| [balance_figures.py](balance_figures.py) | Optional source for the new diagrams. Running this overwrites the preceding file. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_04_Practice.tex](AMM_04_Practice.tex) and [AMM_04_Solutions.tex](AMM_04_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_04/verify.py) records the current structure. The notes inherit the lecture outline during the web export.
