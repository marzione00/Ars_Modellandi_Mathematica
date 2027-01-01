# Lot 06 · Euler’s method, error and stability

[Study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/06/index.html) · [Meeting 11](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#session/11) · [Paired page record](pages.md) · [Questions and figures](topics.md)

The [second reading](../E06/README.md) supplies the current registers, calculations and publication checks. This report preserves the findings of the first reading. The reading covers 106 slides with 106 corresponding notes, 22 student pages with 22 solution pages, all 40 exercises, 56 study questions, the seven experiments, both programs, the CSV and the material used in meeting 11. The comparison point is [the edition after lot 05](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/c2da8a7b6958130215340a20f98c86ae5510f1db/Corso/06).

## A calculation that connects the materials

At the end of year two the stock in the linear model is approximately 210.1342. Two annual Euler steps give 228. The difference is **+17.8658 fish**. The first step has already introduced an error of +14.0640. The balance transmits 60 percent of that error. A tangent starting at the true stock at year one produces the rest.

| Quantity | Calculation | Fish |
| --- | --- | ---: |
| Inherited error | $0.6(180-N(1))$ | +8.4384 |
| Fresh state defect | $N(1)+80e^{-0.4}-N(2)$ | +9.4274 |
| Total signed error | $228-N(2)$ | +17.8658 |

The old derivation and the CSV used opposite subtraction orders. Both conventions work separately. The lecture, reference sheet, E17–18, two web questions, experiment, programs and guide now use **computed minus exact**. The signed deviation from equilibrium is a different quantity. At year four the annual run is below 300 and still overestimates the exact stock. At year eight the four-year run underestimates it by 63.8476 fish. These two examples distinguish the sign of a deviation from the sign of an error.

## Findings and changes

| ID | Priority | Material | Finding and resolution | How to check |
| --- | --- | --- | --- | --- |
| 06.01 | P0 | E12, board page 89 and its study preview | The diagram used a loss coefficient of 0.4 for an exercise with 0.3. The new table places arrival at 10/3 years and reflection at 20/3. W11 now signals the parameter change. | Substitute 10/3 and 20/3 into 1 − 0.3h. They give 0 and −1. |
| 06.02 | P0 | Diagram on p. 15 | The exact solution exceeds zero at time three. Extend the scale to show that endpoint and the negative Euler result. | Evaluate 22 exp(0.6) − 40 ≈ 0.0866 and compare the last two plotted points. |
| 06.03 | P1 | pp. 29–30 and E14 | The board comparison specified in the plan had lost its longer step. The two paths now share a graph, a common date and a worked comparison. The following page returns to the 120-fish inflow before converting units. | At week three compare 49.53125 with 42.5 and return to 180 fish after 12 months in the first lake. |
| 06.04 | P1 | pp. 35–44, 71 and 91 | Carry the sign through the Taylor defect, the rate difference and the leading coefficient. Use absolute errors in ratios. Show the geometric sum and the lake coefficient before evaluating the limit. | Use the year-two calculation above. For the weekly model compare e/h at two and four weeks. |
| 06.05 | P1 | pp. 49–56 and E19 | State the input at the switching instant and give tank volumes and flows. Replace the plot of amplified weights in the time-only problem by a table for unit weights. | With the gate shut at 1.5 the total is 180. Equal tanks give 5 and 5. E19 gives 0.6 at h = 0.1. |
| 06.06 | P1 | pp. 59–67 | Match spring coordinates to the plot. Give both parts of the imaginary-root condition. Evaluate the conserved predator–prey level directly, replacing a fine Euler polygon previously used as the reference. | At h = 0.2 the spring has Q = 4. The critical period is four delays. Check the blue level to 10⁻¹³ before drawing. |
| 06.07 | P1 | pp. 68–83 | Distinguish the weekly and annual growth laws. Compare the week-four cancellation with the first-order error at week two. Specify the residual bound, the initial mismatch and the indexing of the sample dates. | An added squared sine vanishes with its derivative at all five annual dates. The largest missed discrepancy is twelve fish. |
| 06.08 | P2 | Question bank and handouts | Supply missing data in standalone questions. Move solution diagrams inside the reveal for board questions. Use exact exercise-number searches and leave space for signed quantities on the student grids. | Search for Exercise 1. Open a board problem, reveal it and advance. The next solution must be hidden. |
| 06.09 | P2 | Meeting 11 | Restore the multiplier, step boundaries and two-step calculation to the guided route. Replace a request for unspecified crossing dates by a check between annual observations. | Follow the 120-minute route from the printed guide. Test W11 at 340 and 292 in the revision bank. |
| 06.10 | P3 | Opening and examples | State whether a rate comes from the model, distinguish rates from gains and give the units of the step where the model changes. | Recover the gain of 174.08 fish by multiplying each of the four rates by one year. |

## The second lake and the two logistic models

In the second linear lake the physical law is $N'=50-N$ from 20, with time in weeks. The short and long steps both halve the distance to 50 at every update. The long step reverses the sign each time. This is the comparison requested on p. 4 of the course plan.

| Step | Updates by week three | Estimate | Signed error |
| ---: | ---: | ---: | ---: |
| 0.5 week | 6 | 49.53125 | +1.02486 |
| 1.5 weeks | 2 | 42.50000 | −6.00639 |

In the weekly logistic model the capacity is 100 and the starting stock is 20. With the revised sign, the coefficient of the leading global error for a smooth positive autonomous rate along the trajectory is

$$
c(T)=-\frac12 f(N(T))\log\frac{f(N(T))}{f(N(0))}.
$$

The rates agree at 20 and 80. The coefficient therefore vanishes at week four. At week two the rate is greater and the coefficient is negative. The calculation in [check_math.py](check_math.py) checks both limits and the observed orders using the same two steps.

For the annual logistic model reset the capacity to 600 and the starting stock to 150. A discrepancy of 0.032 in the fraction corresponds to 19.2 fish. The final question carries the initial value and the equation residual into M07. M07 uses the same sine on pp. 11–12 and changes the frequency of the squared sine in a later experiment.

## Meeting 11

| Minutes | Activity | Check |
| ---: | --- | --- |
| 30 | Compare annual and four-year steps | Both overshoot the exact year-four stock. Only the longer step crosses 300. |
| 30 | Test the multiplier in two lakes, then split the annual error | Two clocks can have equal contraction per step and different errors at the same date. |
| 25 | Compare the forward and velocity-first spring schemes | Distinguish the physical energy from the preserved quadratic. |
| 35 | Return to the annual logistic lake | A second grid can reveal a discrepancy missed by the five observations. |

The worksheet uses the strict condition for continued increase. At 2.5 years a single step reaches 300 and later steps leave the stock fixed. E12 allows direct arrival under its own parameters.

## Sources and limits

- The supplied *Piano del corso Edwards Penney*, p. 4, specifies the comparison at week three. The supplied fifth edition of Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, covers the Euler construction in section 2.4, including pp. 108–109, the error bound and improved method in section 2.5 from p. 116, Runge–Kutta in section 2.6 from p. 126 and systems in section 4.3 from p. 249.
- [Earlier AMM 02, pp. 23–24](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_02/Modulo_02_en.pdf#page=23) is the source of the retained code M2.13. In this edition that code opens [M06 pp. 13–14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/06/index.html#lezione/M2.13). [M04 pp. 79–80](../../Corso/04/Slide/Modulo_04/Modulo_04_en.pdf#page=79) and [M05 pp. 75–86](../../Corso/05/Slide/Modulo_05/Modulo_05_en.pdf#page=75) provide the spring, tank and switching examples.
- The [Euler Archive](https://scholarlycommons.pacific.edu/euler-works/342/) identifies the historical volume. The classroom example uses modern notation. Driscoll and Braun define the [local truncation error](https://fncbook.com/euler/) as an exact-minus-predicted rate. Multiply it by $-h$ to obtain this module’s state defect. Their [absolute stability discussion](https://fncbook.com/absstab-diffusion/) supplies the mode test.
- [Tong, Mathematical Biology, chapter 1](https://davidtong.org/pdfs/teaching/mathematical-biology/mathbio1.pdf), sections 1.1.2, 1.2 and 1.4.1, supplies background for logistic growth, delay and predator–prey dynamics. [Raissi, Perdikaris and Karniadakis](https://arxiv.org/abs/1711.10561) motivate the equation and data terms. The parameters, validation grids and numerical examples are course calculations.
- [Q10](../questions.md) was resolved during the [M07 review](../Modulo_07/README.md#sources-and-limits). The complete course contains *Euler Steps and Stability*, Lecture 11, PDF pp. 391–410. The lecture outline uses a longer title. Internal pp. 7–12 give the relaxation comparison. Pages 9–10 yield 65 then 42.5 with a step of 1.5 weeks, or 49.53125 after six half-week steps. Page 13 uses exact minus computed for the local defect. Our signed defect reverses that order. Pages 14–15 give the global error argument and pp. 16–19 the weekly logistic example. The printed numbering of this source is separate from the earlier English edition.

## Reproduction

Run these commands from the repository root with the documented course dependencies. The browser checks use Playwright and Chromium.

```sh
python3 Corso/06/Sorgenti/euler_figures.py
bash Corso/06/build.sh
Rscript Corso/06/Laboratorio/euler.R
python3 strumenti/course_index.py
python3 Corso/Guide/print.py
python3 strumenti/pacchetto.py
python3 Revisione/Modulo_06/check_math.py
python3 Revisione/Modulo_06/check_review.py
python3 Corso/06/sito/check_site.py
python3 Revisione/Modulo_06/check_browser.py
python3 strumenti/controlla.py --pdf
```

The page record compares the rendered pairs with the preceding edition. The question record identifies the selected diagram, the exercise and the check behind each answer. The mathematical checks exercise the stated examples and boundary cases. A finite refinement test alone cannot establish a convergence theorem.
