# Lot 04 · Linear systems and the phase plane

[Course unit](../../Corso/04/README.md) · [Paired page register](pages.md) · [Study questions](topics.md) · [Edition before this review](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/ec5b7eaa28b0b82e1a40d942931c4987cd8ed0d9/Corso/04)

**First reading.** See [E04](../E04/README.md) for the current page pairs, laboratory and tests. The figures below describe the first review. The review covers 155 lecture pages and their notes, 22 student pages and their worked counterparts, 40 exercises, 81 study questions, five interactive experiments and the Python laboratory. The comparison with the historical systems file remains **Deferred** under [Q08](../questions.md).

The opening experiment asks what can be learned from a single measurement. At the end of the unit students can identify a pump setting from one mass, explain how a local increase can accompany a decline in the total, and predict what a displacement sensor will miss. Each argument specifies the known initial state and the observation time.

## Findings and checks

| ID | Level | Location | Diagnosis, change and verification | Status |
| --- | --- | --- | --- | --- |
| 04.01 | P1 | 3–8, E1–2 | The first two balances assumed mixing and left the effect on B implicit. With the given concentrations the dye fluxes are 0.8 and 0.2 g/min. Net movement of 20 fish per year changes both lake signs while the total rate remains −5. The joint forecast ends at first depletion. | Verified |
| 04.02 | P0 | Note 20 | The sign of the coefficient of time in the input was reversed. For $p=tu+v$, the identity $b=p'-Mp$ gives slope $-Mu$ and constant term $u-Mv$. Substitution gives the three displayed inputs. | Verified |
| 04.03 | P0 | Notes 24, 27, E7 | Scaling by −1 preserves length. Scaling an eigenvector leaves its line fixed. For the three-dimensional example the candidate $(2,0,1)$ gives −4 in row two. Replacing the last entry by −1 gives the required zero. Verify the other two rows and the basis determinant −16. | Verified |
| 04.04 | P1 | 31–44, W07 | The excess ratio excludes equilibrium. Close the gap between the matrix exponential and a time-dependent input by differentiating the kernel and its endpoint. Signal the exchanged axes in the second node. Distinguish the stable line in physical coordinates from the line of vanishing growing amplitude. | Verified |
| 04.05 | P1 | 45–66, E10–16 | Rotation time and return time agree for the centre. On an expanding spiral the radius changes. A double root can leave either one or two directions. Specify the determinant condition for a centre, the size of the Jacobian increment and the finite lifetime of the growing radial solution. | Verified |
| 04.06 | P1 | 52–56, laboratory | The notes asked students to compare two numerical evaluations which the laboratory did not provide. Compare direct subtraction with `expm1` and the equal-rate limit at three observation times. Check both signs of the perturbation against high-precision values. | Verified |
| 04.07 | P1 | 67–82, E17–22 | After the damped example the kick formula silently returned to free motion. Restore the governing equation, its velocity jump, then the two zero initial data for continuous forcing. Separate the two inputs consistent with the sampled displacements. The Euler comparison uses a fixed final time. | Verified |
| 04.08 | P1 | 83–100, E23–29 | A measured half-life corresponds to a new setting. With known unequal initial masses, one local reading at a positive time recovers the scalar setting. When B doubles in volume the concentration gap still vanishes, while the mass gap tends to −10/3 g. Identify which volumes are restored at the drain. | Verified |
| 04.09 | P0 | 101–104, E30–31 | Opposite initial total rates for equal-sized populations were suggested without a restriction on births. Since $T'=bA-0.2T$ they require $b>0.2$. Long-term growth requires $b>0.3$. At equality $(2J+3A)'=0$ gives 150 juveniles and 300 adults. | Verified |
| 04.10 | P1 | 105–112, E32 | Subtraction alone did not exclude unequal equilibria. At $m=0.2$ a nonzero half-gap would force the mean to 100. Its derivative there is strictly negative. The exact mean equation also explains the failure of the linear forecast in the table below. | Verified |
| 04.11 | P1 | 113–122, E33–36 | Check a closed orbit using compact regular levels and a nonvanishing field. Compare the linear quarter turn with an integral along the exact level. Separate an illustrative landing share, a short survey and a full-period mean. | Verified |
| 04.12 | P1 | 123–132, E37–40 | Starting at the threshold gives an endpoint maximum. Positive initial growth leads to a finite crossing by a differential inequality. A vanishing initial infectious fraction is invariant. The derivative of the sum of two stages cannot recover their hidden transfer. | Verified |
| 04.13 | P0 | Solutions E9–11 and E36 | The general portraits obscured the specified starts. E10 showed a decomposition instead of the crossing. E36 reused a survey with different endpoints. New TikZ drawings use the exact cubic, the first quarter of the expanding spiral and the two given log readings. E10 now uses the amplitude graph on slide 44. | Verified |
| 04.14 | P2 | 133–148, booklets | Restore missing initial data and units. Use explicit sample indices and report the change in energy. Name the breeding population separately from a cohort. Compare all sixteen board statements, answers, caveats, checks, figures and references with the exercise source. | Verified |
| 04.15 | P2 | Study page, indexes, meetings 7–8 | Correct exercise links, including the oscillator card that led to a radial equation. Search by an exact exercise number. Hide board diagrams until the answer opens. Each meeting links the needed derivation and the worksheet states which data change. | Verified |
| 04.16 | P0 | Python laboratory | The previous return search stopped at 100 time units. At $h=0.99$ the first return takes about 303.52. Integrate to the upward event and report loss of numerical resolution. Reject invalid steps and nonfinite inputs. Verify both log identities and the invariant. | Verified |
| 04.17 | P2 | 1–2, 3–132, 155 | The old lecture number coincides with the current transform module. Link each of the 96 inherited examples to its own earlier slide and label the current M03 links. Keep the historical PDF separate from that edition. | Verified |
| 04.18 | P2 | Historical file | Direct comparison of the matrix examples with the original file requires recovery of that file in lot 15. | Deferred |

