# Module 06 · Numerical experiments

Open the [laboratory](../index.html#laboratory) or run `python3 Laboratorio/euler.py` and `Rscript Laboratorio/euler.R` from the module directory. The programs use the Python standard library and base R, respectively. Leave assertions enabled. Both implementations were written for this edition. The [Python output](results.txt) provides comparison values. Add `--csv` to the Python command to regenerate [lake.csv](lake.csv).

## Problem index

| Exercises | Question | [Python](euler.py) | [R](euler.R) |
| --- | --- | --- | --- |
| 1–8 | Does the next slope use the new date? | `first_steps` | `euler` |
| 9–16 | Which multiplier changes the sign? | `records`, `first_steps` | `census`, `balance` |
| 17–24 | How does halving the step affect an endpoint? | `error_budget`, `order` | `error_budget`, `refine`, `times` |
| 25–27 | Does the transfer conserve mass? | `systems` | `tanks` |
| 28–30 | What does the spring preserve? | `systems` | `spring` |
| 31–32 | What changes when only the grid is refined? | `delay`, `systems` | `delayed`, `H` |
| 33–37 | Why are the week-four errors so small? | `logistic`, `euler` | `weekly`, `annual` |
| 38–40 | Can a curve pass a finite set of slope checks? | `residual`, `logistic` | `residual`, `midpoints` |

## Checks to run

1. [Four clocks](../index.html#clocks). The CSV records complete Euler steps through year twelve. Compare rows by year. The five-year grid ends at year ten. Use computed minus exact throughout. Run `error_budget` in either language. With annual updates, the second error is 8.4384 inherited plus 9.4274 newly introduced, giving +17.8658 fish. Repeat with four-year updates. At year eight the inherited term is negative and larger in magnitude than the fresh defect.
For exercise 14 switch to weeks and to $N\prime=50-N$ from 20. Six half-week steps and two 1.5-week steps both reach week three. Compare the signed errors with `second_lake` in R or `first_steps` in Python.

2. [Accuracy](../index.html#refine). Compare four Heun steps with eight Euler steps to the same date. Both require eight calls to the rate function. Extrapolation uses both Euler runs.
3. [Tanks](../index.html#tanks). At five minutes the simultaneous masses are 5 and 5 grams. Overwriting one component early leaves 8.5 grams in total.
4. [Spring](../index.html#spring). At step 0.1, the forward energy at time five is 7.106683 times its initial value. The velocity-first scheme preserves a different quadratic.
5. [Delay](../index.html#delay). The history is 0.9 through time zero. With the delay fixed at three years and 128 steps per year, look back 384 steps. Double that number when the step is halved. Compare the maximum differences at common dates.
6. [Weekly and annual populations](../index.html#weekly). The first uses capacity 100 and weekly rate ln 2. The second uses capacity 600 and unit annual rate. For the annual experiment interpolate successive values linearly. On 400 independent midpoints, steps 0.5, 0.25 and 0.125 give maximum errors of 11.525594, 5.648697 and 2.773319 fish.
7. [Residuals](../index.html#trial). Use 20 training midpoints and 400 separate test midpoints on the interval from zero to four. Compare both sine perturbations at the five integer dates. The squared sine passes both value and slope checks at those dates. The differential residual is measured in fractions of capacity per unit of time.
