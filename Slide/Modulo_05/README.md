# Module 05 · Linear systems and population dynamics

[Course](../../README.md) · [Study online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#modulo/5) · [Slides](Modulo_05_en.pdf) · [Teaching notes](Modulo_05_notes_en.pdf) · [Beamer source](../../Sorgenti/Modulo_05_en.tex) · [Build guide](../../Sorgenti/README.md) · [TikZ figures](../../Sorgenti/comune/sistemi.tex) · [Python lab](../../Laboratorio/systems.py)

Lake A holds 150 fish and lake B holds 250. Each lake supplies 80 fish a year. A channel opens between them. The smaller stock begins to grow. Can both catches continue?

Start with the [two flows](Modulo_05_en.pdf#page=2) and predict the change in each stock. Keep your answers until you reach the [linear approximation](Modulo_05_en.pdf#page=93). Before computing a trajectory, use the [mean and the difference](Modulo_05_en.pdf#page=95) to decide whether that approximation can hold for ten years. The population data are illustrative.

The [contents on page 4](Modulo_05_en.pdf#page=4) link to three parts. The 104 slides and the teaching notes share the same page numbers. Select one of the 48 topic codes to open a question and its worked solution.

## [Interactive study · Two connected reserves](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.03)

Move the slider until the counts are nearly equal. Calculate the two annual flows at that point. Repeat the calculation near the end of the interval.

## A study route through the examples

| Model | Question | Lecture |
| --- | --- | --- |
| The two reserves from Module 03 | Why does equal exchange leave more animals in the east? | [7–8](Modulo_05_en.pdf#page=7) and [29–32](Modulo_05_en.pdf#page=29) |
| Juveniles and adults | How can the adult count rise if both modes decay? | [9–10](Modulo_05_en.pdf#page=9), [17–18](Modulo_05_en.pdf#page=17) and [63–64](Modulo_05_en.pdf#page=63) |
| Seeds and seedlings | Where does the factor of time come from when the two exit rates coincide? | [51–56](Modulo_05_en.pdf#page=51) |
| Three tanks | How do the concentration and the total mass change when we close the circuit? | [67–72](Modulo_05_en.pdf#page=67) |
| Three habitats | Which difference can a survey at the middle site miss? | [73–76](Modulo_05_en.pdf#page=73) |
| Juveniles, adults and births | How many births per adult are needed to sustain the population? | [77–80](Modulo_05_en.pdf#page=77) |
| Seasonal arrivals | How far does the peak in numbers lag behind the peak arrival rate? | [81–82](Modulo_05_en.pdf#page=81) |
| Closed populations | Which internal flows cancel when one compartment is split into two? | [83–86](Modulo_05_en.pdf#page=83) |
| Predators and prey | How well does a quarter turn predict the delay between peaks? | [87–90](Modulo_05_en.pdf#page=87) |
| The two lakes from Module 04 | Why do the two models predict different totals at year ten? | [2–3](Modulo_05_en.pdf#page=2) and [91–98](Modulo_05_en.pdf#page=91) |

## 1. From populations to linear systems

[Topic index](Modulo_05_en.pdf#page=99)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M5.01](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.01) | A channel between two lakes | [2–3](Modulo_05_en.pdf#page=2) | [2–3](Modulo_05_notes_en.pdf#page=2) |
| [M5.02](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.02) | Choosing a state | [5–6](Modulo_05_en.pdf#page=5) | [5–6](Modulo_05_notes_en.pdf#page=5) |
| [M5.03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.03) | Two connected reserves | [7–8](Modulo_05_en.pdf#page=7) | [7–8](Modulo_05_notes_en.pdf#page=7) |
| [M5.04](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.04) | Life stages and losses | [9–10](Modulo_05_en.pdf#page=9) | [9–10](Modulo_05_notes_en.pdf#page=9) |
| [M5.05](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.05) | Reading a matrix by columns | [11–12](Modulo_05_en.pdf#page=11) | [11–12](Modulo_05_notes_en.pdf#page=11) |
| [M5.06](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.06) | Inputs and interactions | [13–14](Modulo_05_en.pdf#page=13) | [13–14](Modulo_05_notes_en.pdf#page=13) |
| [M5.07](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.07) | From order two to dimension two | [15–16](Modulo_05_en.pdf#page=15) | [15–16](Modulo_05_notes_en.pdf#page=15) |
| [M5.08](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.08) | Recovering a second-order law | [17–18](Modulo_05_en.pdf#page=17) | [17–18](Modulo_05_notes_en.pdf#page=17) |
| [M5.09](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.09) | Superposition and independence | [19–20](Modulo_05_en.pdf#page=19) | [19–20](Modulo_05_notes_en.pdf#page=19) |
| [M5.10](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.10) | A particular solution | [21–22](Modulo_05_en.pdf#page=21) | [21–22](Modulo_05_notes_en.pdf#page=21) |
| [M5.11](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.11) | Exponential solutions | [23–24](Modulo_05_en.pdf#page=23) | [23–24](Modulo_05_notes_en.pdf#page=23) |
| [M5.12](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.12) | A growing and a decaying mode | [25–26](Modulo_05_en.pdf#page=25) | [25–26](Modulo_05_notes_en.pdf#page=25) |
| [M5.13](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.13) | Checking the third mode | [27–28](Modulo_05_en.pdf#page=27) | [27–28](Modulo_05_notes_en.pdf#page=27) |
| [M5.14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.14) | Resolving the reserve counts | [29–30](Modulo_05_en.pdf#page=29) | [29–30](Modulo_05_notes_en.pdf#page=29) |
| [M5.15](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.15) | Timing the redistribution | [31–32](Modulo_05_en.pdf#page=31) | [31–32](Modulo_05_notes_en.pdf#page=31) |
| [M5.16](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.16) | The matrix exponential | [33–34](Modulo_05_en.pdf#page=33) | [33–34](Modulo_05_notes_en.pdf#page=33) |

## 2. Geometry, eigenvalues and stability

[Topic index](Modulo_05_en.pdf#page=100)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M5.17](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.17) | Reading a phase portrait | [35–36](Modulo_05_en.pdf#page=35) | [35–36](Modulo_05_notes_en.pdf#page=35) |
| [M5.18](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.18) | Nullclines and equilibria | [37–38](Modulo_05_en.pdf#page=37) | [37–38](Modulo_05_notes_en.pdf#page=37) |
| [M5.19](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.19) | Stable and unstable nodes | [39–40](Modulo_05_en.pdf#page=39) | [39–40](Modulo_05_notes_en.pdf#page=39) |
| [M5.20](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.20) | The two directions of a saddle | [41–42](Modulo_05_en.pdf#page=41) | [41–42](Modulo_05_notes_en.pdf#page=41) |
| [M5.21](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.21) | Initial data near a saddle | [43–44](Modulo_05_en.pdf#page=43) | [43–44](Modulo_05_notes_en.pdf#page=43) |
| [M5.22](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.22) | Complex conjugate modes | [45–46](Modulo_05_en.pdf#page=45) | [45–46](Modulo_05_notes_en.pdf#page=45) |
| [M5.23](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.23) | Two real solutions | [47–48](Modulo_05_en.pdf#page=47) | [47–48](Modulo_05_notes_en.pdf#page=47) |
| [M5.24](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.24) | Spirals and centres | [49–50](Modulo_05_en.pdf#page=49) | [49–50](Modulo_05_notes_en.pdf#page=49) |
| [M5.25](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.25) | A repeated root | [51–52](Modulo_05_en.pdf#page=51) | [51–52](Modulo_05_notes_en.pdf#page=51) |
| [M5.26](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.26) | The missing direction | [53–54](Modulo_05_en.pdf#page=53) | [53–54](Modulo_05_notes_en.pdf#page=53) |
| [M5.27](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.27) | Approaching equal rates | [55–56](Modulo_05_en.pdf#page=55) | [55–56](Modulo_05_notes_en.pdf#page=55) |
| [M5.28](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.28) | Trace and determinant | [57–58](Modulo_05_en.pdf#page=57) | [57–58](Modulo_05_notes_en.pdf#page=57) |
| [M5.29](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.29) | Moving across the diagram | [59–60](Modulo_05_en.pdf#page=59) | [59–60](Modulo_05_notes_en.pdf#page=59) |
| [M5.30](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.30) | A chance to classify a system | [61–62](Modulo_05_en.pdf#page=61) | [61–62](Modulo_05_notes_en.pdf#page=61) |
| [M5.31](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.31) | Transient growth | [63–64](Modulo_05_en.pdf#page=63) | [63–64](Modulo_05_notes_en.pdf#page=63) |
| [M5.32](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.32) | From slopes to a Jacobian | [65–66](Modulo_05_en.pdf#page=65) | [65–66](Modulo_05_notes_en.pdf#page=65) |

## 3. Compartments and population dynamics

[Topic index](Modulo_05_en.pdf#page=101)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M5.33](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.33) | Three tanks in series | [67–68](Modulo_05_en.pdf#page=67) | [67–68](Modulo_05_notes_en.pdf#page=67) |
| [M5.34](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.34) | Delayed peaks in an open chain | [69–70](Modulo_05_en.pdf#page=69) | [69–70](Modulo_05_notes_en.pdf#page=69) |
| [M5.35](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.35) | Closing the circuit | [71–72](Modulo_05_en.pdf#page=71) | [71–72](Modulo_05_notes_en.pdf#page=71) |
| [M5.36](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.36) | Three connected habitats | [73–74](Modulo_05_en.pdf#page=73) | [73–74](Modulo_05_notes_en.pdf#page=73) |
| [M5.37](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.37) | Where to release animals | [75–76](Modulo_05_en.pdf#page=75) | [75–76](Modulo_05_notes_en.pdf#page=75) |
| [M5.38](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.38) | Adding reproduction | [77–78](Modulo_05_en.pdf#page=77) | [77–78](Modulo_05_notes_en.pdf#page=77) |
| [M5.39](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.39) | Persistence and composition | [79–80](Modulo_05_en.pdf#page=79) | [79–80](Modulo_05_notes_en.pdf#page=79) |
| [M5.40](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.40) | Seasonal arrivals | [81–82](Modulo_05_en.pdf#page=81) | [81–82](Modulo_05_notes_en.pdf#page=81) |
| [M5.41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.41) | Closed compartments | [83–84](Modulo_05_en.pdf#page=83) | [83–84](Modulo_05_notes_en.pdf#page=83) |
| [M5.42](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.42) | An intermediate compartment | [85–86](Modulo_05_en.pdf#page=85) | [85–86](Modulo_05_notes_en.pdf#page=85) |
| [M5.43](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.43) | Predators and prey | [87–88](Modulo_05_en.pdf#page=87) | [87–88](Modulo_05_notes_en.pdf#page=87) |
| [M5.44](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.44) | Local rotation and a first integral | [89–90](Modulo_05_en.pdf#page=89) | [89–90](Modulo_05_notes_en.pdf#page=89) |
| [M5.45](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.45) | The lake equilibrium | [91–92](Modulo_05_en.pdf#page=91) | [91–92](Modulo_05_notes_en.pdf#page=91) |
| [M5.46](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.46) | A saddle at the lower threshold | [93–94](Modulo_05_en.pdf#page=93) | [93–94](Modulo_05_notes_en.pdf#page=93) |
| [M5.47](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.47) | The cost of an uneven split | [95–96](Modulo_05_en.pdf#page=95) | [95–96](Modulo_05_notes_en.pdf#page=95) |
| [M5.48](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.48) | Testing the prediction | [97–98](Modulo_05_en.pdf#page=97) | [97–98](Modulo_05_notes_en.pdf#page=97) |

## Readings and original lecture

[Online readings](Modulo_05_en.pdf#page=102) · [Textbook guide](Modulo_05_en.pdf#page=103) · [Original lecture guide](Modulo_05_en.pdf#page=104)

The left column refers to M. De Corato, [Linear systems of differential equations](https://github.com/marzione00/Advanced_calculus_and_stochastic_processes/blob/95229f0fe9baa113973dedf54c30c4118c67eb3b/Sistemi_Di_Equazioni/LinSys.pdf), 3 March 2025.

| Original pages | Topic | Module 05 |
| --- | --- | --- |
| 5–9 | Matrix notation and superposition | [11–14](Modulo_05_en.pdf#page=11) and [19–20](Modulo_05_en.pdf#page=19) |
| 10–13 | A particular solution and three independent modes | [21–22](Modulo_05_en.pdf#page=21) and [27–28](Modulo_05_en.pdf#page=27) |
| 14–25 | Real eigenvalues, invariant lines and a saddle | [23–26](Modulo_05_en.pdf#page=23) and [37–44](Modulo_05_en.pdf#page=37) |
| 26–46 | Three tanks in series | [67–70](Modulo_05_en.pdf#page=67) |
| 47–54 | Closed SIR and SEIR populations | [83–86](Modulo_05_en.pdf#page=83) |
| 55–68 | Complex eigenvectors and real solutions | [45–50](Modulo_05_en.pdf#page=45) |

**A sign to check on pages 12–13 of the original lecture.** For the eigenvalue 3, the middle row requires −v₁ − 2v₃ = 0. With v₁ = 2, the vector is (2, 0, −1)ᵀ. [Slide 27](Modulo_05_en.pdf#page=27) asks you to check this by direct multiplication.

## Reproducing the calculations

From the repository root run `python3 Laboratorio/systems.py` with Python 3.8 or later. Compare the first peak in lake A, both stocks after ten years and the first time either stock reaches zero as the step size is halved. Stop at that event. A later forecast requires another rule for the catch.

The [source guide](../../Sorgenti/README.md) explains how to rebuild the figures, lecture and notes. Run `python3 Slide/Modulo_05/verify.py` with PyMuPDF installed to check the compiled files.

[Module 04 · Bernoulli, Riccati and homogeneous equations](../Modulo_04/README.md) · [All modules](../README.md) · [Module 06 · Laplace transforms and differential equations](../Modulo_06/README.md)
