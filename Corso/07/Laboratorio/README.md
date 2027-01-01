# Module 07 · A population experiment

Open the [browser laboratory](../index.html#laboratory). All seven investigations work offline. For the numerical checks, keep [pinn.py](pinn.py) and [runs.csv](runs.csv) together and use `python3 Laboratorio/pinn.py` from the module directory. This uses the standard library. The [reference output](results.txt) lists all fifteen fits, including starts that reached the evaluation limit.

## Repeat the fits

Install NumPy and SciPy in a Python environment, then run

```sh
python3 Laboratorio/pinn.py --fit new.csv
python3 Laboratorio/pinn.py --read new.csv
```

The first command requires an unused filename and leaves the supplied coefficients intact. The second evaluates the new file without fitting again. The archived runs used NumPy 2.3.5 and SciPy 1.17.0. Other numerical libraries and platforms may produce different weights or stopping codes. Check the predicted fractions and errors before comparing individual weights.

## Protocol

1. Set the annual capacity to 600 and the starting stock to 150. Use the prescribed rate 1, or 1 + 0.4 cos(πt/2) for the seasonal run. A third experiment uses rate 1 and enforces the initial stock exactly.
2. Use scaled time s = t/2 − 1 and three hidden units. The parameter columns after the stop code are a1, b1, w1, a2, b2, w2, a3, b3, w3 and c. Each channel contributes w tanh(as+b). The exact time derivative contains a/2.
3. Draw nine initial coefficients from a normal distribution with mean 0 and standard deviation 0.6 using NumPy default_rng with seeds 11, 23, 37, 47 and 59. In the penalty runs set the initial output bias to 0.5. In the constrained run calculate c from g(0) = 0.25 at every evaluation.
4. Evaluate the analytic slope residual at the 20 dates (j+0.5)/5 for j from 0 to 19. Divide each residual by √20 and, for the penalty fits, append g(0) − 0.25. No later population observations enter this vector.
5. Apply [SciPy nonlinear least squares](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html) with the trust region reflective method, bounds ±8 on free parameters, a complex-step Jacobian, three tolerances of 1e−12 and a maximum of 500 reported function evaluations. The stored training loss is twice the solver cost. Status 1 denotes the gradient test and status 0 denotes the evaluation limit. The count excludes calls for numerical Jacobian estimation.
6. Select by training loss, then check the curve at the 400 disjoint dates (k+0.5)/100. Compute stock errors in fish and slope residuals in fractions per year. Interpolate Euler values linearly at these same dates. No reference values enter fitting or seed selection.

| Law | Selected seed | Calls | Maximum absolute error in fish | Euler at step 0.25 |
| --- | --- | --- | --- | --- |
| Constant | 37 | 57 | Below 1e−10 | 5.648697 |
| Seasonal | 59 | 500 | 0.042511 | 8.217483 |
| Constant with exact initial stock | 59 | 59 | Below 1e−10 | 5.648697 |

The constant-rate reference lies in the one-unit family. All five seasonal runs reached the evaluation limit. The reported maxima describe a particular test grid. They give no bound between dates and no guarantee of optimality.

## Weekly reconstruction

Lecture 12, pp. 18–20 uses weeks, capacity 100 and an initial fraction of 0.2. The two hidden units take x = t/4. The sigmoid receives c + w₁ tanh(a₁x+b₁) + w₂ tanh(a₂x+b₂). Here the order is a₁, a₂, b₁, b₂, w₁, w₂, c. Bound each coefficient by 6 in magnitude. Test the equation at j/4 for j = 0,…,12 and add the initial penalty. The initial loss is 0.02963575. Week four lies outside the fit.

Slide 67 quotes the original forecast 79.997560. Substitution of the printed six-decimal coefficients gives 79.997573. The full vector in the Lecture 12 numerical record agrees with the weekly PINN row in [Module 10](../../10/Laboratorio/runs.csv). It gives 79.99756028. The exact stock is 80. The script reports all three figures. It then changes just the second bias from −0.794959 to −0.7949594. Both round to the same six decimals. The modified prediction is 79.997541. The forecast printed in Lecture 12 falls between the two calculated values. The network varies continuously with the bias, so rounding can account for the difference. This check cannot identify the original coefficients or establish how the solver stopped.

The complete course provides a second check. Take the seven coefficients in the weekly PINN row of [Module 10](../../10/Laboratorio/runs.csv). All seven round to the figures on p. 19 of Lecture 12. Evaluating them here gives 79.99756028 at week four. The loss is 3.22535 × 10⁻¹² to the reported precision. This reproduces the forward calculation. Module 08 also estimates the rate from data and reports a different week-four prediction of 79.99737434.

## Check the scores before fitting

At year two the hand network gives a fraction of 0.5 and a slope of 0.15 per year. The equation requires 0.25 at that height. This particular residual of −0.10 is a hand check outside both grids. At the twenty training dates the mean square is 0.00620349. The initial penalty is 0.00118297. The constrained fit eliminates the initial row entirely.

On the same fixed curve the three counts 282, 432 and 518 give J_D = 0.03581487. Omit year one and average over the remaining two to get 0.04592240. The [browser experiment](../index.html#observations) adds λ_D J_D to the score. All fifteen archived fits used λ_D = 0. The Python fit never reads these later observations.

The CSV reader checks the five starts per case, finite values, free bounds, stopping records, the anchored bias and the residual norm. Selection uses twice the solver cost as stored. Tiny differences between near-zero losses can be smaller than the precision of the independent scalar evaluation.

## Browser investigations

| Experiment | Suggested check | Exercises |
| --- | --- | --- |
| [Between counts](../index.html#census) | Move from year 0.5 to year 1. | 1–5 |
| [Network](../index.html#network) | Change the first weight to 0.32 at year two. | 7–16 |
| [The initial stock](../index.html#penalty) | Compare a penalty with a derived bias. Switch clocks and change the data weight. | 17–21, 38 |
| [Hidden error](../index.html#alias) | Compare years 0.045, 0.05 and 0.1. | 22–24 |
| [One bias](../index.html#descent) | Take two steps at learning rate one. | 25–27 |
| [Five starts](../index.html#fits) | Compare the three cases and halve the Euler step. | 28–36 |
| [Forecast](../index.html#forecast) | Compare years four, five and six with the limiting stock. | 37, 39–40 |
