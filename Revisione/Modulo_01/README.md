# Lot 01 · Complex numbers and iteration

The [second reading](../E01/README.md) contains the current page and study registers. The following report records the first reading.

**Local review complete.** The [paired page register](pages.md) covers 106 slides with their 106 notes and 34 student pages with their 34 solution pages. The [study register](topics.md) covers 49 questions, worked answers and figures. The source of one set of historical page numbers remains open as Q06.

| Reading | Extent | Visible change from the baseline |
| --- | ---: | ---: |
| Lecture | 106 | 37 pages |
| Teaching notes | 106 | 92 pages, including the edition links on pp. 1–85 |
| Student exercises | 34 | 5 pages |
| Worked solutions | 34 | 15 pages |
| Study records | 49 | 21 records, including changes to answers and references |
| Teaching guide | Meetings 1 and 2 | pp. 2–3 |
| Revision sheets and key | W01 and W02 | p. 1 in each file |

Read the [lecture and notes](../../Corso/01/Slide/Modulo_01/README.md) together. The labels E1–E64 refer to exercises in the module books. W01 and W02 refer to the revision tasks linked to the first two worksheets. The page numbers and topic identifiers have been preserved.

## Findings and closure

The numbers in the first column are stable within this lot. Each row has been verified except 01.18. Q04 stays open for the later modules.

| ID | Level | Location and finding | Change and test |
| --- | --- | --- | --- |
| 01.01 | P1 | pp. 1–10 and meeting 1. The square in the worksheet required a construction that the earlier selection of slides skipped. | Build the sides z and iz before adding them. For 3 + 4i the vertex opposite the origin is −1 + 7i. The scalar product is zero and the area is 25. |
| 01.02 | P1 | p. 14. Multiplicativity of the modulus was being used ahead of its justification. | Square both component equations and add. Reconstruct the two possible sign choices and square the answers. |
| 01.03 | P1 | pp. 16–26, M1.10. A slope loses a quadrant and the product rule would assume the angle addition formula it is meant to justify. | Use the two rotated basis vectors. Test a point in quadrant III. Check the cosine zeros in the tangent quotient. |
| 01.04 | P1 | pp. 27–31, 43 and E28. The series argument needed a convergence bound and a derivation independent of polar multiplication. | Bound the tail geometrically. Use Taylor remainders for the trigonometric identification and the exponential series product for the alternative derivation. Allow Euler's formula as a stated identity on the first pass. |
| 01.05 | P1 | pp. 29–30 and M1.14. A change of sign in the phase convention could obscure the initial velocity. | Expand 5 cos(2t + φ) with cos φ = 3/5 and sin φ = 4/5. The initial slope is −8. |
| 01.06 | P1 | pp. 35–49. Root indices, omitted values and the cut of the logarithm needed explicit domains. | Use consecutive integer indices. Check the image of the axes, the omitted origin, the two limits at the cut and the failure of the linear term for squaring at zero. Separate winding round a pole from local rotation. |
| 01.07 | P1 | pp. 53–60, 64–68, 102–103. A point surviving a finite run could be mistaken for a proven member of a set. | Name the variable represented by each pixel and the budget. Contrast the exact disk at c = 0 with a finite plot. Test c = −2 and the fixed start 3 at c = −6. |
| 01.08 | P0 | Note 62. The strict comparison with 0.99 times the error fails at zero error. | Use a weak inequality on the entire closed disk. The zero case is equality. Check the contraction and entry into the disk independently below. |
| 01.09 | P1 | pp. 62–68. Boundedness of one particular orbit and the topology of a whole set require different arguments. | State the role of the critical point and cite the two results separately. Bound the first crossing for the three escaping examples at steps 15, 26 and 19. |
| 01.10 | P1 | pp. 71–82. A singular Newton step and an unresolved numerical run require separate treatment. A scaling fit needs a stated range. | Exclude zero in the rational updates. Test rotation symmetry, both half-planes and singular starts. Identify the two-scale estimate on p. 80 as illustrative. Count 22,970 simulated fern points. |
| 01.11 | P2 | pp. 86–97, E14 and E56. Similar drawings could conflate direction with length or hide coincident points. | Label quadrant III and the six directions. Mark the final radius 8 separately. Mark the coincident input and image in the solution to E56. |
| 01.12 | P0 | p. 101 and E63. The old plot stopped short of the value that certifies escape. | Plot the samples at steps 0 through 3, ending at 5. Contrast with the bounded orbit 0, −2, 2, 2. |
| 01.13 | P1 | E33, E42, E47, E53–54 and E62. A reverse implication, a special root and boundary conditions could be missed. | Verify positivity in recovering the ellipse. Exclude the root 1 in E42. Compare determinant and triangle area. Test the endpoints and both arcs, the full imaginary axis and the period-one exception. |
| 01.14 | P1 | pp. 104–105, E64 and M1.49. The output discussed first differs from the one used to model stock. | Label both probabilities. Compare M09 pp. 59–60 and 63–65 with M10 p. 3. At phase 0 the pair is (1, 0), at π it is (0, 1). The stock is K times the second entry. |
| 01.15 | P0 | Orbit calculator. Rounding can cause a false exact return. Starting at 1/2 with c = 0 eventually underflows in binary floating point. | Claim exact repetition only for safe Gaussian integer data with a small escape radius. Test the fractional start, the exact cycle and escape at step zero. In Python normalise the angle at negative signed zero and test invalid numerical controls. |
| 01.16 | P2 | Study page, meetings and worksheet feedback. Several references led to adjacent topics. | Open with the quadratic. Separate a fourth power from the worked sixth power, and attraction from exact return. Use p. 12 for division and pp. 13 and 57 for the two worksheet retries. Keep E61 optional and choose E62 or E63. Verify the 120 and 180 minute totals. |
| 01.17 | P3 | M1.23 and the module drawing source. A two-line caption intruded into a preview. The source still held 70 unused drawings from M02. | Crop above the caption rule. Inspect the 49 exports. Remove the unused block from M01 only. Compare the two builds at equal scale, including all 280 page images, their extracted text, bookmarks and the exported SVG files. |
| 01.18 | P2 | Notes 1–85. The historical source locator returns HTTP 404. | **Deferred to lot 15 as Q06.** Retain the attribution and page references. Supply separate page links to the earlier English edition. |

