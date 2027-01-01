# Ars Modellandi Mathematica · Module 03

## Riccati equations and oscillations

Two lakes face the same annual catch of 80 fish. Starting at 150 fish, the first lake empties after 4.58 years. Starting at 250, the second reaches 350 after 10.99 years. The unstable equilibrium at 200 separates the two outcomes.

Open [index.html](index.html) to study the lecture or run the four experiments. For offline use keep the course tree together. The meeting links use the parent folders. External readings need a connection. With the source archive alone, follow the [build guide](Sorgenti/README.md) to create the PDFs and web diagrams.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_03/Modulo_03_en.pdf) | 141 slides. Slide 2 opens the six parts. Slides 135–140 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_03/Modulo_03_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_03/AMM_03_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_03/AMM_03_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_03/README.md) | 60 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Compare two fishing policies, measure velocity at resonance find the frequency of maximum response and vary the monthly exit rate of seedlings. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Calculation or test | Exercises |
| --- | --- | --- | --- |
| 03.1 | [3–29](Slide/Modulo_03/Modulo_03_en.pdf#page=3) | Recover the excluded equilibrium and check the first zero of the stock. | 1, 3, 5, 6, 9, 10 |
| 03.2 | [30–51](Slide/Modulo_03/Modulo_03_en.pdf#page=30) | Test the ray slope in the original equation before dividing. | 13, 15, 16 |
| 03.3 | [52–75](Slide/Modulo_03/Modulo_03_en.pdf#page=52) | Find the adult maximum and check that the total cohort continues to shrink. | 22, 24, 25 |
| 03.4 | [76–100](Slide/Modulo_03/Modulo_03_en.pdf#page=76) | Measure velocity and energy after ten periods and shift the next sample. | 31, 32, 34, 36 |
| 03.5 | [101–118](Slide/Modulo_03/Modulo_03_en.pdf#page=101) | Compare the spacing of free peaks with the peak of the forced response. | 37–40 |
| Problem class | [119–134](Slide/Modulo_03/Modulo_03_en.pdf#page=119) | Check each result using the original field, a limiting value or a second measurement. | Sixteen worked answers |

For a shorter lecture, use slides 3–10 and 22–29 on the two lakes. Use 30–34 to distinguish a scale substitution from the linear homogeneous equation. Continue with 52–64 and 76–78. Compare a sinusoidal drive on 88–89 with resonance on 92–100. Ask for the two velocities before showing the second experiment. End with slides 109–110.

For a population modelling seminar, compare the parameters on slides 5–6 with those in Module 02. The carrying capacity stays at 600 fish. Here the intrinsic rate is 0.6 per year and the quota is 80 fish per year. Compare restocking and harvesting on 20–29. On 48–49 calculate the changing ratio of two growing populations. Use the juveniles and seedlings on 57–60 and 74–75 to derive the time of peak abundance. Finish with the seasonal delay in the wetland on 111–113.

The examples use illustrative rates. Stop the constant catch at depletion. The model describes a continuous stock, so fractional values are expected. The historical account of Euler concerns exponential solutions of linear differential equations. The numerical method belongs to Module 06.

## Edition and sources

This edition follows the revised course sequence. It draws on Marzio De Corato’s [original course](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/blob/main/archivio/README.md#linear) and the [AMM lecture series](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones). It combines selected material from the earlier modules 03 and 04. The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).

The study codes retain the earlier numbering. The notes link to the corresponding slides in the earlier English [Riccati lecture](../../Slide/Modulo_04/Modulo_04_en.pdf) and [linear equations lecture](../../Slide/Modulo_03/Modulo_03_en.pdf). The original lecture on linear equations has different pagination. The [source checks](../../Revisione/Modulo_03/README.md#sources-and-limits) record the material available for comparison. The notes cite Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, fifth edition, by section. Further reading includes the [Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Riccati_equation), [Dawkins on substitutions](https://tutorial.math.lamar.edu/classes/de/substitutions.aspx), [Euler’s E62](https://scholarlycommons.pacific.edu/euler-works/62/) and [MIT OpenCourseWare on pure resonance](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/pure-resonance/).

Class 5 uses the reduced harvest equation on slide 6 with a new quota. Class 6 compares the two components of the state at the sampling times on slides 93–94. In the laboratory the time control counts natural periods of length π.
