# Module 03 · Linear differential equations

[Course](../../README.md) · [Study online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#modulo/3) · [Slides](Modulo_03_en.pdf) · [Teaching notes](Modulo_03_notes_en.pdf) · [Beamer source](../../Sorgenti/Modulo_03_en.tex) · [Build guide](../../Sorgenti/README.md) · [TikZ figures](../../Sorgenti/comune/lineari.tex) · [Python lab](../../Laboratorio/linear.py)

What can two annual counts tell us about migration? Start with [Italy in 2024](Modulo_03_en.pdf#page=2) and return to the question using the Essex registers.

The [contents on page 4](Modulo_03_en.pdf#page=4) link to three parts. The 108 slides and the teaching notes share the same page numbers. Select one of the 48 topic codes to open a question and its worked solution.

## [Interactive study · Juveniles and adults](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.20)

Find the time at which the two groups are the same size. Then find the peak of the adult population. Use the inflow and loss rates on slide 42 to explain why these times differ.

## Population studies

| Study | Question | Lecture | Notes |
| --- | --- | --- | --- |
| Italy in 2024 | Can two counts identify net migration? | [Slide 2](Modulo_03_en.pdf#page=2) | [Notes 2](Modulo_03_notes_en.pdf#page=2) |
| Island colony | When does the gap halve? | [Slide 11](Modulo_03_en.pdf#page=11) | [Notes 11](Modulo_03_notes_en.pdf#page=11) |
| Marked birds | How does the hazard change survival? | [Slide 13](Modulo_03_en.pdf#page=13) | [Notes 13](Modulo_03_notes_en.pdf#page=13) |
| Meadow voles | Does spring growth imply annual growth? | [Slide 15](Modulo_03_en.pdf#page=15) | [Notes 15](Modulo_03_notes_en.pdf#page=15) |
| Fishing rules | Which stock reaches zero? | [Slide 27](Modulo_03_en.pdf#page=27) | [Notes 27](Modulo_03_notes_en.pdf#page=27) |
| Restocking | Which schedule gives a higher mean count? | [Slide 29](Modulo_03_en.pdf#page=29) | [Notes 29](Modulo_03_notes_en.pdf#page=29) |
| Two reserves | When do migration flows balance? | [Slide 31](Modulo_03_en.pdf#page=31) | [Notes 31](Modulo_03_notes_en.pdf#page=31) |
| Juveniles and adults | When does the adult cohort peak? | [Slide 42](Modulo_03_en.pdf#page=42) | [Notes 42](Modulo_03_notes_en.pdf#page=42) |
| Seeds and seedlings | What produces the repeated root? | [Slide 44](Modulo_03_en.pdf#page=44) | [Notes 44](Modulo_03_notes_en.pdf#page=44) |
| Migration | Why does abundance peak after the arrivals peak? | [Slide 85](Modulo_03_en.pdf#page=85) | [Notes 85](Modulo_03_notes_en.pdf#page=85) |
| Carrying capacity | When is the tangent accurate? | [Slide 97](Modulo_03_en.pdf#page=97) | [Notes 97](Modulo_03_notes_en.pdf#page=97) |
| Essex | Which fit gives smaller errors? | [Slide 99](Modulo_03_en.pdf#page=99) | [Notes 99](Modulo_03_notes_en.pdf#page=99) |

## 1. First-order equations and population balance

[Topic index](Modulo_03_en.pdf#page=103)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M3.01](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.01) | Italy in 2024 | [2–3](Modulo_03_en.pdf#page=2) | [2–3](Modulo_03_notes_en.pdf#page=2) |
| [M3.02](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.02) | Linear equations | [5–6](Modulo_03_en.pdf#page=5) | [5–6](Modulo_03_notes_en.pdf#page=5) |
| [M3.03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.03) | Superposition and the product rule | [7–8](Modulo_03_en.pdf#page=7) | [7–8](Modulo_03_notes_en.pdf#page=7) |
| [M3.04](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.04) | The integrating factor | [9–10](Modulo_03_en.pdf#page=9) | [9–10](Modulo_03_notes_en.pdf#page=9) |
| [M3.05](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.05) | An island colony | [11–12](Modulo_03_en.pdf#page=11) | [11–12](Modulo_03_notes_en.pdf#page=11) |
| [M3.06](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.06) | Survival of marked birds | [13–14](Modulo_03_en.pdf#page=13) | [13–14](Modulo_03_notes_en.pdf#page=13) |
| [M3.07](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.07) | Seasonal growth in a meadow | [15–16](Modulo_03_en.pdf#page=15) | [15–16](Modulo_03_notes_en.pdf#page=15) |
| [M3.08](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.08) | A changing direction field | [17–18](Modulo_03_en.pdf#page=17) | [17–18](Modulo_03_notes_en.pdf#page=17) |
| [M3.09](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.09) | A logarithmic solution | [19–20](Modulo_03_en.pdf#page=19) | [19–20](Modulo_03_notes_en.pdf#page=19) |
| [M3.10](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.10) | A singular coefficient | [21–22](Modulo_03_en.pdf#page=21) | [21–22](Modulo_03_notes_en.pdf#page=21) |
| [M3.11](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.11) | A probe in a warming room | [23–24](Modulo_03_en.pdf#page=23) | [23–24](Modulo_03_notes_en.pdf#page=23) |
| [M3.12](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.12) | Reciprocal populations | [25–26](Modulo_03_en.pdf#page=25) | [25–26](Modulo_03_notes_en.pdf#page=25) |
| [M3.13](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.13) | Two fishing rules | [27–28](Modulo_03_en.pdf#page=27) | [27–28](Modulo_03_notes_en.pdf#page=27) |
| [M3.14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.14) | Restocking a lake | [29–30](Modulo_03_en.pdf#page=29) | [29–30](Modulo_03_notes_en.pdf#page=29) |
| [M3.15](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.15) | Two connected reserves | [31–32](Modulo_03_en.pdf#page=31) | [31–32](Modulo_03_notes_en.pdf#page=31) |
| [M3.16](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.16) | Loan repayment | [33–34](Modulo_03_en.pdf#page=33) | [33–34](Modulo_03_notes_en.pdf#page=33) |
| [M3.17](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.17) | Price adjustment | [35–36](Modulo_03_en.pdf#page=35) | [35–36](Modulo_03_notes_en.pdf#page=35) |

## 2. Characteristic roots and life stages

[Topic index](Modulo_03_en.pdf#page=104)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M3.18](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.18) | Euler’s exponential trial | [37–38](Modulo_03_en.pdf#page=37) | [37–38](Modulo_03_notes_en.pdf#page=37) |
| [M3.19](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.19) | Initial data and the Wronskian | [39–41](Modulo_03_en.pdf#page=39) | [39–41](Modulo_03_notes_en.pdf#page=39) |
| [M3.20](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.20) | Juveniles and adults | [42–43](Modulo_03_en.pdf#page=42) | [42–43](Modulo_03_notes_en.pdf#page=42) |
| [M3.21](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.21) | Seeds and seedlings | [44–45](Modulo_03_en.pdf#page=44) | [44–45](Modulo_03_notes_en.pdf#page=44) |
| [M3.22](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.22) | Repeated roots | [46–47](Modulo_03_en.pdf#page=46) | [46–47](Modulo_03_notes_en.pdf#page=46) |
| [M3.23](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.23) | Complex roots and phase portraits | [48–49](Modulo_03_en.pdf#page=48) | [48–49](Modulo_03_notes_en.pdf#page=48) |
| [M3.24](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.24) | A saddle | [50–51](Modulo_03_en.pdf#page=50) | [50–51](Modulo_03_notes_en.pdf#page=50) |
| [M3.25](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.25) | An outward spiral | [52–53](Modulo_03_en.pdf#page=52) | [52–53](Modulo_03_notes_en.pdf#page=52) |
| [M3.26](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.26) | A repeated negative root | [54–55](Modulo_03_en.pdf#page=54) | [54–55](Modulo_03_notes_en.pdf#page=54) |
| [M3.27](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.27) | Stability from the roots | [56](Modulo_03_en.pdf#page=56) | [56](Modulo_03_notes_en.pdf#page=56) |
| [M3.28](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.28) | Inventory and damping | [57–58](Modulo_03_en.pdf#page=57) | [57–58](Modulo_03_notes_en.pdf#page=57) |
| [M3.29](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.29) | The inventory envelope | [59–60](Modulo_03_en.pdf#page=59) | [59–60](Modulo_03_notes_en.pdf#page=59) |
| [M3.30](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.30) | Inventory turning points | [61–62](Modulo_03_en.pdf#page=61) | [61–62](Modulo_03_notes_en.pdf#page=61) |
| [M3.31](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.31) | Estimating the damping ratio | [63–64](Modulo_03_en.pdf#page=63) | [63–64](Modulo_03_notes_en.pdf#page=63) |

## 3. Forcing and model comparison

[Topic index](Modulo_03_en.pdf#page=105)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M3.32](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.32) | Particular solutions | [65](Modulo_03_en.pdf#page=65) | [65](Modulo_03_notes_en.pdf#page=65) |
| [M3.33](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.33) | Undetermined coefficients | [66–67](Modulo_03_en.pdf#page=66) | [66–67](Modulo_03_notes_en.pdf#page=66) |
| [M3.34](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.34) | A quadratic input | [68–69](Modulo_03_en.pdf#page=68) | [68–69](Modulo_03_notes_en.pdf#page=68) |
| [M3.35](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.35) | A forced saddle | [70–71](Modulo_03_en.pdf#page=70) | [70–71](Modulo_03_notes_en.pdf#page=70) |
| [M3.36](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.36) | An exponential input | [72–74](Modulo_03_en.pdf#page=72) | [72–74](Modulo_03_notes_en.pdf#page=72) |
| [M3.37](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.37) | A sinusoidal input | [75–76](Modulo_03_en.pdf#page=75) | [75–76](Modulo_03_notes_en.pdf#page=75) |
| [M3.38](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.38) | Suppressing an unstable mode | [77–78](Modulo_03_en.pdf#page=77) | [77–78](Modulo_03_notes_en.pdf#page=77) |
| [M3.39](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.39) | Pure resonance | [79–80](Modulo_03_en.pdf#page=79) | [79–80](Modulo_03_notes_en.pdf#page=79) |
| [M3.40](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.40) | Beats and damping | [81–83](Modulo_03_en.pdf#page=81) | [81–83](Modulo_03_notes_en.pdf#page=81) |
| [M3.41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.41) | Migrating birds at a wetland | [84–86](Modulo_03_en.pdf#page=84) | [84–86](Modulo_03_notes_en.pdf#page=84) |
| [M3.42](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.42) | The daily temperature cycle | [87–89](Modulo_03_en.pdf#page=87) | [87–89](Modulo_03_notes_en.pdf#page=87) |
| [M3.43](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.43) | Debt ratios and feedback | [90–92](Modulo_03_en.pdf#page=90) | [90–92](Modulo_03_notes_en.pdf#page=90) |
| [M3.44](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.44) | A positive debt target | [93–94](Modulo_03_en.pdf#page=93) | [93–94](Modulo_03_notes_en.pdf#page=93) |
| [M3.45](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.45) | A change in equilibrium | [95–96](Modulo_03_en.pdf#page=95) | [95–96](Modulo_03_notes_en.pdf#page=95) |
| [M3.46](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.46) | Near carrying capacity | [97–98](Modulo_03_en.pdf#page=97) | [97–98](Modulo_03_notes_en.pdf#page=97) |
| [M3.47](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.47) | The Essex registers | [99–101](Modulo_03_en.pdf#page=99) | [99–101](Modulo_03_notes_en.pdf#page=99) |
| [M3.48](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.48) | What counts can tell us | [102](Modulo_03_en.pdf#page=102) | [102](Modulo_03_notes_en.pdf#page=102) |

## Readings and reproducibility

- [Data and historical readings](Modulo_03_en.pdf#page=106) include Istat, Verhulst, the Euler Archive, MIT OpenCourseWare and CORE Econ.
- [Textbook guide](Modulo_03_en.pdf#page=107) maps Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, 5th ed., to the worked examples.
- [Lecture concordance](Modulo_03_en.pdf#page=108) links to the [original lecture by Marzio De Corato](https://github.com/marzione00/Advanced_calculus_and_stochastic_processes/blob/95229f0fe9baa113973dedf54c30c4118c67eb3b/Equazioni_differenziali_lineari/Rev2/Presentation_updated_v9.pdf).
- [Numerical exercises](../../Laboratorio/linear.py) and [input tables](../../Laboratorio/README.md) reproduce the population calculations and check the nine equations, the economic models and resonance. The ten population cases between Italy and Essex use illustrative values.

From the project root, run `bash build.sh 03`, then `python3 Laboratorio/linear.py` and `python3 Slide/Modulo_03/verify.py`. The PDF checks require PyMuPDF.

[Module 02 · Ordinary differential equations](../Modulo_02/README.md) · [All modules](../README.md) · [Module 04 · Bernoulli, Riccati and homogeneous equations](../Modulo_04/README.md)
