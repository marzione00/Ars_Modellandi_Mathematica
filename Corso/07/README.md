# Ars Modellandi Mathematica · Module 07

## Physics-informed neural networks

Five annual counts agree with two proposed curves. Halfway through the first year their expectations differ by 19.2 fish. A growth equation gives another way to test each proposal.

Open the [study page](index.html) or the [numerical laboratory](index.html#laboratory). To study offline, extract the archive first. The four PDFs and the seven browser experiments run locally.

| Material | How to use it |
| --- | --- |
| [Lecture](Slide/Modulo_07/Modulo_07_en.pdf) | 106 slides. Slide 2 opens the six parts. Slides 100–105 provide detailed indexes. |
| [Teaching notes](Slide/Modulo_07/Modulo_07_notes_en.pdf) | Use the same page number as the lecture. The notes give arguments, teaching prompts, checks and sources. |
| [Student sheets](Slide/Modulo_07/AMM_07_Practice.pdf) | 40 problems with workspace and blank grids. Print the sheets separately for class. |
| [Worked solutions](Slide/Modulo_07/AMM_07_Solutions.pdf) | Matching pages with a method, a common error, an independent check and a figure. |
| [Topic directory](Slide/Modulo_07/README.md) | 40 lecture topics and 16 board problems with exercise and page links. |
| [Laboratory](Laboratorio/README.md) | Trace a network by hand, update a bias and inspect fifteen fits. |
| [Source and build guide](Sorgenti/README.md) | Editable Beamer, TikZ and print sources with bundled fonts and checks. |
| [Study page guide](sito/README.md) | Local navigation, SVG export and browser tests. |

## Teaching sequence

| Part | Slides | Calculation | Board exercises |
| --- | --- | --- | --- |
| I | [3–18](Slide/Modulo_07/Modulo_07_en.pdf#page=3) | Compare the stocks and tangents of two interpolants. | 3, 5, 7, 8 |
| II | [19–34](Slide/Modulo_07/Modulo_07_en.pdf#page=19) | Raise the first weight to 0.32 at year two. | 11, 12, 16 |
| III | [35–50](Slide/Modulo_07/Modulo_07_en.pdf#page=35) | Find an error of twelve fish between test dates. | 18, 20, 22 |
| IV | [51–67](Slide/Modulo_07/Modulo_07_en.pdf#page=51) | Write the exact solution with one tanh unit. | 25, 28, 29, 31 |
| V | [68–83](Slide/Modulo_07/Modulo_07_en.pdf#page=68) | Compare integrated rates at years one and two. | 34, 38 |
| Problem class | [84–99](Slide/Modulo_07/Modulo_07_en.pdf#page=84) | Vary a parameter and check its units and sign. | Sixteen worked examples |

For a shorter lecture, begin with slides 3–6. On [slide 20](Slide/Modulo_07/Modulo_07_en.pdf#page=20), follow the four calculations, then build the loss on 35–42. Try one update on 55–56. Explain the exact representation on 61 before comparing it with the seasonal problem on 68–75.

For a numerical class, keep the same test dates for all runs. Compare the [hidden error](index.html#alias) with the estimate on slides 49–50. Read the optimiser status before checking the predictions at reserved dates. Change units on 78–79. Finally [score the later counts](index.html#observations) with and without a held-out date on [slide 83](Slide/Modulo_07/Modulo_07_en.pdf#page=83).

For a population seminar, contrast the weekly trajectory in Lecture 12 with the annual lake from Module 06. In the annual example two rates give the same stock at year two and different stocks at year one. Use the observations on slide 83 to introduce Module 08, where a constant rate becomes unknown.

## Reading

The [source map](Sorgenti/README.md#finding-an-earlier-example) locates the course plan, Marzio De Corato’s Lecture 12 and the supplied logistic experiment. The complete course places Lecture 12 on PDF pages 411–433. The weekly fit uses 13 equation checks through week three and an initial count. All fifteen annual fits use the equation and the initial stock. The [later counts](index.html#observations) score a fixed trial curve. The [laboratory protocol](Laboratorio/README.md#weekly-reconstruction) explains the rounding of the weekly coefficients. For the reference model see Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, fifth edition, section 2.1, pp. 76–79. The counts are synthetic.

For feedforward networks see [Goodfellow, Bengio and Courville, chapter 6](https://www.deeplearningbook.org/contents/mlp.html). For differentiation see [Baydin et al.](https://jmlr.org/papers/v18/17-468.html). Compare the [trial functions of Lagaris, Likas and Fotiadis](https://arxiv.org/abs/physics/9705023) with the [2017 preprint](https://arxiv.org/abs/1711.10561) and [2019 paper](https://doi.org/10.1016/j.jcp.2018.10.045) of Raissi, Perdikaris and Karniadakis. For a related logistic problem see [Emmert-Streib et al., section 4.2](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1717117/full). Their example uses a constant rate of 0.5 and capacity 100. The seasonal law and the five starts here are AMM experiments.

The [ACQ layout](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones) is credited to Marzio De Corato and Danilo Bruschi. Course material carries the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) notice. The font licences are included in [the font directory](Sorgenti/comune/fonts).
