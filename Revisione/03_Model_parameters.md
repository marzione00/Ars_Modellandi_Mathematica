# Parameters that travel between modules

Keep examples separate when units or initial data change. Identify each numerical result by the model, state, time, parameters and observation rule. The [guide](../Corso/Guide/README.md) records the conventions in the current demonstrations.

| Case | Data to carry forward | Independent check |
| --- | --- | --- |
| Annual lake | $K=600$, $N(0)=150$, $t$ in years. A constant intrinsic rate of 1 per year gives the initial per capita rate 0.75. The integrated rate for constant growth uses $G(t)=t$. Seasonal growth uses $G(t)=t+(0.8/\pi)\sin(\pi t/2)$. | $N=600/(1+3e^{-G})$. Both give the same count at years 0, 2 and 4. Use unrounded values to test the deadline at 2.25. |
| Two tests of the annual lake | Year one, fixed parameters. Slide 96 and E37 use 288 ± 5. Worksheet 03 uses 300 ± 16. | Both intervals contain 285.22 and exclude 317.55. The separate revision task W03 starts at 100 with capacity 400 and rate 0.8 per year. |
| Squared crowding | M02 pp. 97–99. Use $r=0.3$, $K=600$, $N(0)=200$ for both exponents. | At $\nu=2$, recruitment peaks at $600/\sqrt3$ with about 69.28 fish per year. The logistic comparison peaks at 300 with 45 fish per year. |
| Weekly lake | $K=100$, $N(0)=20$, time in weeks | The initial fraction is 0.2. The annual lake starts at 0.25. |
| Quota of 96 | M02 p. 111 and E40. Start from the annual law with rate 1 and capacity 600. Stop the catch on depletion. | Positive equilibria 120 and 480. At 150 the net rate is +16.5 fish per year. |
| Quota of 80 | Net change $f(N)=0.6N-0.001N^2-80$ in fish per year | M02 p. 110 and M03. Roots 200 and 400. At 150 the net rate is −12.5 fish per year. At stocks $q-d,q+d$, combined growth is $2f(q)-0.002d^2$. Internal transfers cancel. |
| Hatchery | Maturation 0.4 per year, loss 0.2 per year in each stage | A juvenile contributes $e^{-0.2a}-e^{-0.6a}$ adults at age $a$. Check both the age at census and the release date. |
| Resonance | $x''+4x=\cos(2t)$ from rest | $x=t\sin(2t)/4$. Position vanishes at multiples of $\pi/2$ while velocity need not. |
| M01 iteration | $z_0=0$ for parameter scans, fixed $c$ for starting-point scans | At $c=-1$ the origin has period two. At $c=1$ the first three iterates are 1, 2, 5. |
| Phase and population | M01 and M09 phases are in radians unless labelled otherwise. M10 uses a measured probability. | With the stated Hadamard convention, $p_1=\sin^2(\phi/2)$. Multiply the probability by capacity once. |

For a numerical crossing, record the time step and interpolation rule. Convert years to days using the stated 365-day convention. For inverse problems record which data set the intercept, which enter the loss and which were withheld. For circuits distinguish a theoretical probability from an empirical frequency.
