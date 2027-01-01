# E03 · Riccati equations and oscillations

**Source follow-up.** [E15](../E15/README.md) compares the subsequently recovered teaching files. Statements about access below describe the material available during this review.

[Course unit](../../Corso/03/README.md) · [Paired pages](pages.md) · [Study questions and answers](topics.md) · [Exercise changes](exercises.csv) · [Retained passages](retained.csv) · [First reading](../Modulo_03/README.md)

## Reading the two lakes together

The first lake starts with 150 fish and the second with 250. Both lose 80 fish to fishing each year until depletion. Slide 4 uses the initial slopes to predict 12 years to depletion in the first lake and 13⅓ years to reach 350 fish in the second. Slides 24–25 give 4.58 and 10.99 years. The initial acceleration explains the direction of both errors. It is −3.75 fish per year squared in the first lake and +0.75 in the second.

Three changes of scale previously required students to infer which parameters had changed.

| Location | Data | Check |
| --- | --- | --- |
| M02 p. 110 and M03 pp. 3–6 | Growth rate 0.6 per year, capacity 600, catch 80 per year | Scaled quota 2/9. Stocks of 200 and 400 are stationary. |
| M02 p. 111 and revision 05 | Growth rate 1 per year, capacity 600, catch 96 per year | Scaled quota 0.16. Stocks of 120 and 480 are stationary. |
| Worksheet 05 | Scaled quota 3/16 | The fractions 1/4 and 3/4 are stationary. At the critical quota 1/4 the roots coalesce. |

On slide 23, measuring the stock in hundreds multiplies the reciprocal difference by 100. The input in its equation accordingly rises from 0.001 to 0.1. In Exercises 9 and 10 the key now gives the entire trajectory, including the initial ratio, before calculating the event time. The smaller stock reaches zero while the formula is finite. Exercise 11 gives the trajectory at the critical catch of 90 and restores the stationary solution.

Slide 29 and the [survey experiment](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/03/index.html#laboratory) use a separate start of 250 fish. For an observation of 284 ± 12, the lower endpoint is 272. Rounding 271.9525 to an integer would admit the proportional model incorrectly. A bound of 13 admits both models. Students can also choose a range which excludes both.

## Measurements and model assumptions

- **Substitution, pp. 30–49.** Test the slope of a candidate ray against the field on it. A squared observation loses the sign of the initial datum. On p. 40 the ratio fails at zero while the solution passes through (0, 1/e) with derivative one. The obstruction lies further left, where the implicit curve turns.
- **Two rates, pp. 57–60 and 74–75.** The seedling balance has a single maximum for every positive exit rate. The drawing on p. 75 shows the arrival flow and both exit flows. Their intersections with the arrival curve give the times of peak abundance. At 0.4 per month there are about 276 seedlings after 2.5 months. At 0.6 there are about 222 after 2.03 months. With no exits the count approaches 750 without attaining it. The laboratory includes this limit.
- **Sampling, pp. 93–100 and E36.** At time 10π both displacements vanish. For angular frequencies 1.8 and 2 the velocities are 0 and 5π. Sampling a quarter period later gives positions of about 0.206 and 8.050. The two measurements answer different questions. The first requires velocity to distinguish the states. The second distinguishes them by displacement alone.
- **Damping and forcing, pp. 109–118.** For √2 ≤ γ < 2 the free response still oscillates while the largest forced displacement occurs at zero frequency. A room starting at 16 °C at noon reaches its first maximum near 16:55 at 21.67 °C. The settled daily maximum is 24.14 °C near 15:05. The closing example records the phase of a prescribed force alongside position and velocity for Module 04.

## Coverage and editing decisions

The [page register](pages.md) compares the rendered files with [the preceding edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/4e1b03f2bce7323e753e953cd20ef58ffc8b2966). A changed source line or diagram counts as a change. The two registers preserve the original page numbers and study addresses.

| Material | Reviewed | Changed |
| --- | ---: | ---: |
| Projected slides | 141 | 61 |
| Corresponding notes | 141 | 113 |
| Student pages | 22 | 13 |
| Solution pages | 22 | 22 |
| Problems with worked solutions | 40 | 40 |
| Study records | 76 | 65 |

Of 37 revised slide titles, 22 previously ended with a question mark. The remaining questions on the study page ask for a calculation or an explanation from stated data. For example, the former heading “Which lake are we modelling?” becomes “Two quotas at the same carrying capacity”. The note computes the change in the initial rate at 150 fish. The 16 board notes now supply an independent check. The six index notes each compare two calculations.

The exercise register records 40 revisions to the discussion of errors, seven titles, seven tasks, three worked methods and one check. The study register identifies seven revised titles, 64 questions and 65 answers. The [three remaining repetitions](retained.csv) concern credits and the size of the problem class.

**Meetings 5 and 6.** The plans retain 120 and 180 minutes. The meeting 5 calculation ends with the coefficient of the resonant trial. Meeting 6 compares two sampling schedules. Updated pages in the guide series are the course map pp. 1–2, teaching guide pp. 1 and 6–7, workbook pp. 5–6, workbook key p. 2 and both revision booklets p. 2. The problems and marking guide have unchanged page images and links.

## Source editions and outstanding question

The notes retain links to 96 distinct pages in the earlier English lectures. A separate set of 52 references identifies related examples in M. De Corato, *Differential Equations*, Lectures 05 and 06. Page numbers restart with each lecture. In the supplied compilation Lecture 05 occupies PDF pp. 229–251 and Lecture 06 pp. 252–283. These references use the lecture pagination. The compilation is excluded from distribution.

[Q07](../questions.md) remains open. The original linear equations presentation listed in the [first source review](../Modulo_03/README.md#sources-and-limits) still returned HTTP 404 at the recorded revision. The original page numbering requires a copy of that presentation.

## Verification

Run the [rebuild and test sequence](../Modulo_03/README.md#reproducing-the-checks) from the root, followed by `python3 Revisione/E00/audit.py --check`. The module verifier checks 987 internal links and 326 vector pages. The [register test](../Modulo_03/check_review.py) compares both study fields, 163 page pairs, the board and source references, the meetings, the laboratory output and the source archive.

The [independent calculations](../Modulo_03/check_math.py) include the complete lake trajectories and the first indoor maximum. The [offline browser test](../Modulo_03/check_browser.py) opens each study answer at widths of 320, 360, 768 and 1,280 pixels. It checks all 16 concealed diagrams, 180,901 lake settings, 2,046 survey intervals, 101 exit rates, 80,601 forced motions, 50 damping values and the worksheet controls.
