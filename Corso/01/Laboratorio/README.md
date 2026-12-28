# Complex numbers laboratory

Run `python3 Laboratorio/complex_numbers.py` from the archive root. The script uses the Python standard library and prints a [sample run](results.txt). The [interactive version](../index.html#laboratory) displays the iterates of the quadratic map without installing Python.

| Experiment | Predict first | Check |
| --- | --- | --- |
| Quarter turn | Where does 1 − 2i go under multiplication by i? | Divide 2 + i by 1 − 2i. |
| Exercise 61 | How many roots have positive real part? | Compare all cubes with −8 and sum the three roots. |
| Exercises 62–63 | Which parameter returns to zero after two steps? | Compare −1, 1 and −2 from zero. Record the first strict crossing. |
| Slide 63 | What can we claim after 14 steps at 0.3 + 0.6i? | Repeat with 15 steps. |
| General starting point | What happens from 3 when c = −6? | Compute one step by hand and use the larger escape radius. |
| Exercise 64 | Predict the output for relative phase π. | Add the two amplitudes and then square the modulus. |

The file can also be imported from the archive root.

```python
from Laboratorio.complex_numbers import roots, orbit, phase_outputs
from math import pi
print(roots(-8, 3))
print(orbit(-1, n=5))
print(orbit(0.3+0.6j, n=15))
print(phase_outputs(pi/2))
```

The orbit starts at index zero. A missing escape index means the calculation used its budget without proving escape. It does not imply membership of the filled set. The floating-point cube residual depends slightly on the platform. For exact arithmetic use the factorisation on slide 93.
