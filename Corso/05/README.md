# Ars Modellandi Mathematica · Module 05

## Laplace transforms

A spring starts at displacement 1 with velocity −1. A periodic force acts at its natural frequency. Solve the problem in time, take the Laplace transform and compare the two answers. Identify the terms determined by the initial position and velocity in each solution.

Open [index.html](index.html) to study the lecture or run the five experiments. Extract the complete archive before using it offline. The four PDFs and the laboratory work without a network connection.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_05/Modulo_05_en.pdf) | 153 slides. Slide 2 opens the six parts. Slides 147–152 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_05/Modulo_05_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_05/AMM_05_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_05/AMM_05_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_05/README.md) | 64 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Study a finite record, resonance, two tanks, coincident poles and the timing of a fish release. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Question for the class | Board exercises |
| --- | --- | --- | --- |
| 05.1 | [3–26](Slide/Modulo_05/Modulo_05_en.pdf#page=3) | What must vanish at the far endpoint in integration by parts? | 15 |
| 05.2 | [27–52](Slide/Modulo_05/Modulo_05_en.pdf#page=27) | Which term in the inverse records the initial velocity? | 1, 4, 6, 18, 19 |
| 05.3 | [53–82](Slide/Modulo_05/Modulo_05_en.pdf#page=53) | Which measurement determines the exchange rate in two equal tanks? | 2, 3, 10, 13, 21, 24, 25 |
| 05.4 | [83–108](Slide/Modulo_05/Modulo_05_en.pdf#page=83) | When can a second unit impulse stop the spring at equilibrium? | 29 |
| 05.5 | [109–130](Slide/Modulo_05/Modulo_05_en.pdf#page=109) | How does the survey date affect the choice of release schedule? | 36, 39 |
| Problem class | [131–146](Slide/Modulo_05/Modulo_05_en.pdf#page=131) | How can the measured initial velocity be recovered from X(s)? | Sixteen worked answers |

For a shorter lecture, use slides 3–4, 7–12 and 21–26. Invert one fraction by hand on 27–28, work through the repeated pole on 39–40 and complete the square on 35–36. Compare zero initial data on 59–60 with (1, −1) on 61–62. W09 keeps the initial displacement and sets the velocity to zero. At time π, the forcing adds π/2 to all three velocities. Finish with 75–78 on dye exchange. Set exercises 15, 18, 19, 21, 24 and 25.

For a modelling seminar, draw the two balances from Module 04 on the board. Transform the system on 75–82. Ask why losing dye through one outlet removes the zero pole. Use 83–94 for a delayed input, a pulse and two successive stages. Then teach 109–130 as one case study. Ask for a decision at years three and four before computing the crossover. Repeat the decision after changing the objective to accumulated adult-years.

For the next numerical lecture, retain the exact spring and equal-tank solutions. They provide a displacement, a conserved total and a decaying difference against which to check a time-stepping method.

## Interpretation and sources

In this model cohort age is time since release. The population rates are illustrative. The survey counts are expectations. Only the delayed batch in the final experiment is exposed to losses before release.

This edition develops Marzio De Corato’s Laplace lecture. The [earlier English edition, AMM 06](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_06/Modulo_06_en.pdf) uses the old numbering. The current Module 06 covers Euler steps. The [example directory](Sorgenti/README.md#original-examples-in-the-revised-sequence) preserves the first thirteen numbers. The notes refer to Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, fifth edition, chapter 7.

For the transform conventions see [NIST DLMF 1.14(iii)](https://dlmf.nist.gov/1.14#iii). For worked examples see Paul Dawkins on [initial values](https://tutorial.math.lamar.edu/classes/de/IVPWithLaplace.aspx) and [step functions](https://tutorial.math.lamar.edu/Classes/DE/StepFunctions.aspx), and [MIT OpenCourseWare on convolution](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iii-fourier-series-and-laplace-transform/convolution/). The [St Andrews historical glossary](https://mathshistory.st-andrews.ac.uk/Miller/mathword/p/) gives the background to the probability generating function.

The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).
