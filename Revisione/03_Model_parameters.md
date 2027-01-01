# Parameters that travel between modules

Keep examples separate when units or initial data change. Identify each numerical result by the model, state, time, parameters and observation rule. The [guide](../Corso/Guide/README.md) records the conventions in the current demonstrations.

| Case | Data to carry forward | Independent check |
| --- | --- | --- |
| Annual lake | $K=600$, $N(0)=150$, $t$ in years. A constant intrinsic rate of 1 per year gives the initial per capita rate 0.75. The integrated rate for constant growth uses $G(t)=t$. Seasonal growth uses $G(t)=t+(0.8/\pi)\sin(\pi t/2)$. | $N=600/(1+3e^{-G})$. Both give the same count at years 0, 2 and 4. Use unrounded values to test the deadline at 2.25. |
| Two tests of the annual lake | Year one, fixed parameters. Slide 96 and E37 use 288 ± 5. Worksheet 03 uses 300 ± 16. | Both intervals contain 285.22 and exclude 317.55. The separate revision task W03 starts at 100 with capacity 400 and rate 0.8 per year. |
| Squared crowding | M02 pp. 97–99. Use $r=0.3$, $K=600$, $N(0)=200$ for both exponents. | At $\nu=2$, recruitment peaks at $600/\sqrt3$ with about 69.28 fish per year. The logistic comparison peaks at 300 with 45 fish per year. |
| Weekly lake | $K=100$, $N(0)=20$, $r=\ln 2$ per week | The initial fraction is 0.2. The stock reaches 50 and 80 at weeks two and four. Only the latter endpoint cancels the leading Euler error. The annual lake starts at 0.25. |
| M07 weekly fit | $K=100$, $x=t/4$ in the network, 13 checks from week zero to week three. | Week four is outside training. Printed weights give 79.997573. [M10 coefficients evaluated in M07](Confronti/README.md) give 79.99756028, matching Lecture 12 p. 20 to six decimals. |
| M07 forward fits | Annual lake, scaled time $s=t/2-1$, 20 midpoints for fitting and 400 for checking. | Training selects seeds 37, 59, 59 for constant, seasonal and anchored. Seasonal error peaks at year 1.175 among the reserved dates. |
| M07 missed peaks | Add $0.02\sin^2(10\pi t)$ at capacity 600. W12 changes the term to $0.03\sin^2(4\pi t)$ at capacity 500. | Training misses the peak. The reserved annual grid sees 11.706339 fish of 12. W12 gives 15 fish at 1/8 year. |
| M07 to M08 | Synthetic counts 282, 432, 518 in years 1, 2, 3. | The fifteen forward fits use zero weight for those counts. [Hold out year two](Confronti/inverse.md) and compare the two intercepts, the count fit and the network. |
| M06 linear lake | $N'=120-0.4N$ from 100, years | At year four compare 420 and 274.08 with 259.62070. Both errors are positive. The annual run stays below 300. |
| M06 second balance | $N'=50-N$ from 20, weeks | At week three the estimates are 49.53125 and 42.5. The six and two steps have factors +0.5 and −0.5 respectively. |
| E12 and revision W11 | $N'=90-0.3N$, years | The equilibrium stays at 300. The thresholds change to 10/3 for arrival and 20/3 for reflection. From 100 the four-year steps visit 340 and 292. |
| M06 delayed stock | Fraction of capacity, history 0.9 and $r=0.6$ per year | Compare delays of two and three years. Double the number of lag positions when halving the step. |
| Quota of 96 | M02 p. 111 and E40. Start from the annual law with rate 1 and capacity 600. Stop the catch on depletion. | Positive equilibria 120 and 480. At 150 the net rate is +16.5 fish per year. |
| Quota of 80 | Net change $f(N)=0.6N-0.001N^2-80$ in fish per year | M02 p. 110 and M03. Roots 200 and 400. At 150 the net rate is −12.5 fish per year. At stocks $q-d,q+d$, combined growth is $2f(q)-0.002d^2$. Internal transfers cancel. |
| Scaled quota | $u=N/K$, $s=rt$, $h=H/(rK)$. The share of peak growth removed is $4h$. | M03 pp. 5–6 uses $h=2/9$ for the new lakes. Worksheet 05 uses $3/16$ and revision 05 uses $0.16$. The three lower equilibria are $1/3,1/4,1/5$. |
| Policy comparison | M03 pp. 28–29, $N(0)=250$, $r=0.6$, $K=600$. Compare 80 per year with $0.32N$ per year. | Both start at +7.5 fish per year. At year 5 the stocks are 295.07 and 271.95 respectively. The quota ends at depletion. |
| Seedlings | M03 pp. 59–60 and 74–75. Arrival rate $300e^{-0.4t}$ per month, loss coefficient $0.4+\delta$. | Starting at zero, peak times are 2.5 months for equal rates and 2.03 for $\delta=0.2$. |
| Hatchery | Maturation 0.4 per year, loss 0.2 per year in each stage | A juvenile contributes $e^{-0.2a}-e^{-0.6a}$ expected adults $a$ years after release. M05 pp. 109–126 compare 600 now with 300 per year for two years. The positive crossover is at year 3.506737. |
| Resonance | $x''+4x=\cos(2t)$ from $(0,0)$ | $x=t\sin(2t)/4$. At $n\pi/2$ the state is $(0,(-1)^n n\pi/4)$. W06 shifts the samples by $\pi/4$. |
| Three spring trials | M05 E13 starts at $(0,0)$, E21 at $(1,-1)$ and W09 at $(1,0)$. | The same force adds $\pi/2$ to the velocity at time $\pi$. The revision problem W09 changes frequency to 3 and tests displacements 2 and 5 at $\pi/6$. |
| Tank resets | M05 pp. 75–82. From 8 and 2 g keep 100 L each, then double the second volume. Slide 81 uses a fresh one-gram dose and dye-free water in B. | The limiting mass in B is 2/3 g for this dose. Slide 82 returns to 8 and 2 g, equal volumes, and an extra drain of 5 L/min in B. |
| Two accounts | W10 starts at 80 and 20. Revision W10 starts at 90 and 10. | The difference halves in two years and one year respectively. Infer $k=\ln(2)/4$ and $\ln(2)/2$ per year. |
| Release dates | M05 pp. 125–130 use a year-four census. The cohort path uses year five. | With costless holding the optimal delays are 1.253 and 2.253 years. At year four an annual holding loss rate of 0.1 favours immediate release. |
| Linked lakes | M04 pp. 5–8 and 105–112. Each lake has the M03 quota of 80 per year. Use $(150,250)$ and $m=0.2$ per year. | At ten years $T=328.532482$ against a linear prediction of 400. The full model stops at 15.852079 years. At $m=0$ the first depletion time is $5\ln(2.5)$. |
| Tank experiment | M04 pp. 3–4 and 83–90. Initially 8 and 2 g. Equal pumps at 10 L/min between two well-mixed 100 L tanks. | $D=6e^{-0.2t}$. Slide 85 changes the setting to $100\ln(2)/8$ L/min. Slide 86 restores 10 L/min and doubles the capacity of B. Slide 89 restores equal volumes and opens the outlet. |
| Two saddles | M04 pp. 23–26 and 41–44 use rows $(4,2),(3,-1)$. W07 uses $(1,2),(2,1)$. | The stable lines are $y=-3x$ and $y=-x$. In W07 a sum of 0.01 reaches 1 after $\ln(100)/3$. |
| Seasonal forcing | M04 pp. 81–82. With years as the time unit the input is $60+30\cos(2\pi t)$, exit rate 0.5. | The periodic peak lags by 0.237 years. M03 pp. 112–113 use a separate monthly calibration. |
| Period versus survey | M04 pp. 118–122. For $h=0.2$ start at $(1.2,1)$. | At two time units the prey mean is 0.9478. The full turn lasts 7.076493 units with mean 1. E36 instead gives the log gain 0.1 and mean 1.05. |
| Forward maximum | M04 pp. 125–128 and W08. The lecture uses $(s_0,i_0,c)=(0.99,0.01,0.5)$. The worksheet uses $(0.98,0.02,1/3)$. | For $i_0>0$ the maximum is at the start if $s_0\le c$. When $i_0=0$ the state is stationary. |
| Driven response | M03 pp. 98–110. The natural frequency is 2. With no damping, compare $\nu=1.98$ and $1.8$ with resonance. | The first envelope zeros are $100\pi$ and $10\pi$. With $\gamma=1$, free frequency is $\sqrt3$ and peak frequency is $\sqrt2$. |
| M01 iteration | $z_0=0$ for parameter scans, fixed $c$ for starting-point scans | At $c=-1$ the origin has period two. At $c=1$ the first three iterates are 1, 2, 5. |
| Phase and population | M01 and M09 phases are in radians unless labelled otherwise. M10 uses the probability of one. | With a final Hadamard, $p_1=\sin^2(\phi/2)$. With two outer y rotations of 90°, $p_1=\cos^2(\phi/2)$. [Compare both gates](Confronti/README.md). Multiply the probability by capacity once. |

