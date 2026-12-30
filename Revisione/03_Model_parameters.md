# Parameters that travel between modules

Keep examples separate when units or initial data change. Identify each numerical result by the model, state, time, parameters and observation rule. The [guide](../Corso/Guide/README.md) records the conventions in the current demonstrations.

| Case | Data to carry forward | Independent check |
| --- | --- | --- |
| Annual lake | $K=600$, $N(0)=150$, $t$ in years. Constant growth uses $G(t)=t$. Seasonal growth uses $G(t)=t+(0.8/\pi)\sin(\pi t/2)$. | $N=600/(1+3e^{-G})$. Both give the same count at years 0, 2 and 4. Use unrounded values to test the deadline at 2.25. |
| Weekly lake | $K=100$, $N(0)=20$, time in weeks | The initial fraction is 0.2. The annual lake starts at 0.25. |
| Fixed quota | Net change $f(N)=0.6N-0.001N^2-80$ in fish per year | Roots 200 and 400. At stocks $q-d,q+d$, combined growth is $2f(q)-0.002d^2$. Internal transfers cancel. |
| Hatchery | Maturation 0.4 per year, loss 0.2 per year in each stage | A juvenile contributes $e^{-0.2a}-e^{-0.6a}$ adults at age $a$. Check both the age at census and the release date. |
| Resonance | $x''+4x=\cos(2t)$ from rest | $x=t\sin(2t)/4$. Position vanishes at multiples of $\pi/2$ while velocity need not. |
| M01 iteration | $z_0=0$ for parameter scans, fixed $c$ for starting-point scans | At $c=-1$ the origin has period two. At $c=1$ the first three iterates are 1, 2, 5. |
| Phase and population | M01 and M09 phases are in radians unless labelled otherwise. M10 uses a measured probability. | With the stated Hadamard convention, $p_1=\sin^2(\phi/2)$. Multiply the probability by capacity once. |

For a numerical crossing, record the time step and interpolation rule. Convert years to days using the stated 365-day convention. For inverse problems record which data set the intercept, which enter the loss and which were withheld. For circuits distinguish a theoretical probability from an empirical frequency.
