# From the M09 measurement to the M10 slope

[Cross-module checks](README.md) · [Gate conventions](quantum-sources.md) · [Annual fits](../../Corso/10/Laboratorio/runs.csv)

## A one-fish target

Open [experiment 4](../../Corso/10/index.html#gates), select the seasonal law and circuit start 37, then move to year 0.935. Choose 90,000 shots in [experiment 7](../../Corso/10/index.html#shots) and open the comparison. Predict which entries will halve before reading the second column.

At this date the circuit gives $p=0.522186189$ for output one. The exact solution gives $p_*=1/(1+3\exp[-t-(0.8/\pi)\sin(\pi t/2)])$. With a capacity of 600 fish, the signed stock error of the fitted curve is $B=600(p-p_*)=-0.135687$ fish.

| Quantity | 90,000 shots per setting | 360,000 shots per setting |
| --- | ---: | ---: |
| Standard deviation of estimated stock, fish | 0.999015 | 0.499508 |
| Root mean squared stock error against the exact solution, fish | 1.008188 | 0.517609 |
| Standard deviation of estimated slope, per year | 0.001702 | 0.000851 |
| Increase in the mean residual from substituting a measured fraction, per year | 0.000002885 | 0.0000007213 |

The first budget meets a one-fish target for **standard deviation**. It misses the same target for **root mean squared error**. Neither quantity bounds the error of an individual sample.

## Derivation

Let $F=K/M$ be the fraction of ones in $M$ independent preparations of the same ideal state. The M09 binomial model gives $E(F)=p$ and $\operatorname{Var}(F)=p(1-p)/M$. Expanding $600(F-p_*)=600(F-p)+B$ gives

$$
E[(600F-600p_*)^2]=360000\,p(1-p)/M+B^2.
$$

For each of the four angles $\theta_j=a_j(t/2-1)+b_j$, shift only that angle by $\pm\pi/2$ and call the resulting probabilities $p_{j,+}$ and $p_{j,-}$. The half-difference gives the angle derivative. Multiplying by $a_j/2$ converts it to a contribution to the time derivative. For eight independent samples of size $M$,

$$
\operatorname{Var}(\widehat{p'})=
\frac1M\sum_{j=1}^4\frac{a_j^2}{16}
\left[p_{j,+}(1-p_{j,+})+p_{j,-}(1-p_{j,-})\right].
$$

One more sample supplies $F$ at the original angles. Since $E[F(1-F)]=p(1-p)(1-1/M)$, the expected value of $\widehat{p'}-rF(1-F)$ exceeds $p'-rp(1-p)$ by $rp(1-p)/M$. The distinction is visible even with the constant rate at year 2 and start 59. The fitted residual is $1.22246\times10^{-6}$ per year. With 1,000 shots per setting the mean sampled residual is $2.06603\times10^{-4}$ per year.

For $M>1$, replace $F(1-F)$ by $K(M-K)/[M(M-1)]$ to recover the fitted residual in expectation. Squaring that corrected residual estimate still adds its variance to the expected squared value. The archived training runs use exact simulated probabilities. The comparison holds the fit fixed and models measurement noise only.

## A close count with the wrong trend

In [experiment 6](../../Corso/10/index.html#forecast) keep the constant rate and select start 37. The prediction at year six is 595.173 fish, just 0.398 below the reference. Its slope is **−0.689 fish per year**. Any exact solution starting strictly between zero and capacity must still be growing because both annual rates remain positive.

| Law | Start | Last positive slope before the turn | First negative slope on the grid |
| --- | ---: | --- | --- |
| Constant | 37 | +0.081 fish/year at 5.96 | −0.109 fish/year at 5.97 |
| Constant | 59 | +0.101 fish/year at 5.45 | −0.134 fish/year at 5.46 |
| Seasonal | 37 | +0.449 fish/year at 5.83 | −0.140 fish/year at 5.84 |

All ten fitted circuits have one change of sign on the 201 sampled dates from year four through year six. Each sign change brackets a zero by continuity. A grid alone cannot establish uniqueness between its points.

## Independent calculation

Run `python3 -B Revisione/Confronti/check_readout.py` with Playwright and Chromium. An optional directory argument selects a staged course. The check applies [M09 complex matrices](../../Corso/09/Laboratorio/qubit.py) to the seven gates in time order. The M09 phase gate and the M10 rotation about z differ by a common phase factor, so they give the same output probabilities. The browser uses real Bloch coordinates.

The check compares 10 annual circuits at years 0, 0.935, 2, 3.125 and 4. It checks all eight shifted probabilities and four slope contributions against the page, checks the sum by a central difference and tests five pairs of budgets at each date. It also enumerates the counts for six rational probabilities at each sample size from 2 through 12. The separate probability slider must leave the fitted comparison unchanged.

For the lowest-loss runs, [the annual export](../../Corso/10/Laboratorio/comparison.csv) supplies 400 rows per law. Using all four Euler steps gives 3,200 tables. Each check covers four stocks, their signed errors and peak magnitudes, and the circuit residual. The forecast check repeats all 2,010 selections, comparing the signed error, stock and slope with a separate amplitude calculation.
