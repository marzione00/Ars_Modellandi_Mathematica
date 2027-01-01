# Two balances across Modules 03–06

[Cross-module checks](README.md) · [Model parameters](../03_Model_parameters.md)

## A volume changes the meaning of the reading

In the [systems experiment](../../Corso/04/index.html#tanks) and the [Laplace experiment](../../Corso/05/index.html#tanks), choose a flow of 10 L/min in each direction. Tank A holds 100 L. It starts with 8 g of dye, while B starts with 2 g. Write $c_A$ and $c_B$ for the concentrations in grams per litre.

With perfect mixing, $D=c_A-c_B$ satisfies $D'=-q(1/V_A+1/V_B)D$. The mass balance is $V_Ac_A+V_Bc_B=10$. These two equations give the current concentrations without solving a coupled system for the masses. For positive flow the limiting concentration is $10/(V_A+V_B)$ in each tank.

| Volume of B | Initial concentration gap | Decay coefficient | Limiting masses A, B | Time for the gap to halve |
| --- | ---: | ---: | ---: | ---: |
| 100 L | 0.06 g/L | 0.20 per min | 5 g, 5 g | 3.465736 min |
| 200 L | 0.07 g/L | 0.15 per min | 10/3 g, 20/3 g | 4.620981 min |

At zero flow every mass remains fixed. For unequal volumes the **mass difference** need not approach zero. With equal volumes and a nonzero starting gap, a measured half-life $H$ fixes $q/V=\ln(2)/(2H)$. For $H=4$ min the two possible volumes 100 L and 200 L give flows of 8.6643 and 17.3287 L/min. The observation by itself cannot distinguish them.

In [M06](../../Corso/06/index.html#tanks) restore the two equal volumes. A simultaneous Euler update gives masses $8-0.6h$ and $2+0.6h$. Reading the new A value while computing B subtracts $0.06h^2$ grams from the second answer. At five minutes the simultaneous step yields 5 g and 5 g, even though the exact concentration gap is still positive. The overwritten update gives 5 g and 3.5 g. Its 1.5 g shortfall is an error in the algorithm.

## A displacement can hide the energy

The [driven oscillator](../../Corso/03/index.html#laboratory) starts from rest and satisfies $x''+4x=\cos(\nu t)$. At $\nu=2$ the forced response is $x_F=t\sin(2t)/4$. The [M04 sampling experiment](../../Corso/04/index.html#samples) records zero position at every $t=n\pi/2$, yet its velocity is $(-1)^n n\pi/4$. The energy $v^2/2+2x^2$ at those dates grows as $n^2\pi^2/32$. Moving the samples forward by $\pi/4$ makes the velocity alternate between $1/4$ and $-1/4$.

The [M05 experiment](../../Corso/05/index.html#spring) adds the free motion $x_0\cos(2t)+v_0\sin(2t)/2$ for the specified initial data. At time $\pi$ the forcing adds no displacement and adds $\pi/2$ to the velocity.

| Initial state | Position at $\pi/4$ | Velocity at $\pi$ |
| --- | ---: | ---: |
| Exercise 13, $(0,0)$ | $\pi/16$ | $\pi/2$ |
| Exercise 21, $(1,-1)$ | $-1/2+\pi/16$ | $-1+\pi/2$ |
| Worksheet 09, $(1,0)$ | $\pi/16$ | $\pi/2$ |

Finally, [M06](../../Corso/06/index.html#spring) switches the force off and starts at $(1,0)$. Write $z=x+iv/2$. The exact step multiplies $z$ by $e^{-2ih}$, while forward Euler multiplies it by $1-2ih$. The numerical energy ratio after $n$ steps is $(1+4h^2)^n$. The growth here comes entirely from time stepping. Updating velocity first preserves the different quantity $v^2+4x^2-4hxv$.

## When the numerical trend has the wrong sign

In the [portal experiment](../../index.html#oscillator), choose the forced motion from $(1,-1)$, sample 1 and 16 steps per interval. At $t=\pi/2$ the exact velocity is $1-\pi/4$. Although a force is present, **the exact energy decreases**. The Euler approximation suggests the opposite.

| Steps to $\pi/2$ | Work of the force | Numerical energy error | Computed change from the initial energy |
| ---: | ---: | ---: | ---: |
| 16 | −0.476973 | +1.215763 | +0.738790 |
| 32 | −0.476973 | +0.520708 | +0.043735 |
| 256 | −0.476973 | +0.056640 | −0.420333 |

Keep the observation time fixed while refining the step. The work is $E(t)-E(0)$ and the numerical error is $E_h(t)-E(t)$. Adding them gives the change in the computed energy. For a force $F\cos(2t)$, $F\in\{0,1\}$, the exact work at $t=n\pi/2$ is $d(v_0+d/2)$ with $d=Fn\pi/4$. The cross term with the initial velocity can be negative.

An independent check uses the geometric sum of the Euler steps. Put $m$ steps in each sample interval, $h=\pi/(2m)$, $k=nm$, $L=1-2ih$ and $z_0=x_0+iv_0/2$. Expanding the cosine into two complex exponentials gives

$$
z_k=L^kz_0+\frac{ihF}{4}\sum_{\sigma=\pm1}\frac{L^k-(-1)^n}{L-\exp(2i\sigma h)}.
$$

This formula uses $\exp(2i\sigma kh)=(-1)^n$. The real part is the computed displacement, twice the imaginary part is the computed velocity and $2|z_k|^2$ is the computed energy.

## Reproduction

Run the following checks from the repository root with Python, Playwright and Chromium. Each takes an optional directory argument to test a staged site. Both work offline.

- [Tank readings](check_tanks.py) · `python3 -B Revisione/Confronti/check_tanks.py`. The comparison uses the concentration gap for all 37,262 M04 and 31,252 M05 settings. It also checks 46 flow estimates and all 25 M06 updates.
- [Oscillator readings](check_motion.py) · `python3 -B Revisione/Confronti/check_motion.py`. The comparison uses the cosine difference away from resonance and its limit at resonance for 80,601 M03 settings. It checks 170 displayed rows in M04, 1,650 M05 trials and five M06 step sizes. The geometric sum checks 140 portal settings independently of the step-by-step calculation. The check of M06 uses the exact angle $2\arcsin h$ of the velocity-first recurrence for the steps offered.
