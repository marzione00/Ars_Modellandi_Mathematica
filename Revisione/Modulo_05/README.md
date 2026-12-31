# Lot 05 · Laplace transforms

[Course unit](../../Corso/05/README.md) · [Paired page register](pages.md) · [Study questions](topics.md) · [Edition before this review](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/d3ece40473499c2bb637672f118d76c969ba6e03)

**First review.** For the current register and the second reading, see [E05](../E05/README.md). The review covers 153 slides with their notes, 22 student pages with their solutions, all 40 problems, 80 study questions, five experiments and meetings 9–10. The page register compares rendered pages. There are visible changes on 62 slides, 133 notes, 18 student pages and 15 solution pages. The question register identifies the 38 records whose content or references changed. All study codes and page numbers are preserved.

## Findings and checks

| ID | Level | Location | Diagnosis, change and verification | Status |
| --- | --- | --- | --- | --- |
| 05.01 | P1 | 3–4, 59–64, W09 | “From rest” left the displacement open. Specify each initial state in the experiment. At time π, the forcing adds π/2 to velocity in each trial. | Verified |
| 05.02 | P1 | 5–15 | Separate the ordinary series of ones from a probability distribution. A value at one instant cannot change the integral. The finite window at the pole gives T. A power with exponent between −1 and 0 needs an improper integral at zero. | Verified |
| 05.03 | P1 | 17–26 | Define X before integration by parts. State the continuity conditions for the two derivatives. Check both signs with the expansion at large positive s. | Verified |
| 05.04 | P0 | M6.24, E13 | The study answer omitted the minus sign. If $S=a/(s^2+a^2)$ then $X=-S'/(2a)$. Applying the differential operator to $t\sin(at)/(2a)$ recovers the positive cosine. Check the velocity at π for a = 2. | Verified |
| 05.05 | P0 | Solution E16 | The table showed (1, −1) although the exercise specifies (2, −3). A separate TikZ table now gives $s^2X-2s+3$ and $4sX-8$. Test the whole operator on $2-3t$. | Verified |
| 05.06 | P1 | 27–40, E17–19 | Show the missing cancellation in the cleared numerator. Separate polynomial division from ordinary inversion. At the double pole, the regular factor has value 2 and derivative 1. | Verified |
| 05.07 | P1 | 43–48, M6.17 and M6.54 | The two cards asked the same cancellation question. Check initial decline in one and a perturbed velocity in the other. For −3.99 the minimum precedes equality of the two position terms. | Verified |
| 05.08 | P2 | 49–60, E5, E12 | The velocity card used a different frequency from E5. Restore the unit circle. Give the complete equation in E12 and contrast its bounded response with unit-frequency resonance. | Verified |
| 05.09 | P1 | 69–74, E3, E23 | Separate the signed sine coefficients from amplitudes. Both free modes cancel in the forced balance. Distinguish poles of the resolvent from poles supplied by the input. | Verified |
| 05.10 | P1 | 75–82, E24–27 | Specify volumes, flows and the resets before the dose and outlet trials. The one-gram trial starts with water in B. For the outlet, 200 gram-minutes times 0.05 per minute accounts for all ten grams. | Verified |
| 05.11 | P1 | 83–96, E28–30 | The second kick was given before its sign was requested. Leave its coefficient unknown. State causality, time invariance and zero initial state for convolution. Test both signs of the rate gap and its zero limit. | Verified |
| 05.12 | P1 | 97–108, E31–34 | Supply the full periodic transform. Distinguish an instantaneous adjustment rate of 0.5 from halving the gap in one unit. Use a continuous inverse in the pole test. The mean 2 is compatible with positions 1 and 3 recurring forever. | Verified |
| 05.13 | P1 | 109–126, E35–38 | Cohort age measures time since entry. Identify the early integration limits and interpret fractional batches as quadrature weights. The only positive tie, at 3.506737 years, lies strictly between the two peak times. | Verified |
| 05.14 | P1 | 127–130, E39–40 | Put the deadline into the optimisation. Give both point counts and accumulated totals for the delay comparison. Check the analytic maximum against 4,001 candidate dates for each of 24 settings. | Verified |
| 05.15 | P1 | Python and browser | Subtraction lost precision for young cohorts. Evaluate the area as $1000q^2(3-q)$ with $q=1-e^{-0.2t}$. A negative rate gap could also cause overflow in a decaying response. Test a horizon of 1,000 and a gap of −0.9. | Verified |
| 05.16 | P2 | Topic and course indexes | Match each changed illustration to its problem. Exact exercise search distinguishes 1 from 10. Board diagrams appear with the answer. Rebuilding the map after indexing also restores the M04 lake links to E32. | Verified |
| 05.17 | P2 | Meetings 9–10 | The forced problem pair pointed to a double-pole example with a different equation. Use slides 53–54 and 59–60. Check worksheet and revision links, units and durations. | Verified |
| 05.18 | P2 | Notes and references | Link 96 inherited diagrams to their earlier English pages. Distinguish the old numbering from M06 on Euler steps. The historical pagination remains a separate question. | Verified for the English edition |
| 05.19 | P2 | Original example map | Recover the historical file and compare the thirteen inherited example rows against both sets of page numbers under [Q09](../questions.md). | Deferred to lot 15 |

