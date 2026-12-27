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
    "It gives 3i + 4i² = −4 + 3i, a quarter turn counterclockwise."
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
    "The modulus is √2 and the point is in the second quadrant. One argument is 3π/4."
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
    "If w = 1/(1 + it), then the distance from w to 1/2 is 1/2. The point 0 is approached as the magnitude of t grows."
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
    "All positive real multiples of 1 + i have argument π/4 modulo 2π."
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
    "A finite sample alone leaves the later iterates undetermined. An escape test or an independent bound can settle a case."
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
    "For f(y) = 2√|y| the difference quotient from 0 to h is 2/√h for h positive. The Lipschitz bound fails, and each waiting time gives a distinct solution."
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
    "What is the normalized gap at scaled time 1 for u′ = −u and u(0) = 1?",
    "The normalized gap is exp(−1), about 0.368."
  ],
  "M2.26": [
    "What changes when per capita growth falls from r to r − bP?",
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
    "What happens at a withdrawal of 2.5?",
    "The two roots merge at P = 5. The net rate is −(P − 5)²/10, so the equilibrium attracts only from above."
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
    "How does the linearized return time change when δ moves from −1 to −0.1?",
    "The return time 1/|δ| grows from 1 to 10 in the scaled time units."
  ],
  "M2.38": [
    "Why can the potential only decrease or stay constant along a trajectory?",
    "For A′ = −V′(A), the chain rule gives dV/dt = −[V′(A)]², which is nonpositive."
  ],
  "M2.39": [
    "What error results from predicting 35 °C when the thermometer reads 36 °C?",
    "The course uses prediction minus observation. The error is −1 °C."
  ]
};
