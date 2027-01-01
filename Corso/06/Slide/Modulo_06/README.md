# Module 06 · Euler’s method, error and stability

[Home](../../index.html) · [Lecture](Modulo_06_en.pdf) · [Notes](Modulo_06_notes_en.pdf) · [Exercises](AMM_06_Practice.pdf) · [Solutions](AMM_06_Solutions.pdf)

N6 identifies a numerical methods topic. The exponential example retains its original M2.13 code. E6 identifies a board exercise. The left column opens the study question. The two booklets share the same page numbers.

## From a rate to a time step

| Question | Topic | Role | Slides | Notes | Exercise | Solution |
| --- | --- | --- | --- | --- | --- | --- |
| [N6.01](../../index.html#lezione/N6.01) | The opening census | Worked example | [3–4](Modulo_06_en.pdf#page=3) | [3](Modulo_06_notes_en.pdf#page=3) | [1](AMM_06_Practice.pdf#page=3) | [1](AMM_06_Solutions.pdf#page=3) |
| [N6.02](../../index.html#lezione/N6.02) | An exact reference | Core | [5–6](Modulo_06_en.pdf#page=5) | [5](Modulo_06_notes_en.pdf#page=5) | [2](AMM_06_Practice.pdf#page=3) | [2](AMM_06_Solutions.pdf#page=3) |
| [N6.03](../../index.html#lezione/N6.03) | The first tangent | Worked example | [7–8](Modulo_06_en.pdf#page=7) | [7](Modulo_06_notes_en.pdf#page=7) | [3](AMM_06_Practice.pdf#page=4) | [3](AMM_06_Solutions.pdf#page=4) |
| [N6.04](../../index.html#lezione/N6.04) | An integral over one step | Core | [9–10](Modulo_06_en.pdf#page=9) | [9](Modulo_06_notes_en.pdf#page=9) | [4](AMM_06_Practice.pdf#page=4) | [4](AMM_06_Solutions.pdf#page=4) |
| [N6.05](../../index.html#lezione/N6.05) | Recomputing the slope | Worked example | [11–12](Modulo_06_en.pdf#page=11) | [11](Modulo_06_notes_en.pdf#page=11) | [5](AMM_06_Practice.pdf#page=5) | [5](AMM_06_Solutions.pdf#page=5) |
| [M2.13](../../index.html#lezione/M2.13) | Euler and exponential growth | History | [13–14](Modulo_06_en.pdf#page=13) | [13](Modulo_06_notes_en.pdf#page=13) | [6](AMM_06_Practice.pdf#page=5) | [6](AMM_06_Solutions.pdf#page=5) |
| [N6.07](../../index.html#lezione/N6.07) | Time-dependent rates | Worked example | [15–16](Modulo_06_en.pdf#page=15) | [15](Modulo_06_notes_en.pdf#page=15) | [7](AMM_06_Practice.pdf#page=6) | [7](AMM_06_Solutions.pdf#page=6) |
| [N6.08](../../index.html#lezione/N6.08) | Common reporting dates | Worked example | [17–18](Modulo_06_en.pdf#page=17) | [17](Modulo_06_notes_en.pdf#page=17) | [8](AMM_06_Practice.pdf#page=6) | [8](AMM_06_Solutions.pdf#page=6) |

## Stability around an equilibrium

| Question | Topic | Role | Slides | Notes | Exercise | Solution |
| --- | --- | --- | --- | --- | --- | --- |
| [N6.09](../../index.html#lezione/N6.09) | A choice of four steps | Core | [19–20](Modulo_06_en.pdf#page=19) | [19](Modulo_06_notes_en.pdf#page=19) | [9](AMM_06_Practice.pdf#page=7) | [9](AMM_06_Solutions.pdf#page=7) |
| [N6.10](../../index.html#lezione/N6.10) | One year and four years | Worked example | [21–22](Modulo_06_en.pdf#page=21) | [21](Modulo_06_notes_en.pdf#page=21) | [10](AMM_06_Practice.pdf#page=7) | [10](AMM_06_Solutions.pdf#page=7) |
| [N6.11](../../index.html#lezione/N6.11) | Five years and six years | Worked example | [23–24](Modulo_06_en.pdf#page=23) | [23](Modulo_06_notes_en.pdf#page=23) | [11](AMM_06_Practice.pdf#page=8) | [11](AMM_06_Solutions.pdf#page=8) |
| [N6.12](../../index.html#lezione/N6.12) | Stability and accuracy | Core | [25–26](Modulo_06_en.pdf#page=25) | [25](Modulo_06_notes_en.pdf#page=25) | [12](AMM_06_Practice.pdf#page=8) | [12](AMM_06_Solutions.pdf#page=8) |
| [N6.13](../../index.html#lezione/N6.13) | Contraction per year | Worked example | [27–28](Modulo_06_en.pdf#page=27) | [27](Modulo_06_notes_en.pdf#page=27) | [13](AMM_06_Practice.pdf#page=9) | [13](AMM_06_Solutions.pdf#page=9) |
| [N6.14](../../index.html#lezione/N6.14) | Units and time scales | Worked example | [29–30](Modulo_06_en.pdf#page=29) | [29](Modulo_06_notes_en.pdf#page=29) | [14](AMM_06_Practice.pdf#page=9) | [14](AMM_06_Solutions.pdf#page=9) |
| [N6.15](../../index.html#lezione/N6.15) | Nonnegative stocks | Core | [31–32](Modulo_06_en.pdf#page=31) | [31](Modulo_06_notes_en.pdf#page=31) | [15](AMM_06_Practice.pdf#page=10) | [15](AMM_06_Solutions.pdf#page=10) |
| [N6.16](../../index.html#lezione/N6.16) | Backward Euler | Extension | [33–34](Modulo_06_en.pdf#page=33) | [33](Modulo_06_notes_en.pdf#page=33) | [16](AMM_06_Practice.pdf#page=10) | [16](AMM_06_Solutions.pdf#page=10) |

## Local defects and global error

| Question | Topic | Role | Slides | Notes | Exercise | Solution |
| --- | --- | --- | --- | --- | --- | --- |
| [N6.17](../../index.html#lezione/N6.17) | Units of local error | Core | [35–36](Modulo_06_en.pdf#page=35) | [35](Modulo_06_notes_en.pdf#page=35) | [17](AMM_06_Practice.pdf#page=11) | [17](AMM_06_Solutions.pdf#page=11) |
| [N6.18](../../index.html#lezione/N6.18) | The error at year two | Worked example | [37–38](Modulo_06_en.pdf#page=37) | [37](Modulo_06_notes_en.pdf#page=37) | [18](AMM_06_Practice.pdf#page=11) | [18](AMM_06_Solutions.pdf#page=11) |
| [N6.19](../../index.html#lezione/N6.19) | A global bound | Core | [39–40](Modulo_06_en.pdf#page=39) | [39](Modulo_06_notes_en.pdf#page=39) | [19](AMM_06_Practice.pdf#page=12) | [19](AMM_06_Solutions.pdf#page=12) |
| [N6.20](../../index.html#lezione/N6.20) | Observed order | Worked example | [41–42](Modulo_06_en.pdf#page=41) | [41](Modulo_06_notes_en.pdf#page=41) | [20](AMM_06_Practice.pdf#page=12) | [20](AMM_06_Solutions.pdf#page=12) |
| [N6.21](../../index.html#lezione/N6.21) | Extrapolating an endpoint | Extension | [43–44](Modulo_06_en.pdf#page=43) | [43](Modulo_06_notes_en.pdf#page=43) | [21](AMM_06_Practice.pdf#page=13) | [21](AMM_06_Solutions.pdf#page=13) |
| [N6.22](../../index.html#lezione/N6.22) | Heun’s correction | Worked example | [45–46](Modulo_06_en.pdf#page=45) | [45](Modulo_06_notes_en.pdf#page=45) | [22](AMM_06_Practice.pdf#page=13) | [22](AMM_06_Solutions.pdf#page=13) |
| [N6.23](../../index.html#lezione/N6.23) | Eight evaluations of the rate | Extension | [47–48](Modulo_06_en.pdf#page=47) | [47](Modulo_06_notes_en.pdf#page=47) | [23](AMM_06_Practice.pdf#page=14) | [23](AMM_06_Solutions.pdf#page=14) |
| [N6.24](../../index.html#lezione/N6.24) | A known switch | Worked example | [49–50](Modulo_06_en.pdf#page=49) | [49](Modulo_06_notes_en.pdf#page=49) | [24](AMM_06_Practice.pdf#page=14) | [24](AMM_06_Solutions.pdf#page=14) |

## Systems, oscillations and delays

| Question | Topic | Role | Slides | Notes | Exercise | Solution |
| --- | --- | --- | --- | --- | --- | --- |
| [N6.25](../../index.html#lezione/N6.25) | Simultaneous transfers | Worked example | [51–52](Modulo_06_en.pdf#page=51) | [51](Modulo_06_notes_en.pdf#page=51) | [25](AMM_06_Practice.pdf#page=15) | [25](AMM_06_Solutions.pdf#page=15) |
| [N6.26](../../index.html#lezione/N6.26) | A conserved total | Core | [53–54](Modulo_06_en.pdf#page=53) | [53](Modulo_06_notes_en.pdf#page=53) | [26](AMM_06_Practice.pdf#page=15) | [26](AMM_06_Solutions.pdf#page=15) |
| [N6.27](../../index.html#lezione/N6.27) | Different volumes | Worked example | [55–56](Modulo_06_en.pdf#page=55) | [55](Modulo_06_notes_en.pdf#page=55) | [27](AMM_06_Practice.pdf#page=16) | [27](AMM_06_Solutions.pdf#page=16) |
| [N6.28](../../index.html#lezione/N6.28) | The disc in the complex plane | Extension | [57–58](Modulo_06_en.pdf#page=57) | [57](Modulo_06_notes_en.pdf#page=57) | [28](AMM_06_Practice.pdf#page=16) | [28](AMM_06_Solutions.pdf#page=16) |
| [N6.29](../../index.html#lezione/N6.29) | Energy of a free spring | Worked example | [59–60](Modulo_06_en.pdf#page=59) | [59](Modulo_06_notes_en.pdf#page=59) | [29](AMM_06_Practice.pdf#page=17) | [29](AMM_06_Solutions.pdf#page=17) |
| [N6.30](../../index.html#lezione/N6.30) | Symplectic Euler | Extension | [61–62](Modulo_06_en.pdf#page=61) | [61](Modulo_06_notes_en.pdf#page=61) | [30](AMM_06_Practice.pdf#page=17) | [30](AMM_06_Solutions.pdf#page=17) |
| [N6.31](../../index.html#lezione/N6.31) | Delayed feedback | Extension | [63–65](Modulo_06_en.pdf#page=63) | [63](Modulo_06_notes_en.pdf#page=63) | [31](AMM_06_Practice.pdf#page=18) | [31](AMM_06_Solutions.pdf#page=18) |
| [N6.32](../../index.html#lezione/N6.32) | A predator and its prey | Extension | [66–67](Modulo_06_en.pdf#page=66) | [66](Modulo_06_notes_en.pdf#page=66) | [32](AMM_06_Practice.pdf#page=18) | [32](AMM_06_Solutions.pdf#page=18) |

## Population error and slope error

| Question | Topic | Role | Slides | Notes | Exercise | Solution |
| --- | --- | --- | --- | --- | --- | --- |
| [N6.33](../../index.html#lezione/N6.33) | A weekly population | Worked example | [68–69](Modulo_06_en.pdf#page=68) | [68](Modulo_06_notes_en.pdf#page=68) | [33](AMM_06_Practice.pdf#page=19) | [33](AMM_06_Solutions.pdf#page=19) |
| [N6.34](../../index.html#lezione/N6.34) | Cancellation at week four | Extension | [70–71](Modulo_06_en.pdf#page=70) | [70](Modulo_06_notes_en.pdf#page=70) | [34](AMM_06_Practice.pdf#page=19) | [34](AMM_06_Solutions.pdf#page=19) |
| [N6.35](../../index.html#lezione/N6.35) | Scaling a census | Worked example | [72–73](Modulo_06_en.pdf#page=72) | [72](Modulo_06_notes_en.pdf#page=72) | [35](AMM_06_Practice.pdf#page=20) | [35](AMM_06_Solutions.pdf#page=20) |
| [N6.36](../../index.html#lezione/N6.36) | Staying below capacity | Core | [74–75](Modulo_06_en.pdf#page=74) | [74](Modulo_06_notes_en.pdf#page=74) | [36](AMM_06_Practice.pdf#page=20) | [36](AMM_06_Solutions.pdf#page=20) |
| [N6.37](../../index.html#lezione/N6.37) | Two kinds of slope error | Core | [76–77](Modulo_06_en.pdf#page=76) | [76](Modulo_06_notes_en.pdf#page=76) | [37](AMM_06_Practice.pdf#page=21) | [37](AMM_06_Solutions.pdf#page=21) |
| [N6.38](../../index.html#lezione/N6.38) | Five matching counts | Worked example | [78–79](Modulo_06_en.pdf#page=78) | [78](Modulo_06_notes_en.pdf#page=78) | [38](AMM_06_Practice.pdf#page=21) | [38](AMM_06_Solutions.pdf#page=21) |
| [N6.39](../../index.html#lezione/N6.39) | Checks at intermediate dates | Extension | [80–81](Modulo_06_en.pdf#page=80) | [80](Modulo_06_notes_en.pdf#page=80) | [39](AMM_06_Practice.pdf#page=22) | [39](AMM_06_Solutions.pdf#page=22) |
| [N6.40](../../index.html#lezione/N6.40) | The initial condition in a loss | Core | [82–83](Modulo_06_en.pdf#page=82) | [82](Modulo_06_notes_en.pdf#page=82) | [40](AMM_06_Practice.pdf#page=22) | [40](AMM_06_Solutions.pdf#page=22) |

## Problem class

| Question | Topic | Role | Slides | Notes | Exercise | Solution |
| --- | --- | --- | --- | --- | --- | --- |
| [E6.03](../../index.html#lezione/E6.03) | A tangent through equilibrium | Problem class | [84](Modulo_06_en.pdf#page=84) | [84](Modulo_06_notes_en.pdf#page=84) | [3](AMM_06_Practice.pdf#page=4) | [3](AMM_06_Solutions.pdf#page=4) |
| [E6.05](../../index.html#lezione/E6.05) | Four annual increments | Problem class | [85](Modulo_06_en.pdf#page=85) | [85](Modulo_06_notes_en.pdf#page=85) | [5](AMM_06_Practice.pdf#page=5) | [5](AMM_06_Solutions.pdf#page=5) |
| [E6.07](../../index.html#lezione/E6.07) | Time in the rate evaluation | Problem class | [86](Modulo_06_en.pdf#page=86) | [86](Modulo_06_notes_en.pdf#page=86) | [7](AMM_06_Practice.pdf#page=6) | [7](AMM_06_Solutions.pdf#page=6) |
| [E6.08](../../index.html#lezione/E6.08) | The common grid | Problem class | [87](Modulo_06_en.pdf#page=87) | [87](Modulo_06_notes_en.pdf#page=87) | [8](AMM_06_Practice.pdf#page=6) | [8](AMM_06_Solutions.pdf#page=6) |
| [E6.11](../../index.html#lezione/E6.11) | A cycle and a negative estimate | Problem class | [88](Modulo_06_en.pdf#page=88) | [88](Modulo_06_notes_en.pdf#page=88) | [11](AMM_06_Practice.pdf#page=8) | [11](AMM_06_Solutions.pdf#page=8) |
| [E6.12](../../index.html#lezione/E6.12) | Choosing a time step | Problem class | [89](Modulo_06_en.pdf#page=89) | [89](Modulo_06_notes_en.pdf#page=89) | [12](AMM_06_Practice.pdf#page=8) | [12](AMM_06_Solutions.pdf#page=8) |
| [E6.16](../../index.html#lezione/E6.16) | A four-year backward step | Problem class | [90](Modulo_06_en.pdf#page=90) | [90](Modulo_06_notes_en.pdf#page=90) | [16](AMM_06_Practice.pdf#page=10) | [16](AMM_06_Solutions.pdf#page=10) |
| [E6.18](../../index.html#lezione/E6.18) | The second annual error | Problem class | [91](Modulo_06_en.pdf#page=91) | [91](Modulo_06_notes_en.pdf#page=91) | [18](AMM_06_Practice.pdf#page=11) | [18](AMM_06_Solutions.pdf#page=11) |
| [E6.20](../../index.html#lezione/E6.20) | Order estimated from three grids | Problem class | [92](Modulo_06_en.pdf#page=92) | [92](Modulo_06_notes_en.pdf#page=92) | [20](AMM_06_Practice.pdf#page=12) | [20](AMM_06_Solutions.pdf#page=12) |
| [E6.22](../../index.html#lezione/E6.22) | The two slopes in Heun’s method | Problem class | [93](Modulo_06_en.pdf#page=93) | [93](Modulo_06_notes_en.pdf#page=93) | [22](AMM_06_Practice.pdf#page=13) | [22](AMM_06_Solutions.pdf#page=13) |
| [E6.25](../../index.html#lezione/E6.25) | Order of the tank updates | Problem class | [94](Modulo_06_en.pdf#page=94) | [94](Modulo_06_notes_en.pdf#page=94) | [25](AMM_06_Practice.pdf#page=15) | [25](AMM_06_Solutions.pdf#page=15) |
| [E6.28](../../index.html#lezione/E6.28) | A complex exponent | Problem class | [95](Modulo_06_en.pdf#page=95) | [95](Modulo_06_notes_en.pdf#page=95) | [28](AMM_06_Practice.pdf#page=16) | [28](AMM_06_Solutions.pdf#page=16) |
| [E6.29](../../index.html#lezione/E6.29) | Artificial spring energy | Problem class | [96](Modulo_06_en.pdf#page=96) | [96](Modulo_06_notes_en.pdf#page=96) | [29](AMM_06_Practice.pdf#page=17) | [29](AMM_06_Solutions.pdf#page=17) |
| [E6.31](../../index.html#lezione/E6.31) | A biological delay | Problem class | [97](Modulo_06_en.pdf#page=97) | [97](Modulo_06_notes_en.pdf#page=97) | [31](AMM_06_Practice.pdf#page=18) | [31](AMM_06_Solutions.pdf#page=18) |
| [E6.34](../../index.html#lezione/E6.34) | Order at the fourth week | Problem class | [98](Modulo_06_en.pdf#page=98) | [98](Modulo_06_notes_en.pdf#page=98) | [34](AMM_06_Practice.pdf#page=19) | [34](AMM_06_Solutions.pdf#page=19) |
| [E6.38](../../index.html#lezione/E6.38) | Five correct measurements | Problem class | [99](Modulo_06_en.pdf#page=99) | [99](Modulo_06_notes_en.pdf#page=99) | [38](AMM_06_Practice.pdf#page=21) | [38](AMM_06_Solutions.pdf#page=21) |

[Detailed indexes](Modulo_06_en.pdf#page=100) · [Reading and sources](Modulo_06_en.pdf#page=106)
