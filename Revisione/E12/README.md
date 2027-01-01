# E12 · Laboratory calculations and exports

[Scope](../05_Coverage.md) · [Q01–Q04](../questions.md) · [Four estimates](../Confronti/inverse.md) · [Module 08 laboratory](../../Corso/08/Laboratorio/README.md)

## Two different uses of the middle census

On pp. 21–34 of Module 08, cover the second census. The outer counts 282 and 518 determine a line in log odds. Its extrapolation gives 149.636674 fish at year zero. The initial reading of 150 therefore changes the slope if it is imposed exactly. The [first CSV](../../Corso/08/Laboratorio/predictions.csv) gives four answers before rounding.

| Fit | Initial count | Year two, fish | Prediction minus 432, fish |
| --- | ---: | ---: | ---: |
| Free log odds | 149.636674 | 421.791367 | −10.208633 |
| Fixed log odds | 150 | 421.872341 | −10.127659 |
| Direct fit in fish | 150 | 421.747780 | −10.252220 |
| Inverse network, seed 37 | 149.960679 | 421.750310 | −10.249690 |

The last two forecasts round to the same hundredth. Their difference is 0.00253042 fish. Seed 37 minimises the recorded loss for the omitted middle observation. All five starts used 1,500 evaluations. Status zero records exhaustion of that budget.

On pp. 59–60 and in Exercise 29 the network uses all three counts. Its best recorded run starts from seed 23. The [second CSV](../../Corso/08/Laboratorio/errors.csv) separates the 400 grid dates from the exercise. At year two the comparison is with the generating curve. From the printed numbers the stock errors in fish add to 1.124408 + 0.233815 = 1.358223. Subtraction before rounding gives 1.358224. The largest sampled absolute stock error occurs at 1.985 years and the largest absolute equation residual at 2.555 years. The units are fish and inverse years respectively. The 400 dates have spacing 0.01 years and omit year two. For 299 of them the two stock errors have opposite signs. Squaring their sum retains the cross term.

## Evidence by module

| Module | Material and calculation | Result |
| --- | --- | --- |
| 01 | Complex roots, phase, iteration and the qubit example | The archived program reproduces the printed values with assertions enabled. |
| 02 | Both Essex columns, spacing and the sign of the recovered capacity | The 21 register entries match M08. Both readers now reject repeated, missing or unordered years. |
| 03 | Depletion, harvest, forcing and resonance | The limiting cases and the maximum response test pass. |
| 04 | Transfers, events and conserved quantities | The program reproduces the tank trajectories and the event checks. |
| 05 | Batch and distributed releases | Regeneration reproduces the complete schedule, including stream minus batch. |
| 06 | Computed minus exact | [Python and base R](../Confronti/check_euler_languages.py) agree on 23 census rows, 19 error budgets, 41 trajectory pairs, 840 slope residuals and 72,588 states on twelve delay grids. |
| 07 | Known rate and 15 fits | The weekly forward row from M10 gives 79.99756028. Rounding the weights first gives 79.99757256. |
| 08 | 25 fits, the two CSV files and Exercise 29 | [Base R](../Confronti/check_inverse_exports.R) independently reconstructs all four estimates and all 401 rows. The largest residual difference is below 2 × 10⁻¹⁶ per year. |
| 09 | Phase and measurement | The phase CSV has 25 settings. At zero and π the coherent probabilities are 0 and 1. Measurement between the gates gives 1/2 in both cases. |
| 10 | 22 fits, sampled readout and annual stock | The 800 annual comparison rows reproduce exactly. [Sampling checks](../Confronti/check_readout.py) cover 66 binomial moments, 3,200 stock tables and 2,010 forecasts. |

## Reproduction and safeguards

Run [check_labs.py](check_labs.py) from the repository root with standard Python. It reads the laboratory files from `Sorgenti.zip` into a temporary directory, compares their bytes with the distribution, reruns the ten programs and regenerates five CSVs. The ten standard outputs matched the ten reference files. Damaged copies tested 24 header, duplicate and truncation faults, three false losses and four corrupt guide records. The guide now checks the type, size and numerical content of saved results. Its loss values come directly from the same CSV. The M08 reader checks the residual norm so a small fictitious loss cannot pass through an absolute tolerance on the squared norm. Programs that rely on assertions stop with an explanation if Python has disabled them.

The fresh `--fit` runs used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 with one linear algebra thread. The three files with 15, 25 and 22 rows respectively matched the distributed coefficient files byte for byte. Several forward fits recur across modules. Other numerical libraries can stop in different places. The base R checks used R 4.5.0.

[Experiment 13](../Confronti/check_exports13.py) now labels the prediction and its signed reference in fish. All 61 single settings and 3,721 pairs were checked in CSV and text. [Browser downloads](check_downloads.py) verified twelve further files at widths of 320, 768 and 1,280 pixels. Changing the omitted year clears the earlier answer. The [error grid check](../Confronti/check_error_grid.py) compared all 40,025 slider readings and 25 RMS values. These tests accept the prepared site directory as an optional argument. Use Playwright with Chromium for the browser checks.

E15 recovered the weekly inverse coefficients. [Repeating the two calculations](../Confronti/README.md#why-the-inverse-results-differ) gives the same printed rate of 0.6931471816 per week. A separate week-two evaluation reproduces the stored vector and the forecast of 79.99737434 individuals. Taking the week-two value from the grid instead gives 79.99737706. Both replays use the full budget of 5,000 evaluations. The original inverse termination status remains undocumented.
