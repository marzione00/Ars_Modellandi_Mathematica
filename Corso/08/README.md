# Ars Modellandi Mathematica · Module 08

## Forward and inverse problems

A lake begins with 150 fish. With a capacity of 600 and a constant growth rate, can we explain the next three censuses of 282, 432 and 518 fish? Withhold the middle count and ask the class to predict it before fitting all three.

Open the [study page](index.html) or the [numerical laboratory](index.html#laboratory). To study offline, extract the archive first. The four PDFs and the seven browser experiments run locally.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_08/Modulo_08_en.pdf) | 106 slides. Slide 2 opens the six parts. Slides 100–105 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_08/Modulo_08_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_08/AMM_08_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_08/AMM_08_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_08/README.md) | 40 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Estimate a rate by hand and inspect 25 fits with different observations. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Question | Board exercises |
| --- | --- | --- | --- |
| I | [3–18](Slide/Modulo_08/Modulo_08_en.pdf#page=3) | What does one later reading determine if the capacity is known? | 3, 5, 7, 8 |
| II | [19–34](Slide/Modulo_08/Modulo_08_en.pdf#page=19) | Why do three censuses give different rates? | 11, 12, 16 |
| III | [35–50](Slide/Modulo_08/Modulo_08_en.pdf#page=35) | How can we estimate a trajectory and its growth rate together? | 18, 20, 22 |
| IV | [51–67](Slide/Modulo_08/Modulo_08_en.pdf#page=51) | Which observations can test a fitted curve? | 25, 28, 29, 31 |
| V | [68–83](Slide/Modulo_08/Modulo_08_en.pdf#page=68) | Can a population record determine its own carrying capacity? | 34, 38 |
| Problem class | [84–99](Slide/Modulo_08/Modulo_08_en.pdf#page=84) | How can we check each calculation independently? | 16 worked examples |

For a shorter lecture, use [weeks zero and two](index.html#weeks) to derive the rate. Reserve week four to test the forecast. Move to [the three annual censuses](index.html#line), interpolate in log odds with a free intercept, then fix the initial stock at 150. Compare each prediction with [the network prediction](index.html#joint) when that observation is withheld.

For a numerical class, derive the [best rate for a fixed curve](index.html#projection) and test the selected joint fit on dates outside the training grid. [Slide 59](Slide/Modulo_08/Modulo_08_en.pdf#page=59) separates the error in the curve from the error due to the fitted rate.

For a historical seminar, try the [Essex registers](index.html#essex). Starting in 1811, fit three dates five years apart and check the sign of the capacity. Repeat with ten years between dates. Which observations are still available to test the second model?

## Reading

The [source map](Sorgenti/README.md#finding-an-earlier-example) locates the weekly example from Lecture 13 and the earlier material from Modules 02 and 07. The teaching notes give references at the point of use.

For logistic growth see [Verhulst’s 1838 note in translation](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/verhulst_-_law_of_population.pdf) and [OpenStax, Calculus Volume 2, section 4.4](https://openstax.org/books/calculus-volume-2/pages/4-4-the-logistic-equation). For parameter estimation see [Simpson and colleagues on identifiability in population models](https://pubmed.ncbi.nlm.nih.gov/34973274/) and [Raissi, Perdikaris and Karniadakis on forward and inverse problems](https://doi.org/10.1016/j.jcp.2018.10.045).

The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).