## What changes between meetings

| Trial | Fixed data | Result to compare |
| --- | --- | --- |
| E13, E21 and W09 | $x''+4x=\cos(2t)$, initial states $(0,0)$, $(1,-1)$ and $(1,0)$ | Subtract two trials. The difference is a free oscillation. The common forced term is $t\sin(2t)/4$. |
| W09 revision | Angular frequency 3 and velocity zero. Try initial position 2, then 5. | The free contribution vanishes at $\pi/6$. Both positions equal $\pi/36$. |
| W10 | Accounts begin at 80 and 20. The first balance is 65 after two years. | The difference halves in two years, so $k=\ln(2)/4$ per year. |
| W10 revision | Accounts begin at 90 and 10. The first balance is 70 after one year. | The difference halves in one year, so $k=\ln(2)/2$ per year. |
| M05 and the cohort path | Compare deadlines at years four and five under costless holding. | The best time in the lake is $\ln(3)/0.4$ years. The release dates are 1.253 and 2.253 years after the start. |

The year-four optimisation makes the distinction between an unconstrained optimum and a feasible date measurable. For a deadline $T>0$, write $u=T-\tau$. The logarithmic derivative with respect to time in the lake is

$$m-0.2+\frac{0.4}{e^{0.4u}-1}.$$

It decreases strictly for $u>0$. A delay improves the count precisely when this derivative is negative at $T$. At $T=4$ the threshold is 0.09881186 per year. Holding losses of 0.1 per year already favour immediate release. With costless holding, delaying one year increases the expected adult count from 215.17 to 230.11 but reduces the total through the census from 742.73 to 518.86 adult-years.

## Sources and limits

The [earlier English AMM 06](../../Slide/Modulo_06/Modulo_06_en.pdf) has 104 pages. The source guide maps its example pages separately from the [inherited example numbering](../../Corso/05/Sorgenti/README.md#original-examples-in-the-revised-sequence). The pinned path `LaplaceTransform/lapalce_mod.pdf` in `marzione00/Advanced_calculus_and_stochastic_processes` at `95229f0fe9baa113973dedf54c30c4118c67eb3b` returned HTTP 404. This leaves the historical pagination unverified. The current [oscillator](../../Corso/03/README.md) and [systems](../../Corso/04/README.md) units supply the transfer examples.

Chapter 7 of Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, fifth edition, supplies the transformation methods. The [module references](../../Corso/05/README.md#interpretation-and-sources) identify NIST DLMF 1.14(iii), MacTutor, Dawkins and MIT 18.03SC. The constant sequence illustrates geometric weighting. The release schedules and mortality rates are illustrative model inputs.

## Reproduction

Run from the repository root with XeLaTeX, PyMuPDF, SymPy, ReportLab and Playwright with Chromium. The student experiment itself needs only standard Python. Use the existing browser environment variable `CHROMIUM` when required. Rebuild the course index **before** the printable map.

```sh
python3 Corso/05/Sorgenti/transform_figures.py
bash Corso/05/build.sh
python3 strumenti/course_index.py
python3 Corso/Guide/print.py
python3 strumenti/pacchetto.py
python3 Revisione/Modulo_05/check_math.py
python3 Revisione/Modulo_05/check_review.py
python3 Corso/05/sito/check_site.py
python3 Revisione/Modulo_05/check_browser.py
python3 strumenti/controlla.py --pdf
```

The module verifier checks 350 vector pages and 1,045 internal links. The browser test opens every study card at a width of 320 pixels and checks 31,252 tank settings, 99 spring states, 444 weighted records, 4,503 rate pairs and 120 census settings. The registers cover the current teaching unit. The course-wide checks scheduled in lots 11–16 remain separate.
