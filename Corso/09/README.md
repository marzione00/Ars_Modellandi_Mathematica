# Ars Modellandi Mathematica · Module 09

## Quantum computing from first principles

Two sources give a fair bit when measured directly. One always prepares the plus state. The other chooses between the two basis states with a fair coin. A Hadamard gate maps the plus state to ket zero. Either basis state still gives a fair bit after the gate.

Open the [study page](index.html) or the [numerical laboratory](index.html#laboratory). To study offline, extract the archive first. The four PDFs and the seven browser experiments run locally.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_09/Modulo_09_en.pdf) | 106 slides. Slide 2 opens the six parts. Slides 100–105 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_09/Modulo_09_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_09/AMM_09_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_09/AMM_09_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_09/README.md) | 40 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Trace the amplitudes, compare measurement protocols and estimate a stock. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Question | Board exercises |
| --- | --- | --- | --- |
| I | [3–18](Slide/Modulo_09/Modulo_09_en.pdf#page=3) | What does a single measurement reveal about a complex column? | 3, 5, 7, 8 |
| II | [19–34](Slide/Modulo_09/Modulo_09_en.pdf#page=19) | How does an immediate repeat differ from a fresh trial? | 11, 12, 15 |
| III | [35–50](Slide/Modulo_09/Modulo_09_en.pdf#page=35) | Which transformations preserve every state norm? | 18, 20, 21, 23 |
| IV | [51–67](Slide/Modulo_09/Modulo_09_en.pdf#page=51) | How do a phase flip and an intermediate meter affect the second Hadamard? | 26, 29, 32 |
| V | [68–83](Slide/Modulo_09/Modulo_09_en.pdf#page=68) | Can a measurement probability represent the stock of a lake? | 34, 40 |
| Problem class | [84–99](Slide/Modulo_09/Modulo_09_en.pdf#page=84) | Which calculation checks each prediction? | 16 worked examples |

For a short demonstration, begin with the [two sources](Slide/Modulo_09/Modulo_09_en.pdf#page=4). Establish the state and measurement rules on slides 5–10. Compare the two signs on slide 33, the gate columns on 41–44 and the paths on 51–54. Resolve the opening question on 57. Then ask what happens when the intermediate detector is present but its record is discarded.

For a numerical class, compare 100 immediate readings of a single preparation with 100 independent trials on slide 31. Both counts have mean 25 at p = 1/4. The variances are 1,875 and 18.75 respectively. Next, [change the number of fresh preparations](index.html#sampling) before opening the circuit controls. Use the same input for HH and HZH. Then [adjust the phase](index.html#phase) to 60° and 300° and compare the predictions of both measurement settings.

For a modelling seminar, use [three contrasts](index.html#reconstruct) to recover a pure state up to a common phase. Return to the [lake](index.html#stock), encode a stock of 150 fish and find the initial slope a time-dependent circuit would need to match. The final slide gives a check for Module 10.

## Reading

The [source map](Sorgenti/README.md#finding-an-earlier-example) locates the examples from Lecture 14 and ACQ 02–03. For state vectors and circuit conventions see John Watrous, [Quantum information](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/single-systems/quantum-information) and [Circuits](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/quantum-circuits/circuits). The [NIST binomial distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm) gives the count model. The [IBM rotation matrix](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.library.RYGate) fixes the half-angle convention.

The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).