## Independent checks

For note 62, put $p=1/2-\sqrt{3/5}+i\sqrt{3/20}$. The fixed point equation gives $f(p+h)-p=2ph+h^2$. Since $|2p|<0.95$, the next error is at most $0.99|h|$ whenever $|h|\le 1/25$. At the centre of the disk both sides vanish. Interval arithmetic with outward rounding in units of $10^{-32}$ places the 38th iterate strictly inside the disk. Induction now gives the geometric bound for all later iterates. This argument also checks the conclusion without relying on a plot.

[Mathematical checks](check_math.py) include a witness for each of the 64 exercises, checks of the figures and the interval calculation. The samples for loci test the stated derivations. Equality of two sets still needs the two implications in the written argument. [Browser checks](check_browser.py) follow all 49 routes at 320, 360, 768 and 1280 pixels with the network disabled. They compare 7 parameters, 4 starts and 40 budgets with a separate recurrence. [Review checks](check_review.py) compare the registers, handout links, topic data, laboratory output and source archive.

## Sources and limits

- M. Lyubich, [Six Lectures on Real and Complex Dynamics](https://www.math.stonybrook.edu/~mlyubich/Archive/Selected/lectures.pdf). Theorem 1.2 on p. 9 covers connectedness and the Cantor case. Figure 1.2 on p. 10 illustrates the rabbit. Theorem 1.4 on p. 12 supplies the critical point argument. The diagrams in the module are drawn in TikZ.
- The [ACQ layout source](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/blob/7a9723aa740e248157c28226f346a4d023314423/Sorgenti/Modulo_02_en.tex) is pinned to the same file content as the original template. The [earlier English edition](../../Slide/Modulo_01/Modulo_01_en.pdf) has 85 pages. Its corresponding page numbers are used only for the links explicitly labelled as that edition.
- The inherited references to M. De Corato, *Complex numbers, Trigonometry and Fractals*, point to `marzione00/Advanced_calculus_and_stochastic_processes` at `95229f0fe9baa113973dedf54c30c4118c67eb3b`, file `Numeri_complessi/fractal_slides_python_figures_v4_complex_functions/Presentation_extended_fixed_v10.pdf`. The original page references could not be authenticated against that file. Keep the two editions distinct. Exercise checks concern the 64 problems as published in this course.

## Reproduction

Run from the repository root using the [module build instructions](../../Corso/01/Sorgenti/README.md), Python 3, PyMuPDF and Playwright with Chromium. The browser check also accepts a staged site directory as an argument and the `CHROMIUM` environment variable for the browser executable.

```sh
bash build.sh corso 01
python3 strumenti/course_index.py
python3 Corso/Guide/print.py
python3 strumenti/pacchetto.py
python3 Revisione/Modulo_01/check_math.py
python3 Revisione/Modulo_01/check_review.py
python3 Revisione/Modulo_01/check_browser.py
python3 strumenti/controlla.py --pdf
```

The course checks cover cross-links and the full meeting calendar. The remaining guides, the full earlier edition and the other nine teaching modules retain their own [review lots](../05_Coverage.md).
