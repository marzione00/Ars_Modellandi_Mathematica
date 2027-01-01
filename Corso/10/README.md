# Ars Modellandi Mathematica · Module 10

## A circuit for the logistic curve

A population starts at 20, reaches 50 after two weeks and reaches 80 after four. One rotation with an angle linear in time gets all three counts right. At the middle date it predicts a gain of 16.09 individuals per week. The logistic equation requires 17.33. The second experiment fits the circuit using only the initial count and the differential equation. The count at week four then tests the prediction.

Open the [study page](index.html) or the [numerical laboratory](index.html#laboratory). To study offline, extract the archive first. The four PDFs and the seven browser experiments run locally.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_10/Modulo_10_en.pdf) | 106 slides. Slide 2 opens the six parts. Slides 100–105 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_10/Modulo_10_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_10/AMM_10_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_10/AMM_10_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_10/README.md) | 40 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Differentiate a circuit and compare four solutions on the same grid. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Question | Board exercises |
| --- | --- | --- | --- |
| I | [3–18](Slide/Modulo_10/Modulo_10_en.pdf#page=3) | Can three correct counts hide an incorrect slope? | 2, 4, 5, 7 |
| II | [19–34](Slide/Modulo_10/Modulo_10_en.pdf#page=19) | What does the middle phase change? | 9, 12, 14 |
| III | [35–50](Slide/Modulo_10/Modulo_10_en.pdf#page=35) | Which angle shifts give a time derivative? | 18, 19, 21, 24 |
| IV | [51–67](Slide/Modulo_10/Modulo_10_en.pdf#page=51) | How far can a fitted trajectory be extrapolated? | 26, 29, 32 |
| V | [68–83](Slide/Modulo_10/Modulo_10_en.pdf#page=68) | When would a new survey distinguish the two growth rates? | 36, 39 |
| Problem class | [84–99](Slide/Modulo_10/Modulo_10_en.pdf#page=84) | How can we check each calculation independently? | 16 selected problems |

For a short lecture, put the [weekly slopes](index.html#weekly) side by side. Ask students to predict the output after [each phase choice](Slide/Modulo_10/Modulo_10_en.pdf#page=20). Then return to the fourth week with the fitted circuit.

For a numerical class, reproduce [the four terms in the derivative](index.html#gates). In [the lake comparison](index.html#compare), reduce Euler’s step, try each saved start and switch to the seasonal law. Ask why one tanh unit can represent the solution with constant growth exactly.

For a modelling seminar, keep the lowest-loss constant-rate circuit fixed and [forecast year six](index.html#forecast). The output falls while the reference keeps rising. Finish by choosing [one extra census](Slide/Modulo_10/Modulo_10_en.pdf#page=83) to separate the two laws.

## Reading

The [source map](Sorgenti/README.md#finding-an-earlier-example) locates the course material. The [y rotation](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.library.RYGate) and [z rotation](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.library.RZGate) entries give the matrix conventions. For analytic shifts see Schuld et al., [Evaluating analytic gradients on quantum hardware](https://arxiv.org/abs/1811.11184). For differential equations see Kyriienko, Paine and Elfving, [Solving nonlinear differential equations with differentiable quantum circuits](https://arxiv.org/abs/2011.10395). The [SciPy reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html) describes the solver and stopping codes.

The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).
