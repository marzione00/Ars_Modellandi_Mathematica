# Module 06 · Laplace transforms and differential equations

[Course](../../README.md) · [Study online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#modulo/6) · [Slides](Modulo_06_en.pdf) · [Teaching notes](Modulo_06_notes_en.pdf) · [Beamer source](../../Sorgenti/Modulo_06_en.tex) · [Build guide](../../Sorgenti/README.md) · [TikZ figures](../../Sorgenti/comune/laplace.tex) · [Python lab](../../Laboratorio/laplace.py)

A hatchery can release 600 juveniles today or release 300 per year for two years. Which schedule puts more adults in the lake by year three? Would the same schedule win a year later?

Write down your prediction before reading [the balances](Modulo_06_en.pdf#page=3). Each fish needs time to mature. It also faces a risk of dying before the census. The calculation uses constant rates, an initially empty lake and no births. All rates and counts in this example are illustrative.

The [contents on page 4](Modulo_06_en.pdf#page=4) link to three parts. The 104 slides and the teaching notes share the same page numbers. Each of the 48 topic codes opens a question and its worked solution.

## [Interactive study · Two census dates](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.44)

Choose **Year 3** and **Year 4**. Estimate the date when the two counts agree, then compare your estimate with the [calculation on slide 91](Modulo_06_en.pdf#page=91). Does the schedule with the higher peak also produce more adult-years?

| Step | Question | Lecture |
| --- | --- | --- |
| [One cohort in Module 03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.20) | At what age is a fish most likely to be alive and mature? | [83–84](Modulo_06_en.pdf#page=83) |
| [Stage balances in Module 05](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.04) | Which term transfers fish between the two groups? | [2–3](Modulo_06_en.pdf#page=2) |
| A finite release | How does the age distribution change when arrivals stop? | [85–88](Modulo_06_en.pdf#page=85) |
| The census | When do the counts agree? When does each reach its maximum? | [89–92](Modulo_06_en.pdf#page=89) |
| Adult-years | What does the area under each curve measure? | [93–94](Modulo_06_en.pdf#page=93) |
| The release date | How would you change the schedule if the hatchery could hold fish without loss? | [95–98](Modulo_06_en.pdf#page=95) |

## 1. Transforms and partial fractions

[Topic index](Modulo_06_en.pdf#page=99)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M6.01](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.01) | Two release schedules | [2–3](Modulo_06_en.pdf#page=2) | [2–3](Modulo_06_notes_en.pdf#page=2) |
| [M6.02](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.02) | Weighting a time record | [5–6](Modulo_06_en.pdf#page=5) | [5–6](Modulo_06_notes_en.pdf#page=5) |
| [M6.03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.03) | Convergence and growth | [7–8](Modulo_06_en.pdf#page=7) | [7–8](Modulo_06_notes_en.pdf#page=7) |
| [M6.04](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.04) | Linearity and inversion | [9–10](Modulo_06_en.pdf#page=9) | [9–10](Modulo_06_notes_en.pdf#page=9) |
| [M6.05](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.05) | Powers and the gamma integral | [11–12](Modulo_06_en.pdf#page=11) | [11–12](Modulo_06_notes_en.pdf#page=11) |
| [M6.06](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.06) | Sine and cosine | [13–14](Modulo_06_en.pdf#page=13) | [13–14](Modulo_06_notes_en.pdf#page=13) |
| [M6.07](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.07) | Exponential weighting | [15–16](Modulo_06_en.pdf#page=15) | [15–16](Modulo_06_notes_en.pdf#page=15) |
| [M6.08](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.08) | Two simple poles | [17–18](Modulo_06_en.pdf#page=17) | [17–18](Modulo_06_notes_en.pdf#page=17) |
| [M6.09](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.09) | A pole at the origin | [19–20](Modulo_06_en.pdf#page=19) | [19–20](Modulo_06_notes_en.pdf#page=19) |
| [M6.10](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.10) | Repeated factors and division | [21–22](Modulo_06_en.pdf#page=21) | [21–22](Modulo_06_notes_en.pdf#page=21) |
| [M6.11](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.11) | Quadratic factors | [23–24](Modulo_06_en.pdf#page=23) | [23–24](Modulo_06_notes_en.pdf#page=23) |
| [M6.12](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.12) | A constant or a ramp | [25–26](Modulo_06_en.pdf#page=25) | [25–26](Modulo_06_notes_en.pdf#page=25) |
| [M6.13](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.13) | Coefficients at a double pole | [27–28](Modulo_06_en.pdf#page=27) | [27–28](Modulo_06_notes_en.pdf#page=27) |
| [M6.14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.14) | Initial conditions | [29–30](Modulo_06_en.pdf#page=29) | [29–30](Modulo_06_notes_en.pdf#page=29) |
| [M6.15](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.15) | Two differentiation rules | [31–32](Modulo_06_en.pdf#page=31) | [31–32](Modulo_06_notes_en.pdf#page=31) |
| [M6.16](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.16) | A first initial value problem | [33–34](Modulo_06_en.pdf#page=33) | [33–34](Modulo_06_notes_en.pdf#page=33) |

## 2. Initial data and timed inputs

[Topic index](Modulo_06_en.pdf#page=100)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M6.17](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.17) | A growing mode | [35–36](Modulo_06_en.pdf#page=35) | [35–36](Modulo_06_notes_en.pdf#page=35) |
| [M6.18](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.18) | Two decaying modes | [37–38](Modulo_06_en.pdf#page=37) | [37–38](Modulo_06_notes_en.pdf#page=37) |
| [M6.19](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.19) | Initial velocity | [39–40](Modulo_06_en.pdf#page=39) | [39–40](Modulo_06_notes_en.pdf#page=39) |
| [M6.20](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.20) | A constant force | [41–42](Modulo_06_en.pdf#page=41) | [41–42](Modulo_06_notes_en.pdf#page=41) |
| [M6.21](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.21) | Two forcing frequencies | [43–44](Modulo_06_en.pdf#page=43) | [43–44](Modulo_06_notes_en.pdf#page=43) |
| [M6.22](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.22) | A second forced oscillator | [45–46](Modulo_06_en.pdf#page=45) | [45–46](Modulo_06_notes_en.pdf#page=45) |
| [M6.23](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.23) | Resonance at unit frequency | [47–48](Modulo_06_en.pdf#page=47) | [47–48](Modulo_06_notes_en.pdf#page=47) |
| [M6.24](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.24) | Resonance at frequency two | [49–50](Modulo_06_en.pdf#page=49) | [49–50](Modulo_06_notes_en.pdf#page=49) |
| [M6.25](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.25) | Exponential inputs | [51–52](Modulo_06_en.pdf#page=51) | [51–52](Modulo_06_notes_en.pdf#page=51) |
| [M6.26](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.26) | Tracking a ramp | [53–54](Modulo_06_en.pdf#page=53) | [53–54](Modulo_06_notes_en.pdf#page=53) |
| [M6.27](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.27) | A coupled system | [55–56](Modulo_06_en.pdf#page=55) | [55–56](Modulo_06_notes_en.pdf#page=55) |
| [M6.28](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.28) | Recovering both displacements | [57–58](Modulo_06_en.pdf#page=57) | [57–58](Modulo_06_notes_en.pdf#page=57) |
| [M6.29](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.29) | Modes and the resolvent | [59–60](Modulo_06_en.pdf#page=59) | [59–60](Modulo_06_notes_en.pdf#page=59) |
| [M6.30](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.30) | A delayed input | [61–62](Modulo_06_en.pdf#page=61) | [61–62](Modulo_06_notes_en.pdf#page=61) |
| [M6.31](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.31) | A pulse of finite duration | [63–64](Modulo_06_en.pdf#page=63) | [63–64](Modulo_06_notes_en.pdf#page=63) |
| [M6.32](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.32) | An impulse and a jump | [65–66](Modulo_06_en.pdf#page=65) | [65–66](Modulo_06_notes_en.pdf#page=65) |

## 3. Convolution and population models

[Topic index](Modulo_06_en.pdf#page=101)

| Code | Topic | Slides | Notes |
| --- | --- | ---: | ---: |
| [M6.33](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.33) | Adding responses over time | [67–68](Modulo_06_en.pdf#page=67) | [67–68](Modulo_06_notes_en.pdf#page=67) |
| [M6.34](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.34) | Two consecutive stages | [69–70](Modulo_06_en.pdf#page=69) | [69–70](Modulo_06_notes_en.pdf#page=69) |
| [M6.35](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.35) | Periodic releases | [71–72](Modulo_06_en.pdf#page=71) | [71–72](Modulo_06_notes_en.pdf#page=71) |
| [M6.36](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.36) | Price adjustment | [73–74](Modulo_06_en.pdf#page=73) | [73–74](Modulo_06_notes_en.pdf#page=73) |
| [M6.37](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.37) | Capital adjustment | [75–76](Modulo_06_en.pdf#page=75) | [75–76](Modulo_06_notes_en.pdf#page=75) |
| [M6.38](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.38) | A temporary inflation shock | [77–78](Modulo_06_en.pdf#page=77) | [77–78](Modulo_06_notes_en.pdf#page=77) |
| [M6.39](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.39) | Participation and trust | [79–80](Modulo_06_en.pdf#page=79) | [79–80](Modulo_06_notes_en.pdf#page=79) |
| [M6.40](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.40) | Testing a final value | [81–82](Modulo_06_en.pdf#page=81) | [81–82](Modulo_06_notes_en.pdf#page=81) |
| [M6.41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.41) | One cohort of juveniles | [83–84](Modulo_06_en.pdf#page=83) | [83–84](Modulo_06_notes_en.pdf#page=83) |
| [M6.42](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.42) | A constant stream of arrivals | [85–86](Modulo_06_en.pdf#page=85) | [85–86](Modulo_06_notes_en.pdf#page=85) |
| [M6.43](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.43) | Stopping the releases | [87–88](Modulo_06_en.pdf#page=87) | [87–88](Modulo_06_notes_en.pdf#page=87) |
| [M6.44](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.44) | Two census dates | [89–90](Modulo_06_en.pdf#page=89) | [89–90](Modulo_06_notes_en.pdf#page=89) |
| [M6.45](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.45) | The crossover and the peaks | [91–92](Modulo_06_en.pdf#page=91) | [91–92](Modulo_06_notes_en.pdf#page=91) |
| [M6.46](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.46) | Expected time as an adult | [93–94](Modulo_06_en.pdf#page=93) | [93–94](Modulo_06_notes_en.pdf#page=93) |
| [M6.47](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.47) | Checking the prediction | [95–96](Modulo_06_en.pdf#page=95) | [95–96](Modulo_06_notes_en.pdf#page=95) |
| [M6.48](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.48) | Choosing a release date | [97–98](Modulo_06_en.pdf#page=97) | [97–98](Modulo_06_notes_en.pdf#page=97) |

## Exercises from the original lecture

The [original lecture](https://github.com/marzione00/Advanced_calculus_and_stochastic_processes/blob/95229f0fe9baa113973dedf54c30c4118c67eb3b/LaplaceTransform/lapalce_mod.pdf) has 56 PDF pages. Its footer gives a total of 57. The references here and in the notes use the actual PDF pages. The table follows the original exercise numbers. The new lecture groups the equations by the form of the solution.

| Original pages | Set | Lecture pages in original exercise order |
| --- | --- | --- |
| 3–16 | Partial fractions | 1 → [17](Modulo_06_en.pdf#page=17) · 2 → [18](Modulo_06_en.pdf#page=18) · 3 → [19](Modulo_06_en.pdf#page=19) · 4 → [21](Modulo_06_en.pdf#page=21) · 5 → [22](Modulo_06_en.pdf#page=22) · 6 → [23](Modulo_06_en.pdf#page=23) · 7 → [24](Modulo_06_en.pdf#page=24) · 8 → [25](Modulo_06_en.pdf#page=25) · 9 → [26](Modulo_06_en.pdf#page=26) · 10 → [27–28](Modulo_06_en.pdf#page=27) |
| 27–43 | Initial value problems | 1 → [35–36](Modulo_06_en.pdf#page=35) · 2 → [43–44](Modulo_06_en.pdf#page=43) · 3 → [55–60](Modulo_06_en.pdf#page=55) · 4 → [33–34](Modulo_06_en.pdf#page=33) · 5 → [39–40](Modulo_06_en.pdf#page=39) · 6 → [41–42](Modulo_06_en.pdf#page=41) · 7 → [51](Modulo_06_en.pdf#page=51) · 8 → [47–48](Modulo_06_en.pdf#page=47) · 9 → [53–54](Modulo_06_en.pdf#page=53) · 10 → [52](Modulo_06_en.pdf#page=52) · 11 → [37–38](Modulo_06_en.pdf#page=37) · 12 → [45–46](Modulo_06_en.pdf#page=45) · 13 → [49–50](Modulo_06_en.pdf#page=49) |
| 44–48 | Transform pairs | 1 → [12](Modulo_06_en.pdf#page=12) · 2 → [12](Modulo_06_en.pdf#page=12) · 3 → [15](Modulo_06_en.pdf#page=15) · 4 → [16](Modulo_06_en.pdf#page=16) · 5 → [20](Modulo_06_en.pdf#page=20) |
| 49–56 | Price, capital, inflation, participation and trust | 1 → [73–74](Modulo_06_en.pdf#page=73) · 2 → [75–76](Modulo_06_en.pdf#page=75) · 3 → [77–78](Modulo_06_en.pdf#page=77) · 4 → [79](Modulo_06_en.pdf#page=79) · 5 → [80](Modulo_06_en.pdf#page=80) |

For Example 3, eliminate the second coordinate on [slide 56](Modulo_06_en.pdf#page=56). Substitute both displacements back into the equations on [slide 59](Modulo_06_en.pdf#page=59). Only the term at frequency 3 should survive in the applied force.

## Reading and computation

The [reading guide](Modulo_06_en.pdf#page=102) links to the NIST Digital Library of Mathematical Functions, Lamar University and MIT OpenCourseWare. The [textbook guide](Modulo_06_en.pdf#page=103) maps the calculations to Chapter 7 of Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, 5th ed. The [last slide](Modulo_06_en.pdf#page=104) maps the original lecture to this edition.

From the repository root run `python3 Laboratorio/laplace.py` with Python 3.8 or later. Compare the [predicted counts](../../Laboratorio/releases.csv) with your own estimate from eight equal batches. Double the number of batches and calculate the ratio of the two errors. The [build guide](../../Sorgenti/README.md) covers the lecture, diagrams and notes.

[Module 05 · Linear systems and population dynamics](../Modulo_05/README.md) · [Module 07 · Graphs, random walks and Markov chains](../Modulo_07/README.md) · [All modules](../README.md) · [Laboratory](../../Laboratorio/README.md)
