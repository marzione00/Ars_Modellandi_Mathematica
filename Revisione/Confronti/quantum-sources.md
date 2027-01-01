# Locating the one-qubit examples

[Checks between modules](README.md) · [Study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/09/index.html)

Use the English PDFs of Marzio De Corato and Danilo Bruschi, *Ars Computandi Quantica · Lectiones* (ACQ). The page numbers below refer to [ACQ 02](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/blob/84cb73c4a2787d61fad389d5b9d7a6a071821694/Slide/Modulo_02/Modulo_02_en.pdf) and [ACQ 03](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/blob/84cb73c4a2787d61fad389d5b9d7a6a071821694/Slide/Modulo_03/Modulo_03_en.pdf) at the same revision. The two files have 514 and 177 pages. Their printed page numbers agree with the PDF positions at the entries checked below. Lecture 14 of the differential equations course has its own numbering.

## From the earlier derivations to the classroom experiments

| AMM Module 09 | ACQ module and pages | What can be checked there |
| --- | --- | --- |
| [3–18](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=3) | 02 pp. 319–324, 396–397 | Normalise a column, remove a common phase and compute probabilities from squared moduli. A relative sign can survive normalisation. |
| [19–24](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=19) | 02 pp. 410–411 and 416–419 | Project onto the observed eigenspace and renormalise. The example with an intervening measurement uses three successive settings, $Z,X,Z$. The AMM experiment also compares a new preparation with an immediate repeat. |
| [25–32](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=25) | 02 pp. 242–244, 251–252 | Independence permits multiplication of probabilities for distinct trials. The 100 immediate readings in AMM share a single random bit. The numerical record on pp. 29–30 comes from [the AMM simulator](../../Corso/09/Laboratorio/qubit.py). |
| [35–50](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=35) | 02 pp. 356, 362–363 and 03 pp. 3, 26, 28–29, 32–35 | Read a wire in time order. An $X$ followed by $H$ acts by the matrix $HX$. Reverse the order when undoing the gates. ACQ 03 p. 35 proves $HZH=X$. |
| [51–67](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=51) | 03 pp. 36, 38–40, 42–44 | The phase on the lower amplitude changes the two output probabilities with opposite signs. ACQ 03 p. 43 gives both probabilities together. |
| [68–72](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=68) | 02 pp. 324–326, 429 | Page 326 gives the coordinates directly from the amplitudes. Page 429 identifies the three coordinates with the mean results of the Pauli measurements. The sign of the second coordinate depends on which amplitude is conjugated. |
| [73–75](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=73) | 02 pp. 462–464 | Average the predictions of preparations drawn at random. A physical vector lies within the unit ball. Finite samples can give an estimate outside it. |

The broad references to ACQ 02 pp. 331–344 and 369–388 cover inner products, overlaps and rotations. To check the sign in the reconstruction, start at p. 326. To check a mixture, use pp. 462–464. The preparations in the two examples differ. ACQ 02 p. 463 mixes zero with plus. AMM Exercise 35 mixes zero with one. With weights $3/4,1/4$ their squared lengths are $5/8$ and $1/4$ respectively.

## Three short checks

1. **Recover the sign.** For $(\alpha,\beta)=(3/5,4i/5)$, the product $2\bar\alpha\beta=24i/25$. Multiplying the lower entry by $-i$ and applying $H$ gives a probability of one of $1/50$. The contrast $1-2/50=24/25$ has the required positive sign. Using $+i$ gives $49/50$ and the opposite contrast.
2. **Follow one output.** [AMM 01 p. 105](../../Corso/01/Slide/Modulo_01/Modulo_01_en.pdf#page=105) takes the sum for output zero. [AMM 09 p. 65](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=65) takes the difference for output one. [AMM 10 p. 19](../../Corso/10/Slide/Modulo_10/Modulo_10_en.pdf#page=19) uses a final rotation whose lower row takes the sum. At phase $\pi/3$ the three answers are $3/4,1/4,3/4$. The [phase comparison](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#interference) also allows an intermediate measurement.
3. **Convert the probability to a stock.** [AMM 09 pp. 78–83](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=78) uses 600 fish and years. At $p=1/4$ the stock is 150 fish and the slope under $p'=p(1-p)$ is $112.5$ fish per year. [AMM 10 p. 7](../../Corso/10/Slide/Modulo_10/Modulo_10_en.pdf#page=7) switches to a capacity of 100 individuals, an initial fraction of $1/5$ and a weekly rate of $\ln 2$. The gate algebra is common to both examples. The units and coefficients change.

## Keeping the same gates on both branches

After an intermediate measurement on the plus state, the two basis states have equal weights. A final Hadamard gives a probability of one of $1/2$ on each branch. The [laboratory](../../Corso/09/Laboratorio/qubit.py) accepts a gate sequence as a string, a tuple or an iterator. Previously the first branch could exhaust an iterator. The second branch would then keep ket one, raising the combined prediction to $3/4$. The function now stores the sequence before computing either branch. Its checks include a final Hadamard and the sequence $HZH$.

## A larger sample can give a larger error

Set the [Module 09 simulator](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/09/index.html#sampling) to $p=1/4$ and seed 47. The longer record includes all 400 original trials.

| Preparations | Ones | Observed fraction | Absolute error | Standard deviation of the fraction |
| ---: | ---: | ---: | ---: | ---: |
| 400 | 98 | 0.24500 | 0.00500 | 0.021651 |
| 1,600 | 382 | 0.23875 | 0.01125 | 0.010825 |

The standard deviation halves and the realised error more than doubles. The next 1,200 trials contribute 284 ones. The longer record therefore has a smaller fraction of ones even though the target probability is unchanged.

At a stock of $k$ fish, $M$ independent preparations give a sampling variance of $k(600-k)/M$ in squared fish. To achieve a standard deviation of at most five fish, choose the smallest positive integer $M$ satisfying $25M\ge k(600-k)$. This requires 2,700 preparations at $k=150$ and 3,600 at $k=300$. In [Module 10](../../Corso/10/Slide/Modulo_10/Modulo_10_en.pdf#page=80), each of the 181 settings in a direct residual calculation receives its own budget. This is a hypothetical sampling cost. The archived training runs use calculated expectations.

The [browser comparison](check_transitions.py) checks all 2,020 combinations of seed, probability and sample size in Module 09. It compares 3,005 stock and sample size settings with the integer bound and 505 Module 10 settings with the shot budget. All 202 settings common to the two readouts give the same displayed standard deviation.

## Checking the page addresses

Download the two English PDFs linked above, keep their original names and run the [page check](check_quantum_sources.py) with Python and PyMuPDF from the repository root.

```sh
python3 Revisione/Confronti/check_quantum_sources.py Modulo_02_en.pdf Modulo_03_en.pdf
```

The check compares each page cited by an ACQ label in the lecture source with the clickable destination in its compiled note. It verifies both file digests, the page counts and the printed page labels. The additional passages in the table are included in the label check. The comparison uses the pinned edition. Live URLs may serve a newer file if ACQ is revised.
