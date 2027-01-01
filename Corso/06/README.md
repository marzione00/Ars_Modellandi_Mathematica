# Ars Modellandi Mathematica · Module 06

## Euler’s method, error and stability

The population in a lake grows from 100 towards 300 fish. One four-year Euler step predicts 420. Four annual steps predict 274.08. The exact stock at year four is about 259.62 fish.

Open [index.html](index.html) to study the lecture or [choose a step](index.html#clocks) in the laboratory. To study offline, extract the archive first. The four PDFs and the seven browser experiments run locally.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_06/Modulo_06_en.pdf) | 106 slides. Slide 2 opens the six parts. Slides 100–105 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_06/Modulo_06_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_06/AMM_06_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_06/AMM_06_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_06/README.md) | 40 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Compare step sizes, conservation, energy, delayed feedback, endpoint errors and residuals. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Calculation | Board exercises |
| --- | --- | --- | --- |
| 06.1 | [3–18](Slide/Modulo_06/Modulo_06_en.pdf#page=3) | From the initial tangent to the second census | 3, 5, 7, 8 |
| 06.2 | [19–34](Slide/Modulo_06/Modulo_06_en.pdf#page=19) | Decay, sign changes and nonnegative stocks | 11, 12, 16 |
| 06.3 | [35–50](Slide/Modulo_06/Modulo_06_en.pdf#page=35) | The inherited error and the defect at the next step | 18, 20, 22 |
| 06.4 | [51–67](Slide/Modulo_06/Modulo_06_en.pdf#page=51) | Conservation and drift in a tank, a spring and two populations | 25, 28, 29, 31 |
| 06.5 | [68–83](Slide/Modulo_06/Modulo_06_en.pdf#page=68) | Error at two dates and a test between observations | 34, 38 |
| Problem class | [84–99](Slide/Modulo_06/Modulo_06_en.pdf#page=84) | Independent checks for the board problems | Sixteen worked examples |

For a shorter lecture, use slides 3–12 and 17–26. Open the [four choices on slide 20](Slide/Modulo_06/Modulo_06_en.pdf#page=20). Ask for a prediction before revealing each plot. Use [the second annual step](index.html#lezione/N6.18) on slides 35–38. The signed error is the estimate minus the exact stock. Split it into the part inherited from the preceding year and a new defect. Compare absolute errors at year four on 41–44. Close with the five annual observations on 78–83.

For the board comparison on page 4 of the course plan, open [exercise 14](index.html#secondLake) after slide 28. Ask for the two sketches before revealing the week-three comparison. Return to the first lake for the change of units on slide 30.

For a systems class, compare the dye calculations on 51–56 with the exact solutions from Module 05. Move to the stability disc on 57–58. Test the free spring on 59–62 and verify the alternative invariant at the board. Assign exercises 25–30.

For a population seminar, compare the two-cycle on slide 23, the biological delay on 63–65 and the predator-prey orbit on 66–67. Ask what is held fixed during grid refinement. Contrast the weekly example on 68–71 with the annual experiment on 72–83. The annual model starts at 150 fish with capacity 600. On [slide 75](index.html#boundary) compare its two-year steps with the five-year steps of the first lake. Both maps have derivative −1 at equilibrium. The linear map returns to the start after two steps. The logistic one moves closer to equilibrium from a start at 0.8.

## Before Module 07

In the [last experiment](index.html#trial) add 0.02 sin²(πt) to the exact fraction. At integer years neither the stock nor the slope changes. At year 0.5 the stock changes by 12 fish. Module 07 first repeats the ordinary sine on slides 11–12. Later it changes the squared sine to 0.02 sin²(10πt) to match a different set of test dates.

## Reading

The [source map](Sorgenti/README.md#finding-an-earlier-example) locates the original AMM topic, Marzio De Corato’s Lecture 11 and the worked investigations in the course plan. Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, fifth edition, sections 2.4–2.6 and 4.3, cover the numerical methods. For the historical edition see [Euler’s first volume on integral calculus](https://scholarlycommons.pacific.edu/euler-works/342/).

For analysis, see Driscoll and Braun on [Euler stepping](https://fncbook.com/euler/) and [absolute stability](https://fncbook.com/absstab-diffusion/). For the population models see [David Tong, Mathematical Biology](https://davidtong.org/pdfs/teaching/mathematical-biology/mathbio1.pdf), sections 1.1.2, 1.2 and 1.4.1. The final question leads into [Raissi, Perdikaris and Karniadakis, Physics Informed Deep Learning, Part I](https://arxiv.org/abs/1711.10561). All census data in this module are illustrative.

The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/blob/7a9723aa740e248157c28226f346a4d023314423/Sorgenti/Modulo_02_en.tex) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).
