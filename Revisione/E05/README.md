# E05 · Laplace transforms

**Source follow-up.** [E15](../E15/README.md) compares the subsequently recovered teaching files. Statements about access below describe the material available during this review.

[Study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/05/index.html) · [PDFs and topic index](../../Corso/05/Slide/Modulo_05/README.md) · [E00 baseline](../E00/README.md) · [First reading](../Modulo_05/README.md)

## Reading record

| Material | Scope | Changes since E00 |
| --- | --- | --- |
| [Lecture and notes](pages.md) | 153 paired pages | 113 slides and 141 notes differ on rendering. 73 slide titles changed. |
| [Exercise fields](exercises.csv) | 40 problems with solutions, including 16 worked at the board | 3 titles, 10 tasks, 6 methods, 23 explanations of errors and 4 checks. Visible differences on 12 practice pages and 22 solution pages. |
| [Study questions and answers](topics.md) | 80 topic records with their figures | 35 records changed. The edits affect 6 titles, 27 questions and 32 answers, sometimes in the same record. |
| [Laboratory](../../Corso/05/Laboratorio/README.md) | Five experiments and the reference calculations | Explicit control settings, the time needed for 99% coverage, and a warning when the recording window is too short. |
| [Meetings and assignments](../../Corso/Guide/README.md) | Meetings 9 and 10, W09 and W10 | The guide, workbook, key and course map reflect the revised wording. The timetable and data are unchanged. |

All original page numbers and study codes remain available. M6.01–M6.48 come from the earlier Laplace edition. M6.49–M6.64 extend it. The current Module 06 covers Euler’s method. Board problems have E5 codes. The registers from the first reading remain historical records.

## Mathematical findings

| ID | Level | Location | Correction and independent check |
| --- | --- | --- | --- |
| E05.01 | P0 | [Slide 73](../../Corso/05/Slide/Modulo_05/Modulo_05_en.pdf#page=73) and note | The diagram called the applied force a residual. At angular frequency 3 the sine coefficients of x and y are 1 and −6. The operator gives (54 − 12 − 2) sin(3t). The residual is y″ + 2y − 2x − 40 sin(3t), which vanishes for this solution. The two free modes contribute zero separately. This agrees with the convention in Module 07. |
| E05.02 | P1 | 9–15, 21–26, E15 and E16 | The improper integral, rational continuation and large-s expansion require different assumptions. Use s = 1 for the continuation of 1/(s − 2), s = 2 for the finite integral T and s = 2.1 for the tail estimate. The two initial terms have independent signs. |
| E05.03 | P1 | 53–64, E2, E13, E21 and W09 | Compare the three states (0, 0), (1, −1) and (1, 0). At time π the forced displacement vanishes and the increment in velocity is π/2. Convolution gives the same growing term as differentiation with respect to s. |
| E05.04 | P1 | 75–82, E24–E27 and W10 | Separate the common flow estimated with known tank volumes from two unknown transfer coefficients. After a one-gram dose the initial slope in B determines a. The limiting fraction L gives b = a(1/L − 1). The total alone is independent of the exchange rate. |
| E05.05 | P1 | 85–90 and E29 | A step changes the one-sided derivatives in the first-order problem. A unit impulse in the spring equation changes velocity by one. At the first return to equilibrium a second positive impulse stops the mass. |
| E05.06 | P1 | 93–96 and E30 | Use the limit t exp(−t) at equal unit rates. Evaluate the difference near zero with expm1. Compare with numerical convolution for a rate gap of 10⁻¹². |
| E05.07 | P1 | 107–108, E34 and M6.40 | The two sequences of observations at nπ and nπ + π/2 have distinct limits. This supplies a direct test of the pole condition for the final value theorem. |
| E05.08 | P1 | [Slide 119](../../Corso/05/Slide/Modulo_05/Modulo_05_en.pdf#page=119), E36–E37 | Bound the first two years using the increasing cohort response. After year two, the equality reduces to a strictly increasing exponential equal to a constant. The only positive crossing is at about 3.506737 years, between the two peak dates. |
| E05.09 | P1 | [Slides 127–130](../../Corso/05/Slide/Modulo_05/Modulo_05_en.pdf#page=127), E39–E40 | Constrain the age at the census before converting it to the release date. At year four a loss rate of 0.1 per year exceeds the threshold 0.09881186. With no holding loss, a one-year delay raises the expected count by about 15 adults and reduces the integral by about 224 adult-years. |
| E05.10 | P2 | 131–152, web index and booklets | Reconcile the printed index, all 80 topic titles and the 16 board records. Each board record is checked against the title, task, method, error and verification in the shared problem source. |

## Prose and repetition

The earlier lecture contained 47 interrogative slide titles. The new titles identify what the page establishes. Questions inside the exposition still ask for a decision, a prediction or a calculation. The change in title count measures one editorial choice. It cannot measure the quality of an explanation.

| Page | Previous wording | Decision |
| --- | --- | --- |
| 3 | Where do the initial data go? | **Initial conditions and the forced response**. Subtract the equations and use the measured states to explain the difference. |
| 12 | How long a record is enough? | **A one per cent truncation error**. The tolerance fixes the recording time for a given weight. |
| 33 | Dividing what remains by s + 1 leaves the constant one. | Identify the numerator and denominator after subtraction. The study answer checks the decomposition by removing 1/(s + 1). |
| 73 | Which component carries the force? | **Verification of the applied force**. Substitute the two displacements and subtract the prescribed input. |
| 119 | When do the schedules give equal counts? | **The unique positive crossing time**. The two time intervals require separate arguments. |
| 130 | Which record should the hatchery keep? | **Census counts and accumulated adult-years**. Give the change in each quantity with its units. |

The pilot started with 187 flags. The [100 retained occurrences](retained.csv) are exact repetitions, including 47 references to the same source and 22 warnings that the release data are illustrative. Retain the warning in the source field of independently readable notes. The worked problem and its answer key share numerical checks. The two parts of the explanation have distinct purposes.

## Sources and limits

The supplied complete course places Lecture 9 on PDF pages 339–359 and Lecture 10 on pages 360–390. The new references in the notes use the page numbers inside each lecture. Lecture 10 contains twelve exercises. The inherited example list has thirteen. All 96 links to the earlier English edition have been checked. The [source map](../../Corso/05/Sorgenti/README.md) preserves the distinction.

[Q09](../questions.md) stays open. The original historical PDF could not be retrieved at the pinned path. Its thirteen page references remain inherited. The supplied complete course cannot verify that pagination.

## Reproduction

Run from the root of a clean checkout. Use the module’s [build instructions](../../Corso/05/Sorgenti/README.md) to regenerate the four PDFs. The mathematical checks use SymPy. The page comparison uses PyMuPDF and the browser tests use Playwright with Chromium.

```sh
python3 Revisione/E00/audit.py --check
python3 Revisione/Modulo_05/check_math.py
python3 Revisione/Modulo_05/check_review.py
python3 Corso/05/sito/check_site.py
python3 strumenti/prepara_sito.py ../staged-course
python3 Revisione/Modulo_05/check_browser.py ../staged-course
python3 strumenti/controlla.py --pdf
```

The build checks 350 vector pages and 1,045 internal links. The register check compares all 175 page pairs, the question and answer text, the source links, 129 drawing definitions, the two meetings, reference laboratory output and the source archive. The browser checks include hidden answers, five widths from 320 to 1,250 pixels, the divergent boundary, both tank volumes, equal rates and the constrained release date.
