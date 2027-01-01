# Module 10 · Fitting a logistic trajectory

The [browser experiments](../index.html#laboratory) use saved coefficients. The Python program evaluates those coefficients, checks the derivatives and can repeat the optimisation. All circuits are simulated on a classical computer.

## Replay the comparison

From the extracted module directory run the following with standard Python 3. Choose new filenames for all outputs.

```sh
python3 Laboratorio/circuit.py
python3 Laboratorio/circuit.py --csv replay.csv
```

Compare the report with [results.txt](results.txt) and the table with [comparison.csv](comparison.csv). The table has 400 rows per annual law. It records stocks in fish and equation residuals in fractions per year. Each Euler column uses a left-endpoint step and linear interpolation between nodes.

## Repeat the fits

The saved runs used NumPy 2.3.5 and SciPy 1.17.0. Differences in floating-point libraries can change the path to a local minimum. For the figures in the lecture use [runs.csv](runs.csv).

```sh
python3 Laboratorio/circuit.py --fit new.csv --csv comparison-new.csv
python3 Laboratorio/circuit.py --read new.csv
```

Each row gives the clock, model, starting seed, squared residual norm, number of solver function evaluations, status and coefficients in order. A blank coefficient is unused. Status zero records exhaustion of the evaluation budget. Compare runs by training loss within the same model and law before computing test errors. All three stopping tolerances are 10⁻¹².

### The weekly test

Capacity is 100, the initial fraction is 0.2 and the rate is ln 2 per week. For x = t/4 the circuit uses y, z, y rotations with angles uᵢx + vᵢ. The six entries are the three slopes followed by the three offsets. The PINN uses two tanh units with a sigmoid output. Its entries are two slopes, two offsets, two output weights and a bias.

Seed zero denotes a fixed initial vector in each weekly fit. Both fits use 13 equation residuals at j/4 weeks for j from 0 to 12, scaled by 1/√13, and one unscaled initial error. Each coefficient lies in [−6, 6]. The solver has up to 5,000 evaluations. At week four the exact count is 80. The fitted PINN gives 79.99756028 and the circuit gives 79.96166354.

To compare the weekly fit with the Euler example in Module 06, run the following in the laboratory directory. The interpolator returns fractions. Multiplying by the weekly capacity gives 49.011027 and 79.964897 individuals at weeks two and four. The reference counts are 50 and 80.

```python
from circuit import euler
weekly = euler(0.25, 'weekly')
print(100 * weekly(2), 100 * weekly(4))
```

### The annual test

The initial stock is 150 out of 600 fish. The rate is 1 or 1 + 0.4 cos(πt/2) per year. Each model gets the initial condition and the prescribed equation. The twenty residual dates are (j + 0.5)/5, j from 0 to 19. Divide each residual by √20 and append the unscaled initial error. The 400 evaluation dates (k + 0.5)/100 avoid the training grid and integer years.

Use s = t/2 − 1. The PINN stores three triples (slope, offset, output weight) followed by the output bias. The circuit stores three triples (slope, offset, z phase) and a final pair (slope, offset). A slope a and offset b specify the y rotation a·s + b, with derivative a/2 per year.

Each model uses starts 11, 23, 37, 47 and 59 with Gaussian entries of standard deviation 0.6 and zero mean. The PINN output bias starts at 0.5. The annual solver uses a complex-step Jacobian, coefficient bounds [−8, 8] and 500 function evaluations. Sixteen of the twenty annual fits reached that limit. These were all ten circuits, all five seasonal PINNs and the constant-rate PINN with seed 23. The table uses the lowest training loss in each group of five. The experiment measures accuracy at a fixed budget on a classical computer.

| Annual law | Method | Start or step | Largest absolute error in fish |
| --- | --- | --- | --- |
| Constant | Euler | 0.25 | 5.648697 |
| Constant | PINN | 37 | below 10⁻¹⁰ |
| Constant | Circuit | 59 | 0.000416 |
| Seasonal | Euler | 0.25 | 8.217483 |
| Seasonal | PINN | 59 | 0.042511 |
| Seasonal | Circuit | 37 | 0.135687 |

These maxima are over the test grid. At year six, outside the fitted interval, the constant-rate circuit with seed 59 predicts 585.63 fish. The reference gives 595.57. The circuit first turns down near year 5.4543. The exact solution still increases. On the [forecast slider](../index.html#forecast), bracket the change of sign between years 5.45 and 5.46.

### Independent checks

The annual simulation propagates a Bloch vector and its derivative. The program also multiplies complex amplitudes and shifts one rotation at a time by ±π/2. At every test date it checks probabilities and derivatives to 10⁻¹² and compares the derivative with a centred finite difference to 10⁻⁷.

The [sampling calculation](../index.html#shots) uses independent trials. Directly evaluating a loss via shifts needs eight shifted readouts and one ordinary readout per training date, plus the initial value. At 1,000 shots per setting this would take 181,000 preparations for one loss. This count excludes any additional evaluations needed to optimise the coefficients.
