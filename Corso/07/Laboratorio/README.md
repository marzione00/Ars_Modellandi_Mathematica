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

The constant-rate reference lies in the one-unit family. All five seasonal runs reached the evaluation limit. The reported maxima describe a particular test grid. They give no bound between dates and no guarantee of optimality. For the separate weekly experiment the script checks the initial loss from Lecture 12. Slide 67 quotes the original week-four forecast.

## Browser investigations

| Experiment | Suggested check | Exercises |
| --- | --- | --- |
| [Between counts](../index.html#census) | Move from year 0.5 to year 1. | 1–5 |
| [Network](../index.html#network) | Change the first weight to 0.32 at year two. | 7–16 |
| [The initial stock](../index.html#penalty) | Compare a penalty with a derived output bias. Switch between years and months. | 17–21, 38 |
| [Hidden error](../index.html#alias) | Compare years 0.045, 0.05 and 0.1. | 22–24 |
| [One bias](../index.html#descent) | Take two steps at learning rate one. | 25–27 |
| [Five starts](../index.html#fits) | Compare the three cases and halve the Euler step. | 28–36 |
| [Forecast](../index.html#forecast) | Compare years four, five and six with the limiting stock. | 37, 39–40 |
