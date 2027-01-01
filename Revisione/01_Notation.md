# Mathematical conventions

This table is the reference for new edits. Deviations in earlier pages must be recorded before changing dependent calculations.

| Context | Convention | Check |
| --- | --- | --- |
| Complex plane | $z=x+iy$, $\operatorname{Im}z=y$, $\bar z=x-iy$ | The second coordinate is real. $z\bar z=\lvert z\rvert^2$. |
| Polar form | $\operatorname{cis}\theta=\cos\theta+i\sin\theta$. Use radians. $\operatorname{Arg}z\in(-\pi,\pi]$ for $z\ne0$. | An argument is defined modulo $2\pi$. Distinguish the principal value from the set of all arguments. |
| Iteration | $z_0$ is the start, $z_{n+1}=z_n^2+c$. | An update count excludes $z_0$. Label a parameter plane and an initial-value plane differently. |
| Continuous models | $N(t)$ is a stock and $N'(t)$ is its rate. $K$ has the units of $N$. $u=N/K$. | Label time in years, weeks or minutes. $r$ has units of inverse time. |
| Systems | State vectors are columns. A prime denotes the derivative in the stated time variable. | Check the signs of flows in both balances. Give units for matrix entries. |
| Transforms | $F(s)=\mathcal L\{f\}(s)$ for the one-sided transform. | Write the initial term and give the convergence conditions when relevant. |
| Discretisation | $t_n=t_0+nh$, $y_n$ approximates $y(t_n)$. | State the direction of a signed difference beside the first formula and in exported tables. |
| Inverse problems | Distinguish measurements, fitted values and held-out predictions. | State the fitted parameters, fixed data and normalisation used in the loss. |
| Circuits | $a_j$ denotes an amplitude and $p_j=\lvert a_j\rvert^2$ a probability. | State the measurement basis, normalisation and the map from probability to stock. |

In [M06](Modulo_06/README.md), $e_n=Y_n-y(t_n)$ is the signed error. The defect $d_{n+1}$ uses the same subtraction after one step from the true state. The rate defect is $d_{n+1}/h$. Use absolute errors in ratios. The deviation $D_n=Y_n-K$ compares the computed stock with equilibrium, a different reference. See [Q01](questions.md).

In [M07](Modulo_07/README.md), $R=g'-r(t)g(1-g)$ is a rate discrepancy at the trial fraction. Its unit on the annual clock is inverse years. The state error is $600(g-u)$ fish. A count discrepancy in the data term is $g(t_i)-N_i/600$. Reverse the sign when quoting the observed deviation from the model. The forward objective combines the mean squared equation residual with the initial penalty using numerical time in years. Changing the clock to months requires multiplying the equation term by 144. A reserved grid is disjoint by construction. No random sampling is assumed.

## Changes of observable

Use [the comparison across modules](E11/README.md) when an example changes its measured quantity. Write the signed difference before taking a norm.

| Calculation | Quantity | Interpretation |
| --- | --- | --- |
| M02 p. 20 | $d=u_3-e^t$, $R=u_3'-u_3$ | The value error solves $d'-d=R$ with zero initial data. |
| M03–M06 | $E=(v^2+4x^2)/2$, $v=x'$ | For $x''+4x=F$, $E(t)-E(0)$ measures work. $E_h(t)-E(t)$ is the energy error. |
| M04–M06 | $D=x-y$ in grams, $C=x/V_A-y/V_B$ in grams per litre | With positive equal flow, $C$ decays to zero. $D$ tends to zero for equal volumes. On the unequal-volume trial it tends to $-10/3$ g. |
| M07–M08 | $N_{\rm pred}-N_{\rm observed}$ or $N_{\rm pred}-N_*$ | Identify the observation or analytic reference. A fit at the remaining dates may interpolate or extrapolate to the omitted date. |
| M09–M10 | $p=P(1)$ and $N=Kp$ | The annual fraction called $u$ earlier is now the probability of one. A measured frequency estimates $p$. In the binomial experiment use the local definition of the count symbol before substituting a capacity. |

On M03 pp. 94–95 the index counts **full periods** at $t=j\pi$. On M04 p. 78 and worksheet 06 the index counts **half periods** at $t=n\pi/2$. Taking $n=2j$ converts the energy $n^2\pi^2/32$ to $j^2\pi^2/8$.
