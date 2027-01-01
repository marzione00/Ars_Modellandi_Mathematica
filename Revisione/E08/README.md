# E08 · Forward and inverse problems

[Study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/08/index.html) · [128 paired pages](pages.md) · [56 study questions](topics.md) · [Exercise changes](exercises.csv) · [Retained passages](retained.csv) · [Four predictions](../Confronti/inverse.md)

This lot combines the first and second readings of Module 08. The comparison starts at [the E07 merge](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/78e7964d1dbdcc52b2055c39e73749123906d351). It covers 106 lecture pages with their notes, both 22-page booklets, 40 exercise pairs, the 56 online questions and their drawings, seven browser experiments, the numerical laboratory and the material used in meeting 13.

## Findings and checks

| Priority and location | Problem | Change and test |
| --- | --- | --- |
| P1 · 3–18, 60 and exercise 7 | The week-four observation was described as a fourth census. A note on the weekly fit repeated an annual error. | Derive the rate from weeks zero and two. Reserve the third count at week four. Reducing the week-two count to 48 lowers the forecast to 77.3154 individuals. |
| P1 · 19–34, 64 and exercise 12 | Fourteen notes repeated the fixed-intercept rule, even where the line joining years one and three had a free intercept. | The free line implies 149.64 at year zero and predicts 421.791367 at year two. Fixing year zero at 150 gives 421.872341. Varying the hidden count changes neither prediction. |
| P1 · 35–50 and exercises 18–23 | Exercise 21 displayed the objective from a different pair of slopes. The log-rate axis omitted the lower annual bound. | For B = 0.05 and C = 0.12 the unrestricted minimum is 2.4 and the constrained minimum is 2. The two-slope example gives 0.927355. Include ln(0.1) in the drawing. |
| P1 · 51–60 and exercises 25–29 | A discrepancy against the census, a numerical error against an exact trajectory and a slope residual could be read as the same quantity. Rounding changed the final digit. | At year two subtracting the printed stocks gives 1.124408 + 0.233815 = 1.358223 fish. Subtracting before rounding gives 1.358224. On the 400 reserved dates the stock error peaks at 1.985 years and the absolute slope residual at 2.555 years. |
| P1 · 61–67 and exercises 30–32 | The browser used the final scheduled census even after its removal. An interior omission was called a forecast. | With year three withheld the final retained census is year two. Only the omission of year three tests a later forecast. All 15 omission fits reached 1,500 evaluations. The three errors describe these runs at that budget. |
| P1 · 68–83 and exercises 33–40 | Exercise 35 lacked the candidate capacities. The historical output printed a later figure even for a rejected fit. | State 500, 600 and 900. At year three 526.31 is closest to 518. The five-year Essex estimate has negative capacity. For the ten-year estimate all 18 unused dates test interpolation. |
| P2 · 84–106 and study page | Generic index directions displaced worked checks. Some diagrams supplied unrelated data. Search for exercise 3 could include later exercises and reveal answers. | Give a mathematical check in each of the six index notes. Use 17 exercise-specific TikZ drawings. Check exact numbered searches and reveal the board diagram with its answer. |

## Publication material

The 35 revised slide titles agree with bookmarks and the central catalogue. The comparison of rendered PDFs found changes on 62 lecture pages, 106 notes, 17 practice pages and 21 solution pages. The [exercise register](exercises.csv) records 67 changed fields across the 40 problems, including 17 prompts. All 16 board problems share their five text fields and figures with the print files. The drawings are generated from [TikZ source](../../Corso/08/Sorgenti/inverse_figures.py).

The [topic register](topics.md) records 37 changed entries, with 33 revised questions and 34 revised answers. The E00 scan fell from 151 to 40 passages in Module 08. The retained repetitions are credits, source instructions and checks shared by the notes, board problems and solutions. The [meeting](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#session/13) keeps its two hours. Changes in the common handouts affect the teaching guide p. 14, student workbook p. 13, workbook key p. 5 and marking guide p. 2.

## Sources and limits

Marzio De Corato’s *Differential Equations Complete Course*, PDF pp. 434–455, contains Lecture 13, *Learning a Growth Rate*. Its local pp. 3–13 give the weekly counts and sensitivities. Pages 14–18 define a two-unit inverse experiment and report 0.7999737434 at week four. Pages 19–20 discuss uncertainty and assessment. The annual three-unit experiment uses separate data. The old course-plan page labels did not identify a reproducible source for those runs. The notes now point to the laboratory, the guide and the relevant pages of Modules 02 and 07.

E15 recovered the eight weekly inverse parameters in the authoring archive. [Evaluating the week-two observation separately](../Confronti/README.md#why-the-inverse-results-differ) reproduced every stored parameter and the reported forecast of 79.99737434 individuals. The earlier repeat that reused the grid entry gave 79.99737706. Both replays reached 5,000 evaluations. The original termination status is absent from the stored inverse result. The exact solution at the printed fitted rate gives 80.00000007. The forward record in Module 10 reproduces the separate Lecture 12 prediction of 79.997560 to six places.

For Essex the 21 register entries and 21 formula values agree with the two columns in [Verhulst’s 1838 table, translated by D. H. Delphenich, pp. 6–7](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/verhulst_-_law_of_population.pdf#page=6). The CSV agrees byte for byte with Module 02. The reconstructed curve uses register values. In 1816 and 1826 it differs from the registers by +1782.89 and −12.16 people. This comparison checks the published table, without claiming inspection of the original civil registers.

## Reproduction

From the repository root, rebuild with the [module instructions](../../Corso/08/Sorgenti/README.md) and [laboratory protocol](../../Corso/08/Laboratorio/README.md). A fresh run of all 25 annual fits under NumPy 2.3.5 and SciPy 1.17.0 reproduced the archived CSV byte for byte here. The order of near ties may vary with the numerical environment.

```sh
python3 -B Revisione/E08/check_math.py
python3 -B Revisione/Confronti/check_inverse.py
python3 -B Revisione/Confronti/check_clocks.py --inverse
python3 -B Corso/08/sito/check_site.py
python3 -B Revisione/E08/check_browser.py
python3 -B Revisione/Confronti/check_transitions.py
python3 -B Revisione/E08/check_review.py
python3 -B strumenti/controlla.py --pdf
```

The PDF checks use PyMuPDF. The browser checks require Playwright and Chromium. Set `CHROMIUM` to a local executable if needed. The comparison of the 61 starting stocks also requires Node.js. The module browser check in this directory accepts a staged site path. It visits all 56 topics at 320 pixels, varies the middle census over 71 values, checks all 25 stored runs and tests ten historical spacings. The module test covers four additional viewport widths. The [cross-module checks](../Confronti/README.md) include the error convention in Module 06 and the phase examples in Modules 09 and 10. The full reviews of those transitions, the guide and the archive remain in E11–E16.
