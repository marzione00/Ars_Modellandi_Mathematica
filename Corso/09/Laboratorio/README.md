# Module 09 · A one-qubit laboratory

Open the [browser experiments](../index.html#laboratory) after extracting the archive. They use ideal gates and explicitly simulated detector records. No cloud account, device or external package is needed.

## Reproduce the experiments

From the module directory use standard Python 3.

```sh
python3 Laboratorio/qubit.py
python3 Laboratorio/qubit.py --gates HH
python3 Laboratorio/qubit.py --gates HZH
python3 Laboratorio/qubit.py --gates HSH --shots 400 --seed 19
```

The first command verifies the calculations and prints the [reference results](results.txt). The other commands prepare ket zero, apply the chosen gates from left to right and sample a computational measurement on independently prepared copies. For example, XH applies X first and represents the matrix product HX. Use I for the identity, X for the bit flip, Z for the phase flip, H for Hadamard, S for a quarter turn on the lower amplitude and D for its inverse.

An intermediate measurement acts differently from a gate. The function `after_measurement` weights two conditional predictions by their branch probabilities. For example, applying H, measuring, discarding the result and applying H again gives probability 1/2 for one. The coherent sequences HH and HZH give 0 and 1 respectively on the same initial input.

## Seven investigations

| Experiment | Calculation to try | Exercises |
| --- | --- | --- |
| [State](../index.html#normalise) | Divide the entries 3 and 4i by their common length. Then try the zero column. | 1–8 |
| [Two readings](../index.html#protocol) | For a probability of 1/4 compare the chance of agreement under three protocols. | 9–11 |
| [Samples](../index.html#sampling) | Select seed 19. Count the ones in trials 101–400 by subtraction. | 12–16 |
| [Gate order](../index.html#gates) | Compare XHH and HXH. Try HSDH with both inputs. | 17–24 |
| [Interference](../index.html#phase) | Change the phase from 60° to 300°. Which rows can distinguish the two settings? | 25–32 |
| [Three settings](../index.html#reconstruct) | Compare the fair mixture and the plus state. Use three contrasts to recover the pure column. | 33–36 |
| [Stock](../index.html#stock) | Compare 2,700 and 3,600 preparations at quarter and half capacity. | 37–40 |

In the [three samples](../index.html#three-settings) the counts 0, 47 and 48 out of 100 give the contrasts 1, 0.06 and 0.04. Their squared length is 1.0052. A physical state lies in the closed unit ball. The estimates fluctuate across samples. The exact probabilities in the table above the sliders describe the selected source.

## Numerical checks

For each of five inputs the Python script enumerates all words of lengths zero through four on the six gates. It checks the norm, the contrasts, global phase invariance and several identities. It also checks the continuous interference curve at 361 integer angles, every integer stock from 0 to 600 and the [phase table](phase.csv) in steps of 15 degrees.

For reproducible teaching samples both implementations multiply the previous seed by 16,807 and reduce modulo 2,147,483,647. Divide the new value by the modulus and record one when the quotient is below the target probability. With seed 19 at probability 1/4 the first 20, 100, 400, 1,600 and 10,000 bits contain 6, 29, 108, 417 and 2,470 ones respectively. The samples share prefixes. The probability model assumes independent fresh preparations.

At p = 1/4, `count_variances(.25,100)` returns 1,875 and 18.75. In the first experiment one bit determines every subsequent reading. In the second, each preparation contributes an independent bit. With seed 19, trials 101–400 contain 108 − 29 = 79 ones.

The stock estimate equals 600 times the fraction of ones. Its standard deviation describes the sampling of a simulated readout. A census and a growth model may each have additional errors. For a target standard deviation of three fish at every stock, the largest required sample size is 10,000 at half capacity. A standard deviation gives no guarantee for a particular sample.
