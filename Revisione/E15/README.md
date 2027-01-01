# E15 · Earlier English lectures and their sources

[Review register](../README.md) · [Page pairs](pages.csv) · [Historical page guide](../../archivio/README.md) · [Edition checks](../Confronti/editions.md) · [Editorial decisions](retained.csv)

The earlier course contains 693 slides with matching notes and 325 study questions. The [register](pages.csv) gives each page, topic codes where applicable and the sources printed on its note. All seven lectures retain their page numbers and TikZ figures. A reader opening the notes separately now has the same bookmarks as in the slides. The portal gives the source and page guide for each topic.

## Reading and corrections

| Earlier module | Pairs | Check made while reading |
| --- | ---: | --- |
| [01](../../Slide/Modulo_01/README.md) | 85 | Two observations determine a rotation modulo a full turn. The speed bound selects a unique angular velocity. Compare the finite escape test with the invariant disc and repeat the box count after moving the grid. |
| [02](../../Slide/Modulo_02/README.md) | 78 | For the exponential example, computed minus exact is negative. The displayed magnitude is asymptotic to $e/(2n)$. Rescale both the initial stock and the quota in Exercise 36. |
| [03](../../Slide/Modulo_03/README.md) | 108 | Separate migration from the residual in the counts. Allow emigration before inferring mortality from a local census. Substitute the proposed stationary debt in the rate equation. |
| [04](../../Slide/Modulo_04/README.md) | 78 | Check the domain of a substitution before dividing. Compare the delayed solution with the field at the join and the two fishing rules at a stock of 150. Verify B5 and R3 against the stated equations. |
| [05](../../Slide/Modulo_05/README.md) | 104 | Test the eigenvector by multiplication. Distinguish an invariant line from a nullcline and use the upstream tank volume. The lake mean loses 2.5 fish a year from the squared half-difference. |
| [06](../../Slide/Modulo_06/README.md) | 104 | Specify the half-plane of convergence. Distinguish a periodic mean from samples taken at a fixed phase. Follow the age interval in the hatchery convolution. |
| [07](../../Slide/Modulo_07/README.md) | 136 | A sequence of lake names determines visit counts. Durations also require times or rates. At finite times the heat kernel retains every mode. On this connected undirected graph each row tends to the same uniform distribution. |

The earlier edition had 117 interrogative slide titles. Headings now identify the calculation or result. The questions with data remain on the study pages. The [earlier indexes](../Confronti/check_earlier_indexes.py) contain 323 printed rows with 969 destinations and two separate opening problems. E15 checks the visible labels, return links, all 24 indexes and the corresponding study guides. The [page check](check.py) also compares 684 page and guide links and all 62 pairs of questions and answers in the Markov notes with the web version.

## Evidence and limits

- **Q06–Q09.** Six recovered lectures contain 422 pages. The seventh file is the 60-exercise TeX collection. Their measurements match the earlier inventory. [File comparisons](../Confronti/editions.md) describe the limits of identification. The original Git revision has no independently available file hashes in that inventory. The [source guide](../../archivio/README.md) records the mathematical discrepancies. The current Module 01 notes reproduce all 85 page references. The Module 05 table follows all thirteen Laplace examples through four English destinations each.
- **Q11.** The 91-page original cited for graph theory is absent from the recovered folders. Its inherited page numbers remain unverified. The current English evidence includes the 136 pairs, the laboratory calculations and the published script. The replacement birth and death reading is Angela Peace’s 2017 chapter following L. J. S. Allen. The extinction calculation is on pp. 23–27.
- **Numerical records.** The [comparison of the weekly fits](../Confronti/README.md#why-the-inverse-results-differ) uses the source record for the network, circuit and inverse model at six times. The independent grid-row calculation gives 79.99737706 at week four. Evaluating the week-two observation separately reproduces all eight stored inverse coefficients and 79.99737434. Both fresh runs reached 5,000 evaluations. The stored inverse result omits the solver status and intermediate steps.
- **Laboratories.** All seven Python programs and the R companion ran. With a fixed rate per channel, closing A–B gives a mean passage of 12 hours from C to D, compared with 24 after closing A–D. The release schedules cross at about 3.506737 years and both integrate to 2,000 adult-years. The [historical R listing](../../Laboratorio/R/CodeGraphFIN.R) was read and parsed only. Its fifth example requires a separate matrix. Execution of that whole listing remains unverified.
- **External access.** Of 45 distinct third-party addresses extracted from the earlier PDFs, 35 returned HTTP 200. Seven returned 403, two returned 503 and one returned 465. These include textbook and journal hosts. A network response alone does not verify a cited result. The [offline browser check](check_lessons.py) opens every question, answer and paired destination and checks the chosen source section. The [portal check](../E14/check_routes.py) covers 473 views and 6,278 distinct local targets, including the 62 distributed PDFs.

## Reproduction

Run from the root of the repository. The checks below use PyMuPDF, SymPy and Playwright with Chromium. The [private source comparisons](../Confronti/editions.md) are separate. The author’s source archives are excluded from the public package.

```sh
python3 -B Revisione/E15/check.py
python3 -B Revisione/Confronti/check_earlier_indexes.py
python3 -B Revisione/Confronti/check_historical_examples.py
python3 -B Revisione/E15/check_lessons.py
python3 -B Revisione/E00/audit.py --check
```
