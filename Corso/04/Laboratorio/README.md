# Module 04 · Balances and orbits

Open the [interactive laboratory](../index.html#laboratory) after extracting the archive. From the module directory run `python3 Laboratorio/systems.py` to reproduce the [reference output](results.txt). The [program](systems.py) uses the Python standard library. Run with assertions enabled to check the results.

## 1. Two tanks

Compare 100 and 200 litres in B with a pump rate of 10 litres per minute. At five minutes the equal tanks contain 6.1036 and 3.8964 grams. Turn off both pumps and predict the two readings before changing the observation time. For unequal volumes compare concentrations at late times. See [exercise 25](../index.html#lezione/E4.25).

## 2. A sampled oscillator

The exact solution from rest is $x(t)=t\\sin(2t)/4$. At multiples of half a natural period all energy is kinetic. Shift the samples by a quarter period and compare the two records. The Python calculation also compares the energy of the free oscillator after five units of simulated time at five different Euler step sizes. See [exercise 20](../index.html#lezione/E4.20).

## 3. The connected lakes

With exchange at 0.2 per year the first lake reaches a maximum of 169.594657 fish after 5.589529 years. The two stocks total 328.532482 at year ten. The fixed catch calculation stops at the first depletion after 15.852079 years. The code integrates the system with three time steps. Within a step it locates the peak and the first zero by bisection. Compare the result with [the linear prediction](../index.html#lezione/M5.46).

## 4. A period and a shorter survey

Use $x(0)=1.2$ and $y(0)=1$. Compare prey removal coefficients 0 and 0.2. The fourth order Runge–Kutta calculation advances the densities and their time integrals. A complete orbit ends at the next upward crossing of $y=1$ after the trajectory has gone below one. Check the return times against 6.301712 and 7.076493 time units.

The column headed *level drift* measures the maximum absolute departure from the initial value of $H=x-\\ln x+y-(1-h)\\ln y$ at the computed times. The column headed *mean error* compares the two integrated means with the endpoint identities derived from the logarithmic derivatives. See [exercise 35](../index.html#lezione/E4.35).

## 5. A forward maximum

Fix the rate ratio at 0.5. Compare a starting susceptible fraction of 0.99 with 0.50 and 0.40. A stationary point on the full phase curve may lie before the initial state. The Python check includes the invariant edge with no initial infectious fraction. See [exercise 37](../index.html#lezione/E4.37).
