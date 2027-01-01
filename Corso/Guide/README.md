# Fifteen meetings

[Calendar](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#calendar) · [Teaching guide](Teaching_guide.pdf) · [Student problems](Problems.pdf) · [Worked solutions and marking criteria](Marking_guide.pdf)

The schedule follows the 38-hour course calendar. Meetings 01–10 alternate lectures with problem classes. The Euler lecture on 15 March closes the differential equations sequence. In meetings 12–15 the lecturer works through the machine learning and quantum examples. The timetable assigns the two-hour meetings to G.052 and the three-hour meetings to SA.115 Paolo VI. Students can use all ten practice books independently. Page selections are independent of topic tags. The two optional ten-point cases extend the ten-point price exercise. The solutions are public, so use fresh data for a closed assessment.

## Student workbook

[Interactive worksheets](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#workbook) · [Student PDF](Student_workbook.pdf) · [Solutions](Workbook_key.pdf)

Each worksheet number equals its calendar meeting and its student PDF page. Three worked solutions share each page of the separate key. The browser checks the multiple-choice answer and offers the two worked calculations for comparison after an attempt. Written responses are never sent to a server. They stay in session storage for this tab, or in memory if storage is unavailable. Save my work exports the current worksheet and the student's own responses as plain text.

[My work](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#notebook) collects all 15 worksheets and the corresponding experiments. Ask students to save a JSON progress file before closing the tab. When the class resumes, they can open the file, compare drafts and select which entries to import. A checked choice records the outcome of that question alone. Students can revisit the relevant slide before trying again.

Edit [workbook.js](workbook.js) to change a task, option or explanation. Each option pairs the displayed answer with its feedback. Each choice has a stable zero-based index in `options`. The field `correct` gives the index of the answer and `order` lists the indices to display as A, B and C. Change `order` to move an option. Keep the underlying indices fixed so a saved choice retains its meaning. Regenerate both PDFs and run `python3 strumenti/check_guide.py --pdf` after an edit.

## Written practice

[Final problems](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#assessment) uses the printed questions and solutions. Students can assess work done on paper or in the browser. Each of the 30 marks has a separate check. An unchecked step is still pending. The total for each case appears after all ten checks, and the full result after all thirty.

The [review questions](review.js) give each item a title, one criterion per point, a meeting and slide, and a second problem with a short solution. Keep the labels A1 through C4 in paper order. For example, [A2](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#assessment/A/2) changes the step to nine months. Ask students to explain why the price crosses the target at every step yet still converges. Corrections can be written separately from the original argument.

Both PDFs link directly to the exercises. After editing a prompt or its marks, rebuild the handouts and run `python3 strumenti/check_guide.py --pdf` to verify the correspondence.

## Revision

[Practice sheets](Revision.pdf) · [Worked calculations](Revision_key.pdf) · [Revision online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#revision)

The first five pages follow the 15 meetings, three worksheets to a page. The remaining four cover the 12 written questions. Both handouts use the same order. For a short exercise after the class on census dates, use [B2](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#revision/B2) on page 7. Ask for the distance between two intervals and then the number of integer readings in their overlap. An interval from 398 to 402 has length four and contains five integers.

The [revision data](revision.js) supply both handouts and the two checks per topic. Retain the identifiers W01–W15 and A1–C4 when editing. The lecture references come from the corresponding worksheet or written review. After editing, regenerate the handouts and run `python3 strumenti/check_guide.py --pdf`.

## Course map

Each page of the [printable map](Course_map.pdf) starts with one modelling question. Follow the four blue links to the meetings or go directly to the slides, notes and exercises. The final problem uses new data. The worked answer appears under **Compare your reasoning** on the [course website](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#map).

[paths.js](paths.js) gives the steps in teaching order. Each step contains the module, slide page, meeting and instruction. A step can point to the second slide of a study topic. The figure field is the zero-based index of the step that supplies the TikZ diagram. The paper copy uses a light palette. Keep the path order stable because it determines the PDF page numbers.

After changing a topic or an exercise title, run `python3 strumenti/course_index.py` from the repository root. The [index](course_index.js) takes its questions from the module topic lists and its exercise titles from the TeX problem books. Run `python3 Corso/Guide/print.py` to refresh the handouts and `python3 strumenti/check_guide.py --pdf` to verify the pages, dates, links and index.

## Editing the route

- [meetings.js](meetings.js) supplies both the website and the printable guide. Each block contains minutes, the board instruction, slide pages and exercise numbers. Keep the assigned array in JSON syntax.
- [problems.js](problems.js) contains the marks, prompt, answer and scoring criteria for each part. The student PDF omits the last two fields.
- [compare.py](compare.py) reads the module 08 and 10 experiments and saved coefficients. It writes [results.js](results.js). Run `python3 Corso/Guide/compare.py --check` from the repository root to verify the saved results. No optimisation of neural or circuit weights is needed.
- The [course portal](../../sito/teaching.js) uses the current module numbers. The previous edition retains its separate catalogue and fragments.

## Rebuilding the handouts

Run `python3 Corso/Guide/print.py` with ReportLab and PyMuPDF installed. The script reads the bundled IBM Plex and Chakra Petch fonts. Set `AMM_FALLBACK` to the path of DejaVuSans.ttf if the system font is outside its standard Debian location. The guide contains one calendar page followed by one page per meeting. The two assessment handouts contain one page per case.

To rebuild the home plot from [TikZ](lake.tex), change directory to `Corso/Guide` and run the following commands. The SVG contains only vector paths.

```sh
xelatex -no-shell-escape -halt-on-error lake.tex
python3 -c "import fitz, pathlib; f=fitz.open('lake.pdf'); pathlib.Path('lake.svg').write_text(f[0].get_svg_image(text_as_path=True))"
```

## Comparisons across meetings

In the [spring experiment](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#oscillator), start from the state (1, −1) of Module 05, slide 61. At the first sample, record the sign of the exact energy change and compare the Euler values at 16 and 256 steps. Now change the initial velocity to zero as in worksheet 09. Finally remove the force as in Module 06. In this last case all the computed energy gain is numerical error.

For the [two tanks](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#path/transfer) compare three trials. First fix the half-life at four minutes and double both volumes. Next keep the flow fixed and double only the second volume. Finally return to 100 L per tank with a flow of 10 L/min each way and take one five-minute step. State which conclusions follow from the total dye mass alone. Worksheet 10 changes to accounts and years. Its rate has units per year.

## Numerical conventions

The annual lake uses K = 600 and N(0) = 150. The separate weekly example uses K = 100 and N(0) = 20. Stock equals capacity times fraction. Signed errors use prediction minus reference. In Module 06 use Euler minus exact, including the defect of a step started at the exact stock. For the linear lake a second annual update gives +8.4384 inherited and +9.4274 new, or +17.8658 fish. Crossing dates use piecewise linear interpolation for Euler and 365 days per year.

In [meeting 12](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#session/12), the 20 equation tests use midpoints 0.1, 0.3, …, 3.9. The 400 reserved midpoints start at 0.005. Neither grid samples the excess of 12 fish at 0.05. The [grid experiment](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lab/12) changes the number of midpoint tests. Revision W12 changes the frequency and capacity. The [loss experiment](../07/index.html#observations) scores the three synthetic counts separately before meeting 13.

The inverse comparison fixes the initial count for the two analytic fits. The network penalises initial, observation and equation errors. Held-out RMSE uses each excluded observation once. The log fit here fixes the intercept, whereas slide 26 in module 08 interpolates two log odds. The circuit comparison reports all starts in order of training loss. The 400 checks cover the training interval. Year six is outside it.
