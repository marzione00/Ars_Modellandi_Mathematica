# E04 · Linear systems and the phase plane

**Source follow-up.** [E15](../E15/README.md) compares the subsequently recovered teaching files. Statements about access below describe the material available during this review.

[Course unit](../../Corso/04/README.md) · [Paired pages](pages.md) · [Study questions and answers](topics.md) · [Exercise changes](exercises.csv) · [Retained passages](retained.csv) · [First reading](../Modulo_04/README.md)

## Two lakes at the first census

The isolated lakes in Module 03 start at 150 and 250 fish. Each lake supplies 80 fish per year until depletion. Opening a channel changes both local rates immediately. The net transfer is 20 fish per year from the larger lake to the smaller one. Summing the equations removes this transfer. The two totals have the same initial slope.

| Quantity | Closed channel | Open channel at 0.2 per year |
| --- | ---: | ---: |
| Initial rate in A, fish per year | −12.5 | 7.5 |
| Initial rate in B, fish per year | 7.5 | −12.5 |
| Initial rate of the total, fish per year | −5 | −5 |
| Initial second derivative of the total, fish per year squared | −3 | 1 |
| Total after one year, fish | 393.22 | 395.40 |
| First depletion, years | 4.58 | 15.85 |

The local growth slopes at the two starting stocks are 0.3 and 0.1 per year. Thus $T''(0)=0.3A'(0)+0.1B'(0)$ for $T=A+B$. The difference between the two totals begins with $2t^2$. The [laboratory](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/04/index.html#lakes) compares the totals and this approximation over the first four years. Students can check the year-one discrepancy directly before using the linearisation on slides 107–108.

A second comparison keeps migration fixed. Near (200, 200) the linearised total remains 400. The full model gives about 328.53 fish after ten years. Writing $q=(A+B)/2$ and $d=(B-A)/2$ gives $q'=f(q)-0.001d^2$. As soon as the mean falls below 200, even the isolated growth law for that mean predicts depletion in finite time. Slide 110 uses the isolated solution to bound the time left. The calculation ends when the first stock reaches zero.

## Other calculations changed in this reading

- **Tanks, pp. 3–4 and 83–90.** The tangent at time zero predicts 5 g in A at five minutes. The exact solution for a flow of 10 L/min gives 6.10 g. The new TikZ drawing on p. 88 marks the measurements for 5, 10 and 30 L/min. A second trial holds the observed half-life at four minutes. Doubling the common tank volume from 100 L to 200 L doubles the fitted flow from 8.66 to 17.33 L/min. The ratio $q/V$ stays fixed.
- **Saddle, pp. 41–44.** The stable line is vertical in amplitude coordinates and has slope −3 in the original coordinates. In the perturbed example the distance in the amplitude plane reaches its minimum near 0.921. The amplitudes agree later, near 0.987. Their equality depends on how the eigenvectors are scaled.
- **Seeds and seedlings, pp. 52–56.** The perturbation $h$ is the rate difference called $\delta$ on p. 75 of Module 03. At $t=2.5$ months and $h=10^{-12}$, subtracting nearly equal floating point numbers can change the sign of the apparent difference from the limiting count. The first correction in the series gives a check on the sign.
- **Oscillations, pp. 71–82.** The kick changes velocity by one. Its displacement response has a right derivative of one at the jump. The integral of the input power between samples 3 and 4 gives $7\pi^2/32$, matching the increase in kinetic energy. The seasonal example converts the monthly loss rate in Module 03 to an annual rate before comparing delays.
- **Population composition, pp. 101–104 and 113–122.** With 0.25 births per adult per year an all-adult population initially grows even though both modes decay. A separate example uses two illustrative landings. The predator share rises by five percentage points, a relative increase of one quarter, with 20 predators in each landing.
- **Compartment balances, pp. 123–132.** Equality of incoming and outgoing rates establishes stationarity. Slide 131 works through an example where the second derivative is positive. Two different compositions of a fixed total then give opposite signs of the first derivative.

## Page and exercise coverage

The [page register](pages.md) compares the rendered pages with the [preceding edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/660c03253db48950ce80ae014b04bf3e329610d4). Changes in a figure, title or source line count as visible differences. The checks for unchanged pages are recorded alongside them.

| Material | Reviewed | Changed |
| --- | ---: | ---: |
| Lecture pages | 155 | 82 |
| Teaching notes | 155 | 127 |
| Student pages | 22 | 12 |
| Solution pages | 22 | 22 |
| Problems with solutions | 40 | 40 |
| Study records | 81 | 77 |

The revision changes 56 slide titles, including the 37 previously phrased as questions. The 16 board notes now check the result separately from the line shown on the slide. For example, Exercise 10 uses the invariant $u^2v^5$ to test the time found from the ratio. Each of the six index notes now compares two calculations. Navigation stays in the index itself.

The [exercise log](exercises.csv) records changes to nine titles, six tasks, two worked methods and all 40 discussions of common errors. The [study register](topics.md) includes the complete text of each question and answer. Eleven topic names, 76 questions and 77 answers changed. The 81 codes and their links to slides, notes, exercises and figures remain in place. The [five retained flags](retained.csv) cover the lecturer credits, source navigation and a spelling in an external address.

## Meetings 7 and 8

Meeting 7 retains 120 minutes and meeting 8 retains 180 minutes. The problem class includes E10 on growing errors and E40 on hidden stages. W07 uses a different matrix from the lecture. Its stable line has slope −1. Revision 07 retains that matrix and changes the start. In the three SIR examples the ratio of exit to transmission rates is 1/2 on slide 127, 1/3 on W08 and 0.30 in revision 08. Each change of data is explicit.

The changed pages are 1 and 4 in the course map, 1 and 8–9 in the teaching guide, 7–8 in the workbook and 3 in each of the workbook key, revision booklet and revision key. The problems and marking guide have unchanged page images and links.

## Editions and evidence

The notes retain links to 96 distinct pages in the earlier English AMM 05. The 61 added references use the local pagination in M. De Corato, *Differential Equations*. Lecture 07 occupies PDF pp. 284–306 of the supplied compilation and Lecture 08 pp. 307–338. The examples on the same topic sometimes have different initial conditions or coefficients. The compilation remains outside the distribution.

The [source record](../Modulo_04/README.md#sources-and-limits) distinguishes the example counts from the historical discussion in D. Tong, *Mathematical Biology*, section 1.4.1. The repository path for the original `Sistemi_Di_Equazioni/LinSys.pdf` again returned HTTP 404 at the recorded revision. The historical comparison remains open under [Q08](../questions.md). Slide 27 can be checked directly by multiplying the matrix and the proposed column.

## Verification

Run the [rebuild and test sequence](../Modulo_04/README.md#verification) from the root, followed by `python3 Revisione/E00/audit.py --check`. The module verifier checks 354 vector pages and 1,056 internal links. The [register test](../Modulo_04/check_review.py) checks 177 page pairs, 81 study records, 133 drawings, the sources, the meeting plans and the archive.

The [mathematical checks](../Modulo_04/check_math.py) include a separate midpoint calculation in mean and half-gap coordinates. The [offline browser test](../Modulo_04/check_browser.py) opens all 81 answers at four widths and checks the 16 concealed board drawings. It compares 37,262 tank settings, 46 flow estimates, 170 sampled oscillator states, 753 lake forecasts, 41 paired channel trials, 80 fishing records and 100 starting fractions with the predicted values.
