# Ars Modellandi Mathematica · Module 01

## Complex numbers and iteration

The quadratic x² − 6x + 25 has roots 3 ± 4i. Use the first root to rotate and scale a square. Compare two orbits of z ↦ z² + c. Newton’s method returns to the opening equation on slides 81–82.

Extract the course repository and open [index.html](index.html) in a browser. All questions, figures, worked answers, lecture files and the orbit experiment run locally. External readings need a connection.

| Material | Use |
| --- | --- |
| [Lecture](Slide/Modulo_01/Modulo_01_en.pdf) | 106 slides with linked contents on slide 4 and topic indexes on slides 83–85 and 106 |
| [Teaching notes](Slide/Modulo_01/Modulo_01_notes_en.pdf) | One page for each slide, with matching bookmarks |
| [Student exercises](Slide/Modulo_01/AMM_01_Practice.pdf) | 64 problems, blank planes and space for working |
| [Worked solutions](Slide/Modulo_01/AMM_01_Solutions.pdf) | Same pages as the exercises, with methods, common errors and checks |
| [Topic directory](Slide/Modulo_01/README.md) | 49 stable topic codes, page numbers and teaching roles |
| [Laboratory](Laboratorio/README.md) | Reproducible experiments in Python and an offline orbit calculator |
| [Source and build guide](Sorgenti/README.md) | Beamer, TikZ, XeLaTeX, fonts and local checks |

## Teaching sequence

Students need Cartesian coordinates, the Pythagorean theorem, real polynomials and the ability to complete a square. The optional treatment of complex derivatives assumes real differentiation. A geometric bound justifies the exponential series. Students who have not yet studied Taylor series can use Euler’s formula as a stated identity on the first reading. The connectedness theorem is quoted. The proof on slide 62 uses a bound on the error at step 38. The notes give the critical point theorem as an alternative.

| Unit | Lecture | Problem class | Exercises |
| --- | --- | --- | --- |
| 01.1 · Coordinates and arithmetic | 2–13, then 14–15 if needed | 86–87, 96–97 | 6, 7, 18, 35 |
| 01.2 · Length, angle and the unit circle | 16–22, 25–26 | 88–90, 98–99 | 8–10, 24 |
| 01.3 · Euler, de Moivre and roots | 27–28, 31–39 | 91–95 | 14, 16, 17, 40, 61 |
| 01.4 · Quadratic iteration | 54–66 | 100–103 | 62 or 63 |
| Relative phase · return in Module 09 | 9, 28 | 104–105 | 64 |

The units above follow the meeting plan. The lecture indexes on pages 83–85 and 106 follow the four parts of the full PDF. For an optional board calculation on slide 93, first ask how many roots the equation z³ = −8 can have. Compare exercise 16 with exercise 61. Check the three roots by cubing and then by factorisation. For the last discussion, write 1 on the board and ask whether it escapes. The answer depends on whether 1 is the parameter or the initial point.

Additional sections cover differentiation (23–24), oscillations (29–30), complex functions and sampling (40–52), scaling (53), related maps and fractal models (67–80), and a return to the opening polynomial by Newton iteration (81–82). Each subject retains its original slide numbers. The problem class follows the legacy indexes so that previous links still work.

## Sources and edition

The [source map](Sorgenti/README.md#editions-and-page-numbers) distinguishes the supplied course, the earlier English edition and the historical page numbers.

The English lecture adapts [AMM Module 01](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones) by Marzio De Corato. The lecture sources identify the original references and the ACQ layout by Marzio De Corato and Danilo Bruschi. The source lecture credits CC BY-NC-SA 4.0. The supplied exercise booklet is credited separately. Exercises 1–60 retain its numbering. This edition supplies new diagrams, worked explanations and checks. In problem 12 the quotient is +2i. In problem 53 the directed angle selects only the upper semicircle without its endpoints. Exercises 61–64 are new.

The included font licences are in [Sorgenti/comune/fonts](Sorgenti/comune/fonts). All diagram sources use TikZ or PGF. The site uses vector exports from the same PDF pages.

Run the module build inside the extracted course repository. The module PDFs are self-contained. Links to meetings and worksheets use the root portal.
