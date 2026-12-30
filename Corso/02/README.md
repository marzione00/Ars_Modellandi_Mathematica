# Ars Modellandi Mathematica · Module 02

## Initial values and first-order methods

At the first survey a lake holds 150 fish. The population is growing at 112.5 fish per year. How soon will it reach 450? A count and a tangent constrain both candidate models. A second survey tests how their predictions differ.

For offline study, keep the full repository together and open [index.html](index.html). The course and meeting links use the parent directories. The two experiments run locally. External readings need a connection.

If you have only `Sorgenti.zip`, change to `Corso/02` and follow the [build instructions](Sorgenti/README.md) to create the four PDFs and the web figures.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_02/Modulo_02_en.pdf) | 134 slides. Slide 2 opens the six parts. Slides 128–133 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_02/Modulo_02_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_02/AMM_02_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_02/AMM_02_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_02/README.md) | 54 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | A lake forecast and two reconstructions from the Essex register counts. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |

## Choosing a route

The lecture assumes basic differentiation, integration by substitution, partial fractions, exponentials and logarithms. A student should be able to check a solution by differentiation before deriving a general formula.

| Part | Slides | Teaching question | Exercises for the board |
| --- | --- | --- | --- |
| 02.1 | 3–20 | When does a point determine a trajectory? | 1, 4, 5, 6 |
| 02.2 | 21–54 | Which states did we remove by division? | 9, 11, 14, 16, 35 |
| 02.3 | 55–76 | Which factor turns the left side into a product derivative? | 18, 19, 23 |
| 02.4 | 77–99 | Do the two solutions for the lake agree on their domains? | 27, 28, 37 |
| Data and harvesting | 100–111 | Can a curve pass through all three counts and imply an impossible capacity? | 39, followed by 40 for independent work |
| Problem class | 112–127 | How can we check each calculation independently? | 16 selected solutions |

For a shorter lecture keep slides 3–4, 7–18, 21–26, 43–54, 55–63, 77–84 and 92–96. Give out exercises 1, 6, 9, 18, 35 and 37. End by asking students to design the second survey before showing slide 96.

For a population modelling seminar add the island colony, the marked birds and the meadow on slides 62–67. Compare the crowding laws on slides 97–99. Fit the Essex counts twice on slides 100–105. The fixed catch on slides 106–111 prepares the Riccati equation in Module 03. The numerical method of Euler belongs to Module 06.

## What the data mean

The lake, the second count of 288 ± 5, the animal cohorts and the temperature readings are classroom examples. The Essex table records the historical counts and a separate column of calculations from 1838. The modern fits use only the register column. None of the illustrative rates is a field recommendation.

## Edition and sources

This edition follows the revised course sequence. It draws on Marzio De Corato’s original course and the [AMM lecture series](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones). It combines selected material from the earlier English modules [02](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_02/Modulo_02_en.pdf), [03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_03/Modulo_03_en.pdf), [04](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Slide/Modulo_04/Modulo_04_en.pdf). The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).

The lecture and notes give source references at the point of use. For the growth law see [David Tong, Mathematical Biology, Chapter 1](https://davidtong.org/pdfs/teaching/mathematical-biology/mathbio1.pdf). For the historical table see [P.-F. Verhulst, 1838, English translation](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/verhulst_-_law_of_population.pdf). Pages 6–7 distinguish the parish registers from the values published for the formula. Both classroom reconstructions use the registers alone.

The [teaching plan](../Guide/meetings.js) uses this module in meetings 3 and 4. Worksheet 03 uses a separate reading of 300 ± 16 fish. The example on slide 96 uses 288 ± 5. In both tests the rates are fixed before the new count is observed.
