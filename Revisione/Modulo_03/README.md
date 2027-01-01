# Lot 03 · Riccati equations and oscillations

[Course unit](../../Corso/03/README.md) · [Paired page register](pages.md) · [Study questions](topics.md) · [Edition before the review](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/ae82d02e7307ed44e29b26efa0479e837e79a91f/Corso/03)

**First reading.** See [E03](../E03/README.md) for the current page pairs, laboratory and tests. The figures below describe the first review. The review covers the 141 projected pages, 141 teaching notes, 22 student pages, 22 solution pages, 40 exercises, 76 study records and the laboratory. The earlier linear equations original remains **Deferred** under [Q07](../questions.md).

The comparison of the rendered files shows changes on 40 projected pages, 117 teaching notes, 19 student pages and 14 solution pages. Some differences come from corrected references or drawing labels. The study index has 43 changed records. All identifiers, page numbers and exercise numbers remain in place. The six changed pages in the course guides are counted separately.

## Findings and checks

| ID | Level | Location | Diagnosis, change and verification | Status |
| --- | --- | --- | --- | --- |
| 03.01 | P1 | 3–6, E1–2, W05 | The denominator in the scaled quota was easy to mistake for peak recruitment. The chain rule gives $du/ds=N'/(rK)$ and the peak is $rK/4$. The new lakes therefore remove eight ninths of peak growth. Compare the three cases below. | Verified |
| 03.02 | P1 | 7–16, E3–6 | The reciprocal omits a solution. State continuity and recover the reference before division. With $p=-1/x$ the coefficient $2p+2/x$ vanishes. The data give $u=2-x$. Direct substitution gives slope 2 at $(1,0)$. | Verified |
| 03.03 | P0 | Note 22 | The note assigned a constant derivative to intervals about the roots. $F'(n)=0.6-0.2n$ takes the values 0.2, 0 and −0.2 at 2, 3 and 4 respectively. The sign of $F$ confirms the stability classification. | Verified |
| 03.04 | P1 | 23–27, E9–11 | The recovery ratio was introduced only between the roots and then reused below both. It obeys $z'=0.2z$ even for negative $z$. From 150 fish depletion occurs at $z=-1/2$ before the formal pole at $z=-1$. The time at quota 91 is a separate passage from 350 down to 250. | Verified |
| 03.05 | P0 | Solution E8 | The old plot used 100 to 500 fish from slide 21. The new TikZ plot starts at 300 and marks 600 at $\ln(7)/0.8$ years. The ratio falls from 1 to 1/7. | Verified |
| 03.06 | P0 | Laboratory | The algebraic rate at zero was −80 although the simulation stopped fishing. The stopped rate is zero. Tests include an empty lake, both steady stocks, a small positive count, a large initial value and composition of the flow before and after depletion. | Verified |
| 03.07 | P0 | 33–34 | A different initial point on the same curve need not change the fitted slope. It equals $(4+v_0^2)/x_0$. The transformed line loses the sign of the original observation. The positive branch requires $x>4/5$. | Verified |
| 03.08 | P1 | 35–47 | A pole in log coordinates, an excluded diagonal and a singular choice of coordinates have different consequences. The branch through $(1,1)$ for $y'=y/(x+y)$ extends across zero to $x>-e^{-2}$. The negative branch touches an excluded point, now drawn open. The integral on slide 44 has a logarithmic tail. | Verified |
| 03.09 | P1 | 52–63, E21–24 | Add the missing elimination step for the adult population. Check the total independently. The repeated root follows from applying the same first-order operator twice. Differentiate the exponential with respect to the root at fixed time. | Verified |
| 03.10 | P2 | 60, 74–75 | The peak calculation appeared twice with equal rates. The second treatment now derives the unequal-rate peak and takes the limit. The calculation uses months. The earlier adult example uses years. | Verified |
| 03.11 | P0 | 65, 77–81, 88–89 | Data suppress a coefficient, leaving the roots unchanged. A quadratic trial assumes $P(0)\ne0$ and some coefficients may vanish. Test the exception $y''=t^2$. Both trial coefficients contribute to the sine equation $-A-3B=1$. | Verified |
| 03.12 | P1 | 92–100, E34–36 | Restore the undamped equation after the damped example. The two gaps 0.02 and 0.2 give envelope zeros at $100\pi$ and $10\pi$. The work in the third cycle is $5\pi^2/8$, distinct from the total $9\pi^2/8$. | Verified |
| 03.13 | P1 | 108–113, M3.57 | The maximum shifts to zero frequency at equality $\gamma=\sqrt2$. Free motion can still oscillate there. At $\gamma=1$ the three frequencies are $2,\sqrt3,\sqrt2$. Convert phase to time before interpreting the wetland delay. | Verified |
| 03.14 | P0 | 117–118, M3.58 | A nontrivial free orbit with energy 2 never passes through the origin. At zero displacement its velocities are ±2. For the forced example distinguish the vector field at a fixed point from the actual state at the second time. | Verified |
| 03.15 | P2 | 119–134, website, print | Keep the 16 board questions independent of browsing order. Reveal the solution diagram with the answer. Search by an exact exercise number. The same prompt, solution, pitfall, check, figure and slide reference are tested against the book. | Verified |
| 03.16 | P2 | Notes 3–118 and 141 | A generic citation could lead to a different lecture. Link each of the 96 inherited diagrams to its earlier English slide. Identify original and current pagination separately. | Verified |
| 03.17 | P3 | Printed exercises and lecture | Provide negative space on axes where the solution requires it. Mark the clockwise direction of the energy curve. Preserve IBM Plex, Chakra Petch, Latin Modern Math and native TikZ throughout. | Verified |

