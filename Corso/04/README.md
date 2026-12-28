# Ars Modellandi Mathematica · Module 04

## Linear systems and the phase plane

Two tanks hold 100 litres of water each. Two pumps move equal volumes in opposite directions. A level gauge shows no change. A concentration probe in the first tank records a steady decline. Can a single reading determine the pump rate?

Open [index.html](index.html) to study the lecture or run the five experiments. Extract the complete archive before using it offline. The four PDFs and the laboratory work without a network connection.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_04/Modulo_04_en.pdf) | 155 slides. Slide 2 opens the six parts. Slides 149–154 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_04/Modulo_04_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_04/AMM_04_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_04/AMM_04_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_04/README.md) | 65 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Study dye exchange, sampling, linked lakes, period averages and a compartment peak. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Question for the class | Board exercises |
| --- | --- | --- | --- |
| 04.1 | [3–34](Slide/Modulo_04/Modulo_04_en.pdf#page=3) | What does a column of the transfer matrix say about a single stock? | 1, 2, 5, 6, 8 |
| 04.2 | [35–66](Slide/Modulo_04/Modulo_04_en.pdf#page=35) | How much of a portrait can we draw before using initial data? | 10, 12, 14 |
| 04.3 | [67–82](Slide/Modulo_04/Modulo_04_en.pdf#page=67) | Which measurement separates the resonant response from rest? | 17, 20 |
| 04.4 | [83–112](Slide/Modulo_04/Modulo_04_en.pdf#page=83) | When does a smaller gap conceal a falling total? | 23, 25, 30 |
| 04.5 | [113–132](Slide/Modulo_04/Modulo_04_en.pdf#page=113) | How does the observation interval affect a population average? | 35, 37, 40 |
| Problem class | [133–148](Slide/Modulo_04/Modulo_04_en.pdf#page=133) | What independent observation would check the calculation? | Sixteen worked answers |

For a shorter lecture, begin with slides 3–4, 9–14 and 21–26. Use 35–42, 45–50 and 57–60 for portraits. Read the direction of rotation at a point on an axis. Use 67–73 for the oscillator and 83–86 for the tanks. Close with the distinction between an internal transfer and an exit on 123–132. Assign exercises 1, 5, 12, 17, 23 and 37.

For a population seminar, compare the disconnected lakes in Module 03 with slides 5–8. Return to the lakes on 105–112 after deriving the growth threshold for a breeding cohort on 101–104. Use 113–122 to distinguish abundance, catch composition and the time average over a period. Ask the class to predict whether two measurements made at the same time in the two trials correspond to the same part of a cycle.

For the transition to Laplace transforms, retain the two tank balances from slides 83–84 and the resonant convolution on 75–78. The tangent approximation on 79–80 is a short preview of the numerical method in Module 06.

## Interpretation and sources

The example rates, surveys and catch counts are illustrative. In the two-lake calculation a constant catch stops at the first empty lake. The compartment examples use normalised fractions and give no empirical estimates.

This edition develops Marzio De Corato’s [original systems lecture](https://github.com/marzione00/Advanced_calculus_and_stochastic_processes/blob/95229f0fe9baa113973dedf54c30c4118c67eb3b/Sistemi_Di_Equazioni/LinSys.pdf) and the [earlier AMM module 05](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/main/Slide/Modulo_05). The teaching notes refer to Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, fifth edition, chapters 4–6. See also [MIT OpenCourseWare on phase portraits](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iv-first-order-systems/qualitative-behavior-phase-portraits/) and David Tong’s [Mathematical Biology](https://davidtong.org/pdfs/teaching/mathematical-biology/mathbio1.pdf), sections 1.4.1 and 1.5.1. The selective harvest experiment uses a dimensionless classroom model.

The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).
