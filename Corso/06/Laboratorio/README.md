# Module 06 · Numerical experiments

Open the [laboratory](../index.html#laboratory) or run `python3 Laboratorio/euler.py` and `Rscript Laboratorio/euler.R` from the module directory. The programs use the Python standard library and base R, respectively. Keep [lake.csv](lake.csv) beside the Python script for the check. To recreate a missing table, run the script with `--csv`. This option replaces the table. Both implementations were written for this edition. For the state defect this edition uses computed minus exact. Lecture 11, p. 13, uses the opposite sign. Multiply its rate defect by the negative step size to obtain the state defect here. The [Python output](results.txt) provides comparison values.

## Problem index

| Exercises | Test | [Python](euler.py) | [R](euler.R) |
| --- | --- | --- | --- |
| 1–8 | Time argument in the second evaluation | `first_steps` | `euler` |
| 9–16 | Sign of the deviation multiplier | `records`, `first_steps` | `census`, `balance` |
| 17–24 | Absolute error at a fixed date | `error_budget`, `order` | `error_budget`, `refine`, `times` |
| 25–27 | Mass before and after each transfer | `systems` | `tanks` |
| 28–30 | Energy and the quadratic invariant | `systems` | `spring` |
| 31–32 | Grid refinement at a fixed delay and drift in the predator–prey model | `delay`, `systems` | `delayed`, `H` |
| 33–37 | Errors at weeks two and four and a two-step return | `logistic`, `returns` | `weekly`, `returns` |
| 38–40 | Slope tests at census dates and midpoints | `residual`, `logistic` | `residual`, `midpoints` |

## Checks to run

1. [Four step sizes](../index.html#clocks). Read the year column in the CSV. The value 228 occurs at year two and year eight. Its errors are +17.8658 and −63.8476 fish respectively. The five-year grid ends at year ten. Use computed minus exact throughout. Run `error_budget` in either language. With annual updates, the second error is 8.4384 inherited plus 9.4274 newly introduced, giving +17.8658 fish. Repeat with four-year updates. At year eight the inherited term is negative and larger in magnitude than the fresh defect.
For exercise 14 switch to weeks and to $N\prime=50-N$ from 20. Six half-week steps and two 1.5-week steps both reach week three. Compare the signed errors with `second_lake` in R or `first_steps` in Python.

2. [Accuracy](../index.html#refine). Compare four Heun steps with eight Euler steps to the same date. Both require eight calls to the rate function. Extrapolation uses both Euler runs.
3. [Tanks](../index.html#tanks). At five minutes the simultaneous masses are 5 and 5 grams. Overwriting one component early leaves 8.5 grams in total.
4. [Spring](../index.html#spring). At step 0.1, the forward energy at time five is 7.106683 times its initial value. The velocity-first scheme preserves a different quadratic.
5. [Delay](../index.html#delay). The history is 0.9 through time zero. With the delay fixed at three years and 128 steps per year, look back 384 steps. Double that number when the step is halved. Compare the maximum differences at common dates.
6. [Weekly and annual populations](../index.html#weekly). The first uses capacity 100 and weekly rate ln 2. The second uses capacity 600 and unit annual rate. At the [stability boundary](../index.html#boundary) start at 0.8 of equilibrium. A linear step of five years sends 0.8 to 1.2 and back. Two logistic steps of two years send 0.8 to 1.12 and then 0.8512. Compare equal step counts here. The elapsed times differ. For the annual experiment interpolate successive values linearly. On 400 independent midpoints, steps 0.5, 0.25 and 0.125 give maximum errors of 11.525594, 5.648697 and 2.773319 fish.
7. [Residuals](../index.html#trial). Use 20 training midpoints and 400 separate test midpoints on the interval from zero to four. Compare both sine perturbations at the five integer dates. The squared sine passes both value and slope checks at those dates. The differential residual is measured in fractions of capacity per year. For the zero curve the residual vanishes, but the squared initial discrepancy is 1/16.
