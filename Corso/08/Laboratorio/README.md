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

The selected joint run stopped after 533 evaluations with loss 0.000037168472. Its maximum absolute error on the test grid was 1.359280 fish at year 1.985. All fifteen runs with an omitted observation exhausted the evaluation budget (status 0). Interpret these predictions as results at that budget. They do not establish convergence or give a confidence interval.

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

Exercise 29 subtracts the three displayed stocks rounded to six decimal places. The browser rounds after subtraction. At year two this gives a total of 1.358224 fish in the browser and 1.358223 from the printed values.
