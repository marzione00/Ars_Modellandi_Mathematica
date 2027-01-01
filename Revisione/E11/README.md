# E11 · Models and notation across modules

[Course review](../README.md) · [Conventions](../01_Notation.md) · [Nine transitions](../02_Prerequisites.md) · [Model parameters](../03_Model_parameters.md) · [Meetings](../../Corso/Guide/Teaching_guide.pdf) · [Course map](../../Corso/Guide/Course_map.pdf)

The reading starts from the [release after E10](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/b59e8bea9b3c172a6f86d0e5eeefc57020d42a05). It follows a quantity through changes of state, time, initial data, units and measurement. The seven paths now lead to 28 pages that are also present in the named meeting, either in class or under further reading. The meeting dates and durations remain fixed.

## The spring and two measurements of change

On [the spring page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#oscillator) keep the first observation at $\pi/2$. For the initial state $(1,-1)$ the force does work $-0.476973$. Euler with 16 steps adds a numerical error of $+1.215763$. Together these predict a change of $+0.738790$. The exact energy fell. With 256 steps the computed change has the correct sign. The [derivation](../Confronti/balances.md) also gives the independent geometric calculation.

| Reading | Calculation | What changes |
| --- | --- | --- |
| M01 p. 51, M03 pp. 93–95 | One and five turns per second coincide at quarter seconds. At resonance, $x=t\sin(2t)/4$ from zero data. | The position sensor can miss all the motion. Record the sampling interval. |
| M04 pp. 75–80 | At half periods, $v=(-1)^n n\pi/4$. The energy is $n^2\pi^2/32$. | M03 counted full periods. At even n the formulas agree. |
| M05 pp. 59–64, exercises 13 and 21, W09 | Add $a\cos(2t)+(b/2)\sin(2t)$ for the free response. | The three initial pairs are $(0,0)$, $(1,-1)$ and $(1,0)$. The transform of the forced term is unchanged. |
| M06 pp. 59–62 | From $(1,0)$, remove the input. Each forward step multiplies E by $1+4h^2$. | Physical work vanishes. The velocity-first rule preserves its own quadratic form. |
| M02 pp. 20 and 59, M06 pp. 78–82, M07 pp. 45–50 | For the cubic Picard iterate integrate the residual against $\exp(t-s)$. Then compare position error and residual for a zero trial in the forced spring. | Zero sampled displacement error can coexist with a nonzero acceleration residual. In the annual lake the squared sine can hide even the slope error. |

## Transfer between two tanks

The [transfer path](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#path/transfer) now starts on M04 p. 85, where the half-life and volume are both specified. At equal volumes, four minutes to halve a mass difference gives $k=\ln(2)/8$ per minute. A 100 L volume gives 8.6643 L/min, while 200 L gives 17.3287 L/min. The extra problem determines k but leaves V unspecified.

In M04 p. 86 and M05 pp. 79–80 the second volume alone doubles, with the original 10 L/min in each direction. At equilibrium both concentrations are $1/30$ g/L and the masses are $10/3$ and $20/3$ g. In M06 pp. 51–55 the simultaneous five-minute step on the original equal volumes gives 5 g each. It preserves the total while missing the split. An early overwrite loses 1.5 g. The [two balances](../Confronti/balances.md) provide the derivation. The account example in experiment 10 now opens M05 p. 78 on identifying the rate, as does W10. The account clock is in years.

## The seven paths

| Path | Check and action |
| --- | --- |
| Harvest | Open M02 p. 106 to maximise recruitment for capacity ten. M03 p. 22 changes to 600 fish and a catch of 80 per lake. M04 pp. 105 and 109 give a 3.2 fish/year reduction in total recruitment for the 160 and 240 split. |
| Cohort | From M03 p. 58 to M04 p. 11 and M05 pp. 112 and 118, maturation leaves the total unchanged. The delay to the peak is 2.747 years, so release in year 2.253 for the census at five. |
| Spring | Specify both initial values. Compare a velocity of π/2 at time π with a position of 5π/16 at time 5π/4. |
| Transfer | Keep mass, concentration and volume flow separate. In the variant, 11 and 5 grams give a difference of six. After three minutes the difference is two, giving $k=\ln(3)/6$ per minute. |
| Price | Distinguish the example with target ten from the variant with target fifteen. The two shorter steps in the variant give 13.8 and 14.76. |
| Census | M06 uses a sine, then its square. M07 changes the frequency and the grid. The path uses 18 fish as the absolute error bound. At year one the two intervals are 2.14 fish apart. |
| Phase | M01 pp. 104–105 starts with output zero. M09 pp. 60 and 64 compare the two paths at output one, then M10 p. 3 supplies the scale. In the mixed experiment the probability is one third and the represented stock is 200 fish. |

At meeting 10 a further-reading link overlapped the laboratory label on the printed page. The generator now starts another line before it reaches the label. The guide checker requires every path step to be available from its meeting and tests the laboratory link rectangles. The new [guide link test](../Confronti/check_guide_links.py) covers all eight PDFs. For this release it checked 1,086 annotations, 621 distinct addresses, 661 PDF page references and 123 browser destinations offline.

## Checks and boundaries

| Script | Result |
| --- | --- |
| [Paths and spring](check_route.py) | 28 steps, seven final calculations and 140 combinations of initial data, forcing, observation and step size. The spring check uses a discrete convolution. |
| [Spring across modules](../Confronti/check_motion.py) | 80,601 M03 settings, 170 sampled rows, 1,650 M05 trials, five M06 step sizes and a second check of all 140 portal settings. |
| [Dye](../Confronti/check_tanks.py) | 37,262 M04 and 31,252 M05 combinations, 46 flow estimates and 25 Euler steps. |
| [Value and residual](check_residuals.py) | Four integrated defects, 15 grid comparisons, 41 M07 probes and all 801 [portal dates](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#network). These include 20 training and 400 reserved dates. |
| [Clocks](../Confronti/check_lakes.py) | 401 stocks, 81 slopes, 16 checks of weights, six refinements, 3,200 annual interpolations, 79 inverse forecasts and 161 weekly comparisons. |
| [Sign and gate choice](../Confronti/check_transitions.py) | 23 signed stock errors and four pages. Both final gates, 525 mixtures, the 361 phases in each laboratory and the 202 shared sampling deviations agree. |

Run these Python scripts from the repository root with PyMuPDF, Playwright and Chromium. Each takes an optional directory pointing to a prepared Pages site. Run `python3 -B strumenti/check_guide.py --pdf` and `python3 -B strumenti/controlla.py --pdf` for the repository checks.

This reading checks the mathematical transitions in Q01, Q03 and Q04. E12 covers the exported numerical data, including the four distinct estimates in Q02. The link inspection leaves the complete solution and marking review to E13. Historical source recovery remains a separate task under E15.
