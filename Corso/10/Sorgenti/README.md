# Building Module 10

For viewing, use the four PDFs and the offline home page directly. For rebuilding, use Bash, XeLaTeX with Beamer, PGF/TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and the standard LaTeX packages. Python 3 and PyMuPDF provide the vector export and quality checks. Install PyMuPDF in the Python environment that runs the build.

Extract the full [source archive](../../../Sorgenti.zip) and keep its directory structure. The final check follows the links from the study page to the course home page two levels above the module. From the extracted root run

```sh
cd Corso/10
bash build.sh 10
```

The build copies the source tree to a temporary directory, runs three lecture passes, one notes pass and two passes for each booklet. It refreshes the four PDFs, the note bookmarks, the site figures, the topic data and the numerical output. The last step checks the PDF links, page ranges, page boundaries, paired contents, figure types and local paths. Shell escape is disabled. Save a copy of any edits to generated files before rebuilding.

## Editing the material

| File | Contents |
| --- | --- |
| [Modulo_10_en.tex](Modulo_10_en.tex) | Lecture and instructor notes. Edit both in the same frame. |
| [comune/grafici.tex](comune/grafici.tex) | Shared command for placing a named TikZ diagram. |
| [comune/circuit.tex](comune/circuit.tex) | 107 TikZ diagrams and tables, including 26 drawn for individual exercises. |
| [circuit_figures.py](circuit_figures.py) | Optional source for the new diagrams. Running this overwrites the preceding file. |
| [comune/marchio.tex](comune/marchio.tex) | TikZ source for the AMM mark. Its compiled PDF is included. |
| [comune/problems.tex](comune/problems.tex) | Prompts, methods, errors, checks and cross-references shared by both booklets. |
| [comune/book.tex](comune/book.tex) | A4 page layout, contents, reference sheet and answer switch. |
| [Site data](../sito/topics.json) | Topic labels, ranges, figure pages, questions, answers and exercise references. |

The student and instructor entry points are [AMM_10_Practice.tex](AMM_10_Practice.tex) and [AMM_10_Solutions.tex](AMM_10_Solutions.tex). The slide master uses IBM Plex Sans, IBM Plex Mono, Chakra Petch and Latin Modern Math. Source figures are all mathematical drawings. The site uses SVG exports from the same PDF pages.

If you reorder the lecture, update the indexes, the page references in both source files and the website data. The test in [verify.py](../Slide/Modulo_10/verify.py) records the current structure. The notes inherit the lecture outline during the web export.


## Finding an earlier example

Marzio De Corato’s Lecture 15, *A Circuit for Logistic Growth* (CC BY-NC 4.0), supplies the weekly problem. The title follows the opening page of Lecture 15 in *Differential Equations Complete Course*, pp. 478–502. Page numbers in the table are local to the lecture. The course proposal and the AMM logistic experiment supply the four-year lake, the annual grid, the two growth laws and the solver settings.

| Starting point | Revised slides | Exercises |
| --- | --- | --- |
| Lecture 15, pp. 3–7. Rotation and a weekly count | [3–12](../Slide/Modulo_10/Modulo_10_en.pdf#page=3) | 1–6 |
| Lecture 15, pp. 8–13. Two axes and interference | [13–24](../Slide/Modulo_10/Modulo_10_en.pdf#page=13) | 7–11 |
| AMM experiment. Four annual rotations and three phases | [25–34](../Slide/Modulo_10/Modulo_10_en.pdf#page=25) | 12–16 |
| Lecture 15, pp. 14–16. Angle shifts and time derivatives | [35–46](../Slide/Modulo_10/Modulo_10_en.pdf#page=35) | 17–22 |
| Lecture 15, pp. 17–20. Weekly training and prediction | [47–50](../Slide/Modulo_10/Modulo_10_en.pdf#page=47) | 23–24 |
| AMM experiment. A shared annual loss, exact solution and Euler interpolation | [51–65](../Slide/Modulo_10/Modulo_10_en.pdf#page=51) | 25–31 |
| Two further years with the same coefficients, then a separate seasonal fit | [66–75](../Slide/Modulo_10/Modulo_10_en.pdf#page=66) | 32–36 |
| Lecture 15, pp. 21–23. Sampling precision and cost, followed by a survey decision | [76–83](../Slide/Modulo_10/Modulo_10_en.pdf#page=76) | 37–40 |

Slide 20 links to three phases and a comparison. Each of slides 21–24 links back to the choice. The sixteen class frames lead to the corresponding exercises through the [directory](../Slide/Modulo_10/README.md).

From the extracted module directory, run `python3 Sorgenti/circuit_figures.py` to regenerate the diagrams from the saved model coefficients. Then run `bash build.sh 10`. If you replace the fits, review the numerical examples in the lecture and booklets as well. The build replays the saved data without running the optimiser.
