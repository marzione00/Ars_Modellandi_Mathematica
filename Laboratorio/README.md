# Numerical laboratory

[Course](../README.md) · [Modules](../Slide/README.md) · [Study online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#esercizi) · [Data and programs](../Sorgenti.zip)

| Module | Program | Interactive example |
| --- | --- | --- |
| [Module 01 · Complex numbers](../Slide/Modulo_01/README.md) | [complex_numbers.py](complex_numbers.py) | [The unit circle](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M1.08) |
| [Module 02 · Ordinary differential equations](../Slide/Modulo_02/README.md) | [ode.py](ode.py) | [Two cooling laws](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M2.01) |
| [Module 03 · Linear differential equations](../Slide/Modulo_03/README.md) | [linear.py](linear.py) | [Juveniles and adults](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.20) |
| [Module 04 · Bernoulli, Riccati and homogeneous equations](../Slide/Modulo_04/README.md) | [substitutions.py](substitutions.py) | [Two fishing rules](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M4.41) |
| [Module 05 · Linear systems and population dynamics](../Slide/Modulo_05/README.md) | [systems.py](systems.py) | [Two connected reserves](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.03) |
| [Module 06 · Laplace transforms and differential equations](../Slide/Modulo_06/README.md) | [laplace.py](laplace.py) | [Two census dates](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.44) |

All six scripts use only Python 3 and its standard library. Run them from the project root.

```sh
python3 Laboratorio/complex_numbers.py
python3 Laboratorio/ode.py
python3 Laboratorio/linear.py
python3 Laboratorio/substitutions.py
python3 Laboratorio/systems.py
python3 Laboratorio/laplace.py
```

## Complex numbers

| Slides | Investigation |
| --- | --- |
| 15 | Recover a reading in rotated sensor coordinates. |
| 35–39 | Compute and verify all four roots. |
| 40–42, 50 | Map a grid through the reciprocal function and handle its pole. |
| 51–52 | Compare two rotating signals at the same sample times. |
| 54–70 | Check escape times for a selection of complex parameters. |
| 71–73, 81–82 | Follow Newton iteration from conjugate starting points. |

## Ordinary differential equations

| Slides | Question | Function |
| --- | --- | --- |
| 2–3, 37–38, 71 | Do the two time intervals imply the same rate? | cooling |
| 23–24 | What happens to n times the endpoint error as n doubles? | euler |
| 30–33 | Which branch passes through the initial point? | cubic |
| 39–45 | Which variables have a constant fractional rate of adjustment? | adjustment |
| 49, 59–60 | What did Verhulst report for 1816 and what does a modern fit give? | essex |
| 61–64 | When do two equilibria merge? | withdrawal |
| 65–70 | What information is lost on squaring the amplitude? | amplitude |

### Essex, 1811–1831

The [data](essex.csv) come from P.-F. Verhulst, *Notice sur la loi que la population suit dans son accroissement* (1838), [English translation by D. H. Delphenich](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/verhulst_-_law_of_population.pdf), Essex table on pp. 6–7. The file contains annual entries in people. Thousands separators are omitted.

- `year` is the calendar year.
- `registers` is the figure reported for the parish registers.
- `formula_1838` is the calculated value in the printed table.

The lab estimates a modern logistic curve using only the register entries for 1811, 1821 and 1831. The published formula column is reserved for comparison. An error is the reconstructed count minus the register count. The three fitted years agree by construction. The remaining 18 years test interpolation. Call the fitted capacity a model estimate for these data. Extrapolation beyond the observation window needs separate evidence.

For 1816, compare 270,270 in the registers, 272,100 in the historical formula column and about 272,053 from the reconstruction. Refit after replacing the middle year with another year only if you also change the estimation procedure. The ratio of reciprocal differences used here assumes equal time steps.

## Linear differential equations

[Study guide](../Slide/Modulo_03/README.md) · [Python script](linear.py)

Save these three files beside the script. The lab uses only the standard library.

- [Italy, 2024](italy_2024.csv) records the two annual totals and the five components of the change. See [Istat, Table 6, p. 9](https://www.istat.it/wp-content/uploads/2025/12/Censimento-e-dinamica-della-popolazione-Anno-2024.pdf).
- [Essex registers](essex.csv) contains the observations and published formula values from [Verhulst, pp. 6–7](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/verhulst_-_law_of_population.pdf). Use the register column for fitting.
- [Fitted counts and residuals](essex_fits.csv) contains both reconstructions. Each error is the estimated count minus the register count. Only the 18 rows with used_to_fit equal to zero enter the mean absolute errors.

The lab computes the two fits independently, verifies all reported errors and checks the annual balance. The other ten population examples use illustrative parameters. Five-point finite differences evaluate the residuals of the nine worked equations away from singular endpoints. Rebuild the table and the vector drawings with `python3 strumenti/lineari.py` from the repository root.

## Bernoulli, Riccati and homogeneous equations

[Study guide](../Slide/Modulo_04/README.md) · [Python script](substitutions.py)

Use Python 3.8 or later. All lake parameters are illustrative. No data files are required.

| Slides | Investigation |
| --- | --- |
| 7–22 | Check B1–B5, including a solution that stays at zero before capital starts to grow. |
| 23–25 | Change the crowding exponent. Measure the time for the stock to double from 200 to 400. |
| 29–44 | Check R1–R5, including a time-dependent particular solution and an error variance. |
| 45–50 | Compare restocking with a fixed catch. Stop the depletion model when the stock first reaches zero. |
| 53–66 | Check H1–H5 by differentiating each parametrised curve and comparing its slope with the original field. |
| 71–72 | Compare a catch of 80 fish per year with a catch rate of 0.32 per year, starting at 250 fish. |

The five-point derivative uses interior points on each branch. The script divides the absolute slope error by one plus the magnitude of the prescribed slope. It also integrates the lake models independently with a fourth-order Runge–Kutta method. Change the initial stock in both models and check whether the initial catches still agree.

## Linear systems and population dynamics

[Study guide](../Slide/Modulo_05/README.md) · [Python script](systems.py)

Run `python3 Laboratorio/systems.py` using Python 3.8 or later. The population data are illustrative. No external files are needed.

| Slides | Investigation |
| --- | --- |
| 7–32 | Multiply the matrices by the proposed vectors. Check the forced solution and the total in the two reserves. |
| 51–56 | Compare the repeated-root formula with nearby exit rates. Test the direct quotient and `expm1`. |
| 67–72 | Track the salt balance. Locate the maxima in the open chain and check the conserved mass in the closed circuit. |
| 73–80 | Move a release of animals between habitats. Change the birth rate per adult across the persistence threshold. |
| 81–82 | Recover the phase lag from a clock and a forced balance. |
| 87–90 | Measure the delay between peaks and the numerical drift in the conserved quantity as the step shrinks. |
| 91–98 | Compare the two stocks with their linear prediction. Locate the first maximum and the first zero at three step sizes. |

The fourth-order Runge–Kutta solver advances all coordinates together. The event calculation brackets a downward crossing and bisects the step with a new integration from the last accepted state. The prediction under a fixed quota ends when either stock first reaches zero.

## Laplace transforms and differential equations

| Slides | Investigation |
| --- | --- |
| 12–28 | Integrate five transform pairs at three positive weights. Check the ten partial fraction identities using rational arithmetic. |
| 33–60 | Test the initial data and equations for all thirteen problems. For the coupled system, check the force on each mass separately. |
| 73–82 | Check the five adjustment models. Explain why the undamped oscillator fails the final value test. |
| 83–92 | Compare the expected numbers of adults for releases of the same size at different dates. Find the crossing and both maxima. |
| 93–98 | Calculate the expected total time in the adult population. Approximate a continuous release by successively smaller batches. |

### Reading the hatchery results

The model starts with 600 juveniles released at once or 300 juveniles per year for two years. We count the expected number of adults in the lake. The last column of [releases.csv](releases.csv) gives the gradual count minus the batch count. The rates are illustrative.

| Year | Single batch | Two-year stream | Difference |
| ---: | ---: | ---: | ---: |
| 3 | 230.11 | 213.12 | −16.99 |
| 3.506737 | 224.37 | 224.37 | 0.00 |
| 4 | 215.17 | 226.25 | 11.08 |

Compare `adults(4, 2)` with `midpoint(4, 8)` and `midpoint(4, 16)`. The function `integrate(4, 2, 400)` solves the two balances directly and returns juveniles first and adults second. The calculation splits the time interval where the release ends.

Run `python3 Laboratorio/laplace.py` to test the predictions and check the CSV if present. Run `python3 Laboratorio/laplace.py --csv` to regenerate it.
