# E06 · Euler’s method, error and stability

[Module 06](../../Corso/06/README.md) · [Paired pages](pages.md) · [Study questions and answers](topics.md) · [Exercise changes](exercises.csv) · [Retained passages](retained.csv) · [First reading](../Modulo_06/README.md)

## Two estimates of 228 fish

In the first lake $N'=120-0.4N$ and $N(0)=100$. Subtract the equilibrium value of 300 from the Euler update. The deviation is multiplied by $q=1-0.4h$, with $h$ in years. Changing the step from one to four years changes the sign of this factor. After two steps both deviations equal $-200(0.6)^2=-72$ fish.

| Step in years | First estimate | Date of second estimate | Second estimate | Exact stock on that date | Computed minus exact |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 180 | Year 2 | 228 | 210.1342 | +17.8658 |
| 4 | 420 | Year 8 | 228 | 291.8476 | −63.8476 |

The former slide 18 asked for both occurrences of 228 while its table showed only dates shared by the grids. The new table shows both dates. [Exercise 8](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/06/index.html#lezione/E6.08) then fixes the date at year eight. The annual run has reached 296.640768. Its difference from the four-year result equals the difference between the two signed errors.

In the second lake $N'=50-N$ from 20, with time in weeks. Two half-week steps and two steps of 1.5 weeks both give 42.5. At week three the finer grid reaches 49.53125. The intervals, initial conditions and coefficients belong to different models. The [laboratory](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/06/index.html#secondLake) places the two estimates at week three alongside the exact stock.

## Local error and the sign convention

Slide 11 now quantifies the effect of using the first prediction to recompute the loss rate. The computed stock exceeds the true stock by 14.0640 fish, so the loss rate is too high by 5.6256 fish per year. The difference carried into year two is 8.4384 fish. Slides 37–38 insert the endpoint of the tangent starting at the true first census,

$$
M=N(1)+80e^{-0.4}=300-120e^{-0.4}\approx219.5616.
$$

The inherited part is $228-M$. The new defect is $M-N(2)$. In this affine problem one exact and one Euler update can be interchanged since each multiplies the deviation by a scalar. A separate check on p. 91 uses $d_2=e^{-0.4}d_1$.

The supplied compilation *Differential Equations*, Lecture 11, *Euler Steps and Stability*, occupies PDF pp. 391–410. Internal p. 13 subtracts the Euler step from the exact endpoint. For the half-year example on slides 35–36 that choice gives a rate defect of −7.49230 fish per year. Multiplication by $-h$ gives the convention used in this course, a state defect of +3.74615 fish. The 43 page-specific references in the notes use the compilation’s local numbering. The original English topic M2.13 refers separately to [AMM 02, pp. 23–24](../../Slide/Modulo_02/Modulo_02_en.pdf#page=23).

## A multiplier of minus one

The affine lake returns to its starting stock after two five-year updates. A derivative of −1 at equilibrium in a nonlinear model leaves a further calculation. For the annual logistic fraction $u'=u(1-u)$, set $d=u-1$. At step two years the Euler map sends $d$ to $-d-2d^2$. Two applications give

$$
d_{\mathrm{next\ pair}}=d[1-8d^2(1+d)].
$$

For $0<|d|\le0.2$ the factor in brackets lies strictly between zero and one. The even deviations tend to zero and continuity gives the same limit for the odd ones. From 0.8 the fractions are 1.12 and 0.8512. The graph on slide 75 compares logistic steps of 1.5 and 2 years. The [interactive calculation](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/06/index.html#boundary) compares the two models at their respective stability boundaries. It fixes the number of updates and reports the elapsed time in each model.

## Other calculations

- **Mass balance, pp. 51–56.** The exact five-minute values agree with the pump trial in Module 04, slide 88, and the transformed solution in Module 05, slide 77. Overwriting A first loses 1.5 g. Overwriting B first produces an excess of 1.5 g. The simultaneous update gives 5 g in each tank and an incorrect mass difference.
- **Spring and delay, pp. 59–65.** The modified quadratic bounds the physical energy ratio between $1/1.2$ and $1/0.8$ for the velocity-first scheme at step 0.2. The delay calculation differentiates the characteristic equation at the first imaginary roots. A three-year delay requires 384 stored intervals at 128 steps per year and 768 at twice that resolution.
- **Weekly population, pp. 68–71.** The earlier table showed one endpoint. The signed errors now appear for weeks two and four on four grids. Halving from 0.5 to 0.25 weeks gives observed orders of about 1.02 and 2.10. The rates at stocks 20 and 80 agree, which cancels the leading error at week four. The notes derive the coefficient and justify the remainder on the fixed interval.
- **Annual population, pp. 72–83.** A quarter-year step gives an error of +5.122695 fish at year four. Linear interpolation at the 400 reserved midpoints gives a maximum absolute error of 5.648697 fish. Module 07 repeats the ordinary sine on pp. 11–12 and increases the frequency of the squared sine for its later test. The uniform estimate on p. 82 requires a bound throughout the interval.

## Coverage

The counts compare rendered pages against the [preceding edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/66da274c6da6dc74e7878b51f069288658d3832c). Changes to a title, diagram or citation count as visible differences.

| Material | Reviewed | Changed |
| --- | ---: | ---: |
| Lecture pages | 106 | 67 |
| Corresponding notes | 106 | 104 |
| Student pages | 22 | 19 |
| Solution pages | 22 | 22 |
| Problems with solutions | 40 | 40 |
| Study records | 56 | 56 |

The edit changes 35 catalogue titles, including the five previously phrased as questions. Each of the 16 board notes now gives a check different from the one on the projected page. The six index notes contain calculations that connect the examples in the corresponding section. The exercise log records 19 titles, seven tasks, four checks and 40 discussions of errors. The topic identifiers and page ranges are unchanged. Sixteen topic names, 55 questions and 56 answers changed. The 15 retained scan entries record credits, navigation, numbering and the repeated source link on ten separately readable pages.

## Meeting 11 and release checks

The 120-minute demonstration uses the worked slides 87 and 91. W11 keeps the first lake and requires strict increase. Exercise 12 allows direct arrival and uses the revised rates 90 and 0.3. The revision sheet retains those rates, producing 340 and 292 fish. The course map changed on pp. 1 and 3, the teaching guide on pp. 1 and 12, the workbook on p. 11 and its key on p. 4. Both revision booklets changed on p. 4. The assessment and marking guide have unchanged page images and links.

Run the [reproduction sequence](../Modulo_06/README.md#reproduction) followed by `python3 Revisione/E00/audit.py --check`. The module verifier checks 256 vector pages and 797 internal links. The [register check](../Modulo_06/check_review.py) covers 128 page pairs, 56 study records, 84 TikZ drawings, references, meeting 11 and the source archive. The [mathematical checks](../Modulo_06/check_math.py) include the 40 exercises, signed CSV, both update orders, 41 paired returns and the cancellation at week four.

The [offline browser test](../Modulo_06/check_browser.py) opens all 56 answers at four widths and checks the 16 hidden diagrams, both laboratory links, 41 starting fractions and all settings of the seven experiments. The R script was run in WebR with R 4.6.0. The Python and R checks use the same release data. The [source dossier](../Modulo_06/README.md#sources-and-limits) preserves the earlier bibliographic checks. This reading used the available compilation and the earlier English edition. It does not claim a fresh comparison with separate copies of the textbook or course plan.
