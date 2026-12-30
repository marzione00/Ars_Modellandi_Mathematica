# Complex numbers laboratory

Run `python3 Laboratorio/complex_numbers.py` from the Module 01 directory. The script uses the Python standard library and prints a [sample run](results.txt). The [interactive version](../index.html#laboratory) displays the iterates of the quadratic map without installing Python.

| Experiment | Predict first | Check |
| --- | --- | --- |
| Quarter turn | Where does 1 − 2i go under multiplication by i? | Divide 2 + i by 1 − 2i. |
| Exercise 61 | How many roots have positive real part? | Compare all cubes with −8 and sum the three roots. |
| Exercises 62–63 | Which parameter returns to zero after two steps? | Compare −1, 1 and −2 from zero. Record the first strict crossing. |
| Slide 63 | What can we claim after 14 steps at 0.3 + 0.6i? | Repeat with 15 steps. |
| General starting point | What happens from 3 when c = −6? | Compute one step by hand and use the larger escape radius. |
| Exercise 64 | Predict the output for relative phase π. | Add the two amplitudes and then square the modulus. |

The file can also be imported from the Module 01 directory.

```python
from Laboratorio.complex_numbers import roots, orbit, phase_outputs
from math import pi
print(roots(-8, 3))
print(orbit(-1, n=5))
print(orbit(0.3+0.6j, n=15))
print(phase_outputs(pi/2))
```

The orbit starts at index zero. A missing escape index means the calculation used its budget without proving escape. It does not imply membership of the filled set. The floating-point cube residual depends slightly on the platform. For exact arithmetic use the factorisation on slide 93.

## Reading the numerical tests

The root list starts with the principal argument in (−π, π]. The point −1 gives i before −i even when the input stores a negative imaginary zero. The difference matters if you compare roots by index.

The orbit function returns the start as entry 0. For a general start the test uses max(2, |c|). For the critical orbit starting at zero, a parameter with |c| > 2 already gives escape at step 1. A floating-point result close to the threshold needs a separate precision check.

In the Newton experiment, the program stops when the residual is small. The basin drawings on slides 72–73 instead test distance to a known root. A small residual alone does not bound the distance without information about the function. For example, at a double root the residual can be the square of the error.

The two entries from `phase_outputs` refer to outputs 0 and 1 in that order. The population calculation in Module 10 uses the second entry.
