# Module 08 · Estimating a growth rate

Open the [seven browser experiments](../index.html#laboratory) or run `python3 Laboratorio/inverse.py` from the module directory. The script uses standard Python to read [runs.csv](runs.csv) and [essex.csv](essex.csv) and reproduce [results.txt](results.txt). The annual fish counts and the weekly example are synthetic. The Essex register series comes from Module 02.

## Repeat the fits

For fresh estimates, install NumPy and SciPy in a Python environment, then run

```sh
python3 Laboratorio/inverse.py --fit new.csv
python3 Laboratorio/inverse.py --read new.csv
```

Choose an unused path for the first command. The second command reads an existing set of coefficients. The stored computations used NumPy 2.3.5 and SciPy 1.17.0. Small differences in linear algebra can change the final parameters or the order of nearly tied runs.

## Protocol

1. Measure time in years and divide stocks by 600. Use the initial fraction 0.25 and the counts 282, 432 and 518 in years 1, 2 and 3. In the forward problem fix the rate at one per year and include no subsequent counts.
2. With s = t/2 − 1, add three terms of the form w tanh(a s + b) to a bias c. Differentiate with respect to time, including the factor 1/2. For each of the seeds 11, 23, 37, 47 and 59, draw nine normal coefficients with mean zero and standard deviation 0.6. Set c to 0.5. In inverse runs start the rate at 0.7.
3. At the 20 dates (j + 0.5)/5 for j from 0 to 19, divide the slope residuals by √20. Append the initial discrepancy. When m observations are retained, divide each fractional stock discrepancy by √m. Withholding a census removes its height from the loss. All runs keep the same differential equation and initial condition.
4. Use [SciPy least squares](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html) with a complex-step Jacobian, three stopping tolerances of 1e−12 and network coefficients bounded between −8 and 8. Bound the estimated rate between 0.1 and 2. The loss is the sum of squared residuals, twice SciPy’s cost. The reported evaluation budgets are 500 for the forward problem and 1,500 for each inverse fit.
5. For each case choose the lowest training loss. Only then compare to the known synthetic trajectory at 400 separate grid points (k + 0.5)/100 for k from 0 to 399. None of these dates is a training date or a census. The test grid measures numerical error against a known law. Withholding a census measures prediction error against an observation.

| Case | Selected seed | Annual rate | Prediction minus withheld count in fish |
| --- | --- | --- | --- |
| Forward | 37 | 1 prescribed | — |
| All counts | 23 | 1.000949 | — |
| Without year 1 | 23 | 1.000454 | +5.446809 |
| Without year 2 | 37 | 0.980364 | −10.249690 |
| Without year 3 | 59 | 1.020552 | +7.481758 |

The selected joint run stopped after 533 evaluations with loss 0.000037168472. Its maximum absolute error on the test grid was 1.359280 fish at year 1.985. All fifteen network fits with an omitted observation exhausted the evaluation budget (status 0). Interpret these predictions as results at that budget. They do not establish convergence or give a confidence interval.

## The omitted middle count

Use only 282 and 518 at years one and three. Transform each count N to ln[N/(600−N)]. The line through those two values implies an initial stock of 149.64. Fixing the initial stock at 150 constrains the intercept to −ln 3. If z is the change from this intercept, least squares gives (z₁ + 3z₃)/10. [Slide 26](../Slide/Modulo_08/Modulo_08_en.pdf#page=26) and [Worksheet 13](../../../index.html#workbook/13) use the free line first.

| Fit | Initial stock | Rate per year | Year two, fish |
| --- | --- | ---: | ---: |
| Interpolate two log odds | Implied | 0.981700 | 421.791367 |
| Least squares in log odds | Fixed | 0.980407 | 421.872341 |
| Least squares in fish | Fixed | 0.979910 | 421.747780 |
| Network without year two, seed 37 | Penalised | 0.980364 | 421.750310 |

The direct count calculation solves the normal equation for the exact logistic trajectory by bisection between the individual rate estimates. The network fits the fractional counts and slopes together. Its initial stock can depart from 150. Only the omission of year three tests prediction after the last retained count. The other two predictions interpolate between the initial observation and year three.

## Download the calculations

Use `python3 Laboratorio/inverse.py --export tables` to create a new directory. Add `--read new.csv` to use your own coefficients. Each table reports the seed selected by training loss for its own set of counts.

- [Four predictions](predictions.csv) uses the two outer counts. Compare `prediction_year2_fish` with 432. The two entries that round to 421.75 differ by about 0.00253 fish. The final row records the fitted initial count, the loss and the stopping status. Here status zero means the run used all 1,500 evaluations.
- [Joint fit and Exercise 29](errors.csv) uses all three counts. Filter `sample` to `grid` for the 400 dates from 0.005 to 3.995 years. The final row gives year two separately. The curve error compares the network with the exact law at the fitted rate. The rate error compares that law with the generating law. Add the signed errors at each date before taking a root mean square. At 3.5 years the two terms have opposite signs. The last column measures the discrepancy in the derivative of the population fraction per year.

## Checks and precision

The full fit has its largest sampled absolute stock error at year 1.985 and its largest sampled absolute slope residual at year 2.555. Exercise 29 uses year two alone. Subtracting printed values gives 1.358223 fish. The stored coefficients give 1.358224 after rounding the difference. The 400 dates test a discrete grid.

Lecture 13 reports 79.99737434 individuals at week four. The calculation in `inverse.py` rescales the printed fraction and evaluates the exact law at the printed rate. The E15 replay of the lecture protocol evaluates the week-two observation separately from the training grid. It recovers 79.99737434 individuals at week four. The eight saved parameters are in the separate lecture archive. For Essex, `capacity` returns the formal reciprocal solution so that the five-year sign failure can be inspected. The report suppresses predictions for a negative capacity. For the ten-year fit 1831 is a calibration date.

## Browser investigations

| Experiment | Suggested check | Exercises |
| --- | --- | --- |
| [Weekly population](../index.html#weeks) | Change the week-two reading from 50 to 48. Reserve week four. | 1–8 |
| [Annual counts](../index.html#line) | Change 432 to 433. Which prediction stays fixed? | 9–16 |
| [Fixed curve](../index.html#projection) | Increase both slopes until the optimum reaches the upper bound. | 21–23 |
| [Saved fits](../index.html#joint) | Withhold year two and inspect the five final losses. | 17–20, 24, 31 |
| [Prediction error](../index.html#audit) | Compare years 1.985, 3.5 and 6. | 25–30, 32 |
| [Unknown capacity](../index.html#habitat) | Match the same count under capacities of 500, 600 and 900. | 33–35 |
| [Essex registers](../index.html#essex) | Change the spacing between observations from five to ten years. Check 1816 against the second fit. | 36–40 |
