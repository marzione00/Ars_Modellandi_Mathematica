# Building Module 02

In a full repository checkout, use the four PDFs and the offline home page directly. The source archive requires a build first. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

From `Corso/02` run

```sh
bash build.sh 02
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_02_en.tex](Modulo_02_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Selected AMM drawings and the shared TikZ commands. |
| [comune/lake.tex](comune/lake.tex) | Twenty additional vector drawings. |
| [lake_figures.py](lake_figures.py) | Optional source for the new diagrams. Running this overwrites the preceding file. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_02_Practice.tex](AMM_02_Practice.tex) and [AMM_02_Solutions.tex](AMM_02_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

Run `python3 Sorgenti/lake_figures.py` before building if the Essex data or plot definitions change. The script generates 20 diagrams, including the comparison for 1816. The other 89 drawings are in `comune/grafici.tex`.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_02/verify.py) records the current structure. The notes inherit the lecture outline during the web export.

## Source editions

The teaching notes give 90 links to specific pages in the three earlier English slide decks under `Slide/`. The references to Marzio De Corato, *Differential Equations*, use the printed lecture numbers in the course compilation. Lecture 03 spans printed pages 1–27 (PDF pages 166–192) and Lecture 04 spans printed pages 1–36 (PDF pages 193–228). The latter contains thirteen worked examples. Exercise numbers E1–E40 refer to this module's own booklets. The compilation is a separate reference and is not included in the distribution.