For a numerical crossing, record the time step and interpolation rule. Convert years to days using the stated 365-day convention. For inverse problems record which data set the intercept, which enter the loss and which were withheld. For circuits distinguish a theoretical probability from an empirical frequency.

## Cases that change within a meeting

| Locations | Fixed data | Change and numerical check |
| --- | --- | --- |
| M03 pp. 93–95, M04 pp. 77–78, M05 pp. 59–64, W09, M06 pp. 59–62 | $x''+4x=F$, $v=x'$ | For $F=\cos(2t)$ compare $(0,0)$, $(1,-1)$ and $(1,0)$. At $t=\pi/2$ the second state loses 0.476973 units of energy. With $(1,0)$ and $F=0$ the exact energy stays at two. |
| M04 pp. 83–90, M05 pp. 75–82 and M06 pp. 51–55 | Closed system starts at 8 and 2 grams unless specified | For two equal tanks a four-minute half-life gives $k=\ln(2)/8$ per minute. At 100 L each the inferred flow is 8.6643 L/min. Restore 10 L/min each way before doubling only B to 200 L. At equilibrium both concentrations are 1/30 g/L. |
| W10, revision W10 and the transfer path | Symmetric rate $k$ and nonzero initial mass or account gap | Half-life two years gives $k=\ln(2)/4$ per year. The revision variant halves the gap in one year. The transfer path uses minutes and a factor of one third in three minutes, so $k=\ln(3)/6$ per minute. |
| M10 p. 83, W15, exercise 40 and the census path | The gap at year one is 38.14 fish | A 15-fish bound rejects both laws at 305. A ten-fish bound admits just the seasonal law at 315. The path uses 18 fish, leaving a gap of 2.14 fish between the two intervals. |
