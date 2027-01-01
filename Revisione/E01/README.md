# E01 · Complex numbers and iteration

**Source follow-up.** [E15](../E15/README.md) compares the subsequently recovered teaching files. Statements about access below describe the material available during this review.

[Study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/01/index.html) · [PDFs](../../Corso/01/Slide/Modulo_01/README.md) · [First reading](../Modulo_01/README.md) · [E00](../E00/README.md) · [Edition before E01](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/83c51734b7126c7717b08af5f64c12912c35eb7f)

## Reading record

| Material | Extent | Comparison with the preceding edition |
| --- | --- | --- |
| [Lecture and notes](pages.md) | 106 pairs | 51 slides and 101 notes differ on rendering. Changes to source entries alone count here. Nineteen titles changed. |
| [Exercise fields](exercises.csv) | All 64 problems and solutions | 8 titles, 11 tasks, 6 methods, 57 accounts of errors and 13 checks changed. Of 34 pages in each book, 17 student pages and 34 solution pages differ. |
| [Study questions and figures](topics.md) | 49 topics | 43 questions and 41 answers changed across 43 records. The codes, page ranges, source figures and exercise links are stable. |
| [Laboratory](../../Corso/01/Laboratorio/README.md) | Orbit calculator and Python experiments | The calculator reports the distance to the fixed point. The Python calculation encloses the 38th iterate by interval arithmetic. |
| [Teaching material](../../Corso/Guide/README.md) | Meetings 1–2, W01–W02, revision and study paths | The timetable is unchanged. The two meetings use the opening quadratic and the first strict crossing of the escape radius. |

## Mathematical findings

| ID | Level | Location | Evidence and correction |
| --- | --- | --- | --- |
| E01.01 | P1 | 7–10, 27 and 31 | The ratio estimate on slide 27 needs the modulus of a product. Slide 9 derives conjugation of a product from the Cartesian expansion. Slide 10 then takes nonnegative square roots. The polar interpretation can wait until slide 31. |
| E01.02 | P1 | 23, 27–28, 43 and E28 | Compare two triangles with the sector to obtain the derivative on the circle. Bound the Taylor remainder by the first omitted power divided by its factorial. For E28, multiply the two absolutely convergent exponential series and collect terms of total degree n by the binomial theorem. This gives a proof of the angle identities independent of slide 21. |
| E01.03 | P1 | 40–41 | The input lines x = 1 and y = 1 meet once. Their images meet twice. The point 1 + i maps to 2i. Two different inputs, 1 − i and −1 + i, both map to −2i. |
| E01.04 | P1 | 51–52 | At four samples per second, the rotations at 1 Hz and 5 Hz agree at every sample. Their positions differ by a half turn at 1/8 s. The laboratory verifies the distance 2 between these unit vectors. |
| E01.05 | P1 | 57–63, W02, M1.31 and E63 | Start at zero. With c = −2 the orbit stays at 2 from the second iterate. With c = 2 it reaches 6. With c = 0.3 + 0.6i the first strict crossing occurs at 15. For c = −0.2 + 0.6i the invariant disk below settles the question. |
| E01.06 | P1 | 72–73 and 81–82 | A finite Newton basin plot assigns a colour when a root passes the tolerance test. The singular start at zero for the cubic and quartic has no Newton step. For the opening quadratic a real start at 7 reaches the pole 3 in one step. Starting at 3 ± 8i instead leads to the two conjugate roots. |
| E01.07 | P1 | 104–105, E64 and M1.49 | For perpendicular phasors the cross term already vanishes. Averaging the amplitudes introduces a factor of 1/4 on squaring. A common rotation preserves the probabilities. With relative phase π/2 and π the stock in Module 10 is K/2 and K respectively. |
| E01.08 | P2 | E13, E28 and E60 | The three TikZ drawings now show the specified input and output directions in E13, match the second angle symbol in E28 and include the negative real example in E60. |

### Why the orbit on slide 62 converges

For $c=-0.2+0.6i$, substitution gives the fixed point $p=1/2-\sqrt{3/5}+i\sqrt{3/20}$. Writing $h=z-p$ gives

$$
f_c(p+h)-p=2ph+h^2,\qquad
|2ph+h^2|\le (|2p|+|h|)|h|\le 0.99|h|
\quad\text{for }|h|\le 0.04.
$$

The missing step was to place **the orbit starting at zero** in that disk. The [laboratory](../../Corso/01/Laboratorio/complex_numbers.py) bounds each real coordinate, rounding outwards at every multiplication. It proves $|2p|<0.95$ and $|z_{38}-p|<0.038$. Induction now gives $|z_{38+k}-p|\le 0.04(0.99)^k$ for every nonnegative integer $k$. The [teaching note](../../Corso/01/Slide/Modulo_01/Modulo_01_notes_en.pdf#page=62) also gives the argument using the critical point theorem. The browser displays a rounded distance separately from the bound.

## Language and sequence

| Earlier wording or placement | Decision |
| --- | --- |
| “What changes when the target is sixteen?” | “The fourth roots of sixteen”. Compare the vertices with those for −1 on the previous slide. |
| “Which half of the circle?” | “An argument condition on the unit circle”. The sign of the imaginary quotient determines the arc. Check each endpoint separately. |
| “The point is in quadrant II.” | “The signs (−,+) place z in quadrant II.” The original use of “point” was geometric. The signs explain the answer. |
| Instructions for opening the contents in the second note on slide 4 | Work out the midpoint and separation of the two roots before mapping the square. Retain the footer instruction once. |
| A worked drawing beside a problem before an attempt | The ten problem-class cards show the question first. Opening the answer reveals the construction. |

The [two retained repetitions](retained.csv) are source credits. The [scan](../E00/audit.py) locates passages for inspection. The checks above also cover arguments that contained none of the flagged phrases.

## Editions and outstanding evidence

The earlier English edition contains 85 slides. Notes 1–85 retain their individual links. Thirty-two notes also cite parallel passages in M. De Corato, *Differential Equations*, Lecture 01, using the printed numbering 1–101. Its order differs from this lecture. The 18 worked problems in Lecture 02 do not establish the numbering of the 64 current exercises.

[Q06](../questions.md) remains **deferred** to the historical comparison in E15. The inherited locator for *Complex numbers, Trigonometry and Fractals* returned HTTP 404. Its page references are marked unverified in the notes. The [source guide](../../Corso/01/Sorgenti/README.md) distinguishes the three editions.

## Reproduction

Run from the repository root with PyMuPDF, Node.js and Playwright with Chromium installed. Use a fresh directory for the staged site. The browser test accepts the path to a local Chromium executable in `CHROMIUM`.

```sh
python3 Revisione/E00/audit.py --check
python3 Revisione/Modulo_01/check_math.py
python3 Revisione/Modulo_01/check_review.py
node Corso/01/sito/test.cjs
python3 strumenti/prepara_sito.py ../staged
python3 Revisione/Modulo_01/check_browser.py ../staged
python3 strumenti/controlla.py --pdf
```

The offline browser test opens each route at widths of 320, 360, 768 and 1,280 pixels, checks the question, answer, drawing and PDF links, and compares 1,120 orbit settings with an independent recurrence.
