# Lot 07 · Physics-informed neural networks

[Study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/07/index.html) · [Meeting 12](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#session/12) · [Paired reading record](pages.md) · [Study questions](topics.md) · [Laboratory protocol](../../Corso/07/Laboratorio/README.md)

## Scope and sequence

The [second reading](../E07/README.md) gives the current page and question registers. This report preserves the findings of the first reading. The review covers 106 slides with their 106 teaching notes, 22 student pages with 22 corresponding solution pages, 40 exercises, 16 board examples, 56 study questions, the seven browser experiments, the Python laboratory and meeting 12. The comparison starts at [the published edition following lot 06](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/f0528fc8188d2c3f5634fef898894c3ada69bff2/Corso/07). The page numbers and topic identifiers are stable. The rendered differences cover 49 lecture pages, 51 note pages, 20 practice pages and 20 solution pages.

The course plan on p. 5 asks for a neuron, the chain rule, an equation residual, separate initial and observation terms and a transition to estimating a parameter. Meeting 12 now starts from the five censuses in M06. Students compute the slope of a hand network, find an error missed by every training date, take one gradient step and ask what a later observation could identify. The four blocks retain 40, 45, 45 and 50 minutes.

## Findings and checks

**Verified** covers 07.01–07.12, including the distinction between printed and quoted results in 07.06. [E15](../Confronti/README.md#why-the-inverse-results-differ) subsequently checked the full weekly vector against the lecture archive. The [cross-module register](../questions.md) retains the signed-error and unit checks for the final export.

| ID | Priority | Location | Correction | Check |
| --- | --- | --- | --- | --- |
| 07.01 | P1 | 3–12, 31–36, 67–68 | Distinguish measured stock, model rate and trial derivative. Reset capacity and clock at each change of model. | The weekly odds start at 1/4. The annual fraction starts at 1/4. These describe different initial stocks. |
| 07.02 | P1 | 13–30 | Define the neuron before combining units. Write the coefficient order and propagate the scale factor through the activation. | At year two the hand network gives (0.5, 0.15). Raising the first weight to 0.32 gives (0.5, 0.16). |
| 07.03 | P1 | 35–44, 81–83, reference sheet | Introduce the full objective and specify which observations entered each experiment. Separate an initial penalty from an imposed initial condition. | The two hand terms sum to 0.00738646. All fifteen forward fits set the later data weight to zero. Anchoring removes one free coefficient and one residual row. |
| 07.04 | P1 | 37–38, 45–50, worksheet 12 | Prove disjointness and the double zeros. Specify the range and the uniform hypothesis needed in the integrating-factor argument. | The training grid misses 12 fish. The reserved grid sees 11.706339 fish. Neither grid proves an interval bound. |
| 07.05 | P1 | 51–66, 72–75 | Separate the analytic time derivative from the parameter Jacobian. Compare twice the solver cost before opening reserved predictions. | The three winning seeds are 37, 59 and 59. All seasonal runs stopped at the evaluation limit. |
| 07.06 | P2 | 33–34, 67, E32 | Distinguish the reported week-four forecast from a numerical substitution using rounded coefficients. | The two give 79.997560 and 79.997573 respectively. Both are below 80. |
| 07.07 | P1 | 63–65, 74–80 | Put Euler and network stock errors on the same 400 dates. State the two different maxima and label extrapolation explicitly. | The seasonal absolute stock error peaks at 1.175 years on that grid. The largest absolute residual occurs at 0.005. |
| 07.08 | P2 | 81–83, E39–40 | State the direction of each difference. Make the denominator depend on which later counts enter the score. | Observed minus reference is −3.22 fish using the printed numbers. The opposite sign enters the data term before squaring. |
| 07.09 | P0 | Exercise figures and slides 86, 88, 90, 92 | Replace diagrams that answered a different problem. Generate twelve additional TikZ drawings and tables for E2, 7, 9, 11, 13, 16, 20, 21, 23, 30, 35 and 37. | The zero for E7 is at 1.5 years. E11 uses 0.32. E16 is a single-unit sigmoid. E30 starts at 120 and reaches half capacity at ln 4. |
| 07.10 | P2 | Course site and printed guide | Synchronise the board figures, exact exercise searches and question prompts. Keep the answer and diagram together until the student requests them. | All 16 board questions reopen with answers closed. Meeting, worksheet and grid experiment have separate routes. |
| 07.11 | P1 | Laboratory files | Validate coefficients, seeds, stopping records, training norms and interpolation limits. Score the three later counts on the unchanged hand network. | Check 12 combinations of weight and omitted count. Verify all embedded coefficients against the CSV. |
| 07.12 | P3 | Source notes and reading lists | Separate lesson titles in the plan from titles in the recovered lectures. Correct earlier source links and classify the seasonal data as a course experiment. | Follow M06 slides 73 and 78 for the different comparisons. See the source record below. |

## Three calculations to repeat

1. **The hand network.** At year two the trial has 300 fish and grows by 90 fish per year. The model requires 150 at this stock, giving a residual of −60 fish per year. The state error compares 300 with approximately 426.74 fish. Neither number is the discrepancy against a census. Year two belongs to neither of the two midpoint grids.
2. **The grid.** For $w=0.02\sin^2(10\pi t)$, both $w$ and $w'$ vanish at the twenty training dates. The [worksheet](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#workbook/12) asks about years 0.045, 0.05 and 0.10. The [grid experiment](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lab/12) changes the number of midpoint tests. Forty tests see the peak, eighty see half the peak. Written question C1 uses the same law. At year 0.15 the trial and exact slopes agree but the required slope at the trial height differs. Its revision variant uses capacity 750 and a peak of 30 fish. The separate revision problem W12 deliberately changes capacity to 500 and the perturbation to $0.03\sin^2(4\pi t)$.
3. **The later counts.** In the [loss experiment](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/07/index.html#observations) use $J=J_R+J_0+\lambda_D J_D$. Average the squared discrepancies in fractions over the included dates only. The fixed hand network gives $J_D=0.03581487$ for three dates and 0.04592240 after reserving year one. With zero data weight the forward score is unchanged in both cases. Estimating the growth rate belongs to M08.

## Sources and limits

- Marzio De Corato, *Differential Equations Complete Course*, Lecture 11, *Euler Steps and Stability*, PDF pp. 391–410. Internal pp. 7–12 and 13–19 settle [Q10](../questions.md). The earlier local defect on p. 13 has the opposite sign to the convention in [M06](../Modulo_06/README.md#sources-and-limits).
- Lecture 12, *Physics-Informed Neural Networks*, pp. 411–433 in that file. Internal pp. 3–6 compare counts and slopes, pp. 7–10 define the units and coefficients, pp. 11–13 carry out differentiation, pp. 14–17 separate the loss terms, pp. 18–20 give the weekly protocol and forecast and p. 21 controls interval error. The course plan calls the lesson *From Population Data to a PINN*.
- The printed weekly coefficients on p. 19 have limited precision. The initial loss 0.02963575 is reproducible. The full vector recovered during E15 gives 79.99756028 at week four. The weekly calculation is excluded from the count of fifteen independent reruns.
- The [reading list](../../Corso/07/README.md#reading) distinguishes the population model in Edwards, Penney and Calvis, fifth edition, pp. 76–79, from the method references. Lagaris et al. describe neural trial functions with imposed conditions. Raissi et al. use residuals and data in the objective. Baydin et al. explain forward differentiation. The [SciPy documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html) defines cost, termination and evaluation counts. The constant-rate problem in Emmert-Streib et al., section 4.2, uses different parameters.
- All fifteen annual fits were run again with NumPy 2.3.5 and SciPy 1.17.0. The output CSV matched the archived file byte for byte in the review environment. Different numerical libraries can change small residuals, rankings and stopping codes. A small training loss alone establishes neither global optimality nor a uniform error bound. The seasonal estimate at year six is high by about 1.876 fish even though its maximum sampled error through year four is 0.04251 fish.

## Reproduction

Run these commands from the repository root. The full rebuild uses XeLaTeX and PyMuPDF. The browser checks use Playwright and Chromium. Set `CHROMIUM` to a local browser executable when needed. The numerical review uses standard Python. Refitting separately requires NumPy and SciPy and a new filename.

```sh
python3 Corso/07/Sorgenti/network_figures.py
bash Corso/07/build.sh
python3 strumenti/course_index.py
python3 Corso/Guide/print.py
python3 strumenti/pacchetto.py
python3 Revisione/Modulo_07/check_math.py
python3 Revisione/Modulo_07/check_review.py
python3 Corso/07/sito/check_site.py
python3 Revisione/Modulo_07/check_browser.py
python3 strumenti/controlla.py --pdf
```

The [page record](pages.md) compares rendered content. The [question record](topics.md) links each study card to the appropriate page and exercise. The [source map](../../Corso/07/Sorgenti/README.md#finding-an-earlier-example) and [laboratory protocol](../../Corso/07/Laboratorio/README.md) identify the two sets of coefficients. The historical course files remain outside the public distribution.
