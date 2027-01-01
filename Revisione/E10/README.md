# E10 · A circuit for the logistic curve

[Course review](../README.md) · [128 page pairs](pages.md) · [56 study questions](topics.md) · [Exercise changes](exercises.csv) · [Retained wording](retained.csv) · [Study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/10/index.html)

The opening calculation takes 150 fish out of 600 and asks for the speed of a rotation that follows the growth law. The weekly example then gives a counterexample. An angle fitted to two endpoints gets the middle count right while missing its slope. The last calculation uses two growth laws that agree at three censuses and give different answers at a deadline.

## Reading record

Read all 106 slides with their notes, then the forty tasks separately from the methods, pitfalls and checks. Compare each of the 16 board examples with its printed version. The [page register](pages.md) records the check at every address. Against the [previous edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/7ea0210b66fecc62323b53efe65d3cfd2acb635c) the rendered pages changed on 58 slides, 106 notes, 17 practice sheets and 21 solution sheets. Source and bookmark edits may leave a rendering unchanged.

The catalogue has 35 changed bookmark labels. The six index notes now give a calculation or a question about the selected part. The worked answers identify a specific mistake for each exercise. Nineteen printed prompts changed. Twenty-six new TikZ drawings bring the total to 107. Online, 37 questions and 33 answers changed. Search for `Exercise 2` to find just its two entries. The sixteen board diagrams appear when the reader opens the solution. The [33 retained matches](retained.csv) give authorship, source details, index instructions or checks shared by the notes and exercise books.

## Findings and checks

| Location | Problem | Revision and independent check |
| --- | --- | --- |
| M09 p. 83 to M10 pp. 3–12 | A fresh state at each date could be confused with one evolving sample. The derivation of the angular speed needs a nonzero sine. | Specify the initial state, the principal interval and the two constant solutions. At one quarter of capacity, angular speed √3/4 gives fractional slope 3/16 at unit rate. |
| pp. 7–12 and 85 | Rounding the angular speed before differentiation gave a different last digit in the laboratory. The line uses a future count. | Calculate the endpoint angle difference before rounding. At week two the line gives 16.08753 individuals per week against 17.32868. Only the subsequent fit reserves week four. |
| pp. 13–34 and exercises 9, 13–16 | The sign of the interference term depends on the final gate. Removing fixed phases can leave equivalent sets of coefficients. | Use the lower row of the final y rotation. With balanced outer gates the output is cos²(b/2). At zero phases only the two sums of slopes and offsets survive. Exercise 14 supplies the input, offsets and capacity. |
| pp. 35–46 | A shift of the date can move more than one gate. A parameter can occur twice. | Two adjacent rotations by q give sin² q. Shifting both by a quarter turn gives identical readings at either shift, yet the derivative is one at π/4. Sum the separate derivatives. Test the Bloch velocity and the shifted results against centred differences. |
| pp. 47–54 and exercises 23–26 | The two clocks, initial penalties and test grids have different roles. | Fit thirteen weekly residuals and twenty annual residuals in separate experiments. The initial error has weight one in both. Multiplication by 200 gives even training dates and odd test dates in the annual problem. |
| pp. 55–67 | A low fitting loss does not guarantee a positive slope in year six. | Rank by loss inside each law and model. Keep the coefficients of constant-rate start 59 fixed. Its slope changes sign near year 5.454304. At year six the signed error is −9.94 fish. |
| pp. 68–75 | Equal stocks at even years can hide unequal rates. A bound on the continuous residual needs a uniform hypothesis. | Integrate the seasonal coefficient. At year two it is 0.6 against 1 for the constant law. For exercise 36 the bound is 0.06(exp(4) − 1) fish. A set of twenty residual values cannot establish that bound. |
| pp. 76–81 and laboratory | A sampling standard deviation can be smaller than the error against the analytic stock. Substitution of an observed frequency biases the quadratic growth term. | [Compute both contributions](../Confronti/readout.md). The seasonal example at year 0.935 gives SD 0.999015 and root mean squared error 1.008188 fish at 90,000 shots. The 181,000 preparations on p. 80 refer to one loss at 1,000 per setting. |
| pp. 82–83, meeting 15, worksheet and exercise 40 | Choosing a date and testing a reading are separate decisions. | For 450 fish the cumulative growth must reach ln 9. The constant and seasonal laws reach it at 2.197225 and 2.319849 years. A year-one reading of 305 with error at most 15 rules out both. The separate exercise uses 315 and a bound of ten, admitting only the seasonal prediction. |

