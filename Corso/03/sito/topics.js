const topics = [
 {
  "id": "M4.01",
  "group": 1,
  "title": "Two lakes with one quota",
  "page": 3,
  "end": 4,
  "figure": 4,
  "tag": "Worked example",
  "exercise": 1,
  "question": "With recruitment G(N) = 0.6N − 0.001N² and annual catch 80, which lake initially gains fish if the stocks are 150 and 250?",
  "answer": "The net rate is 0.001(N − 200)(400 − N). The lake with 150 loses 12.5 fish per year initially. The one with 250 gains 7.5. The equilibrium at 200 separates these two behaviours.",
  "keys": [
   "402",
   "403"
  ],
  "range": "3–4"
 },
 {
  "id": "M3.49",
  "group": 1,
  "title": "Two scales for the lake",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "Core",
  "exercise": 2,
  "question": "For G(N) = rN(1 − N/600), what fractions of peak recruitment do (r,H) = (1,96) and (0.6,80) remove?",
  "answer": "Peak recruitment is 150r fish per year. The fractions are 96/150 = 0.64 and 80/90 = 8/9. In the scaled equation the quotas are one quarter of those fractions.",
  "keys": [
   "calibration",
   "divide"
  ],
  "range": "5–6"
 },
 {
  "id": "M4.15",
  "group": 1,
  "title": "A known particular solution",
  "page": 7,
  "end": 8,
  "figure": 8,
  "tag": "Core",
  "exercise": 3,
  "question": "For the Riccati equation y′ = ay² + by + c with continuous coefficients, which solution is lost in setting u = 1/(y − p) for a known solution p?",
  "answer": "At y = p the denominator is zero. If the two initial values agree, local uniqueness gives y = p throughout their common interval. A different solution cannot cross p there.",
  "keys": [
   "427",
   "428"
  ],
  "range": "7–8"
 },
 {
  "id": "M4.16",
  "group": 1,
  "title": "Two constant branches",
  "page": 9,
  "end": 10,
  "figure": 10,
  "tag": "Worked example",
  "exercise": 4,
  "question": "For xy′ = (y − 1)(y + 2) on x > 0, which equilibrium has a finite value of u = 1/(y − 1)?",
  "answer": "The equilibrium y = −2 gives u = −1/3 and satisfies xu′ + 3u = −1. The equilibrium y = 1 must be included separately.",
  "keys": [
   "429",
   "430"
  ],
  "range": "9–10"
 },
 {
  "id": "M4.17",
  "group": 1,
  "title": "Limiting values",
  "page": 11,
  "end": 11,
  "figure": 11,
  "tag": "Extension",
  "exercise": 4,
  "question": "How fast does y = 1 − 3x³/(x³ + 2) approach −2 as x grows?",
  "answer": "Subtract −2 from 1 − 3x³/(x³ + 2). The gap is 6/(x³ + 2), which decays as 6/x³.",
  "keys": [
   "431"
  ],
  "range": "11"
 },
 {
  "id": "M4.18",
  "group": 1,
  "title": "A repeated equilibrium",
  "page": 12,
  "end": 13,
  "figure": 13,
  "tag": "Worked example",
  "exercise": 5,
  "question": "When does the solution of y′ = (y − 1)² with y(0) = 3 become unbounded?",
  "answer": "The reciprocal difference 1/(y − 1) starts at 1/2 and falls at unit speed. It reaches zero at t = 1/2. The maximal interval through zero ends there.",
  "keys": [
   "432",
   "433"
  ],
  "range": "12–13"
 },
 {
  "id": "M4.19",
  "group": 1,
  "title": "A moving reference curve",
  "page": 14,
  "end": 15,
  "figure": 15,
  "tag": "Worked example",
  "exercise": 6,
  "question": "For y′ = y² + 2y/x + 2/x² and p = −1/x, what equation does u = 1/(y − p) satisfy on x > 0?",
  "answer": "The coefficient 2p + 2/x vanishes. For z = y − p, subtraction leaves z′ = z². Thus u′ = −1 and u = C − x.",
  "keys": [
   "434",
   "435"
  ],
  "range": "14–15"
 },
 {
  "id": "M4.20",
  "group": 1,
  "title": "Checking the reconstructed curve",
  "page": 16,
  "end": 16,
  "figure": 16,
  "tag": "Worked example",
  "exercise": 6,
  "question": "Does y = −1/x + 1/(2 − x) have the slope required by y′ = y² + 2y/x + 2/x² at (1, 0)?",
  "answer": "Differentiation gives 1/x² + 1/(2 − x)². At x = 1 this is 2. Substitution of x = 1 and y = 0 into the field gives 2 as well.",
  "keys": [
   "436"
  ],
  "range": "16"
 },
 {
  "id": "M4.21",
  "group": 1,
  "title": "Simple equilibria",
  "page": 17,
  "end": 18,
  "figure": 18,
  "tag": "Worked example",
  "exercise": 7,
  "question": "For y′ = y² − 1 and y(0) = 0, can the solution reach −1 at finite time?",
  "answer": "The solution is −tanh t. It approaches −1 as time grows. Local uniqueness also prevents it from meeting the constant solution.",
  "keys": [
   "437",
   "438"
  ],
  "range": "17–18"
 },
 {
  "id": "M4.22",
  "group": 1,
  "title": "Time to divergence",
  "page": 19,
  "end": 19,
  "figure": 19,
  "tag": "Extension",
  "exercise": 7,
  "question": "For y′ = y² − 1 with y(0) = 2, when does the solution first diverge?",
  "answer": "The reciprocal 1/(y − 1) equals −1/2 + 3 exp(−2t)/2. Its first zero occurs at (ln 3)/2 ≈ 0.549.",
  "keys": [
   "439"
  ],
  "range": "19"
 },
 {
  "id": "M4.26",
  "group": 1,
  "title": "Regular restocking",
  "page": 20,
  "end": 21,
  "figure": 21,
  "tag": "Extension",
  "exercise": 8,
  "question": "With natural growth G(N) = 0.6N(1 − N/600) fish per year and no catch, what annual inflow sustains 700 fish?",
  "answer": "At 700 fish the natural change is −70 fish per year. An inflow of 70 balances this loss. The carrying capacity of 600 describes the population in the absence of an external supply.",
  "keys": [
   "445",
   "446"
  ],
  "range": "20–21"
 },
 {
  "id": "M4.27",
  "group": 1,
  "title": "The fishing threshold",
  "page": 22,
  "end": 23,
  "figure": 23,
  "tag": "Worked example",
  "exercise": 9,
  "question": "For N′ = 0.001(N − 200)(400 − N), can a reading of 200 ± 1 fish determine whether the stock will recover?",
  "answer": "At 199 the stock declines, at 200 it remains constant and at 201 it grows towards 400. The reading permits all three cases.",
  "keys": [
   "447",
   "448"
  ],
  "range": "22–23"
 },
 {
  "id": "M4.28",
  "group": 1,
  "title": "Recovery and depletion times",
  "page": 24,
  "end": 25,
  "figure": 25,
  "tag": "Worked example",
  "exercise": 10,
  "question": "Starting at 150 fish with N′ = 0.6N − 0.001N² − 80, why does extrapolating the initial loss overestimate the time to depletion?",
  "answer": "At 150 the loss is 12.5 fish per year. As the stock falls, recruitment decreases and the loss grows. The tangent reaches zero at 12 years. The actual stock reaches zero after 5 ln(5/2) ≈ 4.58 years.",
  "keys": [
   "449",
   "450"
  ],
  "range": "24–25"
 },
 {
  "id": "M3.50",
  "group": 1,
  "title": "A quota near its limit",
  "page": 26,
  "end": 27,
  "figure": 27,
  "tag": "Extension",
  "exercise": 11,
  "question": "In N′ = −ε − 0.001(N − 300)², what is the leading dependence of the time from 350 down to 250 fish on small positive ε?",
  "answer": "The integral gives 2 arctan(50√(0.001/ε))/√(0.001ε) years. As ε tends to zero the arctangent tends to π/2. Dividing a small excess quota by four approximately doubles the passage time.",
  "keys": [
   "critical",
   "bottleneck"
  ],
  "range": "26–27"
 },
 {
  "id": "M4.41",
  "group": 1,
  "title": "Comparing two fishing rules",
  "page": 28,
  "end": 29,
  "figure": 29,
  "tag": "Worked example",
  "exercise": 12,
  "question": "From 250 fish the five-year forecasts are 295.07 under a fixed quota and 271.95 under proportional harvesting. Which forecast fits 280 ± 10 fish?",
  "answer": "The interval [270, 290] contains only 271.95. At 284 ± 12 the interval becomes [272, 296]. The proportional forecast falls just below the lower endpoint. Compare the unrounded forecasts with the bounds.",
  "keys": [
   "471",
   "472"
  ],
  "range": "28–29"
 },
 {
  "id": "M4.29",
  "group": 2,
  "title": "Rays of constant slope",
  "page": 30,
  "end": 31,
  "figure": 31,
  "tag": "Core",
  "exercise": 13,
  "question": "When is the ray y = mx a solution of y′ = F(y/x)?",
  "answer": "Substitution gives slope m on the left and F(m) on the right. Equality requires F(m) = m in the domain of F.",
  "keys": [
   "451",
   "452"
  ],
  "range": "30–31"
 },
 {
  "id": "M4.30",
  "group": 2,
  "title": "One field, two methods",
  "page": 32,
  "end": 33,
  "figure": 33,
  "tag": "Worked example",
  "exercise": 14,
  "question": "How does v = y/x recover the branch of 2xyy′ = 4x² + 3y² through (1, 1)?",
  "answer": "Integrating 2v dv/(4 + v²) = dx/x gives 4 + v² = 5x. The datum selects y = x√(5x − 4) for x > 4/5. At the endpoint the original equation cannot hold with y = 0.",
  "keys": [
   "453",
   "454"
  ],
  "range": "32–33"
 },
 {
  "id": "M4.31",
  "group": 2,
  "title": "Sign of the reconstructed solution",
  "page": 34,
  "end": 34,
  "figure": 34,
  "tag": "Worked example",
  "exercise": 14,
  "question": "Both y = x√(5x − 4) and its negative give 4 + (y/x)² = 5x for x > 4/5. Which measurement selects a branch?",
  "answer": "Measure the sign of y at one point. At x = 1 the two values are +1 and −1. A solution cannot cross zero because the original equation 2xyy′ = 4x² + 3y² fails there.",
  "keys": [
   "455"
  ],
  "range": "34"
 },
 {
  "id": "M4.32",
  "group": 2,
  "title": "An invariant line and a pole",
  "page": 35,
  "end": 36,
  "figure": 36,
  "tag": "Worked example",
  "exercise": 15,
  "question": "For y′ = y/x + (y/x)² with y(1) = 1, does the first pole to the right coincide with a singular coefficient?",
  "answer": "The pole at x = e comes from the zero of 1 − ln x in y = x/(1 − ln x). The field is defined there for every finite value of y.",
  "keys": [
   "456",
   "457"
  ],
  "range": "35–36"
 },
 {
  "id": "M3.51",
  "group": 2,
  "title": "A pole on the logarithmic scale",
  "page": 37,
  "end": 38,
  "figure": 38,
  "tag": "Core",
  "exercise": 16,
  "question": "For y′ = y/x + (y/x)² with y(1) = −1, on which side of the starting point is the pole?",
  "answer": "The reciprocal ratio x/y = −1 − ln x vanishes at x = 1/e. The maximal interval containing 1 is (1/e, ∞).",
  "keys": [
   "logtime",
   "ray"
  ],
  "range": "37–38"
 },
 {
  "id": "M4.33",
  "group": 2,
  "title": "A forbidden diagonal",
  "page": 39,
  "end": 40,
  "figure": 40,
  "tag": "Worked example",
  "exercise": 17,
  "question": "For y′ = y/(x + y), can the curve x = y(1 + ln y) pass through x = 0 even though y/x is undefined there?",
  "answer": "At x = 0 this positive branch has y = exp(−1). The field is defined and gives slope 1. Its singular line is x + y = 0, reached at the excluded endpoint (−exp(−2), exp(−2)).",
  "keys": [
   "458",
   "459"
  ],
  "range": "39–40"
 },
 {
  "id": "M4.34",
  "group": 2,
  "title": "An implicit turning point",
  "page": 41,
  "end": 41,
  "figure": 41,
  "tag": "Extension",
  "exercise": 17,
  "question": "For y < 0, where does the curve x = y(1 + ln(−y)) have a vertical tangent in the (x,y) plane?",
  "answer": "The derivative dx/dy = 2 + ln(−y) vanishes at y = −exp(−2). There x = exp(−2), so the slope y/(x + y) is undefined.",
  "keys": [
   "460"
  ],
  "range": "41"
 },
 {
  "id": "M4.35",
  "group": 2,
  "title": "Rationalising a square root",
  "page": 42,
  "end": 43,
  "figure": 43,
  "tag": "Extension",
  "exercise": 18,
  "question": "For x > 0, can a ray y = mx solve y′ = √(1 + (y/x)²)?",
  "answer": "A ray requires m = √(1 + m²). The square root exceeds the absolute value of every finite real m. The ratio increases along every solution for x > 0.",
  "keys": [
   "461",
   "462"
  ],
  "range": "42–43"
 },
 {
  "id": "M4.36",
  "group": 2,
  "title": "A parametric solution",
  "page": 44,
  "end": 44,
  "figure": 44,
  "tag": "Extension",
  "exercise": 18,
  "question": "Let H(0) = 0 and H′(v) = √(1 + v²) + v. For x = exp(H(v)) and y = vx, what is the slope at v = 0?",
  "answer": "At zero, x = 1 and y = 0. Since dx/dv = xH′(v) and dy/dv = x + v dx/dv, both derivatives equal 1 there. Their ratio gives dy/dx = 1.",
  "keys": [
   "463"
  ],
  "range": "44"
 },
 {
  "id": "M4.37",
  "group": 2,
  "title": "Two reciprocal ratios",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Extension",
  "exercise": 19,
  "question": "For y′ = y/x − x/y with y(1) = 1, where does the positive branch end on the right?",
  "answer": "The squared ratio 1 − 2 ln x vanishes at √e. The original slope contains x/y, so this endpoint cannot be included.",
  "keys": [
   "464",
   "465"
  ],
  "range": "45–46"
 },
 {
  "id": "M4.38",
  "group": 2,
  "title": "Height and ratio",
  "page": 47,
  "end": 47,
  "figure": 47,
  "tag": "Extension",
  "exercise": 19,
  "question": "For y = x√(1 − 2 ln x), where does y increase while v = y/x falls?",
  "answer": "For 0 < x < 1, v exceeds one. Thus y′ = v − 1/v > 0 while v′ = −1/(xv) < 0. At x = 1 the height reaches its maximum.",
  "keys": [
   "466"
  ],
  "range": "47"
 },
 {
  "id": "M4.39",
  "group": 2,
  "title": "Comparing populations",
  "page": 48,
  "end": 49,
  "figure": 49,
  "tag": "Worked example",
  "exercise": 20,
  "question": "Two positive populations obey X′ = aX and Y′ = bY. Over one interval X doubles and Y grows by a factor √2. Which rate ratio follows?",
  "answer": "The ratio b/a is ln(√2)/ln 2 = 1/2. Doubling both rates and halving the elapsed time would produce the same endpoints.",
  "keys": [
   "467",
   "468"
  ],
  "range": "48–49"
 },
 {
  "id": "M4.40",
  "group": 2,
  "title": "Choosing a substitution",
  "page": 50,
  "end": 51,
  "figure": 51,
  "tag": "Core",
  "exercise": 13,
  "question": "For y′ = y/x + (y/x)² with x > 0 and y ≠ 0, how are z = 1/y and v = y/x related?",
  "answer": "The expression xz = 1/v has derivative −1/x by either substitution. The separate solution y = 0 is lost when taking the reciprocal.",
  "keys": [
   "469",
   "470"
  ],
  "range": "50–51"
 },
 {
  "id": "M3.18",
  "group": 3,
  "title": "Euler’s exponential trial",
  "page": 52,
  "end": 53,
  "figure": 53,
  "tag": "History",
  "exercise": 21,
  "question": "Which real values of r make exp(rt) a solution of y″ − 4y = 0?",
  "answer": "Substitution gives (r² − 4)exp(rt) = 0. The exponential is positive. Hence r = 2 or −2 and the two modes have different initial slopes.",
  "keys": [
   "337",
   "338"
  ],
  "range": "52–53"
 },
 {
  "id": "M3.19",
  "group": 3,
  "title": "Initial data and the Wronskian",
  "page": 54,
  "end": 56,
  "figure": 56,
  "tag": "Core",
  "exercise": 21,
  "question": "For the modes exp(−t) and exp(−3t), why can any initial position and velocity be fitted at zero?",
  "answer": "The state columns are (1, −1) and (1, −3). Their determinant is −2, so the two coefficients are uniquely determined.",
  "keys": [
   "339",
   "340",
   "341"
  ],
  "range": "54–56"
 },
 {
  "id": "M3.20",
  "group": 3,
  "title": "Juveniles and adults",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Worked example",
  "exercise": 23,
  "question": "In one cohort J′ = −0.6J and A′ = 0.4J − 0.2A. At the adult maximum what fraction of the survivors are adults?",
  "answer": "Setting A′ = 0 gives A = 2J. Adults comprise A/(A + J) = 2/3. The total continues to fall because its derivative is −0.2(A + J).",
  "keys": [
   "342",
   "343"
  ],
  "range": "57–58"
 },
 {
  "id": "M3.21",
  "group": 3,
  "title": "Seeds and seedlings",
  "page": 59,
  "end": 60,
  "figure": 60,
  "tag": "Worked example",
  "exercise": 24,
  "question": "In L′ + 0.4L = 300 exp(−0.4t) with L(0) = 0, how does doubling the input affect the time and height of the peak?",
  "answer": "The new count is 600t exp(−0.4t). It peaks at 2.5 months, as before. The height doubles from 750/e to 1,500/e seedlings.",
  "keys": [
   "344",
   "345"
  ],
  "range": "59–60"
 },
 {
  "id": "M3.22",
  "group": 3,
  "title": "Repeated roots",
  "page": 61,
  "end": 62,
  "figure": 62,
  "tag": "Core",
  "exercise": 27,
  "question": "For (D − r)²y = 0, which solution starts at zero with slope one?",
  "answer": "The function t exp(rt) has those initial data. Applying D − r once gives exp(rt) and applying it again gives zero.",
  "keys": [
   "346",
   "347"
  ],
  "range": "61–62"
 },
 {
  "id": "M3.23",
  "group": 3,
  "title": "Complex roots and phase portraits",
  "page": 63,
  "end": 64,
  "figure": 64,
  "tag": "Core",
  "exercise": 28,
  "question": "Where does the orbit of y″ + 4y = 0 starting at (1,0) first cross the velocity axis?",
  "answer": "The solution is cos(2t). At t = π/4 its position is zero and its velocity is −2, so the first crossing is (0, −2).",
  "keys": [
   "348",
   "349"
  ],
  "range": "63–64"
 },
 {
  "id": "M3.24",
  "group": 3,
  "title": "A saddle",
  "page": 65,
  "end": 66,
  "figure": 66,
  "tag": "Extension",
  "exercise": 26,
  "question": "At y(0) = 2, which velocity suppresses the growing mode of y″ + y′ − 6y = 0?",
  "answer": "The stable line is v = −3y. Set v(0) = −6 and obtain y = 2 exp(−3t).",
  "keys": [
   "350",
   "351"
  ],
  "range": "65–66"
 },
 {
  "id": "M3.25",
  "group": 3,
  "title": "An outward spiral",
  "page": 67,
  "end": 68,
  "figure": 68,
  "tag": "Extension",
  "exercise": 25,
  "question": "For roots 3 ± 2i, what factor relates the states at t and t + π?",
  "answer": "Both trigonometric factors repeat after π. Position and velocity are each multiplied by exp(3π). Only the zero state returns to its starting point.",
  "keys": [
   "352",
   "353"
  ],
  "range": "67–68"
 },
 {
  "id": "M3.26",
  "group": 3,
  "title": "A repeated negative root",
  "page": 69,
  "end": 70,
  "figure": 70,
  "tag": "Worked example",
  "exercise": 27,
  "question": "For y = (1 + Bt)exp(−t), which B makes the solution start from rest?",
  "answer": "Differentiation gives y′(0) = B − 1. Set B = 1. The resulting solution decreases for all positive times.",
  "keys": [
   "354",
   "355"
  ],
  "range": "69–70"
 },
 {
  "id": "M3.27",
  "group": 3,
  "title": "Stability from the roots",
  "page": 71,
  "end": 71,
  "figure": 71,
  "tag": "Core",
  "exercise": 26,
  "question": "Can two characteristic roots with zero real part produce an unbounded free motion?",
  "answer": "A double zero root gives y = A + Bt, unbounded for B ≠ 0. Distinct purely imaginary roots give bounded oscillations.",
  "keys": [
   "356"
  ],
  "range": "71"
 },
 {
  "id": "M3.52",
  "group": 3,
  "title": "Initial velocity and phase",
  "page": 72,
  "end": 73,
  "figure": 73,
  "tag": "Core",
  "exercise": 28,
  "question": "For x″ + 4x = 0, compare the energies and initial phases for (x,v) = (1,0) and (0,2). When does each first attain its maximum at or after zero?",
  "answer": "Both have energy 2. The first is cos(2t) and peaks at zero. The second is sin(2t) and first peaks at π/4. The phase difference is π/2.",
  "keys": [
   "sine",
   "energy"
  ],
  "range": "72–73"
 },
 {
  "id": "M3.53",
  "group": 3,
  "title": "A repeated root in a cohort",
  "page": 74,
  "end": 75,
  "figure": 74,
  "tag": "Worked example",
  "exercise": 24,
  "question": "Starting with no seedlings and input 300 exp(−0.4t) per month, how does raising the exit rate from 0.4 to 0.6 per month affect the peak?",
  "answer": "At rate 0.4 the peak is 750/e ≈ 276 seedlings at 2.5 months. At rate 0.6, solve exp(0.2t) = 1.5. The peak comes at about 2.03 months and has height 2,000/9 ≈ 222.",
  "keys": [
   "cohort",
   "peak"
  ],
  "range": "74–75"
 },
 {
  "id": "M3.32",
  "group": 4,
  "title": "Particular solutions",
  "page": 76,
  "end": 76,
  "figure": 76,
  "tag": "Core",
  "exercise": 29,
  "question": "If u and v solve the same forced equation L[y] = g with L linear, which equation does u − v solve?",
  "answer": "Linearity gives L[u − v] = g − g = 0. Replacing one particular solution by the other changes the free correction by their difference.",
  "keys": [
   "365"
  ],
  "range": "76"
 },
 {
  "id": "M3.33",
  "group": 4,
  "title": "Undetermined coefficients",
  "page": 77,
  "end": 78,
  "figure": 78,
  "tag": "Core",
  "exercise": 30,
  "question": "What trial fits y″ − 2y′ + y = exp(t)?",
  "answer": "The polynomial (r − 1)² has a double root at 1. Try At² exp(t). Applying the operator gives 2A exp(t), so A = 1/2.",
  "keys": [
   "366",
   "367"
  ],
  "range": "77–78"
 },
 {
  "id": "M3.34",
  "group": 4,
  "title": "A quadratic input",
  "page": 79,
  "end": 80,
  "figure": 80,
  "tag": "Extension",
  "exercise": 29,
  "question": "For y″ + y′ − 2y = t², why does the trial At² + Bt + C require a constant term?",
  "answer": "The constant coefficient is 2A + B − 2C. With A = B = −1/2 it vanishes only for C = −3/4.",
  "keys": [
   "368",
   "369"
  ],
  "range": "79–80"
 },
 {
  "id": "M3.35",
  "group": 4,
  "title": "A forced saddle",
  "page": 81,
  "end": 82,
  "figure": 82,
  "tag": "Extension",
  "exercise": 29,
  "question": "For y″ + y′ − 2y = t², compare the state derivatives at (0,0) at times 0 and 2. Are they equal?",
  "answer": "The field at that point is (0,t²). It gives (0,0) and (0,4). These are evaluations at the same state, regardless of which states the trajectory visits.",
  "keys": [
   "370",
   "371"
  ],
  "range": "81–82"
 },
 {
  "id": "M3.36",
  "group": 4,
  "title": "An exponential input",
  "page": 83,
  "end": 85,
  "figure": 85,
  "tag": "Worked example",
  "exercise": 31,
  "question": "In y″ + 4y = exp(3t), which term causes every solution to grow without bound?",
  "answer": "The particular term exp(3t)/13 grows. Any free correction is a bounded combination of cos(2t) and sin(2t).",
  "keys": [
   "372",
   "373",
   "374"
  ],
  "range": "83–85"
 },
 {
  "id": "M3.54",
  "group": 4,
  "title": "A repeated forcing exponent",
  "page": 86,
  "end": 87,
  "figure": 87,
  "tag": "Worked example",
  "exercise": 32,
  "question": "For (D + 1)²y = exp(−t), what residual does the trial t exp(−t) leave if we subtract the input from the left side?",
  "answer": "The trial is a free mode. Its residual is −exp(−t). Multiplying by exp(t) gives −1 at every time. The trial t² exp(−t)/2 has zero residual.",
  "keys": [
   "double",
   "defect"
  ],
  "range": "86–87"
 },
 {
  "id": "M3.37",
  "group": 4,
  "title": "A sinusoidal input",
  "page": 88,
  "end": 89,
  "figure": 89,
  "tag": "Extension",
  "exercise": 33,
  "question": "For y″ + y′ − 2y = sin t, what amplitude follows from the periodic trial A cos t + B sin t?",
  "answer": "Matching gives −3A + B = 0 and −A − 3B = 1. The coefficients are −1/10 and −3/10, so the amplitude is √10/10.",
  "keys": [
   "375",
   "376"
  ],
  "range": "88–89"
 },
 {
  "id": "M3.38",
  "group": 4,
  "title": "Suppressing an unstable mode",
  "page": 90,
  "end": 91,
  "figure": 91,
  "tag": "Extension",
  "exercise": 33,
  "question": "For y″ + y′ − 2y = sin t with y(0) = 0, which velocity gives a bounded response for t ≥ 0?",
  "answer": "The periodic term starts at −0.1 with slope −0.3. Add 0.1 exp(−2t) to enforce zero position without a growing mode. The required initial velocity is −0.3 − 0.2 = −0.5.",
  "keys": [
   "377",
   "378"
  ],
  "range": "90–91"
 },
 {
  "id": "M3.39",
  "group": 4,
  "title": "Pure resonance",
  "page": 92,
  "end": 93,
  "figure": 93,
  "tag": "Core",
  "exercise": 34,
  "question": "Compare x″ + 4x = cos t with x″ + 4x = cos(2t), both starting from rest at the origin. Which displacement remains bounded?",
  "answer": "The first displacement is (cos t − cos(2t))/3, bounded by 2/3. The second is t sin(2t)/4 and attains successively larger magnitudes at t = π/4 + nπ/2.",
  "keys": [
   "379",
   "380"
  ],
  "range": "92–93"
 },
 {
  "id": "M3.55",
  "group": 4,
  "title": "Work over one period",
  "page": 94,
  "end": 95,
  "figure": 94,
  "tag": "Core",
  "exercise": 35,
  "question": "For x″ + 4x = cos(2t) from rest at zero, how much work does the force supply during the third cycle?",
  "answer": "At t = nπ we have x = 0 and v = nπ/2. For unit mass E = n²π²/8. The third cycle contributes E₃ − E₂ = 5π²/8.",
  "keys": [
   "work",
   "period"
  ],
  "range": "94–95"
 },
 {
  "id": "M3.40",
  "group": 4,
  "title": "Beats and damping",
  "page": 96,
  "end": 98,
  "figure": 98,
  "tag": "Worked example",
  "exercise": 36,
  "question": "For x″ + 4x = cos(1.8t) from rest at zero, when does the slow modulation first return to zero?",
  "answer": "The factor sin(0.1t) first returns to zero at 10π. Its argument uses half the difference between the two angular frequencies.",
  "keys": [
   "381",
   "382",
   "383"
  ],
  "range": "96–98"
 },
 {
  "id": "M3.56",
  "group": 4,
  "title": "Frequency and observation time",
  "page": 99,
  "end": 100,
  "figure": 100,
  "tag": "Extension",
  "exercise": 36,
  "question": "How long does the first beat take for x″ + 4x = cos(νt) from rest at zero when ν is 1.98 rather than 1.8?",
  "answer": "The time is 2π divided by the absolute frequency gap. The return takes 100π at 1.98 and 10π at 1.8. Six units of time cover less than 2% of the longer interval.",
  "keys": [
   "window",
   "detune"
  ],
  "range": "99–100"
 },
 {
  "id": "M3.28",
  "group": 5,
  "title": "Inventory and damping",
  "page": 101,
  "end": 102,
  "figure": 102,
  "tag": "Core",
  "exercise": 37,
  "question": "In x″ + 2ζx′ + x = 0 with ζ > 0, which damping ratio gives a repeated root?",
  "answer": "The discriminant 4(ζ² − 1) vanishes at ζ = 1. The root is −1 and the two independent modes are exp(−t) and t exp(−t).",
  "keys": [
   "357",
   "358"
  ],
  "range": "101–102"
 },
 {
  "id": "M3.29",
  "group": 5,
  "title": "The inventory envelope",
  "page": 103,
  "end": 104,
  "figure": 104,
  "tag": "Extension",
  "exercise": 37,
  "question": "Why does the amplitude factor exceed 1 for an inventory deviation starting at x = 1, v = 0 with ω = 1 and ζ = 1/4?",
  "answer": "The cosine coefficient is 1 and the sine coefficient is 1/√15. The length of this coefficient pair is 4/√15, about 1.033.",
  "keys": [
   "359",
   "360"
  ],
  "range": "103–104"
 },
 {
  "id": "M3.30",
  "group": 5,
  "title": "Inventory turning points",
  "page": 105,
  "end": 106,
  "figure": 106,
  "tag": "Extension",
  "exercise": 37,
  "question": "In an underdamped inventory model with angular frequency √15/4, how long after a minimum does the next maximum occur?",
  "answer": "Adjacent extrema are separated by half a cycle. The time is 4π/√15 ≈ 3.24.",
  "keys": [
   "361",
   "362"
  ],
  "range": "105–106"
 },
 {
  "id": "M3.31",
  "group": 5,
  "title": "Estimating the damping ratio",
  "page": 107,
  "end": 108,
  "figure": 108,
  "tag": "Extension",
  "exercise": 38,
  "question": "In a freely decaying oscillation the second positive peak is 0.197 times the first. What damping ratio follows?",
  "answer": "The logarithmic decrement is ln(1/0.197) ≈ 1.625. Dividing by √(4π² + 1.625²) gives a damping ratio near 0.25. Using adjacent extrema of opposite sign would halve the time interval.",
  "keys": [
   "363",
   "364"
  ],
  "range": "107–108"
 },
 {
  "id": "M3.57",
  "group": 5,
  "title": "Peak frequency and free oscillation",
  "page": 109,
  "end": 110,
  "figure": 110,
  "tag": "Core",
  "exercise": 39,
  "question": "For x″ + 2γx′ + 4x = cos(νt), γ > 0, when is the steady displacement largest at ν = 0?",
  "answer": "The derivative of the inverse squared amplitude is 4ν(ν² − 4 + 2γ²). For γ ≥ √2 this is positive at all positive frequencies. Free oscillations still occur for √2 ≤ γ < 2.",
  "keys": [
   "response",
   "shift"
  ],
  "range": "109–110"
 },
 {
  "id": "M3.41",
  "group": 5,
  "title": "Migrating birds at a wetland",
  "page": 111,
  "end": 113,
  "figure": 113,
  "tag": "Worked example",
  "exercise": 40,
  "question": "On the settled cycle of N′ + 0.5N = 60 + 30 cos(πt/6), how long after peak arrivals does the wetland flock reach its maximum?",
  "answer": "The angular frequency is π/6 radians per month. The phase lag is arctan(π/3). Dividing by π/6 gives about 1.54 months. At that time arrivals equal departures.",
  "keys": [
   "384",
   "385",
   "386"
  ],
  "range": "111–113"
 },
 {
  "id": "M3.42",
  "group": 5,
  "title": "The daily temperature cycle",
  "page": 114,
  "end": 116,
  "figure": 116,
  "tag": "Extension",
  "exercise": 40,
  "question": "Outdoors Q = 20 + 6 cos(πt/12) and T′ = k(Q − T). Why does the indoor equation have input amplitude 6k?",
  "answer": "In T′ + kT = kQ, multiplying the outdoor temperature by k converts the swing of six degrees into a rate amplitude of 6k degrees per hour.",
  "keys": [
   "387",
   "388",
   "389"
  ],
  "range": "114–116"
 },
 {
  "id": "M3.58",
  "group": 5,
  "title": "From a trajectory to a state",
  "page": 117,
  "end": 118,
  "figure": 117,
  "tag": "Core",
  "exercise": 28,
  "question": "For x″ + 4x = cos(2t) from rest at the origin, which state does the oscillator occupy at t = π/2?",
  "answer": "The position t sin(2t)/4 is zero then. The velocity is −π/4. The acceleration at the hypothetical state (0,0) at that time would be −1. The actual state is (0,−π/4).",
  "keys": [
   "portrait",
   "transfer"
  ],
  "range": "117–118"
 },
 {
  "id": "E3.01",
  "group": 6,
  "title": "Initial estimates for the two lakes",
  "page": 119,
  "end": 119,
  "figure": 119,
  "tag": "Problem class",
  "exercise": 1,
  "question": "For N′ = 0.6N − 0.001N² − 80, what ten-year changes would the initial tangents at 150 and 250 fish predict?",
  "answer": "The rates are −12.5 and +7.5 fish per year. The predicted changes are −125 and +75, giving stocks of 25 and 325. Under the full model the first stock is zero by year ten and the second is about 342.",
  "keys": [
   "e1"
  ],
  "range": "119"
 },
 {
  "id": "E3.03",
  "group": 6,
  "title": "Subtracting a known trajectory",
  "page": 120,
  "end": 120,
  "figure": 120,
  "tag": "Problem class",
  "exercise": 3,
  "question": "For y′ = ay² + by + c with a known solution p, which linear equation does v = 1/(y − p) satisfy?",
  "answer": "Subtract the equation for p. With z = y − p the difference satisfies z′ = (2ap + b)z + az². Since v′ = −z′/z², obtain v′ + (2ap + b)v = −a wherever z ≠ 0.",
  "keys": [
   "e3"
  ],
  "range": "120"
 },
 {
  "id": "E3.05",
  "group": 6,
  "title": "An equilibrium with a double zero",
  "page": 121,
  "end": 121,
  "figure": 121,
  "tag": "Problem class",
  "exercise": 5,
  "question": "For y′ = (y − 1)², which branch disappears on division and where does the branch from y(0) = 2 end?",
  "answer": "Dividing by (y − 1)² removes the constant y = 1. The branch from 2 is 1 + 1/(1 − t) for t < 1 and has a pole at 1.",
  "keys": [
   "e5"
  ],
  "range": "121"
 },
 {
  "id": "E3.06",
  "group": 6,
  "title": "A moving particular solution",
  "page": 122,
  "end": 122,
  "figure": 122,
  "tag": "Problem class",
  "exercise": 6,
  "question": "Which two obstructions bound the interval for y′ = y² + 2y/x + 2/x² through (1,0)?",
  "answer": "Using p = −1/x gives 1/(y − p) = 2 − x. In y = −1/x + 1/(2 − x) the coefficients are singular at zero and the reciprocal difference vanishes at 2. The interval is (0,2).",
  "keys": [
   "e6"
  ],
  "range": "122"
 },
 {
  "id": "E3.09",
  "group": 6,
  "title": "Time to recovery",
  "page": 123,
  "end": 123,
  "figure": 123,
  "tag": "Problem class",
  "exercise": 9,
  "question": "From 250 fish, how many years does N′ = 0.001(N − 200)(400 − N) take to reach 350, and how long is spent below 300?",
  "answer": "The ratio (N − 200)/(400 − N) grows at rate 0.2 per year from 1/3 through 1 to 3. Each tripling takes 5 ln 3 years. The full rise takes 5 ln 9 ≈ 10.99 years.",
  "keys": [
   "e9"
  ],
  "range": "123"
 },
 {
  "id": "E3.10",
  "group": 6,
  "title": "Time to depletion",
  "page": 124,
  "end": 124,
  "figure": 124,
  "tag": "Problem class",
  "exercise": 10,
  "question": "Starting at 150 fish with N′ = 0.001(N − 200)(400 − N), does depletion coincide with the pole of the formula?",
  "answer": "The ratio z = (N − 200)/(400 − N) starts at −1/5. It reaches −1/2 at 5 ln(5/2) years, when fishing stops. The formal pole at z = −1 would occur at 5 ln 5 years.",
  "keys": [
   "e10"
  ],
  "range": "124"
 },
 {
  "id": "E3.13",
  "group": 6,
  "title": "Testing an invariant ray",
  "page": 125,
  "end": 125,
  "figure": 125,
  "tag": "Problem class",
  "exercise": 13,
  "question": "For y′ = y/x + (y/x)² on x > 0, the slopes along y = 0 and y = −x are both zero. Which ray is a solution?",
  "answer": "Only y = 0 has tangent slope zero. The line y = −x has tangent slope −1. A solution ray of slope m must satisfy m = m + m².",
  "keys": [
   "e13"
  ],
  "range": "125"
 },
 {
  "id": "E3.15",
  "group": 6,
  "title": "The positive branch and its pole",
  "page": 126,
  "end": 126,
  "figure": 126,
  "tag": "Problem class",
  "exercise": 15,
  "question": "For y′ = y/x + (y/x)² with y(1) = 1, which interval contains the initial point and what solution disappears during separation?",
  "answer": "For v = y/x, the equation xv′ = v² gives 1/v = 1 − ln x on this branch. Thus y = x/(1 − ln x) for 0 < x < e. Dividing by v² removes the separate solution y = 0.",
  "keys": [
   "e15"
  ],
  "range": "126"
 },
 {
  "id": "E3.16",
  "group": 6,
  "title": "The pole to the left",
  "page": 127,
  "end": 127,
  "figure": 127,
  "tag": "Problem class",
  "exercise": 16,
  "question": "For y′ = y/x + (y/x)² with y(1) = −1, where are the pole and the maximum?",
  "answer": "The reciprocal ratio is −1 − ln x, so the pole is at 1/e. The derivative −ln x/(1 + ln x)² changes from positive to negative at 1. The maximum is −1.",
  "keys": [
   "e16"
  ],
  "range": "127"
 },
 {
  "id": "E3.22",
  "group": 6,
  "title": "Two decaying modes",
  "page": 128,
  "end": 128,
  "figure": 128,
  "tag": "Problem class",
  "exercise": 22,
  "question": "For y = exp(−t) − exp(−3t), why does the solution initially rise and when does it peak?",
  "answer": "The faster decay enters with a minus sign. At zero the slope is −1 + 3 = 2. The derivative vanishes when exp(2t) = 3 and then becomes negative. The peak time is (ln 3)/2.",
  "keys": [
   "e22"
  ],
  "range": "128"
 },
 {
  "id": "E3.24",
  "group": 6,
  "title": "Seeds and seedlings",
  "page": 129,
  "end": 129,
  "figure": 129,
  "tag": "Problem class",
  "exercise": 24,
  "question": "When does L = 300t exp(−0.4t) reach its maximum, and how large is the inflow 300 exp(−0.4t) then?",
  "answer": "For t in months, L′ has the sign of 1 − 0.4t. At 2.5 months L = 750/e seedlings. The inflow and loss rates are both 300/e seedlings per month.",
  "keys": [
   "e24"
  ],
  "range": "129"
 },
 {
  "id": "E3.25",
  "group": 6,
  "title": "A growing oscillation",
  "page": 130,
  "end": 130,
  "figure": 130,
  "tag": "Problem class",
  "exercise": 25,
  "question": "Given y″ − 6y′ + 13y = 0, y(0) = 1 and y′(0) = 3, what value does y take half an oscillation later?",
  "answer": "The roots are 3 ± 2i. The data give y = exp(3t) cos(2t). At t = π/2 the cosine is −1, so y = −exp(3π/2).",
  "keys": [
   "e25"
  ],
  "range": "130"
 },
 {
  "id": "E3.31",
  "group": 6,
  "title": "An exponential drive",
  "page": 131,
  "end": 131,
  "figure": 131,
  "tag": "Problem class",
  "exercise": 31,
  "question": "Which free correction makes exp(3t)/13 solve y″ + 4y = exp(3t) with both initial values zero?",
  "answer": "The exponential starts with position 1/13 and velocity 3/13. Add −cos(2t)/13 − 3 sin(2t)/26 to cancel both.",
  "keys": [
   "e31"
  ],
  "range": "131"
 },
 {
  "id": "E3.32",
  "group": 6,
  "title": "Forcing at a double root",
  "page": 132,
  "end": 132,
  "figure": 132,
  "tag": "Problem class",
  "exercise": 32,
  "question": "For y″ + 2y′ + y = exp(−t) with both initial values zero, at what time is the response largest?",
  "answer": "Putting y = exp(−t)u gives u″ = 1 and u = t²/2. Then y′ = t exp(−t)(1 − t/2) changes from positive to negative at 2. The peak is 2 exp(−2).",
  "keys": [
   "e32"
  ],
  "range": "132"
 },
 {
  "id": "E3.34",
  "group": 6,
  "title": "Resonance from rest",
  "page": 133,
  "end": 133,
  "figure": 133,
  "tag": "Problem class",
  "exercise": 34,
  "question": "For x″ + 4x = cos(2t) from rest at zero, what coefficient makes x = At sin(2t) a solution?",
  "answer": "The second derivative is 4A cos(2t) − 4At sin(2t). Adding 4x cancels the last term. Thus A = 1/4. Both x and its derivative vanish at zero.",
  "keys": [
   "e34"
  ],
  "range": "133"
 },
 {
  "id": "E3.36",
  "group": 6,
  "title": "Equal displacements and unequal velocities",
  "page": 134,
  "end": 134,
  "figure": 134,
  "tag": "Problem class",
  "exercise": 36,
  "question": "For x″ + 4x = cos(νt) from rest at zero, which measurement at t = 10π distinguishes ν = 1.8 from ν = 2?",
  "answer": "Both displacements are zero. The velocities are 0 and 5π respectively. For unit mass the energies are therefore 0 and 25π²/2.",
  "keys": [
   "e36"
  ],
  "range": "134"
 }
];