## What changes between examples?

| Setting | Scaled quota | Positive equilibrium fractions |
| --- | ---: | --- |
| M02 p. 111 and the revision problem for meeting 5 | 0.16 | 0.2 and 0.8 |
| M03 pp. 3–6 and M02 p. 110 | 2/9 | 1/3 and 2/3 |
| Worksheet 05 | 3/16 | 1/4 and 3/4 |
| Limiting quota | 1/4 | A double equilibrium at 1/2 |

The fixed quota and the proportional policy both remove 80 fish per year at a stock of 250. The initial slope is 7.5 fish per year. After five years the stocks are 295.07 and 271.95 respectively. An observation with a guaranteed error of at most ten fish could distinguish these two predictions if the parameters are exact. The [laboratory](../../Corso/03/Laboratorio/README.md) shows the stocks and catches together.

For seedlings with $L(0)=0$ and input $300e^{-0.4t}$, the peak occurs at $\ln(1+\delta/0.4)/\delta$ when the loss coefficient $0.4+\delta$ is positive and $\delta\ne0$. At equal rates it occurs at 2.5 months. At zero loss the count approaches 750 without a finite maximum. Factoring out the slower exponential avoids overflow for negative rate differences at late times.

## Meetings and assessment

- **Meeting 5, 120 minutes.** Connect the scaling to the reciprocal shift, check invariant lines and then contrast the two uses of homogeneous. End with a failed sinusoidal trial and a successful one. Worksheet 05 and revision 05 both link to slide 6. Their inputs are intentionally different.
- **Meeting 6, 180 minutes.** Pair E22, E27 and E25 with distinct, repeated and complex roots in that order. Compare E31, E34 and E36 using both initial conditions. A sensor taking readings at $t=n\pi/2$ always sees zero displacement for the resonant response. Its velocity is $(-1)^nn\pi/4$. Moving the samples by $\pi/4$ gives displacements $(-1)^nt/4$.
- **Hand-off.** Carry the state into Module 04 and the forced response into Module 05. The two-component state determines autonomous motion. For a prescribed periodic input the time or the phase must also be specified.
- **Guide comparison.** The [teaching guide](../../Corso/Guide/Teaching_guide.pdf) changes on pp. 6–7, the [workbook](../../Corso/Guide/Student_workbook.pdf) on p. 5 and the [key](../../Corso/Guide/Workbook_key.pdf) on p. 2. Both revision PDFs change only the slide reference on p. 2. The problems, marking guide and course map have unchanged page images and links.

## Sources and limits

- Marzio De Corato, *Bernoulli, Riccati and Homogeneous ODEs*, supplied V2, pp. 27–39, 48–60 and 63–65. The calculation printed on p. 35 gives $u=x+Cx^2$. Differentiation contradicts $u'=-1$. The current lecture already used the correct solution. The revised note shows the cancellation and identifies the discrepancy.
- C. H. Edwards, D. E. Penney and D. Calvis, *Differential Equations and Boundary Value Problems*, fifth edition. Section 1.6, problem 63, printed p. 70 gives the Riccati reduction. The section references for linear modes, forced motion and elimination follow chapters 3 and 4 of the supplied edition. Private source copies are excluded.
- [Euler Archive E62](https://scholarlycommons.pacific.edu/euler-works/62/) distinguishes the writing and publication dates. The classroom calculation uses modern second-order notation. Compare [MIT 18.03SC](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/pure-resonance/), [Dawkins](https://tutorial.math.lamar.edu/classes/de/substitutions.aspx) and the [Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Riccati_equation) for the analytical methods. The classroom rates are illustrative.
- **Q07, lot 15.** The original `Equazioni_differenziali_lineari/Rev2/Presentation_updated_v9.pdf` returned HTTP 404 at the [recorded revision](https://github.com/marzione00/Advanced_calculus_and_stochastic_processes/tree/95229f0fe9baa113973dedf54c30c4118c67eb3b). Compare the historical numbering if that copy is recovered. The [earlier English linear equations](../../Slide/Modulo_03/Modulo_03_en.pdf) and [Riccati](../../Slide/Modulo_04/Modulo_04_en.pdf) lectures have their own pagination.

## Reproducing the checks

Use Python with SymPy, PyMuPDF and Playwright, Chromium and XeLaTeX. Run from the repository root and use a new directory for the staged site. Set `CHROMIUM` to the browser executable if needed.

```sh
python3 Corso/03/Sorgenti/mode_figures.py
(cd Corso/03 && bash build.sh 03)
python3 Corso/Guide/print.py
python3 strumenti/course_index.py
python3 strumenti/pacchetto.py
python3 Revisione/Modulo_03/check_math.py
python3 Revisione/Modulo_03/check_review.py
python3 Corso/03/sito/check_site.py
python3 strumenti/controlla.py --pdf
python3 strumenti/prepara_sito.py ../pages-03
python3 Revisione/Modulo_03/check_browser.py ../pages-03
```

The mathematical checks use independent identities, limits, initial data and numerical comparisons. The first browser test traversed all 76 study cards at 320 pixels and compared the three controls with independent formulas for 180,901 lake settings, 80,601 oscillator settings and 50 damping values. It sampled the displayed table separately. The first release had 985 internal links.