## The two lakes

The [laboratory](../../Corso/04/Laboratorio/README.md) starts at $(150,250)$ and stops the entire comparison at the first depletion. With $q=(A+B)/2$ and $d=(B-A)/2$, the mean obeys $q'=f(q)-0.001d^2$. The initial loss in the mean is 2.5 fish per year. The linear approximation discards that term and stays on $q=200$. It predicts $d=50e^{(0.2-2m)t}$.

| Check at $m=0.2$ per year | Full equations | How to reproduce |
| --- | ---: | --- |
| A reaches its maximum | 169.594657 fish at 5.589529 years | Bracket the change of sign of the first rate |
| Combined stock at ten years | 328.532482 fish | Add both counts before rounding. The linear prediction is 400 |
| First depletion | 15.852079 years | Stop at the first zero of the smaller stock |

The laboratory halves the Runge–Kutta step from 0.04 to 0.02 and 0.01 years and bisects each event. The independent test integrates the mean and half-gap by midpoint steps of 0.0005 years, then interpolates the crossings. With the channel shut, the first depletion agrees with $5\ln(2.5)$ from M03. The browser evaluates both forecasts at the time reached even when a later date is requested.

## Meetings and continuity

- Meeting 7 retains 120 minutes. The lecture saddle has stable line $y=-3x$. W07 changes the matrix and gives $y=-x$. Its unstable sum grows as $e^{3t}$ times the starting sum.
- Meeting 8 retains 180 minutes. Check the two thresholds separately. W08 uses $c=1/3$ and the lecture calculation uses $c=1/2$. Revisit the two tank measurements before the transform module.
- For M05 retain the velocity jump and the two tank balances. For M06 compare Euler energy at the same final time. For M08 keep the distinction between a total and a local observation.

## Sources and limits

- The [earlier English AMM 05](../../Slide/Modulo_05/Modulo_05_en.pdf) has 104 pages. Its inherited diagrams have identifiers 502–503 and 505–598. The last two digits identify the source page. [Current M03](../../Corso/03/Slide/Modulo_03/Modulo_03_en.pdf) supplies the fixed catch, stage counts, repeated rates and resonant motion.
- The [source history](../../archivio/README.md) records `Sistemi_Di_Equazioni/LinSys.pdf` at `95229f0fe9baa113973dedf54c30c4118c67eb3b`. The pinned locator returned HTTP 404. The third-component check on slide 27 is a direct matrix calculation. No conclusion about a misprint in that unavailable file is required.
- Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, fifth edition, chapters 4–6, supplies the section structure for methods and stability. The additional checks are independent derivations. See also [MIT 18.03SC on phase portraits](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iv-first-order-systems/qualitative-behavior-phase-portraits/), [linearisation](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iv-first-order-systems/linearization-near-critical-points/) and [Dawkins on repeated eigenvalues](https://tutorial.math.lamar.edu/Classes/DE/RepeatedEigenvalues.aspx).
- [David Tong, Mathematical Biology](https://davidtong.org/pdfs/teaching/mathematical-biology/mathbio1.pdf#page=45), section 1.4.1, printed pp. 39–40, gives the prey-only loss and the coexistence point in equations (1.110) and (1.111), then discusses D’Ancona and Volterra. The two landing counts are classroom data. Section 1.5.1 covers the closed SIR equations. The four-compartment balance is an extension.

## Verification

Comparing the PDF renderings before and after the review gives 48 changed projected pages, 136 notes, 20 student pages, 17 solution pages and four guide pages. The [study register](topics.md) records 51 changed entries. Page numbers, exercise numbers and topic identifiers are stable. The 354 module pages contain vector material and 1,056 internal links. The 133 distinct TikZ drawings include three used only in the solutions.

Run from the root of a clean checkout. The build uses XeLaTeX and PyMuPDF. The independent mathematics checks need SymPy and mpmath. The two browser checks use Playwright with Chromium. The student laboratory needs only the Python standard library.

```sh
python3 Corso/04/Sorgenti/balance_figures.py
bash Corso/04/build.sh
python3 Corso/Guide/print.py
python3 strumenti/course_index.py
python3 strumenti/pacchetto.py
python3 Revisione/Modulo_04/check_math.py
python3 Revisione/Modulo_04/check_review.py
python3 Corso/04/sito/check_site.py
python3 strumenti/controlla.py --pdf
python3 strumenti/prepara_sito.py ../pages-04
python3 Revisione/Modulo_04/check_browser.py ../pages-04
```