## Computational evidence

The replay rejects damaged run records, unknown growth laws and unsupported rotation axes. Euler interpolation now takes the correct initial fraction and speed on the weekly clock and requires a step that partitions the interval. Analytic checks remain active under Python optimisation.

Two fresh runs with NumPy 2.3.5, SciPy 1.17.0 and one BLAS thread reproduced both [the 22 fitted records](../../Corso/10/Laboratorio/runs.csv) and [the 800 annual comparisons](../../Corso/10/Laboratorio/comparison.csv) byte for byte. Sixteen of the twenty annual runs reached the evaluation limit. The weekly circuit used 91 function evaluations. The results describe these classical simulations.

| Check | Result |
| --- | --- |
| [Printed and digital editions](check_review.py) | 256 vector pages and 793 internal links in the module build. The register, source archive, 47 links to 21 earlier pages, board calculations, guide and worksheet agree. |
| [Replay and invalid data](check_fits.py) | Normal and optimised Python agree on the report and both replays. All 24 malformed files were rejected. |
| [Angles, clocks and forecasts](check_math.py) | 361 phase settings, all 22 runs, both grids, the change in slope and both target dates checked. |
| [Browser](check_browser.py) and [local study page](../../Corso/10/sito/check_site.py) | 56 figures, 40 exercise searches, 601 stock settings, 161 weekly dates, seven experiments and meeting 15. The narrowest tested viewport was 320 pixels. |
| [Two populations](../Confronti/check_lakes.py) and [sampling](../Confronti/check_readout.py) | 3,200 annual interpolations, 79 inverse predictions, 66 exact binomial checks, 3,200 stock tables, 2,010 forecasts and 250 pairs of measurement budgets. |

Run these commands from the repository root with PyMuPDF and Playwright installed. The browser scripts accept `CHROMIUM` as an executable path.

```sh
python3 -B Revisione/E10/check_fits.py
python3 -B Revisione/E10/check_math.py
python3 -B Revisione/E10/check_review.py
python3 -B Corso/10/sito/check_site.py
python3 -B Revisione/E10/check_browser.py
python3 -B Revisione/Confronti/check_lakes.py
python3 -B Revisione/Confronti/check_readout.py
python3 -B Revisione/Confronti/check_transitions.py
python3 -B strumenti/controlla.py --pdf
```

## Sources and limits

The supplied *Programma_equazioni_differenziali.pdf*, pp. 1 and 3, assigns the meeting of 30 March to a rotation, a second axis, optimisation using the residual and comparison with the exact solution and PINN. The four blocks retain 40, 45, 45 and 50 minutes. The [guide](../../Corso/Guide/Teaching_guide.pdf#page=16) and [worksheet](../../Corso/Guide/Student_workbook.pdf#page=15) use the same deadline. The [source map](../../Corso/10/Sorgenti/README.md#finding-an-earlier-example) distinguishes the two experiments.

The collected *Differential Equations Complete Course*, PDF pp. 478–502, contains all 25 pages of Marzio De Corato’s Lecture 15, *A Circuit for Logistic Growth*. The page numbers in the teaching notes are local to that lecture. The initial weekly coefficients and training record are on p. 18. The forecasts are on pp. 19–20. The annual experiment uses the AMM code and saved data. [E15](../Confronti/editions.md) matched the separate lecture to the collected volume. The authoring record confirms the six weekly circuit coefficients and 91 evaluations. The earlier proposal and the detailed optimisation history remain separate from this check.

For matrix conventions see IBM Quantum on [y](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.library.RYGate) and [z](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.library.RZGate) rotations. The shift identity follows [Schuld et al.](https://arxiv.org/abs/1811.11184). For the differential-equation setting see [Kyriienko, Paine and Elfving](https://arxiv.org/abs/2011.10395). The [solver documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html) defines the cost, stopping codes and evaluation counts.
