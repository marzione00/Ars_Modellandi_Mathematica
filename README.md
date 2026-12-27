# Ars Modellandi Mathematica

**Advanced Calculus and Stochastic Processes · UNICATT**

Based on lectures by Marzio De Corato. All teaching material is in English.

[Module 01](Slide/Modulo_01/README.md) · [Module 02](Slide/Modulo_02/README.md) · [Module 03](Slide/Modulo_03/README.md) · [Module 04](Slide/Modulo_04/README.md) · [Module 05](Slide/Modulo_05/README.md) · [Numerical lab](Laboratorio/README.md) · [LaTeX sources](Sorgenti/README.md)

## Open the interactive course

1. [Download the course ZIP](https://github.com/marzione00/Ars_Modellandi_Mathematica/archive/refs/heads/main.zip) and extract it.
2. Open **index.html** in a browser. GitHub displays the HTML source when you browse the file in the repository.
3. Choose a module and a topic. Each topic links to the lecture and teaching notes and includes a question with a worked solution.

Press **/** or **Ctrl + K** to search all five lectures. Enter a page such as `60` or restrict it to a module with `2:60`. Bookmark a lesson to resume it in the same browser.

## Course programme

| Module | Study guide | Lecture | Teaching notes | Topics |
| --- | --- | --- | --- | ---: |
| 01 | [Complex numbers](Slide/Modulo_01/README.md) | [85 slides](Slide/Modulo_01/Modulo_01_en.pdf) | [85 pages](Slide/Modulo_01/Modulo_01_notes_en.pdf) | 39 |
| 02 | [Ordinary differential equations](Slide/Modulo_02/README.md) | [78 slides](Slide/Modulo_02/Modulo_02_en.pdf) | [78 pages](Slide/Modulo_02/Modulo_02_notes_en.pdf) | 39 |
| 03 | [Linear differential equations](Slide/Modulo_03/README.md) | [108 slides](Slide/Modulo_03/Modulo_03_en.pdf) | [108 pages](Slide/Modulo_03/Modulo_03_notes_en.pdf) | 48 |
| 04 | [Bernoulli, Riccati and homogeneous equations](Slide/Modulo_04/README.md) | [78 slides](Slide/Modulo_04/Modulo_04_en.pdf) | [78 pages](Slide/Modulo_04/Modulo_04_notes_en.pdf) | 41 |
| 05 | [Linear systems and population dynamics](Slide/Modulo_05/README.md) | [104 slides](Slide/Modulo_05/Modulo_05_en.pdf) | [104 pages](Slide/Modulo_05/Modulo_05_notes_en.pdf) | 48 |

### Complex numbers

The two roots of a quadratic introduce arithmetic and geometry in the complex plane. The course then studies oscillations, the geometry of complex maps, Julia sets and fractals. Newton iteration brings us back to the original roots. [Run the six Python examples](Laboratorio/complex_numbers.py).

### Ordinary differential equations

A cooling experiment introduces rates and initial data. The module develops direction fields, existence and uniqueness, separation of variables, equilibrium and bifurcations. The [Essex table](Laboratorio/essex.csv) provides 21 years of observations for a comparison with Verhulst’s formula. [Run the seven Python examples](Laboratorio/ode.py).

### Linear differential equations

Twelve population studies connect the integrating factor, characteristic roots and forcing. The [Italian balance](Laboratorio/italy_2024.csv) opens a question about migration. The [Essex comparison](Slide/Modulo_03/Modulo_03_en.pdf#page=99) tests two fitted curves against eighteen intermediate observations. Nine worked equations and four economic models cover the other applications. [Run the lab](Laboratorio/linear.py).

### Bernoulli, Riccati and homogeneous equations

Two lakes have the same carrying capacity and the same fishing quota. One fish population recovers and the other disappears. [Find the threshold](Slide/Modulo_04/Modulo_04_en.pdf#page=47) and [compare the two fishing rules](Slide/Modulo_04/Modulo_04_en.pdf#page=71). Fifteen worked equations cover changes of variable, lost solutions and intervals of validity. [Run the lab](Laboratorio/substitutions.py).

### Linear systems and population dynamics

A channel connects the two lakes. The smaller stock rises while the total falls. [Follow both stocks](Slide/Modulo_05/Modulo_05_en.pdf#page=97) and compare the result with a linear approximation. The module also covers [phase portraits](Slide/Modulo_05/Modulo_05_en.pdf#page=35), [three connected habitats](Slide/Modulo_05/Modulo_05_en.pdf#page=73) and [the threshold for reproduction](Slide/Modulo_05/Modulo_05_en.pdf#page=78). [Run the lab](Laboratorio/systems.py).

## Readings

- Edwards, Penney and Calvis, *Differential Equations and Boundary Value Problems*, 5th ed., Chapters 1–6. See the [section guide for linear systems](Slide/Modulo_05/Modulo_05_en.pdf#page=103).
- Sornette, *Critical Phenomena in Natural Sciences*, 2nd ed., Chapter 10, pp. 256–259.
- Lyubich, [Six Lectures on Real and Complex Dynamics](https://www.math.stonybrook.edu/~mlyubich/Archive/Selected/lectures.pdf), Lecture 1.

The [historical reading guide](Slide/Modulo_02/Modulo_02_en.pdf#page=76) covers Newton and Leibniz through Peano and Picard. The teaching notes link each example to its sources.

## Course files

[Slides and graphic conventions](Slide/README.md) · [Build instructions](Sorgenti/README.md) · [Original lectures](archivio/README.md) · [Site guide](sito/README.md) · [Source archive](Sorgenti.zip) · [Course checks](strumenti/controlla.py)

## Credits and licences

The Beamer layout and visual conventions follow *Ars Computandi Quantica*, by Marzio De Corato and Danilo Bruschi. Course slides and notes carry the [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en) notice. The [template licence](LICENSE-QuantumComputing_CORSO.txt) and [font licences](Sorgenti/comune/fonts/) accompany the sources. Third-party works retain their original terms.
