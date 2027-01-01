# Module 04 · Balances and orbits

Open the [interactive laboratory](../index.html#laboratory) after extracting the archive. From the module directory run `python3 Laboratorio/systems.py` to reproduce the [reference output](results.txt). The [program](systems.py) uses the Python standard library. Run with assertions enabled to check the results.

## 1. Two tanks

Compare 100 and 200 litres in B with a pump rate of 10 litres per minute. At five minutes the equal tanks contain 6.1036 and 3.8964 grams. For the three settings on slide 88 use 5, 10 and 30 L/min with 100 litres per tank. The masses in A after five minutes are 6.8196, 6.1036 and 5.1494 grams. For the inverse calculation, `pump_from_half_life(4,100)` gives 8.6643 L/min. At 200 litres per tank the required flow doubles. Turn off both pumps and predict the two readings before changing the observation time. For unequal volumes compare concentrations at late times. See [exercise 25](../index.html#lezione/E4.25).

## 2. A sampled oscillator

The exact solution from rest is $x(t)=t\sin(2t)/4$. At multiples of half a natural period all energy is kinetic. Shift the samples by a quarter period and compare the two records. The Python calculation also compares the energy of the free oscillator after five units of simulated time at five different Euler step sizes. See [exercise 20](../index.html#lezione/E4.20).

## 3. The connected lakes

Compare the two first-year totals with `lake_comparison(1)`. With an open channel the prediction is 395.40 fish. Without exchange it is 393.22. The initial slope is $-5$ fish per year for both totals. Their second derivatives are $+1$ and $-3$ fish per year squared. The resulting difference of about $2t^2$ fish is a short-time approximation. Use it before the first isolated depletion.

With exchange at 0.2 per year the first lake reaches a maximum of 169.594657 fish after 5.589529 years. The two stocks total 328.532482 at year ten. The fixed catch calculation stops at the first depletion after 15.852079 years. Use `lake_state(10, move=0.2)` for the time reached, A, B, mean, half-gap, linear A, linear B and the stopping flag. For the linear prediction the mean stays at 200 and the half-gap is $50e^{(0.2-2m)t}$. Both calculations use the time reached, even if the requested survey would be later. Try `move=0` to recover the first isolated depletion in Module 03. The linear approximation is local.

The code integrates the system with three time steps. Within a step it locates the peak and the first zero by bisection. Compare the result with [the linear prediction](../index.html#lezione/M5.46).

## 4. A period and a shorter survey

Use $x(0)=1.2$ and $y(0)=1$. Compare prey removal coefficients 0 and 0.2. The fourth-order Runge–Kutta calculation advances the densities and their time integrals. A complete orbit ends at the next upward crossing of $y=1$ after the trajectory has gone below one. Check the return times against 6.301712 and 7.076493 time units.

The column headed *level drift* measures the maximum absolute departure from the initial value of $H=x-\ln x+y-(1-h)\ln y$ at the computed times. The column headed *mean error* compares the two integrated means with the endpoint identities derived from the logarithmic derivatives. For $h=0.2$ the two-unit record gives a prey mean of 0.9478. The hypothetical endpoints in exercise 36 describe a different record. See [exercise 35](../index.html#lezione/E4.35).

## 5. A forward maximum

Fix the rate ratio at 0.5. Compare a starting susceptible fraction of 0.99 with 0.50 and 0.40. A stationary point on the full phase curve may lie before the initial state. The Python check includes the invariant edge with no initial infectious fraction. See [exercise 37](../index.html#lezione/E4.37).

## 6. Nearly equal rates

For [exercise 13](../index.html#lezione/E4.13), fix the time at 2.5 months. The limiting count is $750/e$. Compare `seedlings(2.5,h)` for $h=0.1$, $10^{-12}$, $0$ and $-0.1$. The first table shows what happens to the direct subtraction $1-e^{-ht}$ at three times. The stable calculation uses `expm1` and factors out the slower decay. The exit rate must stay positive.

Use finite nonnegative times and positive integration steps up to 0.1. For the lakes also require $m\,\Delta t\le0.1$. In the fishing experiment $h$ denotes the prey removal rate. Near $h=1$ the orbit can take a long time to return. The program reports numerical range loss if a density reaches zero in floating point.
