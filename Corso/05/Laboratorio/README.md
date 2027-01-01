# Module 05 · Numerical laboratory

Open the [five experiments](../index.html#laboratory) after extracting the archive. From the module directory run `python3 Laboratorio/laplace.py` to reproduce the [reference output](results.txt). The [program](laplace.py) uses the Python standard library. Keep [releases.csv](releases.csv) beside the Python script for the check. To recreate a missing table, run the script with `--csv`. This option replaces the table.

## 1. Truncation error for exponential growth

Take the signal exp(2t) and weight it at s = 2.1. At T = 10 the unobserved fraction is about 36.79 per cent. Set T = 46.1 and compare it with one per cent. Now move the weight to 2. The finite area still exists even though the improper integral diverges. See [exercise 15](../index.html#lezione/E5.15).

## 2. Free and forced motion

Compare the three initial states (0, 0) in Exercise 13, (1, −1) in Exercise 21 and (1, 0) in W09. The Python function `spring` returns the free and forced parts of position and velocity. Set the displacement to 1 and the velocity to −1 and measure the position at t = π/4. Then set the velocity to zero. The change in position is 1/2. At time π, the forced displacement vanishes and its velocity is π/2. Check both readings by [convolution](../index.html#lezione/M6.56). The program integrates the product at six different times.

## 3. Estimating the pump rate

Set the flow to 10 litres per minute in each direction and both volumes to 100 litres. At five minutes the tanks hold 6.1036 and 3.8964 grams. Double the volume of B and compare the limiting concentrations. Recover the pump rate from the time at which the original mass difference falls to one gram. See [exercise 25](../index.html#lezione/E5.25).

## 4. The limit at a repeated pole

At t = 1 let δ approach zero from each side. The two rates are 1 and 1 + δ, with δ > −1. The quotient tends to the repeated-pole response, which peaks at 1/e. The browser evaluates the small difference with `expm1`. The numerical check integrates the two-stage response independently, including a rate gap of 10⁻¹². See [nearly equal rates](../index.html#lezione/M6.62).

## 5. Release schedules and the census date

Time u starts at release. A single juvenile has adult response h(u) = exp(−0.2u) − exp(−0.6u). Compare 600 juveniles today with 300 per year over two years. The CSV records years, the expected numbers of adults under each schedule and the stream count minus the batch count. The two schedules cross after 3.506737 years. The program checks the balances by fourth-order Runge–Kutta integration, splitting the interval at the end of the stream. It also integrates the cohort response directly by midpoint sums.

At year four compare a batch today with a batch delayed by one year. Without holding losses, the delay raises the census from 215.17 to 230.11 but reduces accumulated adult-years from 742.73 to 518.86. At a holding loss rate of 0.1 per year, the delayed census falls to 208.21. Check the maximum with [exercise 39](../index.html#lezione/E5.39). The program tests the proposed optimum against 4,001 release dates for each of four census dates and six loss rates.

For a census at T > 0, a delay helps only when the holding loss rate is below 0.2 − 0.4/(exp(0.4T) − 1). The function `critical_loss` returns zero when no nonnegative rate qualifies. For T = 4 it returns 0.09881186 per year. Compare this with the boundary at 0.2 in the unconstrained calculation on slide 128.

For short intervals, subtracting two nearly equal exponential averages loses significant digits. Write q = 1 − exp(−0.2u). The adult-years for an immediate batch are 1000q²(3 − q). The program evaluates q with `expm1` and factors the average over the release interval in the same way.
