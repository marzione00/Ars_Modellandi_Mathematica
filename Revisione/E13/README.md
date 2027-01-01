# E13 · The fifteen meetings and the eight handouts

[Teaching guide](../../Corso/Guide/Teaching_guide.pdf) · [Student workbook](../../Corso/Guide/Student_workbook.pdf) · [Workbook key](../../Corso/Guide/Workbook_key.pdf) · [Written problems](../../Corso/Guide/Problems.pdf) · [Marking guide](../../Corso/Guide/Marking_guide.pdf) · [Revision](../../Corso/Guide/Revision.pdf) · [Revision key](../../Corso/Guide/Revision_key.pdf) · [Course map](../../Corso/Guide/Course_map.pdf)

## Timetable and readings

The timetable on p. 1 of the teaching guide follows the supplied `Programma_equazioni_differenziali.pdf`, pp. 1–3. Meetings 01–10 pair a two-hour lecture with a three-hour problem class each week. Euler’s method on 15 March is a two-hour lecture. The four instructor demonstrations begin on 16 March. The allocation is 5 hours for complex numbers, 22 for differential equations, 5 for machine learning and 6 for quantum computing. G.052 and SA.115 Paolo VI are the rooms listed in the supplied timetable. This comparison checks the scheduled rooms, without claiming a live booking.

The printed plans now link each of the 50 exercise references directly to its solution page. The old label led to the meeting overview. The site gives the same meeting number, time, type and room. Exercise 35 of Module 02 occurs twice because the second calculation changes the method.

## Reworking each sheet

The first column gives the teaching plan, student worksheet and solution page in that order. Letters refer to this printing. Each line uses the data of that sheet.

| Pages | Meeting and calculation | Choice and comparison |
| --- | --- | --- |
| 2 / 1 / 1 | 01. Multiplication sends the vertices to 0, 3 + 4i, −1 + 7i and −4 + 3i. The columns have dot product zero and determinant 25. | B. The inverse is (3 − 4i)/25. |
| 3 / 2 / 1 | 02. At −2 the orbit fixes 2. At 2 it reaches 6 and 38. For r > 2 and a parameter of modulus at most 2 the excess over 2 grows by at least r + 2. | C. The stopping question now quantifies over the whole parameter disc. Four bounded steps cannot decide membership. |
| 4 / 3 / 1 | 03. Matching the slopes gives 0.75 per year. Initial curvatures are 84.375 and 56.25. At one year the forecasts are 317.55 and 285.22. | A. Only the logistic forecast lies in [284, 316]. The opening survey 288 ± 5 is a separate test. |
| 5 / 4 / 2 | 04. The reciprocal is 1 + 3 exp(−t). At 450 fish the odds are 3, giving ln 9 years. Starting at zero gives no crossing. | A. The reciprocal keeps the equilibrium at one. |
| 6 / 5 / 2 | 05. For h = 3/16 the roots are 1/4 and 3/4. The field is positive between them. Shifting by 1/4 and inverting gives v′ + v/2 = 1. | C. At h = 1/4 the squared gap enters with a negative sign. Only the upper side is attracted. |
| 7 / 6 / 2 | 06. The resonant coefficient is 1/4. At π/2 and π the velocities are −π/4 and π/2. Offsetting the samples by π/4 gives alternating positions of magnitude t/4. | B. Zero position readings alone establish no velocity. At 10π the two driving frequencies in the plan give velocities 0 and 5π. |
| 8 / 7 / 3 | 07. The sum grows at rate 3 and the difference decays at rate 1. The stable line is y = −x. The second starting sum reaches 1 at ln(100)/3. | C. Measure the sum. In the two-lake opening example migration changes the rates from −12.5 and +7.5 to +7.5 and −12.5 fish per year. |
| 9 / 8 / 3 | 08. The three initial derivatives −0.01176, +0.00776 and +0.004 sum to zero. At an interior maximum the susceptible fraction crosses 1/3 downwards. | A. With s initially 0.30 the maximum occurs immediately. The revised initial fractions sum to one. |
| 10 / 9 / 3 | 09. The transform separates into s/(s² + 4) and s/(s² + 4)². Inverting gives cos(2t) and t sin(2t)/4. Only the latter survives zero initial data. | B. The repeated poles yield the factor t. The worksheet now gives the derivative identity needed for the inversion. |
| 11 / 10 / 4 | 10. Total 100, difference 60 exp(−2kt). At year two y = 35 and the difference has halved. Thus k = ln(2)/4 per year and x(4) = 57.5. | C. The total contains no information about k. The tank example also needs volume to recover flow. |
| 12 / 11 / 4 | 11. The multiplier is 1 − 0.4h. A single step yields 420. Annual steps give 274.08, below equilibrium but 14.46 above the true year-four stock. | B. Strict increase at every update requires 0 < h < 2.5 years. At equality the first update reaches 300. |
| 13 / 12 / 4 | 12. Both perturbation and derivative vanish at odd tenths. Excesses are 11.7063, 12 and 0 fish at 0.045, 0.05 and 0.10 years respectively. | B. Year 0.15 reveals an excess of 12. At a peak of the perturbation the equation residual can still be nonzero. |
| 14 / 13 / 5 | 13. Take the geometric mean of 282/318 and 518/82, then convert the odds to 421.79 fish. The fixed intercept gives 421.87. | A. Interpolation. The student page keeps the withheld count out of view. [Four fits](../Confronti/inverse.md) |
| 15 / 14 / 5 | 14. HH gives (1, 0), HZH gives (0, 1). In HMH each measured branch gives a fair bit after H. For p = 1/4 the count variances for repeated and fresh readings are 1,875 and 18.75. | A. A common sign preserves the zero probability of one. The plan now asks for the variance of the count explicitly. |
| 16 / 15 / 5 | 15. Both accumulated rates increase. The forecasts at year 2.25 are 455.86 and 444.92. The gaps at years one and three are 38.14 and 18.96, so only year one separates the error intervals. | C. The interval [290, 320] excludes both predictions. |

