# First-order models · Laboratory

Open the [laboratory](../index.html#laboratory) in a browser or run the following command from `Corso/02`. Python 3.9 or later is sufficient. The program uses only the standard library.

```sh
python3 Laboratorio/first_order.py
```

Compare your output with [results.txt](results.txt). The program checks the initial-value solutions by two formulas, a finite-difference residual at 500 points, equilibrium and threshold cases, selected exercises and both fits to the registers.

## 1 · Designing a survey

Begin with 150 fish, capacity 600 and an intrinsic rate of one per year. Before changing the time, calculate the exponential rate that gives the same initial tangent. Then use the controls to find the first time on the 0.01-year grid at which the forecasts differ by more than 30 fish.

1. Write both forecasts at one year. Predict which one would be compatible with a hypothetical interval of 283 to 293 fish.
2. Record the first time at which each reaches 450 fish. Explain the factor of nine in the logistic calculation using odds.
3. Set the initial stock to zero, then 600. Which step in a reciprocal or separated derivation becomes illegal? Check the constant solutions directly.
4. Reset the experiment. Keep the two rates matched at the origin and double the observation time from 0.1 to 0.2 years. Why does the gap nearly quadruple?

### Checks

The initial per capita rate is 0.75 per year. At one year the forecasts are 317.55 and 285.22 fish. The logistic estimate falls inside the specified interval. At the threshold the times are 1.465 and 2.197 years, respectively. On this grid the gap grows from 29.75 fish at 0.97 years to 30.59 at 0.98. At small times the gap is approximately 14.0625 times the square of elapsed time. The gaps at 0.1 and 0.2 years are 0.1540 and 0.6737 fish. Their ratio tends to four as the times shrink. Slides 92–96 give the calculation.

The browser asks when the stock first reaches **at least** 450 fish. In Python, `at_least(450, initial=500)` therefore returns zero. The function `passage(450, initial=500)` asks for equality and returns infinity. The growing stock starts above 450 and never falls to it.

## 2 · Survey precision

Choose **Slide 96** to test a reading of 288 ± 5 fish. Choose **W03** for an alternative survey of 300 ± 16 fish. Both readings refer to the end of year one and only the logistic forecast lies in either interval. Keep the two rates fixed throughout.

Change the bound to 17. First try 300, then 301. The upper endpoint moves from 317 to 318, so the exponential forecast enters the interval. A bound of 16 guarantees that at most one forecast can agree with any reading because the forecast gap exceeds twice the bound. A count of 300 with zero tolerance excludes both.

In Python, `assess_survey(count, bound)` returns three booleans. The first two test the logistic and exponential forecasts against this particular reading. The last tests whether the two ranges of possible real readings are disjoint.

## 3 · Identifying capacity from three dates

The [CSV file](essex.csv) contains the annual Essex table for 1811–1831, as transcribed for the [AMM course](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones). The source is the [1838 paper by Verhulst](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/verhulst_-_law_of_population.pdf). The units are people. The column `registers` holds the historical counts and `formula_1838` holds historical calculated values. Fit only the counts. At 1816 the three entries to compare are 270,270 in the registers, 272,100 in the historical formula column and about 272,053 from the ten-year reconstruction. See pp. 6–7 of the translation.

1. Fit 1811, 1821 and 1831. Inspect the error at 1816 and identify the largest absolute discrepancy among the 18 unused years.
2. Switch to 1811, 1816 and 1821. Check the reciprocal capacity before reporting a forecast. Why is the expression at 1831 only a formal extrapolation?
3. Explain why the first experiment tests interpolation and the second can also test extrapolation. Distinguish the role of 1816 in the two fits.

### Checks

The ten-year spacing gives a capacity of about 370,384. The calculation exceeds the 1816 register by about 1,783. The largest absolute discrepancy occurs in 1815. Among unused years, the error (fit minus register) is positive in 1812–20, negative in 1822–26 and positive in 1827–30. In 1826 the reconstruction gives an error of about −12 people, while the formula column gives +88. With five-year spacing the fitted capacity is about −3.29 million. All three fitted values are exact in each case. The second capacity violates the assumed positive-capacity model. The program requires `formal=True` to evaluate that expression.

For a written submission use exercises 35–39. Report units, the dates used for fitting, a check against an unused observation and a limitation of each model.
