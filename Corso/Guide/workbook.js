window.AMM_WORKBOOK = [
{
 "meeting":1,"title":"The image of a square","page":13,
 "given":"Multiply every point of the unit square with vertices 0, 1, 1 + i and i by z = 3 + 4i.",
 "tasks":[
  ["List the four images in order. Use the two sides from zero to decide whether the orientation is preserved.","The vertices become 0, 3 + 4i, −1 + 7i and −4 + 3i. The sides from zero are (3, 4) and (−4, 3). The second is a positive quarter turn of the first, so orientation is preserved."],
  ["Check that the new sides meet at right angles. Find the area and explain how it depends on the modulus of z.","The dot product is −12 + 12 = 0. Both lengths are 5, so the area is 25. Multiplication scales lengths by |z| and areas by |z|²."] ],
 "check":"Which multiplier undoes this transformation in a single step?",
 "options":[["3 − 4i","Multiplication by the conjugate reverses the angle and scales lengths by 5 again. The product is 25."],["(3 − 4i)/25","The product with z is (9 + 16)/25 = 1. This reverses the rotation and divides lengths by 5."],["(3 + 4i)/25","The length factor is 1/5. The rotation has the same sign as the original one, so the angles add."]],"order":[0,1,2],"correct":1
},
{
 "meeting":2,"title":"Two orbits at radius two","page":57,
 "given":"Start at z₀ = 0 and iterate zₙ₊₁ = zₙ² + c. In the first experiment use c = −2. In the second use c = 2.",
 "tasks":[
  ["Write the first four values, including the start, for each parameter. Can the first modulus alone distinguish the two cases?","For −2 the values are 0, −2, 2, 2. For 2 they are 0, 2, 6, 38. Both first iterates have modulus 2, so the first modulus alone cannot decide escape."],
  ["Prove that the first orbit stays bounded. For the other, find an inequality valid after the second step that forces divergence.","In the first orbit 2 is fixed. In the second, once x ≥ 2 the recurrence gives x² + 2 ≥ 2x. Starting with the second iterate 6, the subsequent terms at least double."] ],
 "check":"For z₀ = 0 and any complex c with |c| ≤ 2, which stopping rule is valid?",
 "options":[["Stop as soon as the modulus reaches 2.","The first orbit reaches 2 and remains bounded. Test the equality case separately."],["Declare membership after four steps inside the test disk.","At c = 0.3 + 0.6i the first crossing occurs at step 15. Four steps alone cannot establish boundedness."],["Certify escape once the modulus exceeds 2.","For |c| ≤ 2 and r = |z| > 2, the next modulus is at least r² − 2. The excess over 2 grows by at least the factor r + 2."]],"order":[0,1,2],"correct":2
},
{
 "meeting":3,"title":"Two laws with one tangent","page":95,
 "given":"A lake starts with 150 fish. Time is in years. Model A uses N′ = aN. Model B uses N′ = N(1 − N/600).",
 "tasks":[
  ["Choose a to match the initial slopes. Compare the second derivatives at t = 0.","Both initial slopes must be 112.5 fish per year. This gives a = 0.75 per year. For A the initial second derivative is 84.375 fish per year squared. For B it is (1 − 2 × 150/600) × 112.5 = 56.25."],
  ["Solve both initial value problems and forecast the two counts at year 1. Keep the unrounded values until the final step.","The solutions are 150 exp(0.75t) and 600/[1 + 3 exp(−t)]. At t = 1 they give 317.55 and 285.22 fish, a difference of about 32.33 fish."] ],
 "check":"For a separate test, take a year-one count of 300 with an error of at most 16 fish. Which forecasts remain possible?",
 "options":[["Only B","Only 285.22 lies in [284, 316]. The forecasts differ by more than 32 fish, so no interval of this width can contain both."],["Both A and B","Check the upper endpoint of the measurement interval against the exponential prediction."],["Neither A nor B","A reading with a stated error bound allows an interval of true values. Compare each forecast with that interval."]],"order":[0,1,2],"correct":0
},
{
 "meeting":4,"title":"A reciprocal and a missing solution","page":92,
 "given":"A lake has capacity 600 fish. Let u = N/600 and measure time in years. Then u′ = u(1 − u) and u(0) = 1/4. Use v = 1/u wherever the reciprocal exists.",
 "tasks":[
  ["Derive the linear equation for v, solve it and return to u. Check the initial condition by direct substitution.","Since v′ = −u′/u² = 1 − v, the initial value v(0) = 4 gives v = 1 + 3 exp(−t). Thus u = 1/[1 + 3 exp(−t)] and u(0) = 1/4."],
  ["Find when the fraction first reaches 3/4. Repeat the setup with u(0) = 0 and explain which step now fails.","At 450 fish, u = 3/4 and 3 exp(−t) = 1/3. Hence t = ln 9 years. At u(0) = 0 the reciprocal is undefined. The solution u ≡ 0 never reaches 3/4."] ],
 "check":"Which constant solution survives the substitution v = 1/u?",
 "options":[["Only u = 0","The reciprocal cannot be formed at zero. Substitute into the original equation first."],["Both equilibria","Dividing by u removes one of the two equilibria from the transformed problem."],["Only u = 1","The nonzero equilibrium becomes v = 1, which solves v′ + v = 1."]],"order":[2,1,0],"correct":2
},
{
 "meeting":5,"title":"Equilibria under a fixed quota","page":6,
 "given":"Set u = N/K and s = rt. Then du/ds = u(1 − u) − h, with h = H/(rK). Use h = 3/16 for this exercise. The two lakes on slide 6 use h = 2/9.",
 "tasks":[
  ["Find both steady stocks and draw the direction of motion on each side. Which one attracts nearby positive stocks?","The right side factors as −(u − 1/4)(u − 3/4). It is positive between the roots and negative outside. The upper stock attracts nearby stocks and the lower stock repels them."],
  ["Use the lower steady stock a to set v = 1/(u − a). Derive the new equation and identify the solution excluded by the change.","Put w = u − 1/4. Then w′ = w/2 − w². Differentiating the reciprocal gives v′ + v/2 = 1. Recover u = 1/4 separately."] ],
 "check":"At h = 1/4, which stocks close to 1/2 approach that equilibrium?",
 "options":[["The equilibrium attracts from both sides.","Check the sign just below 1/2. There the stock falls, moving away from the equilibrium."],["The equilibrium attracts only from above.","The field becomes −(u − 1/2)². A stock above 1/2 decreases towards it. A stock below 1/2 keeps falling."],["Two distinct equilibria remain.","The maximum of u(1 − u) equals the harvest. The horizontal line touches the parabola at one point."]],"order":[0,2,1],"correct":1
},
{
 "meeting":6,"title":"Sampling a resonant oscillator","page":93,
 "given":"A spring starts from rest at x(0) = 0 and obeys x″ + 4x = cos(2t). A position sensor samples at t = nπ/2 for integers n ≥ 0.",
 "tasks":[
  ["Test x = A t sin(2t). Determine A and check both initial values.","Differentiation gives x″ + 4x = 4A cos(2t), so A = 1/4. Both t sin(2t) and its first derivative vanish at zero."],
  ["Compute the state (x, x′) at π/2 and π. Suggest one change to the sensor schedule that would reveal growth.","The velocity is sin(2t)/4 + t cos(2t)/2. The states are (0, −π/4) and (0, π/2). At nπ/2, v = (−1)ⁿ nπ/4. Sample at nπ/2 + π/4 instead. Then x = (−1)ⁿ t/4."] ],
 "check":"Which statement follows from the unshifted position readings alone?",
 "options":[["Position vanishes at the sampling dates.","At each sample sin(nπ) vanishes. The speed nπ/4 grows at these same instants."],["The spring has remained at rest.","A continuous trajectory can leave zero and return between readings. Evaluate the displacement halfway through one interval."],["The spring has lost all its energy.","Kinetic energy depends on velocity. The position readings contain no direct velocity measurement."]],"order":[1,0,2],"correct":0
},
{
 "meeting":7,"title":"The stable line for a second saddle","page":41,
 "given":"Change the matrix from slides 41–42. Here x′ = x + 2y and y′ = 2x + y. Set s = x + y and d = x − y.",
 "tasks":[
  ["Find the scalar equations for s and d. Use them to draw the stable and unstable lines through the origin.","Adding gives s′ = 3s and subtracting gives d′ = −d. Suppressing the growing sum requires y = −x, the stable line. The line y = x has d = 0 and is unstable."],
  ["Compare the initial states (1, −1) and (1, −0.99). Write each sum at time t. When does the second sum reach 1?","The first sum stays zero. For the second, s(0) = 0.01. Solve 0.01 exp(3t) = 1 to find t = ln(100)/3 ≈ 1.535."] ],
 "check":"Which measurement detects the growing mode directly?",
 "options":[["x − y","The difference satisfies d′ = −d. It decays for either initial state."],["x + y","The sum projects onto the growing mode and evolves independently as exp(3t) times its initial value."],["The sign of x at the initial instant","Both initial states have a positive first coordinate. Its sign cannot distinguish these two cases."]],"order":[0,2,1],"correct":1
},
{
 "meeting":8,"title":"An interior peak and an endpoint maximum","page":125,
 "given":"In a closed SIR model the fractions satisfy s′ = −βsi, i′ = βsi − γi and r′ = γi. Set β = 0.6 and γ = 0.2 per day. Slide 127 uses a different rate ratio. Initially s = 0.98, i = 0.02 and r = 0.",
 "tasks":[
  ["Calculate all three initial derivatives and check their sum. How does the sign of i′ depend on s when i is positive?","The initial derivatives are −0.01176, +0.00776 and +0.004 per day. Their sum is zero. For positive i, the sign of i′ is the sign of βs − γ."],
  ["Find the susceptible fraction at an interior infection peak. Verify the direction in which s crosses this value.","At the peak s = γ/β = 1/3. Here s′ = −γi is negative. As s crosses downward, i′ changes from positive to negative."] ],
 "check":"Keep both rates. Start at s = 0.30, i = 0.02 and r = 0.68. When is i largest?",
 "options":[["At a later crossing of s = 1/3","The susceptible fraction starts below the threshold and cannot rise to it in this closed model."],["When r first equals i","That equality does not set the derivative of i to zero. Inspect the two flows into and out of i."],["At the initial instant","The susceptible fraction starts below 1/3 and decreases. The infectious fraction therefore decreases from the start."]],"order":[2,1,0],"correct":2
},
{
 "meeting":9,"title":"Initial displacement at resonance","page":61,
 "given":"A spring obeys x″ + 4x = cos(2t). Keep x(0) = 1 from slide 61 and change x′(0) from −1 to 0. Denote the Laplace transform of x by X(s).",
 "tasks":[
  ["Transform the equation. Separate X(s) into the contribution from the initial displacement and the contribution from the force.","The second derivative contributes s²X − s. Thus (s² + 4)X = s + s/(s² + 4), giving X = s/(s² + 4) + s/(s² + 4)²."],
  ["Invert both terms and check the initial data. Which term would remain if the spring started from rest at zero?","Use −d[2/(s² + 4)]/ds = 4s/(s² + 4)². Thus x = cos(2t) + t sin(2t)/4, with x(0) = 1 and x′(0) = 0. Only the second term remains for zero initial data."] ],
 "check":"Which feature of X(s) explains the growing envelope?",
 "options":[["The double poles at ±2i","The double poles generate a factor t. A free oscillation can change the initial position without cancelling this term."],["A pole at zero","The denominator is nonzero at s = 0. Locate the roots of s² + 4 instead."],["The nonzero initial displacement","The same resonant growth occurs with zero initial data. Separate the two contributions in the transformed equation."]],"order":[1,0,2],"correct":0
},
{
 "meeting":10,"title":"Estimating an exchange rate","page":78,
 "given":"Use the balance law of slide 78 for two accounts. Funds move according to x′ = k(y − x) and y′ = k(x − y). Time is in years. Initially the balances are 80 and 20. At year 2 the first balance is 65.",
 "tasks":[
  ["Find the total and the difference d = x − y as functions of time. Reconstruct the unreported balance at year 2.","The total stays at 100. The difference obeys d′ = −2kd, so d(t) = 60 exp(−2kt). At year 2 the second balance is 35 and the difference is 30."],
  ["Estimate k with units. Predict the first balance at year 4 without rounding the rate.","The ratio 30/60 equals exp(−4k). Thus k = ln(2)/4 per year, about 0.1733. The difference halves again to 15 at year 4. The first balance is (100 + 15)/2 = 57.5."] ],
 "check":"Which record would leave k undetermined?",
 "options":[["The first balance at a single known positive time, with the original initial data","Together with the conserved total it determines the difference and hence the rate."],["The difference at year 2, with its initial value known","The nonzero starting difference supplies the scale needed to recover the decay rate."],["A continuous record of the total alone","All positive rates produce the same total. Adding the balances gives x′ + y′ = 0 for every k."]],"order":[0,1,2],"correct":2
},
{
 "meeting":11,"title":"Two estimates at year four","page":37,
 "given":"A lake starts with 100 fish and follows N′ = 120 − 0.4N. Time is in years. Use forward Euler. Throughout this sheet signed error means computed minus exact.",
 "tasks":[
  ["Find the equilibrium. Define the signed deviation as stock minus equilibrium. Derive its Euler multiplier and find the deviation after one four-year step.","The equilibrium is 300. For Dₙ = Yₙ − 300 the update is Dₙ₊₁ = (1 − 0.4h)Dₙ. At h = 4 the multiplier is −0.6. The gap changes from −200 to +120, giving a count of 420."],
  ["Compare one four-year step and four annual steps with the exact year-four census. Which estimate has a negative deviation and a positive error?","The exact value is 300 − 200 exp(−1.6) ≈ 259.62. The annual steps give 300 − 200(0.6)⁴ = 274.08. The errors are +160.38 and +14.46 fish. The annual run is 25.92 below 300 despite its positive error."] ],
 "check":"Which steps give strict increase towards 300 at every update?",
 "options":[["0 < h < 5 years","That interval gives decay in magnitude. A negative multiplier also allows alternating overshoots."],["0 < h < 2.5 years","Strict approach from below requires 0 < 1 − 0.4h < 1. At h = 2.5 the method reaches equilibrium in a single step."],["2.5 < h < 5 years","The gap changes sign on every step in this interval. That produces a damped oscillation."]],"order":[0,1,2],"correct":1
},
{
 "meeting":12,"title":"A curve that passes every training check","page":45,
 "given":"The exact stock fraction satisfies u′ = u(1 − u), u(0) = 1/4. Form v = u + w with w(t) = 0.02 sin²(10πt). Check the equation at t = (j + 0.5)/5 for j from 0 to 19. Capacity is 600 fish. The reserved dates are (k + 0.5)/100 years for k = 0,…,399.",
 "tasks":[
  ["Find w(0) and differentiate w. Show exactly what a test of v′ − v(1 − v) returns at all twenty dates.","At zero w vanishes. Its derivative is 0.2π sin(20πt). The sampled angles 10πt are odd multiples of π, so both w and w′ vanish. The sampled residual therefore vanishes too."],
  ["Find trial minus exact in fish at years 0.045, 0.05 and 0.10. Identify the training date, the reserved date and the date on neither grid.","At 0.045 the excess is 12 sin²(0.45π) ≈ 11.7063 fish. At 0.05 it reaches 12 fish. At the training date 0.10 it vanishes. Only 0.045 is reserved. The peak at 0.05 lies between checks."] ],
 "check":"Which additional test would reveal the discrepancy in stock?",
 "options":[["An independent stock measurement at year 0.15","The added term reaches its maximum at that date. A sufficiently precise count detects the discrepancy."],["A further residual check at year 0.20","The added term and its derivative vanish again at that time. Try shifting by a quarter of the sine period."],["A second evaluation at each original date","Repeating the same exact evaluations provides no information between the dates."]],"order":[1,0,2],"correct":0
},
{
 "meeting":13,"title":"Predict the missing year","page":26,
 "given":"Capacity is 600 fish. The counts at years 0, 1 and 3 are 150, 282 and 518. For this prediction use only years 1 and 3 to fit a straight line to the log odds. Leave the intercept free.",
 "tasks":[
  ["Form the odds O = N/(600 − N) at years 1 and 3. If ln O varies linearly, how do you recover the odds at year 2?","The outer odds are 282/318 and 518/82. The log odds at year 2 are the arithmetic mean of the outer log odds. Thus O₂ = √[(282/318)(518/82)]."],
  ["Convert the middle odds to a stock. Record your estimate before revealing the census. Why might fixing the initial condition change this result?","The formula N = 600O/(1 + O) gives 421.79 fish, or −10.21 against 432. Fixing the initial stock at 150 sets the intercept to −ln 3. Put zᵢ = ln Oᵢ + ln 3. The slope (z₁ + 3z₃)/10 is 0.980407 per year and gives 421.87 fish."] ],
 "check":"What type of prediction have you made?",
 "options":[["An extrapolation beyond the fitted dates","The prediction date falls between the two observations used to fit the line."],["An interpolation at a withheld date","The date lies inside the fitted interval. The unused count tests this interpolation."],["An exact reconstruction of a measured count","The fitted relation constrains the curve. A measurement can depart from it because of noise or model error."]],"order":[1,0,2],"correct":1
},
{
 "meeting":14,"title":"A meter between two gates","page":54,
 "given":"Prepare ket zero afresh for each circuit. A Hadamard gate H maps (a, b) to ((a + b)/√2, (a − b)/√2). The gate Z maps (a, b) to (a, −b). Use the squared modulus of the second amplitude for the probability of one.",
 "tasks":[
  ["Apply H twice. Then repeat with Z between the two gates. Write the final amplitudes and the probability of one in each case.","The first H gives (1/√2, 1/√2). The second H returns (1, 0), so the probability is zero. Inserting Z changes the sign of the second contribution. The final state is (0, 1), giving probability one."],
  ["Replace Z by a measurement in the computational basis and ignore its outcome. Condition on each branch to find the final probability of one.","The meter leaves ket zero or ket one with probability 1/2 each. Both give a fair bit after H. Weighting the branches gives (1/2)(1/2) + (1/2)(1/2) = 1/2."] ],
 "check":"Start with HH on ket zero. Multiply both amplitudes by −1 between the gates. Find the final probability of one.",
 "options":[["The probability of one becomes 1.","Changing both signs leaves their relative phase unchanged. Compare with flipping only the second sign."],["The probability of one becomes 1/2.","After a common sign change the two amplitudes still agree. Their difference at the lower output vanishes."],["The probability of one stays at 0.","Linearity gives (−1, 0) at the output. The global sign disappears when the squared moduli are taken."]],"order":[2,1,0],"correct":2
},
{
 "meeting":15,"title":"A decision between census dates","page":83,
 "given":"In years, N(t) = 600/[1 + 3 exp(−A(t))]. Compare A(t) = t with A(t) = t + (0.8/π) sin(πt/2). The target is 450 fish by year 2.25. Use radians.",
 "tasks":[
  ["Check that both stocks increase and agree at years 0, 2 and 4. Calculate each count at the deadline and state the decision under each law.","The seasonal derivative A′ = 1 + 0.4 cos(πt/2) is at least 0.6. Both stocks increase. The sine vanishes on the census dates. The deadline forecasts are 455.86 and 444.92 fish. Only constant growth meets the target. At 450 fish the odds are 3, so A(t) = ln 9."],
  ["A new count can be taken at year 1 or 3. Its absolute error is at most 15 fish. Calculate the two model gaps and choose the more informative date.","At year 1 the predictions are 285.22 and 323.36, a gap of 38.14 fish. At year 3 they are 522.03 and 503.07, a gap of 18.96. Only the first gap exceeds twice the bound. Choose year 1."] ],
 "check":"A year-one census reports 305 fish with the stated error bound. Which conclusion follows?",
 "options":[["Neither prediction lies inside the allowed interval.","The possible true counts range from 290 to 320. Recheck the assumptions or the error bound before choosing either model."],["Select the nearer model even if it falls outside the interval.","A guaranteed bound requires a compatibility check before ranking the two distances."],["Both models are compatible with this count.","Compare 285.22 and 323.36 separately with the interval around the reading."]],"order":[2,1,0],"correct":0
}
];