## Three written cases and their marks

The pages correspond in the problems and marking guide. The [twelve online variations](../Confronti/marking.md) and the [revision questions](../../Corso/Guide/revision.js) use different numbers.

| Page | Independent calculation | Mark allocation |
| --- | --- | --- |
| A · 1 | The gap is −4 exp(−2t). With multiplier 1 − 2h, annual updates alternate, half-year steps reach equilibrium, and quarterly steps give 9.75 after a year. Strict increase needs 0 < h < 1/2. The rounded price interval [9.455, 9.465) gives approximate rate limits of 1.99326 and 2.01178 per year, with central estimate 2.00248. Demand at 6 determines b, then c. | 3 + 3 + 2 + 2. The question now specifies the tie rule and distinguishes the given product from the later unknown. |
| B · 2 | The census decision follows worksheet 15. The exact dates are ln 3 and ln 9. Subtracting these from the printed Euler dates gives +13.66 and +2.33 days. The omitted middle count tests interpolation with error −10.25 fish. Independent repeats can assess counting noise. | 3 + 3 + 2 + 2. The prompt requests both gaps and fixes the direction of subtraction. |
| C · 3 | The candidate v starts at 1/4. It has zero residual at all twenty dates and an excess of 12 fish at 0.05. Gate probabilities are 0, 1 and 1/2. The shifted values (2 ± √3)/4 give √3/4 per radian and √3/2 per year. Start 59 has the lower loss. Selecting 37 for its smaller absolute error at year six consumes the independent test. | 3 + 2 + 3 + 2. The brief defines v, the angular direction is explicit and the last part identifies the annual law. |

## Further practice

Each line pairs one revision page with the same page in the key. Each pair of results follows the order of the two prompts. Values below are given before rounding where an exact expression is short.

| Page | First question pair | Second question pair | Third question pair |
| --- | --- | --- | --- |
| 1 | W01. 5, 1/5 | W02. 3, 2 | W03. 0.6, 11.85318 fish |
| 2 | W04. −4, 1/2 | W05. 0.2, −0.01 | W06. −π/4, 5π/16 |
| 3 | W07. 0.16, 1 | W08. 0.3, −0.15 percentage points per day | W09. 1/6, π/36 |
| 4 | W10. ln(2)/2, 55 | W11. 340, 292 fish | W12. 15 fish, 0 per year |
| 5 | W13. 1/2, 500/3 fish | W14. 1/4, 3/4 | W15. 324 fish, bound 15 |
| 6 | A1. ln 2, 4 years | A2. 10, 11.96875 | A3. ln 4, ln(8/2.05) |
| 7 | A4. 2.5, 1.5 | B1. 220.071 fish, one law | B2. gap 10, five readings |
| 8 | B3. ln 4, −9.59744 days | B4. +7, +2 fish | C1. 30 fish, 150π fish per year |
| 9 | C2. 0.8, 0.7 | C3. 0.25, −0.3 per year | C4. 7 fish, zero test dates |

The [seven map pages](../E11/README.md) lead in order to combined catches 160 and 156.8, release at year 2.253, readings π/2 and 5π/16, exchange coefficient ln(3)/6 per minute, prices 21 and 9 versus 13.8 and 14.76, separation at year one and a mixed readout of 200 fish. Page 2 now distinguishes maturation from losses. Page 6 gives the 0.032 sine amplitude used on the linked slide.

## Checks and limits

- [Handouts](../Confronti/check_handouts.py) checked 800 text correspondences, glyph bounds and answer separation across all 67 pages. [Links](../Confronti/check_guide_links.py) checked 1,118 annotations, 661 distinct destinations, 711 PDF page references and 123 offline destinations.
- [Choices](check_choices.py) exercised all 45 original option identifiers through import, display, correction and both text reports. Previously every third worksheet had A as its correct letter. The student PDF, key, browser and exports now use a separate display order. Progress files continue to store the option identifier. A letter copied by hand from an earlier printing must be read with that printing.
- [Self-assessment](../Confronti/check_marks.cjs) enumerated 177,147 sets of marks, one case at a time. The 54 numerical practice answers passed the [independent calculations](../../strumenti/check_revision.cjs). The assessment, revision and notebook browser checks include saved drafts and changes of context. Marking written arguments remains a human judgement.
- Run the checks from the repository root. The Python checks of the handouts use PyMuPDF. Browser checks use Playwright and Chromium. Each linked script under E13 and Confronti accepts the staged site as an optional argument.
