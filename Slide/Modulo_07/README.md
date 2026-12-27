# Module 07 · Graphs, random walks and Markov chains

[Course](../../README.md) · [Study online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#modulo/7) · [Slides](Modulo_07_en.pdf) · [Teaching notes](Modulo_07_notes_en.pdf) · [Beamer source](../../Sorgenti/Modulo_07_en.tex) · [TikZ](../../Sorgenti/comune/reti.tex)

A receiver at D records the first arrival of a fish released at C. Repairs will close either A–B or A–D for a day. Both plans leave a route of two crossings. Which plan gives the fish a better chance of reaching D in twelve hours?

Sketch a route on [the map](Modulo_07_en.pdf#page=2). Write down the number of crossings and the time spent in each lake. Compare your two predictions with [the first-passage calculation](Modulo_07_en.pdf#page=79). Then [change the movement rate](Modulo_07_en.pdf#page=102) and decide whether the recommendation still holds.

The [contents](Modulo_07_en.pdf#page=4) lead to six parts. Each topic has a pair of slides, two pages of teaching notes and a question with a worked solution. Page numbers agree in both PDFs.

## Four experiments

| Study page | Investigation | Slides |
| --- | --- | --- |
| [Closing a channel](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.41) | Set a twelve-hour deadline. Compare a fixed movement rate per fish with a fixed rate per open channel. | [79–84](Modulo_07_en.pdf#page=79) |
| [Capital at risk](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.32) | Start with four units. What happens to the risk of ruin and the duration when the game becomes biased? | [65–68](Modulo_07_en.pdf#page=65) |
| [Growth and extinction](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.45) | Hold the founders fixed. Compare extinction by year six with eventual extinction, then make the rates equal. | [87–92](Modulo_07_en.pdf#page=87) |
| [PageRank](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.53) | Add a link from C to D. Vary the damping factor and compare the iterates with their limit. | [105–114](Modulo_07_en.pdf#page=105) |

## From population balances to probability

[Module 05](../Modulo_05/README.md) describes transfers between compartments. Here the state can be the location of one animal. The generator acts on row distributions from the right. To use the column convention of Module 05, transpose the generator.

[Module 06](../Modulo_06/README.md) predicts the mean number of adults after two release schedules. [Pages 121–126](Modulo_07_en.pdf#page=121) compare independent cohorts of 600 fish. The gradual schedule uses independent release dates uniform over the first two years. A fish that matures and dies before the census contributes to the number ever mature and contributes zero to the adult count at the census.

## Part I · Graphs and network structure

[Topic index](Modulo_07_en.pdf#page=127)

| Study page | Topic | Slides | Notes |
| --- | --- | --- | --- |
| [M7.01](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.01) | Five channels | [2–3](Modulo_07_en.pdf#page=2) | [2–3](Modulo_07_notes_en.pdf#page=2) |
| [M7.02](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.02) | Vertices and edges | [5–6](Modulo_07_en.pdf#page=5) | [5–6](Modulo_07_notes_en.pdf#page=5) |
| [M7.03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.03) | Recording a network | [7–8](Modulo_07_en.pdf#page=7) | [7–8](Modulo_07_notes_en.pdf#page=7) |
| [M7.04](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.04) | Degrees and counts | [9–10](Modulo_07_en.pdf#page=9) | [9–10](Modulo_07_notes_en.pdf#page=9) |
| [M7.05](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.05) | Walks and distances | [11–12](Modulo_07_en.pdf#page=11) | [11–12](Modulo_07_notes_en.pdf#page=11) |
| [M7.06](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.06) | Searching by layers | [13–14](Modulo_07_en.pdf#page=13) | [13–14](Modulo_07_notes_en.pdf#page=13) |
| [M7.07](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.07) | Connectivity and trees | [15–16](Modulo_07_en.pdf#page=15) | [15–16](Modulo_07_notes_en.pdf#page=15) |
| [M7.08](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.08) | Flows and conservation | [17–18](Modulo_07_en.pdf#page=17) | [17–18](Modulo_07_notes_en.pdf#page=17) |
| [M7.09](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.09) | Random graphs | [19–20](Modulo_07_en.pdf#page=19) | [19–20](Modulo_07_notes_en.pdf#page=19) |
| [M7.10](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.10) | Choosing a network model | [21–22](Modulo_07_en.pdf#page=21) | [21–22](Modulo_07_notes_en.pdf#page=21) |
| [M7.11](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.11) | Comparing networks | [23–24](Modulo_07_en.pdf#page=23) | [23–24](Modulo_07_notes_en.pdf#page=23) |

## Part II · Probability and random walks

[Topic index](Modulo_07_en.pdf#page=128)

| Study page | Topic | Slides | Notes |
| --- | --- | --- | --- |
| [M7.12](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.12) | Experiments and outcomes | [25–26](Modulo_07_en.pdf#page=25) | [25–26](Modulo_07_notes_en.pdf#page=25) |
| [M7.13](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.13) | Conditional probability | [27–28](Modulo_07_en.pdf#page=27) | [27–28](Modulo_07_notes_en.pdf#page=27) |
| [M7.14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.14) | Independence | [29–30](Modulo_07_en.pdf#page=29) | [29–30](Modulo_07_notes_en.pdf#page=29) |
| [M7.15](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.15) | Random variables | [31–32](Modulo_07_en.pdf#page=31) | [31–32](Modulo_07_notes_en.pdf#page=31) |
| [M7.16](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.16) | Mean and variance | [33–34](Modulo_07_en.pdf#page=33) | [33–34](Modulo_07_notes_en.pdf#page=33) |
| [M7.17](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.17) | Counting successes | [35–36](Modulo_07_en.pdf#page=35) | [35–36](Modulo_07_notes_en.pdf#page=35) |
| [M7.18](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.18) | Waiting for an event | [37–38](Modulo_07_en.pdf#page=37) | [37–38](Modulo_07_notes_en.pdf#page=37) |
| [M7.19](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.19) | Continuous waiting times | [39–40](Modulo_07_en.pdf#page=39) | [39–40](Modulo_07_notes_en.pdf#page=39) |
| [M7.20](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.20) | Memory and competing clocks | [41–42](Modulo_07_en.pdf#page=41) | [41–42](Modulo_07_notes_en.pdf#page=41) |
| [M7.21](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.21) | Paths and ensembles | [43–44](Modulo_07_en.pdf#page=43) | [43–44](Modulo_07_notes_en.pdf#page=43) |
| [M7.22](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.22) | Choosing an observation rule | [45–46](Modulo_07_en.pdf#page=45) | [45–46](Modulo_07_notes_en.pdf#page=45) |

## Part III · Discrete-time Markov chains

[Topic index](Modulo_07_en.pdf#page=129)

| Study page | Topic | Slides | Notes |
| --- | --- | --- | --- |
| [M7.23](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.23) | The Markov property | [47–48](Modulo_07_en.pdf#page=47) | [47–48](Modulo_07_notes_en.pdf#page=47) |
| [M7.24](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.24) | The transition matrix | [49–50](Modulo_07_en.pdf#page=49) | [49–50](Modulo_07_notes_en.pdf#page=49) |
| [M7.25](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.25) | Several steps | [51–52](Modulo_07_en.pdf#page=51) | [51–52](Modulo_07_notes_en.pdf#page=51) |
| [M7.26](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.26) | Communication and return | [53–54](Modulo_07_en.pdf#page=53) | [53–54](Modulo_07_notes_en.pdf#page=53) |
| [M7.27](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.27) | Stationary distributions | [55–56](Modulo_07_en.pdf#page=55) | [55–56](Modulo_07_notes_en.pdf#page=55) |
| [M7.28](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.28) | Walking on a graph | [57–58](Modulo_07_en.pdf#page=57) | [57–58](Modulo_07_notes_en.pdf#page=57) |
| [M7.29](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.29) | Periodicity | [59–60](Modulo_07_en.pdf#page=59) | [59–60](Modulo_07_notes_en.pdf#page=59) |
| [M7.30](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.30) | First arrival | [61–62](Modulo_07_en.pdf#page=61) | [61–62](Modulo_07_notes_en.pdf#page=61) |
| [M7.31](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.31) | Expected visits | [63–64](Modulo_07_en.pdf#page=63) | [63–64](Modulo_07_notes_en.pdf#page=63) |
| [M7.32](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.32) | Gambler’s ruin | [65–66](Modulo_07_en.pdf#page=65) | [65–66](Modulo_07_notes_en.pdf#page=65) |
| [M7.33](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.33) | Bias and duration | [67–68](Modulo_07_en.pdf#page=67) | [67–68](Modulo_07_notes_en.pdf#page=67) |
| [M7.34](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.34) | Inference from a path | [69–70](Modulo_07_en.pdf#page=69) | [69–70](Modulo_07_notes_en.pdf#page=69) |
| [M7.35](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.35) | Testing the model | [71–72](Modulo_07_en.pdf#page=71) | [71–72](Modulo_07_notes_en.pdf#page=71) |

## Part IV · Continuous-time Markov chains

[Topic index](Modulo_07_en.pdf#page=130)

| Study page | Topic | Slides | Notes |
| --- | --- | --- | --- |
| [M7.36](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.36) | Rates and the generator | [73–74](Modulo_07_en.pdf#page=73) | [73–74](Modulo_07_notes_en.pdf#page=73) |
| [M7.37](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.37) | Forward equations | [75–76](Modulo_07_en.pdf#page=75) | [75–76](Modulo_07_notes_en.pdf#page=75) |
| [M7.38](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.38) | Counting jumps in continuous time | [77–78](Modulo_07_en.pdf#page=77) | [77–78](Modulo_07_notes_en.pdf#page=77) |
| [M7.39](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.39) | Hours to the first arrival | [79–80](Modulo_07_en.pdf#page=79) | [79–80](Modulo_07_notes_en.pdf#page=79) |
| [M7.40](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.40) | Maintenance decisions | [81–82](Modulo_07_en.pdf#page=81) | [81–82](Modulo_07_notes_en.pdf#page=81) |
| [M7.41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.41) | A deadline for repairs | [83–84](Modulo_07_en.pdf#page=83) | [83–84](Modulo_07_notes_en.pdf#page=83) |
| [M7.42](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.42) | Laplace transforms of arrival times | [85–86](Modulo_07_en.pdf#page=85) | [85–86](Modulo_07_notes_en.pdf#page=85) |
| [M7.43](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.43) | Birth and death events | [87–88](Modulo_07_en.pdf#page=87) | [87–88](Modulo_07_notes_en.pdf#page=87) |
| [M7.44](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.44) | Extinction despite growth | [89–90](Modulo_07_en.pdf#page=89) | [89–90](Modulo_07_notes_en.pdf#page=89) |
| [M7.45](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.45) | Extinction by a given date | [91–92](Modulo_07_en.pdf#page=91) | [91–92](Modulo_07_notes_en.pdf#page=91) |
| [M7.46](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.46) | A finite queue | [93–94](Modulo_07_en.pdf#page=93) | [93–94](Modulo_07_notes_en.pdf#page=93) |
| [M7.47](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.47) | Colonisation | [95–96](Modulo_07_en.pdf#page=95) | [95–96](Modulo_07_notes_en.pdf#page=95) |

## Part V · Spectral methods and PageRank

[Topic index](Modulo_07_en.pdf#page=131)

| Study page | Topic | Slides | Notes |
| --- | --- | --- | --- |
| [M7.48](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.48) | Laplacian modes | [97–98](Modulo_07_en.pdf#page=97) | [97–98](Modulo_07_notes_en.pdf#page=97) |
| [M7.49](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.49) | Diffusion on a graph | [99–100](Modulo_07_en.pdf#page=99) | [99–100](Modulo_07_notes_en.pdf#page=99) |
| [M7.50](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.50) | What does a centrality measure count? | [101–102](Modulo_07_en.pdf#page=101) | [101–102](Modulo_07_notes_en.pdf#page=101) |
| [M7.51](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.51) | Counting walks | [103–104](Modulo_07_en.pdf#page=103) | [103–104](Modulo_07_notes_en.pdf#page=103) |
| [M7.52](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.52) | A directed web | [105–106](Modulo_07_en.pdf#page=105) | [105–106](Modulo_07_notes_en.pdf#page=105) |
| [M7.53](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.53) | PageRank with restarts | [107–108](Modulo_07_en.pdf#page=107) | [107–108](Modulo_07_notes_en.pdf#page=107) |
| [M7.54](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.54) | Convergence of PageRank | [109–110](Modulo_07_en.pdf#page=109) | [109–110](Modulo_07_notes_en.pdf#page=109) |
| [M7.55](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.55) | Restart and the resolvent | [111–112](Modulo_07_en.pdf#page=111) | [111–112](Modulo_07_notes_en.pdf#page=111) |
| [M7.56](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.56) | Personalising the walk | [113–114](Modulo_07_en.pdf#page=113) | [113–114](Modulo_07_notes_en.pdf#page=113) |

## Part VI · Applications and model validation

[Topic index](Modulo_07_en.pdf#page=132)

| Study page | Topic | Slides | Notes |
| --- | --- | --- | --- |
| [M7.57](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.57) | Ratings and absorption | [115–116](Modulo_07_en.pdf#page=115) | [115–116](Modulo_07_notes_en.pdf#page=115) |
| [M7.58](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.58) | Regimes and rewards | [117–118](Modulo_07_en.pdf#page=117) | [117–118](Modulo_07_notes_en.pdf#page=117) |
| [M7.59](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.59) | Cohorts and validation | [119–120](Modulo_07_en.pdf#page=119) | [119–120](Modulo_07_notes_en.pdf#page=119) |
| [M7.60](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.60) | One juvenile, three states | [121–122](Modulo_07_en.pdf#page=121) | [121–122](Modulo_07_notes_en.pdf#page=121) |
| [M7.61](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.61) | Uncertainty in a census | [123–124](Modulo_07_en.pdf#page=123) | [123–124](Modulo_07_notes_en.pdf#page=123) |
| [M7.62](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.62) | Two decisions under uncertainty | [125–126](Modulo_07_en.pdf#page=125) | [125–126](Modulo_07_notes_en.pdf#page=125) |

## Readings and computations

The [reading guide](Modulo_07_en.pdf#page=133) covers networks, probability and computation. [Pages 135–136](Modulo_07_en.pdf#page=135) map the [original handout](../../archivio/README.md) to this edition. The four-lake calculations use illustrative rates.

The [laboratory guide](../../Laboratorio/README.md) matches the nineteen original examples to the companion programs. Save [channels.csv](../../Laboratorio/channels.csv) with [markov.R](../../Laboratorio/markov.R) and [markov.py](../../Laboratorio/markov.py). Run the programs from the repository root.

```sh
python3 Laboratorio/markov.py
Rscript Laboratorio/markov.R
```

[Module 06 · Laplace transforms and differential equations](../Modulo_06/README.md) · [All modules](../README.md) · [Laboratory](../../Laboratorio/README.md)
