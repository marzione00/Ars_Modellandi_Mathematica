window.VERIFICHE = {
  "M1.01": [
    "Why does x² − 6x + 25 have no real roots?",
    "Completing the square gives (x − 3)² + 16. Its minimum on the real line is 16."
  ],
  "M1.02": [
    "What point represents 3 − 4i?",
    "The real coordinate is 3 and the imaginary coordinate is −4, so the point is (3, −4)."
  ],
  "M1.03": [
    "What is the sum of 3 + 4i and 3 − 4i?",
    "Add the two real parts. The imaginary parts cancel, leaving 6."
  ],
  "M1.04": [
    "Where does multiplication by i send 3 + 4i?",
    "It gives 3i + 4i² = −4 + 3i, a quarter turn anticlockwise."
  ],
  "M1.05": [
    "How can you find the modulus of 3 + 4i using its conjugate?",
    "The product (3 + 4i)(3 − 4i) is 25, the squared modulus. The modulus is 5."
  ],
  "M1.06": [
    "What is the reciprocal of 1 + 2i?",
    "Multiply numerator and denominator by 1 − 2i to obtain (1 − 2i)/5."
  ],
  "M1.07": [
    "Find both square roots of 3 + 4i.",
    "Squaring 2 + i gives 3 + 4i. Its negative, −2 − i, has the same square."
  ],
  "M1.08": [
    "What point on the unit circle has argument π/3?",
    "Its coordinates are cos(π/3) = 1/2 and sin(π/3) = √3/2."
  ],
  "M1.09": [
    "Why is the tangent undefined at π/2?",
    "The quotient sin θ / cos θ has denominator zero and numerator one there."
  ],
  "M1.10": [
    "Use the subtraction formula to find cos(π/12).",
    "Write π/12 as π/4 − π/6. The cosine is (√6 + √2)/4."
  ],
  "M1.11": [
    "Find the velocity of (cos t, sin t) at t = π/2.",
    "Differentiating gives (−sin t, cos t), which equals (−1, 0) at π/2."
  ],
  "M1.12": [
    "Give a polar representation of −1 + i.",
    "The signs (−, +) put −1 + i in quadrant II. Its polar form is √2 exp(3πi/4)."
  ],
  "M1.13": [
    "How do you recover sin t from two complex exponentials?",
    "Subtract exp(−it) from exp(it). The cosine terms cancel and division by 2i gives sin t."
  ],
  "M1.14": [
    "What is the amplitude of 3 cos(2t) − 4 sin(2t)?",
    "The amplitude is √(3² + 4²) = 5. The angular frequency is 2."
  ],
  "M1.15": [
    "What happens to the argument of a nonzero complex number when you divide by i?",
    "Subtract π/2 modulo 2π. Its modulus stays the same."
  ],
  "M1.16": [
    "Use polar form to evaluate (1 + i)⁴.",
    "Raise √2 to the fourth power and multiply the argument π/4 by four. The result is 4 exp(iπ) = −4."
  ],
  "M1.17": [
    "How far apart are consecutive nth roots of a nonzero number in angle?",
    "Adding 2π before dividing the argument by n gives a spacing of 2π/n radians."
  ],
  "M1.18": [
    "What is the modulus of any fourth root of −8 + 8√3 i?",
    "The given number has modulus 16. A fourth root therefore has modulus 2."
  ],
  "M1.19": [
    "Where does the imaginary axis go under z ↦ z²?",
    "For real y, (iy)² = −y², so the image is the nonpositive real axis."
  ],
  "M1.20": [
    "Which circle is traced by the reciprocal of 1 + it for real t?",
    "If w = 1/(1 + it), then the distance from w to 1/2 is 1/2. The image omits 0, which it approaches as |t| grows."
  ],
  "M1.21": [
    "Why can a complex number have several logarithms?",
    "The exponential has period 2πi. Adding 2πik to one logarithm gives another for every integer k."
  ],
  "M1.22": [
    "Can complex conjugation have a complex derivative at zero?",
    "Along real increments the difference quotient is 1. Along imaginary increments it is −1. A unique limit cannot exist."
  ],
  "M1.23": [
    "How does the square map transform small displacements near z = i?",
    "Its derivative is 2i there. To first order, lengths double and directions rotate by π/2."
  ],
  "M1.24": [
    "If hue records argument, which points have the same hue as 1 + i in the identity map?",
    "With a continuous hue scale, precisely the points t(1 + i) for real t > 0 have argument π/4 modulo 2π."
  ],
  "M1.25": [
    "Why break the plotted image of a line at a pole of the reciprocal map?",
    "The function is undefined at zero. Joining samples on opposite sides would draw a segment across a gap in the image."
  ],
  "M1.26": [
    "Why do rotations at 1 Hz and 5 Hz agree when sampled at 4 Hz from the same phase?",
    "At time n/4 the accumulated phase difference is 2πn. Both rotations give the same sample."
  ],
  "M1.27": [
    "A set consists of four copies scaled by one half. What similarity dimension does this specify?",
    "Solve 4(1/2)ᵈ = 1 to obtain d = 2."
  ],
  "M1.28": [
    "Starting at zero, what orbit does z ↦ z² − 1 produce?",
    "The first two iterates are −1 and 0, so the orbit repeats with period two."
  ],
  "M1.29": [
    "For z ↦ z² + 1 starting at zero, when does the modulus first exceed 2?",
    "The sequence begins 0, 1, 2, 5. The third iterate is the first outside the circle."
  ],
  "M1.30": [
    "Which variable changes from pixel to pixel in a Mandelbrot plot?",
    "Each pixel represents a different parameter c. The starting point stays at zero."
  ],
  "M1.31": [
    "Can 80 bounded iterates certify that the full orbit is bounded?",
    "No. An orbit can cross the escape radius after step 80. To prove boundedness, find a bounded region that contains the current iterate and maps into itself."
  ],
  "M1.32": [
    "What is the filled Julia set for z ↦ z²?",
    "It is the closed unit disk. The modulus is squared at each step, so points outside escape."
  ],
  "M1.33": [
    "What distinguishes a period-three orbit from a fixed point?",
    "The orbit returns after three steps and does not return after a single step."
  ],
  "M1.34": [
    "How does the argument change when z is cubed?",
    "It triples modulo 2π. The modulus is cubed."
  ],
  "M1.35": [
    "Write one Newton step for f(z) = z³ − 1 at z = 2.",
    "The derivative at 2 is 12. The next value is 2 − 7/12 = 17/12."
  ],
  "M1.36": [
    "Which two operations define one update of the random fern construction?",
    "Choose a map using its assigned probability, then apply that affine map to the current point."
  ],
  "M1.37": [
    "How does the length change at each step in the Koch construction?",
    "Four new segments replace each old one. Each has one third of the original length, giving a factor of 4/3."
  ],
  "M1.38": [
    "If halving box size triples the number of occupied boxes, what dimension does the scaling suggest?",
    "The estimate is log 3 / log 2, about 1.585. Check several scales before drawing a conclusion."
  ],
  "M1.39": [
    "Why does Newton iteration for x² − 6x + 25 fail when started at 3?",
    "The derivative 2x − 6 is zero there while the polynomial is 16. The Newton quotient is undefined."
  ],
  "M2.01": [
    "Why use 60 and 30 as the two temperature gaps?",
    "The room stays at 20 °C. Subtracting it from 80 °C and 50 °C gives the two gaps and a ratio of one half."
  ],
  "M2.02": [
    "If x = t², what is the instantaneous rate at t = 1?",
    "The secant slope over a time step h is 2 + h. Its limit as h tends to zero is 2."
  ],
  "M2.03": [
    "Which two initial values determine the motion of a body with constant acceleration?",
    "An initial position and an initial velocity determine the two integration constants."
  ],
  "M2.04": [
    "Is y′ + ty = 1 linear?",
    "Yes. The coefficient t depends on the independent variable, and both y and its derivative occur linearly."
  ],
  "M2.05": [
    "Why is the slope of a hanging chain zero at its lowest point?",
    "With arc length s measured from that point, H y′ = ws gives y′ = 0 at s = 0 for positive horizontal tension H."
  ],
  "M2.06": [
    "Why does the same spatial sine profile lead to different time equations for heat and a string?",
    "The heat equation has a first time derivative and the wave equation has a second time derivative. The amplitudes undergo decay and oscillation respectively."
  ],
  "M2.07": [
    "Is u = x² − y² harmonic?",
    "The second derivatives are 2 and −2, so the Laplacian vanishes everywhere."
  ],
  "M2.08": [
    "Which solution of y′ = 2t passes through (1, 3)?",
    "Integrate to get t² + C. The initial value gives C = 2."
  ],
  "M2.09": [
    "For y′ = t − y, what is the slope at (1, 2)?",
    "Substitution gives 1 − 2 = −1."
  ],
  "M2.10": [
    "Where does y = t − 1 + 2 exp(−t) have a horizontal tangent?",
    "Set 1 − 2 exp(−t) equal to zero. The tangent is horizontal at t = ln 2."
  ],
  "M2.11": [
    "Why does the waiting-time example allow more than one solution from zero?",
    "For f(y) = 2√|y| the difference quotient from 0 to h is 2/√h for h positive. No local Lipschitz constant exists. For any a ≥ 0 take y = 0 up to time a and y = (t − a)² afterwards. Both pieces have derivative zero at the join and satisfy the equation."
  ],
  "M2.12": [
    "Starting with u₀ = 1, what is the second Picard iterate for y′ = y and y(0) = 1?",
    "The first iterate is 1 + t. Integrating it from 0 to t and adding 1 gives 1 + t + t²/2."
  ],
  "M2.13": [
    "Use two Euler steps of length 0.5 for y′ = y with y(0) = 1.",
    "Each step multiplies the current value by 1.5. The approximation at t = 1 is 2.25."
  ],
  "M2.14": [
    "What restriction is needed before dividing y′ = a(t)b(y) by b(y)?",
    "Work on an interval where b(y) stays nonzero. Check every zero of b separately for an equilibrium solution."
  ],
  "M2.15": [
    "Which solution disappears on dividing y′ = 2t(y − 1) by y − 1?",
    "The constant solution y = 1 satisfies the original equation and must be retained separately."
  ],
  "M2.16": [
    "How long does doubling take at a continuous growth rate of 0.1 per year?",
    "Solve exp(0.1t) = 2. This gives t = 10 ln 2, about 6.93 years."
  ],
  "M2.17": [
    "What is the maximal interval through t = 0 for y = 1/(1 − t)?",
    "The interval is (−∞, 1). The solution diverges as t approaches 1 from below."
  ],
  "M2.18": [
    "Find the integration constant in y³ − 5y = 4x − x² + C for y(1) = 3.",
    "Substitution gives 27 − 15 = 4 − 1 + C, hence C = 9."
  ],
  "M2.19": [
    "Why is the branch above √(5/3) single valued?",
    "The derivative of y³ − 5y is 3y² − 5. It is positive throughout that branch, so the function is strictly increasing there."
  ],
  "M2.20": [
    "Does y = 2x solve x + yy′ = 0 on an interval?",
    "Substitution gives 5x, which vanishes only at the origin."
  ],
  "M2.21": [
    "If the excess temperature halves every two minutes, when does it fall from 60 to 15 degrees?",
    "Two halvings are needed, so the time is four minutes."
  ],
  "M2.22": [
    "How long does a tank with c(t) = 3(1 − exp(−0.8t)) take to reach 2.7 g/L?",
    "Solve exp(−0.8t) = 0.1 to get ln 10 / 0.8, about 2.88 minutes."
  ],
  "M2.23": [
    "At what price do the schedules 5 − 2P and 1 + 2P meet?",
    "Solving 5 − 2P = 1 + 2P gives P = 1. Both quantities equal 3."
  ],
  "M2.24": [
    "What rate lies halfway between 2.6 and 1.2 in logarithmic units?",
    "Exponentiating the mean of the logarithms gives √(2.6 × 1.2), about 1.766."
  ],
  "M2.25": [
    "What is the normalised gap at scaled time 1 for u′ = −u and u(0) = 1?",
    "The normalised gap is exp(−1), about 0.368."
  ],
  "M2.26": [
    "If the per capita rate is r − bP, at which positive population does growth cease?",
    "Total growth changes from rP to rP − bP². For positive r and b it vanishes at P = r/b."
  ],
  "M2.27": [
    "How many annual entries are there from 1811 to 1831 inclusive?",
    "There are 21 entries, including the three years used to estimate the curve."
  ],
  "M2.28": [
    "What does the logistic model predict for a population above its carrying capacity?",
    "The factor 1 − P/K is negative, so a positive population decreases toward K."
  ],
  "M2.29": [
    "Which transformation of P makes logistic growth linear in time for 0 < P < K?",
    "The logarithm of P/(K − P) increases at the constant rate r."
  ],
  "M2.30": [
    "For K = 10 and P₀ = 2, what is A in the logistic denominator?",
    "The equation 2 = 10/(1 + A) gives A = 4."
  ],
  "M2.31": [
    "Where is growth fastest on an increasing logistic curve?",
    "The growth rate rP(1 − P/K) is maximal at P = K/2 and equals rK/4 there."
  ],
  "M2.32": [
    "How far above the 1816 register count is the modern reconstruction?",
    "Subtract 270,270 from approximately 272,053. The excess is about 1,783 people."
  ],
  "M2.33": [
    "Which equilibria occur for a constant withdrawal of 1.6 in the course example?",
    "Solving P(1 − P/10) = 1.6 gives 2 and 8. The lower equilibrium repels and the upper one attracts."
  ],
  "M2.34": [
    "Which initial stocks approach equilibrium when the withdrawal is 2.5?",
    "The two roots merge at P = 5. The net rate is −(P − 5)²/10, so stocks above 5 approach 5. A stock of 5 stays fixed. Smaller positive stocks decline to zero."
  ],
  "M2.35": [
    "Which equilibria occur for A′ = δA − A³ when δ is positive?",
    "The roots are zero and ±√δ. The derivative of the rate is positive at zero and negative at both nonzero roots."
  ],
  "M2.36": [
    "Why must we retain the initial sign after substituting B = A²?",
    "Both A and −A give the same B. The initial sign determines which square root recovers the trajectory."
  ],
  "M2.37": [
    "In the linearised model, how long does the amplitude take to fall to 1/e of its initial value for δ = −1 and δ = −0.1?",
    "The decay time 1/|δ| grows from 1 to 10 in the scaled time units."
  ],
  "M2.38": [
    "Why can the potential only decrease or stay constant along a trajectory?",
    "For A′ = −V′(A), the chain rule gives dV/dt = −[V′(A)]², which is nonpositive."
  ],
  "M2.39": [
    "What error results from predicting 35 °C when the thermometer reads 36 °C?",
    "The course uses prediction minus observation. The error is −1 °C."
  ],
  "M3.01": [
    "If births and deaths were unknown, could the annual change identify migration?",
    "No. A loss of 20,485 before the adjustment is consistent with zero natural change and net emigration of 20,485. The vital records instead give natural change of −283,165 and net immigration of 262,680."
  ],
  "M3.02": [
    "Does a time-dependent coefficient make N′ + sin(t)N = 3 nonlinear?",
    "No. The coefficient is prescribed independently of N. The highest derivative has coefficient one, so all real times are regular."
  ],
  "M3.03": [
    "Two solutions have the same input g. Which combinations still have input g when g is nonzero?",
    "Linearity gives (a + b)g. The combination au + bv solves the same problem whenever a + b = 1."
  ],
  "M3.04": [
    "Find the integrating factor for y′ + 2ty = t with initial time 1.",
    "Integrate 2s from 1 to t and exponentiate. The factor is exp(t² − 1). The solution is 1/2 + (y(1) − 1/2) exp(1 − t²)."
  ],
  "M3.05": [
    "For N′ = 60 − 0.2N, with time in years, the colony starts below equilibrium. How long does it take to close three quarters of the initial gap from equilibrium?",
    "The remaining fraction is exp(−0.2t). Set it equal to 1/4 to obtain 5 ln 4, about 6.93 years."
  ],
  "M3.06": [
    "What proportion of birds alive in year five survives to year ten?",
    "Cumulative hazard increases from 1 to 3. Conditional survival is exp(−2), about 13.5 per cent."
  ],
  "M3.07": [
    "Why is the annual multiplier independent of the starting month?",
    "The cosine integrates to zero over every full year. The constant term gives exp(−0.24), about 0.787."
  ],
  "M3.08": [
    "Can a solution starting below 2 cross the constant solution?",
    "The difference is C exp(−x³). The exponential is positive at every finite x, so its sign never changes."
  ],
  "M3.09": [
    "Find the maximum for y = (ln x + 1)/x on x > 0.",
    "The derivative is −ln(x)/x². It changes from positive to negative at x = 1, where the maximum is 1."
  ],
  "M3.10": [
    "Which solution of xy′ + y = 2x extends smoothly through zero?",
    "On each side y = x + C/x. Finite limits require both constants to vanish, giving y = x on the whole line."
  ],
  "M3.11": [
    "How would doubling the warming rate affect the time of minimum temperature?",
    "For b = 2 the time is ln(19)/0.6, about 4.91 minutes. The faster warming brings the crossing forward."
  ],
  "M3.12": [
    "For positive P, how does z = 1/P simplify logistic growth?",
    "Differentiation gives z′ = −r/P + r/K, so z′ + rz = r/K. The zero population is a separate equilibrium."
  ],
  "M3.13": [
    "How many fish remain at the fixed quota's depletion time under proportional fishing?",
    "At t = 10 ln 5 the other model gives 800 exp(−0.025t) = 800 divided by the fourth root of 5, about 535."
  ],
  "M3.14": [
    "Why can a single release leave fewer fish at the end but more fish on average?",
    "Both plans introduce 200 fish. Loss equals the rate constant times the area under the stock curve. The single release loses 100 fish, so its area exceeds that of the gradual plan, which loses about 56."
  ],
  "M3.15": [
    "At equal counts, which way does the net flow run?",
    "At 500 per reserve, 30 move east and 20 move west per year. The west loses 10 per year. Balanced flows occur at 400 west and 600 east."
  ],
  "M3.16": [
    "Can 12.5 be repaid with one unit per year at a continuous rate of 8 per cent?",
    "The initial interest charge is exactly 1 per year. The balance stays at 12.5, so this payment never clears the principal."
  ],
  "M3.17": [
    "Why is the rate jump independent of the current price?",
    "Subtract the two one-sided derivatives at the common price. Only the target difference remains, multiplied by the adjustment speed. Here it gives 0.35 × 20 = 7 units per month."
  ],
  "M3.18": [
    "Find the characteristic roots of y″ − 4y = 0 using y = exp(rt).",
    "The common exponential cancels and leaves r² − 4 = 0. The independent modes are exp(2t) and exp(−2t)."
  ],
  "M3.19": [
    "What is the Wronskian of exp(−t) and exp(−3t) at zero?",
    "The two state columns are (1, −1) and (1, −3). Their determinant is −2, so every pair of initial values determines unique coefficients."
  ],
  "M3.20": [
    "What fraction of the surviving cohort are adults at their peak?",
    "The peak condition is 0.4J = 0.2A, hence A = 2J. Adults form two thirds of the surviving cohort."
  ],
  "M3.21": [
    "How does doubling the initial seed count change the peak time?",
    "It doubles the seedling curve to 600t exp(−0.4t). The derivative still changes sign at 2.5 months, so peak height doubles at the same time."
  ],
  "M3.22": [
    "For a double root r, find a solution starting at zero with slope one.",
    "The function t exp(rt) has the required data. Applying D − r once gives exp(rt) and applying it again gives zero."
  ],
  "M3.23": [
    "Where does the orbit of y″ + 4y = 0 starting at (1,0) first cross the velocity axis?",
    "The solution is cos(2t). At t = π/4 its position is zero and its velocity is −2, so the first crossing is (0, −2)."
  ],
  "M3.24": [
    "At y(0) = 2, which velocity suppresses the growing mode of y″ + y′ − 6y = 0?",
    "The stable line is v = −3y. Set v(0) = −6 and obtain y = 2 exp(−3t)."
  ],
  "M3.25": [
    "Does the motion with roots 3 ± 2i repeat after π time units?",
    "The sine and cosine repeat, but the exponential multiplies the position and velocity by exp(3π). Only the zero solution returns to its initial state."
  ],
  "M3.26": [
    "For y = (1 + Bt)exp(−t), which B makes the solution start from rest?",
    "Differentiation gives y′(0) = B − 1. Set B = 1. The resulting solution decreases for all positive times."
  ],
  "M3.27": [
    "Are two roots with zero real part enough to guarantee bounded motion?",
    "No. A double zero root gives y = A + Bt, which grows without bound for nonzero B. Distinct purely imaginary roots give bounded oscillations."
  ],
  "M3.28": [
    "At unit frequency, which damping ratio gives a repeated root?",
    "The discriminant is 4(ζ² − 1). For positive damping the repeated root occurs at ζ = 1 and equals −1."
  ],
  "M3.29": [
    "Why does the amplitude factor exceed 1 for the inventory path?",
    "The cosine coefficient is 1 and the sine coefficient is 1/√15. The length of this coefficient pair is 4/√15, about 1.033."
  ],
  "M3.30": [
    "How long after the first shortage does the next positive maximum occur?",
    "Adjacent extrema are separated by π/ωd. With ωd = √15/4 this is 4π/√15, about 3.24 time units."
  ],
  "M3.31": [
    "What does a ratio of 0.197 between consecutive positive peaks imply?",
    "The logarithmic decrement is ln(1/0.197) ≈ 1.625. Dividing by √(4π² + 1.625²) gives a damping ratio near 0.25."
  ],
  "M3.32": [
    "Why can one particular solution be replaced by another?",
    "The difference solves the homogeneous equation. Its two constants can be absorbed into the homogeneous correction."
  ],
  "M3.33": [
    "What trial fits y″ − 2y′ + y = exp(t)?",
    "The polynomial (r − 1)² has a double root at 1. Try At² exp(t). Applying the operator gives 2A exp(t), so A = 1/2."
  ],
  "M3.34": [
    "Why does the particular solution include a constant when the input is t²?",
    "Differentiation of the quadratic and linear terms produces constants. Matching the constant coefficient requires 2A + B − 2C = 0, giving C = −3/4."
  ],
  "M3.35": [
    "At rest at the origin, how does the vector field depend on the clock?",
    "For the input t², the state derivative at (0,0) is (0,t²). It vanishes at time zero and equals (0,4) at time two."
  ],
  "M3.36": [
    "Why does the oscillator grow despite purely imaginary roots?",
    "The input exp(3t) generates exp(3t)/13. Every homogeneous correction remains bounded, so the growing term is forced."
  ],
  "M3.37": [
    "Find the amplitude of the periodic part of y″ + y′ − 2y = sin t.",
    "The cosine and sine coefficients are −1/10 and −3/10. Their Euclidean length is √10/10."
  ],
  "M3.38": [
    "For zero starting position, what velocity gives a bounded response?",
    "Cancel the growing mode. A decaying coefficient of 0.1 cancels the initial position of the periodic part. The initial slope is −0.3 − 0.2 = −0.5."
  ],
  "M3.39": [
    "What distinguishes the rest responses to cos t and cos 2t for natural frequency 2?",
    "The first is bounded by 2/3. The second is t sin(2t)/4 and attains successively larger magnitudes because the input matches the natural frequency."
  ],
  "M3.40": [
    "For angular frequencies 1.8 and 2, when does the slow modulation first vanish after zero?",
    "The half-difference is 0.1. The first positive zero of sin(0.1t) is at 10π."
  ],
  "M3.41": [
    "Why does the largest flock occur after the arrival rate has peaked?",
    "At peak arrivals the flock is still gaining birds. The maximum comes when arrivals fall to equal departures, about 1.54 months later in the settled cycle."
  ],
  "M3.42": [
    "Why is the forcing amplitude 6k when the outdoor swing is six degrees?",
    "Expanding T′ = k(Q − T) gives T′ + kT = kQ. Multiplication by k changes the amplitude of the rate input to 6k."
  ],
  "M3.43": [
    "Test both B = −1 and B = 1 in B′ = (r − φ)B − s₀ for r = 0.03, φ = 0.05 and s₀ = 0.02. Which is an equilibrium?",
    "The derivative is −0.02B − 0.02. Substituting B = −1 gives zero. At B = 1 the derivative is −0.04."
  ],
  "M3.44": [
    "At a target of 60 per cent of GDP and an interest-growth gap of 2 percentage points, what surplus balances the ratio?",
    "The required annual surplus is 0.02 × 0.60 = 0.012 of GDP, or 1.2 per cent. A feedback coefficient above 0.02 makes deviations decay."
  ],
  "M3.45": [
    "Why does the old rule fail to maintain the target when the gap rises to 0.04?",
    "At B = 0.60 the required surplus doubles to 0.024. The rule still provides only 0.012. Its unchanged slope stabilises the new ratio at 1."
  ],
  "M3.46": [
    "At a herd size of 800 and a capacity of 1,000, what fraction of the linear growth term is discarded?",
    "In hundreds the displacement is −2. The quadratic term has magnitude 0.4 against a linear magnitude of 2. Their ratio is 20 per cent."
  ],
  "M3.47": [
    "Why exclude 1811, 1821 and 1831 from the error comparison?",
    "Both fits reproduce these three counts exactly by construction. The remaining 18 test interpolation. Their mean absolute errors are 1,046.47 people for the linear fit and 965.33 for the logistic fit."
  ],
  "M3.48": [
    "Which new observations would test a proposed migration mechanism?",
    "Measure births, deaths and net migration over the same period. Those observations distinguish flows that a single net change cannot separate. A later census would also test extrapolation."
  ],
  "M4.01": [
    "Where does annual recruitment equal the catch of 80?",
    "Solve 0.6N − 0.001N² = 80. The factors (N − 200)(N − 400) give two stocks. Between them recruitment exceeds the quota."
  ],
  "M4.02": [
    "What exponent turns y′ + py = qy³ into a linear equation?",
    "Use v = y⁻² on a nonzero branch. Its derivative is −2y⁻³y′, giving v′ − 2pv = −2q. Check y = 0 separately."
  ],
  "M4.03": [
    "For the substitution v = y², which initial values give v(1) = 1?",
    "The transform is v = y². Both 1 and −1 give v(1) = 1. Their original solutions have opposite signs throughout the common interval."
  ],
  "M4.04": [
    "Can the upper branch include x = 0.8?",
    "The square root tends to zero there. The term 2x/y becomes undefined, so the endpoint is excluded."
  ],
  "M4.05": [
    "What is the initial transformed value when y(1) = −8?",
    "The real cube root of −8 is −2. Its reciprocal is −1/2, so the integration constant in v = x + Cx² is −3/2."
  ],
  "M4.06": [
    "What did division by y raised to the power 4/3 discard?",
    "It excluded y = 0. Substitution verifies this solution. Local uniqueness for positive x prevents any other solution from touching it."
  ],
  "M4.07": [
    "How does doubling investment affect the steady stock when the exponent is one half?",
    "The steady stock is the square of the ratio of investment coefficient to effective loss rate. Doubling the coefficient multiplies steady capital by four."
  ],
  "M4.08": [
    "What is capital when the square-root gap has halved from its initial value of 2?",
    "The square root has risen from 1 to 2 on its way to 3. Capital equals 4, leaving a gap of 5 from the target of 9."
  ],
  "M4.09": [
    "Why do both signs of the inverse square root appear?",
    "The transformed variable 1/y² cannot retain the sign. Both choices solve the equation on 0 < x < 2. Positive initial data select the positive branch."
  ],
  "M4.10": [
    "Why does the positive branch turn at x = 3/2?",
    "At a stationary point x³y² = 2. The solution gives x³y² = 1/(2 − x). Equating the two gives 3/2 and the slope changes from negative to positive."
  ],
  "M4.11": [
    "With D′ = 0.2D − 0.04D², what is the slope of 1/D at D = 2?",
    "The stock changes at 0.24 per year. The reciprocal changes at −0.24/4 = −0.06, also given by 0.04 − 0.2/2."
  ],
  "M4.12": [
    "Does a debt level starting at 8 ever reach 4?",
    "The level tends to 5 from above. Its reciprocal increases from 0.125 toward 0.2 and never reaches 0.25."
  ],
  "M4.13": [
    "Which population reaches 400 first when both start at 200?",
    "With capacity 600 and growth rate 0.3, the squared crowding term gives about 3.09 years. The logistic model takes about 4.62 years."
  ],
  "M4.14": [
    "How does a fixed quota change the equation for the reciprocal stock?",
    "Differentiating z = 1/N multiplies the catch term −h by −1/N². This gives hz², so the reciprocal equation remains nonlinear."
  ],
  "M4.15": [
    "For a Riccati equation with continuous coefficients, which solution passes through a point on the known solution?",
    "The reciprocal difference is undefined. Uniqueness gives the reference solution itself."
  ],
  "M4.16": [
    "Which constant solution corresponds to u = −1/3 when y = 1 + 1/u?",
    "It gives y = −2. The other constant solution y = 1 must be included separately."
  ],
  "M4.17": [
    "How fast does the solution approach −2 as x grows?",
    "Subtract −2 from 1 − 3x³/(x³ + 2). The gap is 6/(x³ + 2), which decays as 6/x³."
  ],
  "M4.18": [
    "When does the solution starting at 3 diverge for y′ = (y − 1)²?",
    "The reciprocal difference starts at 1/2 and declines at unit speed. It reaches zero at t = 1/2."
  ],
  "M4.19": [
    "Why is the integrating factor one for the third Riccati example?",
    "With the reference −1/x the coefficient is 2(−1/x) + 2/x = 0. Hence u′ = −1, so u = C − x."
  ],
  "M4.20": [
    "What is the slope at x = 1 for the branch through (1,0)?",
    "The derivative is 1/x² + 1/(2 − x)². At 1 it equals 2. Substituting y = 0 into the original rate gives the same value."
  ],
  "M4.21": [
    "For y′ = y² − 1 and y(0) = 0, can the solution reach −1 at finite time?",
    "The solution is −tanh t. It approaches −1 as time grows. Local uniqueness also prevents it from meeting the constant solution."
  ],
  "M4.22": [
    "For y′ = y² − 1, how long does the solution starting at 2 last?",
    "The transformed solution is −1/2 + 3 exp(−2t)/2. Its first zero gives t = ln(3)/2, about 0.549."
  ],
  "M4.23": [
    "Why is the error variance nonnegative?",
    "It is the expectation of the squared estimation error for an unbiased estimate. Squaring gives a nonnegative quantity on every path."
  ],
  "M4.24": [
    "How does doubling observation noise intensity affect the gain at fixed variance?",
    "With c and P fixed, L = cP/R halves. The long-term variance can also change when the filter runs with the new noise intensity."
  ],
  "M4.25": [
    "Why does a variance starting at zero increase?",
    "At P = 0 the variance derivative equals the process intensity q = 1. The filter cannot preserve exact knowledge of a state subject to new noise."
  ],
  "M4.26": [
    "Why can a lake support 700 fish with a natural capacity of 600?",
    "At 700, natural change is −70 fish per year. The annual inflow of 70 balances the loss at the new equilibrium."
  ],
  "M4.27": [
    "A lake in equilibrium at 200 fish loses one fish. Can it recover under the same fixed quota?",
    "A stock of 199 lies below the unstable threshold. The fixed catch then exceeds natural recruitment, so the deterministic path declines further."
  ],
  "M4.28": [
    "Why does the stock starting at 150 disappear before the straight-line estimate?",
    "Recruitment falls as the stock falls, increasing the net loss. The exact depletion time is 5 ln(5/2), about 4.58 years."
  ],
  "M4.29": [
    "When is the ray y = mx a solution of y′ = F(y/x)?",
    "Substitution gives slope m on the left and F(m) on the right. Equality requires F(m) = m in the domain of F."
  ],
  "M4.30": [
    "How can the Bernoulli solution be checked using a ratio?",
    "Divide y² + 4x² = 5x³ by x². The result is (y/x)² + 4 = 5x, the same equation obtained by separating the ratio."
  ],
  "M4.31": [
    "Can transformed observations of 4 + (y/x)² identify the sign of y?",
    "The sign disappears in the square. A signed original observation or initial value is needed to choose the branch."
  ],
  "M4.32": [
    "Where does the nonzero solution through (1,1) cease to exist on the right?",
    "Its denominator is 1 − ln x. The first positive zero to the right of 1 is e. The original coefficients remain regular there."
  ],
  "M4.33": [
    "Why is the line y = −x excluded from y′ = y/(x + y)?",
    "The denominator vanishes. In ratio coordinates this is v = −1. It is not a stationary ratio."
  ],
  "M4.34": [
    "Where does x = y(1 + ln(−y)) have a vertical tangent for negative y?",
    "Set dx/dy = 2 + ln(−y) equal to zero. This gives y = −exp(−2) and x = exp(−2), on the forbidden diagonal."
  ],
  "M4.35": [
    "Why does the positive square-root slope have no invariant ray?",
    "The required equality √(1 + v²) = v would imply 1 = 0 after squaring. The ratio increases throughout its domain."
  ],
  "M4.36": [
    "How does the parameter v recover the initial point?",
    "At v = 0 the integral H vanishes. Then x = exp(0) = 1 and y = vx = 0. The slope there is 1."
  ],
  "M4.37": [
    "For y′ = y/x − x/y and y(1) = 1, where does the positive branch end on the right?",
    "The squared ratio 1 − 2 ln x vanishes at √e. The original slope contains x/y, so this endpoint cannot be included."
  ],
  "M4.38": [
    "Can y increase while y/x decreases?",
    "Yes. For 0 < x < 1 on this branch the ratio exceeds one and is falling, while y′ = v − 1/v is positive."
  ],
  "M4.39": [
    "What does a doubling of X and a rise of Y by a factor √2 identify?",
    "The ratio of logarithmic changes is 1/2. This determines b/a but does not fix a or b without elapsed time."
  ],
  "M4.40": [
    "For y′ = y/x + (y/x)², how are the two transformed variables related?",
    "If z = 1/y and v = y/x then xz = 1/v. Both methods give the same derivative −1/x for this expression."
  ],
  "M4.41": [
    "Why take a second stock count when the initial catch is the same?",
    "At 250 fish both rules have slope 7.5 fish per year. After five years the fixed quota gives about 295 fish and proportional harvesting gives about 272. A later count distinguishes the paths."
  ],
  "M5.01": [
    "If 20 fish per year move from B to A on balance, how does migration change the initial total rate?",
    "It adds 20 to A and subtracts 20 from B. The rates become 7.5 and −12.5 fish per year. Their sum is still −5."
  ],
  "M5.02": [
    "Can the total of 400 fish determine its own derivative?",
    "No. A split of 200 and 200 gives zero change. A split of 150 and 250 gives a loss of five fish per year under the same rules."
  ],
  "M5.03": [
    "With 800 animals in the west and 200 in the east, what are the gross and net westward flows?",
    "Eight animals per year enter the west and 48 leave it. The net westward rate is −40 animals per year."
  ],
  "M5.04": [
    "How can the adult count rise by 240 per year while the whole cohort shrinks?",
    "Maturation transfers 240 juveniles per year into adulthood at the start. Only mortality changes the total, initially by −120 per year."
  ],
  "M5.05": [
    "Where does the rate of maturation appear in the juvenile column?",
    "It contributes −0.4 to the juvenile row and +0.4 to the adult row. The additional juvenile mortality of 0.2 makes the diagonal entry −0.6."
  ],
  "M5.06": [
    "Does a seasonal rate make the reserve equations nonlinear?",
    "A prescribed rate depending only on time still multiplies the state linearly. A rate depending on the current population can produce a nonlinear term."
  ],
  "M5.07": [
    "What initial state corresponds to y(0) = 3 and y′(0) = −1?",
    "Using position followed by velocity gives the column (3, −1). The first equation must read x₁′ = x₂."
  ],
  "M5.08": [
    "Why must we specify the initial derivative when we eliminate the juveniles?",
    "The adult count alone loses the juvenile count. Recover the missing datum from A′(0) = 0.4J(0) − 0.2A(0)."
  ],
  "M5.09": [
    "Why do two trajectories on the same line fail to describe every initial state?",
    "Their initial vectors span only one direction. No choice of coefficients can reach an initial vector outside that line."
  ],
  "M5.10": [
    "If two solutions have the same input, what equation does their difference satisfy?",
    "Subtract their equations. The inputs cancel and the difference z solves z′ = Mz."
  ],
  "M5.11": [
    "Why is the zero vector excluded as an eigenvector?",
    "Every matrix maps zero to zero. That identity imposes no condition on the growth rate and supplies no direction for a solution."
  ],
  "M5.12": [
    "For the matrix with rows (4, 2) and (3, −1), which direction decays?",
    "Multiplying (1, −3) by the matrix gives (−2, 6), which is −2 times the original vector. Its amplitude decays as exp(−2t)."
  ],
  "M5.13": [
    "For the matrix on slide 22, why does (2, 0, 1) fail at λ = 3?",
    "The middle component of the product is −4. It must be zero. Replacing the last entry by −1 makes the two terms cancel."
  ],
  "M5.14": [
    "How much of (800, 200) lies in the decaying direction (1, −1)?",
    "Subtract the equilibrium (400, 600). The difference is (400, −400), so its coefficient is 400."
  ],
  "M5.15": [
    "When is the western excess one quarter of its initial value?",
    "Solve exp(−0.1t) = 1/4 to obtain 10 ln 4, about 13.86 years. West then holds 500 animals."
  ],
  "M5.16": [
    "For constant M, what is the initial value of the matrix exponential and what is its derivative at zero?",
    "The constant term is the identity matrix and the linear term is tM. Hence the initial value is I and the initial derivative is M."
  ],
  "M5.17": [
    "What distinguishes a point in the phase plane from a point on a time series?",
    "A phase point records both state coordinates at one instant. Time is implicit and arrows indicate increasing time."
  ],
  "M5.18": [
    "At a point with x′ = 0 and y′ positive, which way does the trajectory move?",
    "The velocity has no horizontal component. It points straight up at that instant."
  ],
  "M5.19": [
    "For x′ = −3x and y′ = −y, what is the final approach direction when y starts nonzero?",
    "The ratio x/y decays by a factor exp(−2t). The path becomes tangent to the vertical axis at the origin."
  ],
  "M5.20": [
    "For x′ = 5x and y′ = −2y, which initial states reach the origin in the limit?",
    "Exactly those with x₀ = 0. Every nonzero horizontal component grows exponentially."
  ],
  "M5.21": [
    "If the growing coefficient is 0.001 and the decaying coefficient is 1, when are their magnitudes equal?",
    "Solve 0.001 exp(5t) = exp(−2t). The crossing is at ln(1000)/7, roughly 0.987 time units."
  ],
  "M5.22": [
    "What does an eigenvalue 4 + 3i tell us about the corresponding exponential?",
    "Its modulus grows as exp(4t) and its phase advances by three radians per time unit. A full turn takes 2π/3 time units."
  ],
  "M5.23": [
    "What are the two initial vectors obtained from the real and imaginary parts of (1, i)?",
    "They are (1, 0) and (0, 1). They already form a basis, so both real solutions are needed."
  ],
  "M5.24": [
    "Which parameter changes a centre into a stable spiral for z′ = (a + 3i)z?",
    "Any negative a makes the radius decay as exp(at). The angular frequency stays at three."
  ],
  "M5.25": [
    "Do two equal eigenvalues always produce a factor of t?",
    "No. A scalar multiple of the identity has two independent directions in the plane. A defective matrix has only one and requires a second construction."
  ],
  "M5.26": [
    "For H on slide 51, what does (H + 0.4I) do to (1, 0)?",
    "It returns (0, 0.3). Applying the same matrix once more gives zero."
  ],
  "M5.27": [
    "What limit replaces (1 − exp(−ht))/h as h tends to zero?",
    "For fixed t, the exponential expansion gives t. The limit generates the factor multiplying the common exponential."
  ],
  "M5.28": [
    "A matrix has trace −4 and determinant 3. What type of equilibrium does it have?",
    "The polynomial is λ² + 4λ + 3. The roots are −1 and −3, so the origin is a stable node."
  ],
  "M5.29": [
    "Classify the linear system with eigenvalues a ± 3i at a = 0.",
    "The trace vanishes and the determinant is nine. The linear motion is periodic with period 2π/3."
  ],
  "M5.30": [
    "For the matrix with rows (−2, 1) and (−5, 2), what are the trace and determinant?",
    "They are zero and one. The eigenvalues are ±i and every nonzero orbit is a closed ellipse."
  ],
  "M5.31": [
    "If both modes decay, must every component decrease from the start?",
    "No. Transfer from a large component can make another component rise temporarily. In the example the receiving component peaks at ln 2."
  ],
  "M5.32": [
    "For a single lake with f(N) = 0.6N − 0.001N² − 80, what are the slopes at 200 and 400?",
    "The derivative is 0.6 − 0.002N. It gives +0.2 at the lower threshold and −0.2 at the upper equilibrium."
  ],
  "M5.33": [
    "Why does the rate constant for a tank equal the flow divided by the volume?",
    "The outflow carries the current concentration x/V. Multiplying by the volume flow r gives the salt flux rx/V, so r/V is a rate per minute."
  ],
  "M5.34": [
    "At the peak in tank 3, how do the two masses in tanks 2 and 3 compare?",
    "The balance 0.25x₂ = 0.20x₃ gives x₃ = 1.25x₂. Equal fluxes need not mean equal masses."
  ],
  "M5.35": [
    "If the closed system contains 15 pounds and volumes are 50, 25 and 50 gallons, what is the equilibrium distribution?",
    "At equilibrium the concentration is 15/125 = 0.12 pounds per gallon throughout. The three masses are 6, 3 and 6 pounds."
  ],
  "M5.36": [
    "A line of three habitats has symmetric movement at rate 0.1 along each edge. What is the equilibrium for 900 animals?",
    "Equal neighbouring counts give zero net movement on each edge. The equilibrium is (300, 300, 300)."
  ],
  "M5.37": [
    "What initial redistribution isolates the fast mode while keeping 900 animals?",
    "For example, start at (200, 500, 200). Subtracting (300, 300, 300) leaves 100 times (−1, 2, −1)."
  ],
  "M5.38": [
    "What birth rate per adult balances mortality for a population with twice as many adults as juveniles?",
    "With A = 2J, births bA must equal 0.2(J + A). Hence b = 0.3 per year."
  ],
  "M5.39": [
    "At b = 0.3, which weighted count stays constant even while the total changes?",
    "Differentiate 2J + 3A. The coefficients of J and A both cancel. This conserved quantity fixes the final level."
  ],
  "M5.40": [
    "For 60 arrivals per year on average and a per capita exit rate of 0.5 per year, find the mean count over one cycle of the periodic solution.",
    "Over one complete periodic year the net change vanishes. The mean count is 60/0.5 = 120."
  ],
  "M5.41": [
    "In a closed SIR model, where do individuals go once they leave the infectious compartment?",
    "They enter the removed compartment R. They remain part of the total S + I + R."
  ],
  "M5.42": [
    "Does adding a compartment between S and I destroy conservation?",
    "No. Its incoming flow is subtracted from S and its outgoing flow is added to I. Both terms cancel in the full balance."
  ],
  "M5.43": [
    "For x′ = x(1 − y) and y′ = y(x − 1), which population grows at (1.2, 1)?",
    "The prey rate is zero and the predator rate is 0.2. The path moves upward at the prey maximum."
  ],
  "M5.44": [
    "Why do imaginary eigenvalues alone fail to establish periodic motion in a nonlinear system?",
    "The neglected terms can change the radius. Here an additional conserved quantity confines positive solutions to closed curves."
  ],
  "M5.45": [
    "Why is (200, 200) an equilibrium even when fish move between lakes?",
    "At 200 fish recruitment equals the catch in each lake. Equal stocks also give equal transfers, so both net rates vanish."
  ],
  "M5.46": [
    "At q = 200 and m = 0.2, what are the two linear rates?",
    "The common rate is +0.2 per year and the difference rate is −0.2. The equilibrium is a saddle."
  ],
  "M5.47": [
    "At fixed mean stock q, how much recruitment is lost when the two stocks are q − d and q + d?",
    "Expanding the two quadratic terms gives 2G(q) − 0.002d². At d = 50 the loss is five fish per year."
  ],
  "M5.48": [
    "At year ten the nonlinear model gives about 329 fish. Find the error in the linear prediction of 400.",
    "The linear model overestimates the total by about 71 fish. Its stable direction misses the loss of recruitment caused by the initial imbalance."
  ],
  "M6.01": [
    "What are the units of the number 300 in the gradual release? How many fish have entered after 18 months?",
    "It is a rate in fish per year. Over 1.5 years the hatchery releases 300 × 1.5 = 450 fish. The other 150 have yet to enter the lake."
  ],
  "M6.02": [
    "If time is in years and s = 0.5 per year, how much weight does a reading at year four receive relative to one at year two?",
    "The ratio is exp(−0.5 × (4 − 2)) = exp(−1), about 0.368. The weight depends on the time difference."
  ],
  "M6.03": [
    "For f(t) = exp(2t), why does substituting s = 1 into 1/(s − 2) give an impossible answer for the integral?",
    "The integrand becomes exp(t), so the integral diverges. The value −1 comes from evaluating the rational expression outside its region of convergence."
  ],
  "M6.04": [
    "Do two inputs that differ only at the instant t = 2 necessarily have different transforms?",
    "No. Changing one value leaves every defining integral unchanged. At a switch the model must specify the value by a separate convention."
  ],
  "M6.05": [
    "For real s greater than zero, what is the transform of 3t² − 2t?",
    "The power formula gives 3 × 2/s³ − 2/s². At s = 1 the weighted integral is 4."
  ],
  "M6.06": [
    "What is the inverse of 5/(s² + 9) for a causal signal?",
    "The sine with frequency 3 has numerator 3. Multiplying it by 5/3 gives the desired inverse, (5/3) sin(3t)."
  ],
  "M6.07": [
    "Which way does the pole of 1/(s + 1) move when the time signal is multiplied by exp(−3t)?",
    "Replace s by s + 3. The pole moves from −1 to −4 because the time signal decays four times as fast as exp(−t)."
  ],
  "M6.08": [
    "How can a nonzero transform with two simple poles have an inverse that starts at zero?",
    "The two exponential coefficients can sum to zero. For 5/((s + 1)(s + 2)) the coefficients are 5 and −5."
  ],
  "M6.09": [
    "The inverse of (3s + 7)/(s(s + 1)) tends to 7. What value does it take at zero?",
    "Its inverse is 7 − 4 exp(−t), so the initial value is 3. The transient contributes −4 at zero and disappears in the long run."
  ],
  "M6.10": [
    "Can (s² + 3s + 5)/(s + 1) be the transform of an ordinary piecewise continuous function of exponential order?",
    "No. Division gives s + 2 + 3/(s + 1). The polynomial grows as s increases, whereas an ordinary transform under these assumptions tends to zero."
  ],
  "M6.11": [
    "Why begin with a linear numerator over s² + 1 if the coefficient of s eventually vanishes?",
    "A real quadratic allows both a sine and a cosine term. Matching coefficients decides whether either contribution vanishes."
  ],
  "M6.12": [
    "What change in the denominator introduces a ramp into the inverse of a rational function?",
    "A genuine double pole at zero contributes a nonzero multiple of 1/s². Its inverse is a multiple of t."
  ],
  "M6.13": [
    "Let F(s) have a double pole at −1 and set R(s) = (s + 1)²F(s). What do R(−1) and R′(−1) recover?",
    "R(−1) is the coefficient of the double term. Its derivative at −1 gives the coefficient of the simple term at that pole."
  ],
  "M6.14": [
    "For x(0) = 2 and x′(0) = −1, what is the transform of x″?",
    "Applying the derivative rule twice gives s²X(s) − 2s + 1. The final plus sign comes from subtracting the negative initial velocity."
  ],
  "M6.15": [
    "Why does the transform of t sin(2t) have a squared denominator?",
    "Multiplication by t gives minus the s derivative. Differentiating 2/(s² + 4) and changing the sign gives 4s/(s² + 4)²."
  ],
  "M6.16": [
    "For x′ + 2x = 4, suppose the initial value changes from 1 to 3. Which part of the solution changes?",
    "The equilibrium stays at 2. The transient changes from −exp(−2t) to +exp(−2t), so the solution approaches from above."
  ],
  "M6.17": [
    "For x″ − x′ − 6x = 0 with x(0) = 2, which initial velocity removes the growing mode?",
    "A pure decay would be 2 exp(−2t). It starts with velocity −4, so choosing x′(0) = −4 cancels the pole at 3."
  ],
  "M6.18": [
    "Why can an exponential sum with a negative coefficient stay positive for every t ≥ 0?",
    "Here x(t) = exp(−2t)(3 − 2 exp(−t)). The factor in parentheses is at least one, so x(t) remains positive."
  ],
  "M6.19": [
    "If x″ + 4x = 0 starts from zero with unit velocity, what are its amplitude and period?",
    "The transform is 1/(s² + 4). Its inverse is sin(2t)/2, with amplitude one half and period π."
  ],
  "M6.20": [
    "A constant force shifts the equilibrium to 2. Why does the solution of x″ + 4x = 8 keep moving?",
    "There is no damping. Relative to the new equilibrium the solution is −cos(2t), which retains its amplitude."
  ],
  "M6.21": [
    "Why is the coefficient of sin(2t) equal to 3/10 in the solution of x″ + 4x = sin(3t) from rest?",
    "The partial fraction at s² + 4 has numerator 3/5. Inverting 1/(s² + 4) divides that coefficient by 2."
  ],
  "M6.22": [
    "At t = π/2, what is the response of x″ + x = sin(2t) with zero initial data?",
    "Substitute in (2 sin t − sin(2t))/3. The second sine vanishes and the first equals one, giving 2/3."
  ],
  "M6.23": [
    "How large is x(t) = t sin(t)/2 at the times π/2 and 5π/2?",
    "The sine equals one at both instants. The values are π/4 and 5π/4, so the displacement increases by π over one cycle."
  ],
  "M6.24": [
    "For a positive natural frequency a, solve x″ + a²x = cos(at) with zero initial data.",
    "The transform is s/(s² + a²)². Differentiate the transform of sin(at) and divide by 2a to obtain x(t) = t sin(at)/(2a)."
  ],
  "M6.25": [
    "For x′ + 2x = exp(−t) with x(0) = 0, when does the output peak?",
    "The solution is exp(−t) − exp(−2t). Its derivative vanishes when exp(t) = 2. At t = ln 2 the maximum equals 1/4."
  ],
  "M6.26": [
    "At what time does the tracking error for x′ + x = t, x(0) = 0 reach 90% of its limiting value?",
    "The error t − x is 1 − exp(−t). Solving 1 − exp(−t) = 0.9 gives t = ln 10, about 2.303."
  ],
  "M6.27": [
    "Why does the coupled system have natural frequencies 1 and 2 even though the diagonal coefficients are 3 and 2?",
    "The determinant is (s² + 3)(s² + 2) − 2 = (s² + 1)(s² + 4). Its zeros give frequencies 1 and 2. Coupling changes both modes."
  ],
  "M6.28": [
    "How do the coefficients 5, −8 and 3 for X change when recovering Y = (s² + 3)X?",
    "At s² = −1, −4 and −9 multiply by 2, −1 and −6. This gives 10, 8 and −18. The constant terms cancel because 5 − 8 + 3 = 0."
  ],
  "M6.29": [
    "Why can a pole of the resolvent (sI − M)⁻¹ be absent from an observed output?",
    "The input may fail to excite that mode, or the observation may cancel it. In either case its coefficient in the output is zero."
  ],
  "M6.30": [
    "What is the inverse of exp(−3s)/(s + 2)?",
    "It is zero before time three. From time three onwards it equals exp(−2(t − 3)). The exponential starts at one when the switch closes."
  ],
  "M6.31": [
    "For x′ + x = 1 − H₂ and x(0) = 0, compare the state and its one-sided derivatives at time two.",
    "The state reaches 1 − exp(−2) and stays continuous. Its derivative decreases by one when the input stops. Thereafter the state decays exponentially."
  ],
  "M6.32": [
    "A unit impulse enters x′ + 2x at t = 1. If x(1−) = 3, what is x(1+)?",
    "Integrate over a shrinking interval around one. The bounded loss contributes zero in the limit. The jump equals the impulse area, so x(1+) = 4."
  ],
  "M6.33": [
    "If the input u is constant at 2 and the response to a unit impulse is exp(−t), what is the output from zero initial stock?",
    "Integrate 2 exp(−(t − τ)) from τ = 0 to τ = t. The answer is 2(1 − exp(−t)). It starts at zero and tends to two."
  ],
  "M6.34": [
    "Evaluate the convolution of exp(−at) and exp(−bt) when a = b.",
    "At a = b the integrand is exp(−at), independent of the integration variable. The integral is t exp(−at), the inverse of 1/(s + a)²."
  ],
  "M6.35": [
    "A hatchery supplies 100 fish per month for one month every four months. What is the average input rate?",
    "Each period supplies 100 fish. Dividing by four months gives an average of 25 fish per month. That average alone cannot determine a census count."
  ],
  "M6.36": [
    "If the initial price is 14 and the target remains 10, how long does the initial gap take to halve when the rate is 2?",
    "The gap is 4 exp(−2t). It halves after ln(2)/2, about 0.347 time units, exactly as for an initial price of 6."
  ],
  "M6.37": [
    "How long does the model K(t) = 100 − 40 exp(−t/2) take to close 95% of the original gap?",
    "The remaining fraction is exp(−t/2). Setting it equal to 0.05 gives t = 2 ln 20, about 5.99 time units."
  ],
  "M6.38": [
    "In the model π′ + π = exp(−t), π(0) = 0, what is the maximum deviation and when does it occur?",
    "The deviation is t exp(−t). Its derivative is (1 − t) exp(−t), so the unique maximum occurs at one time unit and equals 1/e."
  ],
  "M6.39": [
    "Which model closes 90% of its initial gap sooner, participation with rate 3 or trust with rate 1?",
    "The remaining fractions are exp(−3t) and exp(−t). Participation needs ln(10)/3 time units and trust needs ln(10), three times as long."
  ],
  "M6.40": [
    "For x(t) = 2 − cos(2t) we have lim sX(s) = 2 as s approaches zero from above. Why is that answer unsafe as a final value?",
    "The poles of sX at ±2i produce an undamped oscillation. The displacement keeps moving between 1 and 3. The required pole condition fails."
  ],
  "M6.41": [
    "How many adults does the model predict at year two after a single release of 600 juveniles?",
    "The adult count is 600 times the difference exp(−0.4) − exp(−1.2). This gives 221.48 expected adults, or about 221 fish."
  ],
  "M6.42": [
    "For a continuous release of 300 juveniles per year into an empty lake, how many adults are present after one year?",
    "The expected count is 300 times the integral of h from zero to one. The integral is about 0.15437 years, giving 46.31 expected adults."
  ],
  "M6.43": [
    "At year four, which ages should enter the integral for a release spread over the first two years?",
    "The oldest cohort is four and the youngest is two. Integrate h over ages two through four, then multiply by 300. Ages below two would include fish never released."
  ],
  "M6.44": [
    "Of the batch at time zero and the two-year stream, does one give more expected adults at both censuses, in years three and four?",
    "No. At year three the batch gives about 230 adults against 213. At year four the gradual schedule gives about 226 against 215. The objective must specify a date or a weighting of dates."
  ],
  "M6.45": [
    "Does the crossing of the two curves coincide with the maximum of either one?",
    "No. The batch peaks near 2.747 years, the curves cross at 3.507 years and the gradual release peaks near 3.878 years. Equality of levels and zero slope are different conditions."
  ],
  "M6.46": [
    "If the adult mortality rate is 0.2 per year, why does one released juvenile contribute 10/3 adult-years on average rather than five?",
    "The probability of reaching adulthood is 0.4/0.6 = 2/3. Conditional on maturing, the mean adult lifetime is five years. Multiplying gives 10/3 years per released juvenile."
  ],
  "M6.47": [
    "How can we verify the gradual count without using a Laplace transform?",
    "Divide the release interval into short batches and add the expected contribution of each batch at its midpoint age. Halving the time step tests convergence. A separate check integrates the two balance equations directly."
  ],
  "M6.48": [
    "If the census is fixed at year four and the full batch may be delayed, when should the hatchery release the fish?",
    "The age that maximises h is ln(3)/0.4, about 2.747 years. Release the batch at 4 − 2.747 = 1.253 years, assuming no cost or mortality before release."
  ],
  "M7.01": [
    "Can closing one channel disconnect the four lakes?",
    "No. Every channel lies on a cycle. The remaining edges of that cycle still connect its endpoints."
  ],
  "M7.02": [
    "A gate allows travel only from C to A on their shared channel. Which adjacency entry becomes zero?",
    "The single undirected channel becomes an arc from C to A. The adjacency entry in row A, column C becomes zero."
  ],
  "M7.03": [
    "How many entries equal one in the original adjacency matrix?",
    "Ten. Each of the five undirected edges contributes two symmetric entries."
  ],
  "M7.04": [
    "After closing A–D, what is the new mean degree?",
    "Four edges contribute eight endpoints. Dividing by four vertices gives a mean degree of two."
  ],
  "M7.05": [
    "How many shortest paths lead from C to D before maintenance?",
    "There are two, through A and through B. Each has length two."
  ],
  "M7.06": [
    "Why does the first discovery give a shortest route in breadth-first search?",
    "The queue exhausts every layer of smaller distance before it expands the next. A shorter predecessor would already have discovered the vertex."
  ],
  "M7.07": [
    "How many edges does a spanning tree of the lake graph contain?",
    "Three. Starting from one vertex, each of the three additions reaches one previously unseen vertex."
  ],
  "M7.08": [
    "If five fish move from A to B, which components of the population vector change?",
    "A loses five and B gains five. The total is unchanged because the signed incidence column sums to zero."
  ],
  "M7.09": [
    "With 30 vertices and edge probability 0.05, how many edges do we expect?",
    "There are 435 possible unordered pairs. Multiplying by 0.05 gives 21.75 expected edges."
  ],
  "M7.10": [
    "What does random pairing of half-edges preserve?",
    "Every vertex receives its prescribed degree, counting a loop twice. The construction may create loops or parallel edges."
  ],
  "M7.11": [
    "Calculate the sum of the six pairwise distances after A–B closes.",
    "It rises from seven to eight. Only A and B acquire a longer shortest route."
  ],
  "M7.12": [
    "How can a time-stamped record give both the share of visits and the share of time at A?",
    "Divide visits to A by all visits. For the time share, divide the hours in A by all observed hours, including any partial visits at the endpoints."
  ],
  "M7.13": [
    "Given an arrival at A, how likely is it that the fish came from C?",
    "Among the three equally likely arrivals BA, CA and DA, one starts at C. The conditional probability is one third."
  ],
  "M7.14": [
    "If two independent fish each reach D with probability one half, what is the probability that at least one arrives?",
    "The probability of two failures is one quarter. Its complement is three quarters."
  ],
  "M7.15": [
    "From C a fish cannot reach D in one crossing and first reaches D in two with probability 1/3. Find the probability that it needs at least three crossings.",
    "The only earlier arrival is at crossing two. Its complement has probability 1 − 1/3 = 2/3."
  ],
  "M7.16": [
    "What is the standard deviation of a fair zero-or-one observation?",
    "Its variance is one quarter. The standard deviation is the square root, one half."
  ],
  "M7.17": [
    "If 600 independent fish each have probability 0.25 of being in A, what is the variance of the count?",
    "Add the 600 indicator variances. The result is 600 times 0.25 times 0.75, or 112.5."
  ],
  "M7.18": [
    "If each independent trial succeeds with probability 0.2, how many trials are expected until the first success?",
    "The expected count including the successful trial is 1/0.2, or five."
  ],
  "M7.19": [
    "At rate one half per hour, what is the probability of waiting over two hours?",
    "The survival function at two hours is exp(−1), approximately 0.368."
  ],
  "M7.20": [
    "Two channels have rates 0.1 and 0.3 per hour. How often does the first win the race?",
    "Its rate is a quarter of the total rate. The chance is 0.25 and the mean waiting time for either exit is 2.5 hours."
  ],
  "M7.21": [
    "A fish is in B at hour twelve. Can it have visited D before then?",
    "Yes. Unless D is made absorbing, the fish can leave it again. A census records its current position only."
  ],
  "M7.22": [
    "Given only the sequence of lakes, with no times or known rates, can we infer a mean visit duration?",
    "No. Doubling every exit rate at one lake preserves the destination probabilities and halves the mean visit duration. Time stamps distinguish these models."
  ],
  "M7.23": [
    "Does the Markov property require successive locations to be independent?",
    "No. A location can depend strongly on the current lake. Once that lake is given, earlier locations add no information about the next move."
  ],
  "M7.24": [
    "If today is sunny, what is the probability of rain tomorrow in the two-state model?",
    "Read the sunny row and rainy column. The probability is 0.3."
  ],
  "M7.25": [
    "Starting in rain, what is the two-day probability of sun?",
    "The paths rain to sun to sun and rain to rain to sun contribute 0.28 and 0.24. Their sum is 0.52."
  ],
  "M7.26": [
    "If a state is absorbing, how many different states can communicate with it?",
    "None besides itself. An absorbing state cannot reach a different state."
  ],
  "M7.27": [
    "For the weather chain, how much probability flows from sun to rain in equilibrium?",
    "The flux is (4/7) times 0.3, which equals (3/7) times 0.4. Both are 6/35."
  ],
  "M7.28": [
    "At equilibrium how often does a crossing follow the directed edge C to A?",
    "The stationary mass of C is 0.2 and the conditional chance of choosing A is 0.5. The product is 0.1."
  ],
  "M7.29": [
    "After A–B closes, where can a fish starting at C be after 101 crossings?",
    "Only A or B. Each crossing changes the group, and 101 is odd."
  ],
  "M7.30": [
    "How does making D absorbing turn first arrival into a matrix entry?",
    "Once the modified chain reaches D it remains there. Its probability of being at D after n moves equals the original probability of arrival by move n."
  ],
  "M7.31": [
    "Why does the identity matrix appear in the sum of transient visits?",
    "The initial observation counts as a visit at step zero. Its transition matrix is the identity."
  ],
  "M7.32": [
    "Starting at four with a fair coin and a target of ten, how likely is ruin?",
    "The success probability is 4/10. The probability of hitting zero first is 6/10."
  ],
  "M7.33": [
    "For a fair game with target ten, which starting capital gives the longest expected duration?",
    "The mean is i times (10 minus i). The maximum is 25 tosses at i equal to five."
  ],
  "M7.34": [
    "What can we estimate for a state seen only at the end of one record?",
    "We have no observed departure from it. Its transition row is unidentified unless we add information or make an explicit assumption."
  ],
  "M7.35": [
    "What signal would suggest that the previous two days matter for tomorrow’s weather?",
    "Among records with the same current weather, compare next-day frequencies for different preceding days. Check the difference on held-out data."
  ],
  "M7.36": [
    "Why is the diagonal of a generator negative for a lake with an exit?",
    "The diagonal is the negative sum of all rates leaving that state. It balances the outgoing terms so the row sum is zero."
  ],
  "M7.37": [
    "If 600 fish start at C, what is the initial rate of change of the expected count at A?",
    "Each fish has rate 1/6 per hour into A. The initial gain is 100 fish per hour, with no initial loss from A."
  ],
  "M7.38": [
    "Why can a simulated clock tick leave a fish in the same lake?",
    "The common clock dominates the local exit rate. Extra ticks are represented by self-transitions with the remaining probability."
  ],
  "M7.39": [
    "What is the mean time from A to D when all five channels are open?",
    "It is nine hours. From C we spend three hours on average before reaching A or B, so the mean from C is twelve hours."
  ],
  "M7.40": [
    "Do fewer crossings guarantee a quicker arrival if every channel keeps its rate?",
    "No. Closing A–B reduces the mean crossing count from five to four. The longer visits at A and B exactly offset the reduction."
  ],
  "M7.41": [
    "What is the chance of missing the twelve-hour deadline when A–D closes?",
    "Subtract the arrival probability from one. The result is about 63 per cent."
  ],
  "M7.42": [
    "What does the first derivative at zero of the transform of a nonnegative arrival time give?",
    "It gives the negative mean, provided the mean is finite. Differentiating exp(−sT) introduces the factor −T."
  ],
  "M7.43": [
    "With five individuals and per capita rates 0.6 and 0.4 per year, how long is the next wait on average?",
    "The total event rate is five per year. The mean wait is 0.2 years, and the next event is a birth with probability 0.6."
  ],
  "M7.44": [
    "With birth rate 0.6 and death rate 0.4, what is the eventual extinction probability from three founders?",
    "One lineage dies out with probability two thirds. Three independent lineages all disappear with probability 8/27."
  ],
  "M7.45": [
    "For one founder at equal birth and death rate 0.5 per year, what is the probability of extinction within two years?",
    "At criticality the formula is bt divided by one plus bt. Substituting b equal to 0.5 and t equal to two gives one half."
  ],
  "M7.46": [
    "With arrival rate 0.8 per minute and service rate one per minute, what is the ratio of successive stationary probabilities below capacity?",
    "Local balance gives the ratio 0.8, including the last step from four to five."
  ],
  "M7.47": [
    "If an empty habitat is colonised at twice the rate at which an occupied one is lost, what is its equilibrium occupancy?",
    "Balance arrivals into the occupied state and losses. The equilibrium probability is two thirds."
  ],
  "M7.48": [
    "How many independent zero modes would remain if lake D were isolated from the other three?",
    "Two. A vector in the kernel can have one constant value on the connected triple and another on D."
  ],
  "M7.49": [
    "Why do the rows of the heat kernel approach the same limit on this connected graph?",
    "Every nonconstant mode has a positive Laplacian eigenvalue. Its weight tends to zero but stays positive at each finite time. Each row tends to the uniform law."
  ],
  "M7.50": [
    "Does a high probability of being at the starting lake after an hour imply frequent movement between lakes?",
    "No. Some fish have yet to leave. A census at the starting lake includes these fish as well as those that left and returned."
  ],
  "M7.51": [
    "How many walks of length two start and end at A?",
    "Three. Choose any one of the three neighbours and return directly."
  ],
  "M7.52": [
    "What goes wrong if the transition row of a page with no links is left at zero?",
    "When probability reaches that row, the next update loses that mass. The transition matrix must specify a destination even there."
  ],
  "M7.53": [
    "What ranking results when the probability of following links is zero?",
    "Every update gives the restart law itself. With a uniform law the four scores are all one quarter."
  ],
  "M7.54": [
    "If the current residual is 0.00015 and the damping factor is 0.85, what upper bound follows for the current error in the sum norm?",
    "Divide by one minus the damping factor. The bound is 0.001."
  ],
  "M7.55": [
    "For damping 0.8, how many link choices occur on average before a restart?",
    "A geometric number of failures before the first restart has mean 0.8 divided by 0.2, or four link choices."
  ],
  "M7.56": [
    "Can two readers rank the same pages differently without changing any hyperlinks?",
    "Yes. Different restart laws assign different weights to the walks starting at each page."
  ],
  "M7.57": [
    "Why is the stationary distribution uninformative about differences between initial ratings in this example?",
    "Every live rating can reach the only absorbing state. The limiting distribution therefore puts all mass on default whatever the initial rating."
  ],
  "M7.58": [
    "An index starts at 100, rises by 3 per cent and then falls by 2 per cent. Find its final value.",
    "Multiplication gives 100 times 1.03 times 0.98, or 100.94. Adding the rates would give 101."
  ],
  "M7.59": [
    "Why can a single long path be poor evidence for transitions among temporary states?",
    "After absorption every subsequent observation repeats the absorbing state. Independent restarts supply fresh observations before absorption."
  ],
  "M7.60": [
    "What is the chance that a juvenile dies before maturing under the rates from Module 06?",
    "Juvenile death has rate 0.2 and maturation has rate 0.4. The chance of death first is 0.2 divided by 0.6, or one third."
  ],
  "M7.61": [
    "How can a count have a mean of 215.17 if no survey reports a fractional fish?",
    "The mean averages across all possible integer counts weighted by their probabilities. A single census always gives an integer."
  ],
  "M7.62": [
    "If the batch and gradual releases share a common environmental shock, can we multiply their marginal count probabilities?",
    "No. A shared shock can make the counts dependent. We would need their joint law or a model conditional on the shock."
  ]
};
