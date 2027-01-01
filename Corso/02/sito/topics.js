const topics = [
 {
  "id": "M2.40",
  "group": 1,
  "title": "Two models for one lake",
  "page": 3,
  "end": 4,
  "figure": 4,
  "tag": "Core",
  "exercise": 1,
  "question": "A lake holds 150 fish and gains 112.5 fish per year at the first survey. Can this information alone determine next year’s count?",
  "answer": "The data fix the initial tangent, N = 150 + 112.5t. Both N′ = 0.75N and N′ = N(1 − N/600) have that tangent. After one year they predict about 318 and 285 fish respectively.",
  "keys": [
   "start",
   "match"
  ],
  "range": "3–4"
 },
 {
  "id": "M2.02",
  "group": 1,
  "title": "Newton and Leibniz",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "History",
  "exercise": 14,
  "question": "A probe in a room at 20 °C reads 80 °C and then 50 °C two minutes later. If the temperature excess halves every two minutes, what is the next reading?",
  "answer": "The excesses are 60, 30 and 15 degrees. The third reading is 20 + 15 = 35 °C. A constant fall of 30 degrees every two minutes would give 20 °C.",
  "keys": [
   "205",
   "206"
  ],
  "range": "5–6"
 },
 {
  "id": "M2.03",
  "group": 1,
  "title": "Order and initial data",
  "page": 7,
  "end": 8,
  "figure": 8,
  "tag": "Core",
  "exercise": 2,
  "question": "Two bodies start at height h with velocities 0 and v. Both have acceleration −g. How far apart are they vertically at time t before impact?",
  "answer": "Their heights are h − gt²/2 and h + vt − gt²/2. Their vertical separation is |v|t. Specifying the initial height alone leaves the term vt undetermined.",
  "keys": [
   "207",
   "208"
  ],
  "range": "7–8"
 },
 {
  "id": "M2.04",
  "group": 1,
  "title": "Linearity and autonomy",
  "page": 9,
  "end": 10,
  "figure": 10,
  "tag": "Core",
  "exercise": 1,
  "question": "For y′ = t − y, compare the slopes at (0, 1) and (2, 1). Is the equation linear, autonomous or both?",
  "answer": "The slopes are −1 and 1 at the same height. The field depends on time. Writing y′ + y = t shows that the equation is linear.",
  "keys": [
   "209",
   "autonomy"
  ],
  "range": "9–10"
 },
 {
  "id": "M2.08",
  "group": 1,
  "title": "The Cauchy problem",
  "page": 11,
  "end": 11,
  "figure": 11,
  "tag": "Core",
  "exercise": 3,
  "question": "For y′ = 2t, which solution passes through (1, 3), and why is it unique?",
  "answer": "Integration gives y = t² + C. The datum fixes C = 2. Two solutions differ by a constant and agreement at one point makes that constant zero.",
  "keys": [
   "215"
  ],
  "range": "11"
 },
 {
  "id": "M2.09",
  "group": 1,
  "title": "Direction fields",
  "page": 12,
  "end": 14,
  "figure": 12,
  "tag": "Core",
  "exercise": 4,
  "question": "For y′ = t − y, what slopes should the three segments at t = 1 have at heights 0, 1 and 2?",
  "answer": "The slopes are 1, 0 and −1 respectively. Each unit increase in height reduces the slope by one.",
  "keys": [
   "216",
   "217",
   "218"
  ],
  "range": "12–14"
 },
 {
  "id": "M2.10",
  "group": 1,
  "title": "Zero slopes",
  "page": 15,
  "end": 15,
  "figure": 15,
  "tag": "Worked example",
  "exercise": 5,
  "question": "For y′ = t − y, can a trajectory follow the line y = t for a whole interval?",
  "answer": "On that line the equation prescribes a horizontal tangent. The line itself has derivative 1. At a meeting with the line a solution has y′ = 0 and y″ = 1 − y′ = 1, hence a local minimum.",
  "keys": [
   "219"
  ],
  "range": "15"
 },
 {
  "id": "M2.11",
  "group": 1,
  "title": "Existence and uniqueness",
  "page": 16,
  "end": 18,
  "figure": 18,
  "tag": "Core",
  "exercise": 6,
  "question": "The exponential and logistic forecasts start together. Why does their later separation agree with the uniqueness theorem?",
  "answer": "The two laws use different functions of stock. Local uniqueness compares solutions of one equation with the same initial data. At 300 fish the two laws prescribe 225 and 150 fish per year.",
  "keys": [
   "220",
   "order",
   "221"
  ],
  "range": "16–18"
 },
 {
  "id": "M2.12",
  "group": 1,
  "title": "Picard iteration",
  "page": 19,
  "end": 20,
  "figure": 20,
  "tag": "Extension",
  "exercise": 7,
  "question": "From u₂ = 1 + t + t²/2 for y′ = y, y(0) = 1, what residual and value error does the next Picard iterate give at t = 1?",
  "answer": "Integrating u₂ from 0 to t and adding 1 gives u₃ = u₂ + t³/6. The residual u₃′ − u₃ equals −1/6 at t = 1. The error u₃ − exp(t) there is 8/3 − e ≈ −0.0516.",
  "keys": [
   "222",
   "picard"
  ],
  "range": "19–20"
 },
 {
  "id": "M2.14",
  "group": 2,
  "title": "Separation of variables",
  "page": 21,
  "end": 21,
  "figure": 21,
  "tag": "Core",
  "exercise": 9,
  "question": "If y′ = a(t)b(y) and b(c) = 0, which solution disappears on division by b(y)?",
  "answer": "The constant solution y = c. On an interval avoiding every zero of b, an antiderivative B of 1/b gives dB(y(t))/dt = a(t).",
  "keys": [
   "225"
  ],
  "range": "21"
 },
 {
  "id": "M2.15",
  "group": 2,
  "title": "Equilibrium solutions",
  "page": 22,
  "end": 22,
  "figure": 22,
  "tag": "Core",
  "exercise": 9,
  "question": "For y′ = 2t(y − 1), which solution has y(0) = 0? Can it reach 1?",
  "answer": "The solution is 1 − exp(t²). Its difference from 1 is strictly negative. Keeping only the positive sign after exponentiating ln|y − 1| would lose this branch.",
  "keys": [
   "226"
  ],
  "range": "22"
 },
 {
  "id": "M2.16",
  "group": 2,
  "title": "Natural growth",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Core",
  "exercise": 10,
  "question": "A population grows continuously at 0.1 per year per individual. Starting from 50 or 100, how long does doubling take?",
  "answer": "Both gains take ln(2)/0.1 ≈ 6.93 years. The multiplier exp(0.1t) equals 2 at the same time for every positive initial stock.",
  "keys": [
   "227",
   "228"
  ],
  "range": "23–24"
 },
 {
  "id": "M2.17",
  "group": 2,
  "title": "Maximal intervals",
  "page": 25,
  "end": 26,
  "figure": 26,
  "tag": "Core",
  "exercise": 11,
  "question": "For y′ = y² and y(0) = 1, the formula 1/(1 − t) gives −1 at t = 2. Why is that value outside the solution of the initial value problem?",
  "answer": "The solution ends at the pole t = 1. Its maximal interval through zero is (−∞, 1). The negative branch on (1, ∞) has a separate interval of existence.",
  "keys": [
   "229",
   "interval"
  ],
  "range": "25–26"
 },
 {
  "id": "M2.18",
  "group": 2,
  "title": "An implicit cubic",
  "page": 27,
  "end": 28,
  "figure": 28,
  "tag": "Extension",
  "exercise": 12,
  "question": "For y³ − 5y = 13 − (x − 2)², what makes (1, 3) a regular point of the upper branch?",
  "answer": "The derivative with respect to y is 3y² − 5, which equals 22 there. The implicit function theorem gives a local graph. Its slope at (1, 3) is 2/22 = 1/11.",
  "keys": [
   "230",
   "231"
  ],
  "range": "27–28"
 },
 {
  "id": "M2.19",
  "group": 2,
  "title": "Selecting a branch",
  "page": 29,
  "end": 30,
  "figure": 30,
  "tag": "Extension",
  "exercise": 12,
  "question": "How can the branch through (1, 3) of y³ − 5y = 13 − (x − 2)² end at finite height?",
  "answer": "On y > s = √(5/3) the cubic increases strictly. At y = s its derivative vanishes. The endpoints x = 2 ± √(13 + 10s/3) give a nonzero numerator in y′ = (4 − 2x)/(3y² − 5), so the slope diverges.",
  "keys": [
   "232",
   "233"
  ],
  "range": "29–30"
 },
 {
  "id": "M2.20",
  "group": 2,
  "title": "Semicircles and extra factors",
  "page": 31,
  "end": 32,
  "figure": 32,
  "tag": "Worked example",
  "exercise": 13,
  "question": "Multiplying x² + y² − 4 by y − 2x adds a line to the zero set. Does that line solve y′ = −x/y?",
  "answer": "At x ≠ 0 on the line y = 2x, the field prescribes −1/2. The line has slope 2. At the origin the field is undefined.",
  "keys": [
   "234",
   "235"
  ],
  "range": "31–32"
 },
 {
  "id": "M2.01",
  "group": 2,
  "title": "The cooling experiment",
  "page": 33,
  "end": 34,
  "figure": 34,
  "tag": "Worked example",
  "exercise": 14,
  "question": "A probe falls from 80 °C to 50 °C in two minutes in a room at 20 °C. When do linear cooling and Newton’s law each predict 35 °C?",
  "answer": "At 15 degrees per minute the fall takes three minutes. Under Newton’s law the excess halves every two minutes. Two halvings take four minutes.",
  "keys": [
   "202",
   "203"
  ],
  "range": "33–34"
 },
 {
  "id": "M2.21",
  "group": 2,
  "title": "Estimating a cooling rate",
  "page": 35,
  "end": 37,
  "figure": 37,
  "tag": "Core",
  "exercise": 14,
  "question": "With a room at 20 °C and readings 80 °C and 50 °C two minutes apart, which ratio gives the rate constant in Newton’s law?",
  "answer": "The excess ratio (50 − 20)/(80 − 20) = 1/2 equals exp(−2k). Hence k = ln(2)/2 ≈ 0.3466 per minute.",
  "keys": [
   "236",
   "237",
   "238"
  ],
  "range": "35–37"
 },
 {
  "id": "M2.39",
  "group": 2,
  "title": "An independent reading",
  "page": 38,
  "end": 38,
  "figure": 38,
  "tag": "Worked example",
  "exercise": 15,
  "question": "The probe reads 36 °C after four minutes. What are the signed errors of the linear prediction of 20 °C and Newton’s prediction of 35 °C?",
  "answer": "Subtract the observation from each prediction. The errors are −16 °C and −1 °C. A one-degree error bound on this last reading would include 35 °C at the lower endpoint.",
  "keys": [
   "271"
  ],
  "range": "38"
 },
 {
  "id": "M2.22",
  "group": 2,
  "title": "A mixing tank",
  "page": 39,
  "end": 40,
  "figure": 40,
  "tag": "Worked example",
  "exercise": 16,
  "question": "A well-mixed 100 L tank receives and loses 80 L/min. What fraction of the initial concentration gap remains after 1.25 minutes?",
  "answer": "The gap decays as exp(−0.8t), since 80/100 = 0.8 per minute. At t = 1.25 the fraction remaining is exp(−1) ≈ 0.368.",
  "keys": [
   "239",
   "240"
  ],
  "range": "39–40"
 },
 {
  "id": "M2.26",
  "group": 2,
  "title": "Malthus and Verhulst",
  "page": 41,
  "end": 42,
  "figure": 42,
  "tag": "History",
  "exercise": 33,
  "question": "For P′ = rP − bP² with r, b > 0, how does doubling a positive stock P affect the rate per individual?",
  "answer": "The per capita rate falls from r − bP to r − 2bP, a decrease of bP. With b = 0 the per capita rate would stay constant.",
  "keys": [
   "247",
   "248"
  ],
  "range": "41–42"
 },
 {
  "id": "M2.28",
  "group": 2,
  "title": "Capacity and phase lines",
  "page": 43,
  "end": 44,
  "figure": 44,
  "tag": "Core",
  "exercise": 34,
  "question": "For P′ = P(1 − P/10), which way does a population of 2 move? What about one of 12?",
  "answer": "The rates are 1.6 and −2.4. The first population rises and the second falls. Both approach 10. Uniqueness prevents crossing the equilibrium.",
  "keys": [
   "250",
   "251"
  ],
  "range": "43–44"
 },
 {
  "id": "M2.29",
  "group": 2,
  "title": "Logistic integration",
  "page": 45,
  "end": 47,
  "figure": 47,
  "tag": "Core",
  "exercise": 35,
  "question": "Why does the integral contain a difference of logarithms?",
  "answer": "For P different from 0 and K, K/[P(K − P)] = 1/P + 1/(K − P). Since d(K − P)/dP = −1, integration gives ln|P| − ln|K − P| + C. Check P = 0 and P = K separately.",
  "keys": [
   "252",
   "253",
   "254"
  ],
  "range": "45–47"
 },
 {
  "id": "M2.30",
  "group": 2,
  "title": "Checking the solution",
  "page": 48,
  "end": 49,
  "figure": 49,
  "tag": "Core",
  "exercise": 35,
  "question": "For P′ = P(1 − P/10) and P(0) = 12, what sign must the constant A have in P = 10/(1 + A exp(−t))?",
  "answer": "A = 10/12 − 1 = −1/6. For t ≥ 0 the denominator increases from 5/6 towards 1. The stock decreases to 10 from above.",
  "keys": [
   "255",
   "256"
  ],
  "range": "48–49"
 },
 {
  "id": "M2.31",
  "group": 2,
  "title": "Growth and target times",
  "page": 50,
  "end": 51,
  "figure": 51,
  "tag": "Core",
  "exercise": 36,
  "question": "A logistic population starts at 0.6K. When is its growth rate greatest for t ≥ 0?",
  "answer": "The stock already exceeds K/2 and continues to rise. Since P″ = r(1 − 2P/K)P′ is negative, the largest future rate occurs at t = 0. The inflection lies in the past.",
  "keys": [
   "257",
   "258"
  ],
  "range": "50–51"
 },
 {
  "id": "M2.41",
  "group": 2,
  "title": "The lake by separation",
  "page": 52,
  "end": 54,
  "figure": 54,
  "tag": "Worked example",
  "exercise": 36,
  "question": "Starting from 150 fish, when do E′ = 0.75E and N′ = N(1 − N/600) first give 450 fish?",
  "answer": "The exponential stock triples in ln(3)/0.75 ≈ 1.465 years. The logistic odds rise from 1/3 to 3 in ln(9) ≈ 2.197 years. Annual surveys first record at least 450 in years 2 and 3 respectively.",
  "keys": [
   "scale",
   "odds",
   "hit"
  ],
  "range": "52–54"
 },
 {
  "id": "M3.02",
  "group": 3,
  "title": "Linear equations",
  "page": 55,
  "end": 56,
  "figure": 56,
  "tag": "Core",
  "exercise": 17,
  "question": "Can a differentiable solution of t²y′ + ty = 1 include t = 0?",
  "answer": "At t = 0 the original equation would require 0 = 1. Division by t² is valid on either open half-line.",
  "keys": [
   "305",
   "306"
  ],
  "range": "55–56"
 },
 {
  "id": "M3.03",
  "group": 3,
  "title": "Superposition and the product rule",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Core",
  "exercise": 17,
  "question": "Two functions solve y′ + y = 1. Which of their sum, mean and difference solves the same equation?",
  "answer": "The mean does. Applying the operator to the sum gives 2 and applying it to the difference gives 0. Every linear combination whose coefficients sum to 1 preserves this input.",
  "keys": [
   "307",
   "308"
  ],
  "range": "57–58"
 },
 {
  "id": "M3.04",
  "group": 3,
  "title": "The integrating factor",
  "page": 59,
  "end": 61,
  "figure": 61,
  "tag": "Core",
  "exercise": 18,
  "question": "For y′ + 2y = 6 and y(1) = 5, which integrating factor has value 1 at the initial time?",
  "answer": "Integrating 2 from 1 to t gives μ(t) = exp(2(t − 1)). The product starts at 5. Integrating its derivative 6μ yields y = 3 + 2 exp(−2(t − 1)).",
  "keys": [
   "309",
   "310",
   "constant"
  ],
  "range": "59–61"
 },
 {
  "id": "M3.05",
  "group": 3,
  "title": "An island colony",
  "page": 62,
  "end": 63,
  "figure": 63,
  "tag": "Worked example",
  "exercise": 19,
  "question": "An island colony follows N′ = 60 − 0.2N. At N = 300 immigration stops. What population does the model predict five years later?",
  "answer": "After immigration stops the equation is N′ = −0.2N. The stock falls to 300 exp(−1) ≈ 110 birds. The original equilibrium depended on the inflow.",
  "keys": [
   "311",
   "312"
  ],
  "range": "62–63"
 },
 {
  "id": "M3.06",
  "group": 3,
  "title": "Survival of marked birds",
  "page": 64,
  "end": 65,
  "figure": 65,
  "tag": "Worked example",
  "exercise": 20,
  "question": "Of 1,000 marked birds, about 368 survive to year five and 50 to year ten. In which period is the loss fraction greater, and in which do more birds die?",
  "answer": "The losses are about 632 and 318. Their respective denominators are 1,000 and 368, giving loss fractions of about 63% and 86%. More birds die in the first interval and a larger fraction dies in the second.",
  "keys": [
   "313",
   "314"
  ],
  "range": "64–65"
 },
 {
  "id": "M3.07",
  "group": 3,
  "title": "Seasonal growth in a meadow",
  "page": 66,
  "end": 67,
  "figure": 67,
  "tag": "Extension",
  "exercise": 21,
  "question": "A seasonal rate differs from its mean by 0.08 cos(πt/6) per month. Can counts at months 0, 6 and 12 distinguish this law from constant growth at the mean rate?",
  "answer": "The extra log growth is (0.48/π) sin(πt/6), zero at all three dates. A count at month 3 would test a predicted ratio of exp(0.48/π) ≈ 1.165 between the two curves.",
  "keys": [
   "315",
   "316"
  ],
  "range": "66–67"
 },
 {
  "id": "M3.08",
  "group": 3,
  "title": "A changing direction field",
  "page": 68,
  "end": 69,
  "figure": 69,
  "tag": "Worked example",
  "exercise": 22,
  "question": "In y′ = 3x²(2 − y), every solution has a horizontal tangent at x = 0. Which height gives a horizontal solution for all x?",
  "answer": "Only y = 2 makes 3x²(2 − y) vanish for every x. The solution through (0, 1) increases on both sides of zero.",
  "keys": [
   "317",
   "318"
  ],
  "range": "68–69"
 },
 {
  "id": "M3.09",
  "group": 3,
  "title": "A logarithmic solution",
  "page": 70,
  "end": 71,
  "figure": 71,
  "tag": "Worked example",
  "exercise": 23,
  "question": "Where does y = ln(x)/x reach its maximum, and how does the slope field confirm the height?",
  "answer": "The sign of y′ is the sign of 1 − ln(x). It changes from positive to negative at e. The zero-slope curve y = 1/x also gives height 1/e there.",
  "keys": [
   "319",
   "320"
  ],
  "range": "70–71"
 },
 {
  "id": "M3.10",
  "group": 3,
  "title": "A singular coefficient",
  "page": 72,
  "end": 73,
  "figure": 73,
  "tag": "Extension",
  "exercise": 24,
  "question": "For xy′ + y = 2x the solutions on x > 0 have the form y = x + C/x. Which of them extends through zero?",
  "answer": "A finite limit forces C = 0. The extension y = x solves the original equation everywhere. The divided form y′ + y/x = 2 remains undefined at zero.",
  "keys": [
   "321",
   "322"
  ],
  "range": "72–73"
 },
 {
  "id": "M3.11",
  "group": 3,
  "title": "A warming room",
  "page": 74,
  "end": 76,
  "figure": 76,
  "tag": "Worked example",
  "exercise": 25,
  "question": "A probe starts at 80 °C and obeys T′ = 0.6(20 + t − T) with time in minutes. At what temperature does it stop cooling?",
  "answer": "The excess above the room is (60 + 1/0.6) exp(−0.6t) − 1/0.6. It vanishes after ln(37)/0.6 ≈ 6.02 minutes. The minimum reading is then 20 + 6.02 = 26.02 °C.",
  "keys": [
   "272",
   "323",
   "324"
  ],
  "range": "74–76"
 },
 {
  "id": "M4.02",
  "group": 4,
  "title": "The Bernoulli substitution",
  "page": 77,
  "end": 78,
  "figure": 78,
  "tag": "Core",
  "exercise": 26,
  "question": "For y′ + py = qyⁿ with y > 0 and n ≠ 1, which multiplier produces the derivative of v = y^(1−n)?",
  "answer": "Multiply every term by (1 − n)y^(−n). The derivative becomes v′, the coefficient of v is (1 − n)p and the input becomes (1 − n)q.",
  "keys": [
   "405",
   "406"
  ],
  "range": "77–78"
 },
 {
  "id": "M4.03",
  "group": 4,
  "title": "A reciprocal term",
  "page": 79,
  "end": 80,
  "figure": 80,
  "tag": "Worked example",
  "exercise": 27,
  "question": "For y′ − 3y/(2x) = 2x/y with x > 0, which linear equation does v = y² satisfy?",
  "answer": "Multiplication by 2y gives v′ − 3v/x = 4x. The integrating factor is 1/x³. The two data y(1) = ±1 give the same v(1) = 1.",
  "keys": [
   "407",
   "408"
  ],
  "range": "79–80"
 },
 {
  "id": "M4.04",
  "group": 4,
  "title": "An endpoint at zero",
  "page": 81,
  "end": 81,
  "figure": 81,
  "tag": "Core",
  "exercise": 27,
  "question": "The branch y = x√(5x − 4) tends to zero as x decreases to 4/5. Can it solve y′ − 3y/(2x) = 2x/y at the endpoint?",
  "answer": "The term 2x/y is undefined there. The derivative of the positive branch tends to positive infinity. The maximal interval through 1 is (4/5, ∞).",
  "keys": [
   "409"
  ],
  "range": "81"
 },
 {
  "id": "M4.05",
  "group": 4,
  "title": "A fractional exponent",
  "page": 82,
  "end": 83,
  "figure": 83,
  "tag": "Worked example",
  "exercise": 28,
  "question": "With v = y^(−1/3) and v = x − x²/2, what happens to y as x approaches 2 from below?",
  "answer": "The factorisation v = x(2 − x)/2 gives v → 0 from above. Hence y = 1/v³ tends to positive infinity. The negative values for x > 2 belong to another branch.",
  "keys": [
   "410",
   "411"
  ],
  "range": "82–83"
 },
 {
  "id": "M4.06",
  "group": 4,
  "title": "The missing solution",
  "page": 84,
  "end": 84,
  "figure": 84,
  "tag": "Core",
  "exercise": 28,
  "question": "Does xy′ + 6y = 3xy^(4/3) admit a solution through (1, 0) even though v = y^(−1/3) is singular there?",
  "answer": "The zero function satisfies the original equation. For x > 0 the derivative of the rate with respect to y is continuous near y = 0. Local uniqueness excludes a delayed departure.",
  "keys": [
   "412"
  ],
  "range": "84"
 },
 {
  "id": "M4.07",
  "group": 4,
  "title": "Capital per worker",
  "page": 85,
  "end": 86,
  "figure": 86,
  "tag": "Extension",
  "exercise": 29,
  "question": "For k′ = 0.6√k − 0.2k on a positive branch, how do the equilibria of the transformed and original equations compare?",
  "answer": "With v = √k, the equation is v′ = 0.3 − 0.1v. Its equilibrium v = 3 gives k = 9. The original equation also admits k = 0, lost on division by √k.",
  "keys": [
   "413",
   "414"
  ],
  "range": "85–86"
 },
 {
  "id": "M4.08",
  "group": 4,
  "title": "Waiting to leave zero",
  "page": 87,
  "end": 88,
  "figure": 88,
  "tag": "Extension",
  "exercise": 29,
  "question": "Why can a solution of k′ = 0.6√k − 0.2k with k(0) = 0 start growing after a wait of two years?",
  "answer": "Take k = 0 until year 2 and k = 9[1 − exp(−0.1(t − 2))]² thereafter. The two values and both derivatives agree at year 2. Shifting the departure time gives further solutions.",
  "keys": [
   "415",
   "416"
  ],
  "range": "87–88"
 },
 {
  "id": "M4.09",
  "group": 4,
  "title": "An inverse square",
  "page": 89,
  "end": 90,
  "figure": 90,
  "tag": "Worked example",
  "exercise": 30,
  "question": "If v = y⁻² = x³(2 − x), which sign and interval give the solution with y(1) = 1?",
  "answer": "Use y = 1/√v on (0, 2). The negative sign would give −1 at x = 1. At both ends v tends to zero and the magnitude of y diverges.",
  "keys": [
   "417",
   "418"
  ],
  "range": "89–90"
 },
 {
  "id": "M4.10",
  "group": 4,
  "title": "A minimum in the field",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Worked example",
  "exercise": 30,
  "question": "On the positive branch y = 1/√(x³(2 − x)), where does the slope change sign?",
  "answer": "The derivative of the expression under the square root is 2x²(3 − 2x). Its maximum at x = 3/2 gives a minimum of y there. The slope changes from negative to positive and the minimum is 4/√27.",
  "keys": [
   "419"
  ],
  "range": "91"
 },
 {
  "id": "M2.42",
  "group": 4,
  "title": "The lake by substitution",
  "page": 92,
  "end": 96,
  "figure": 96,
  "tag": "Core",
  "exercise": 37,
  "question": "With N(0) = 150 and N′ = N(1 − N/600), which equation does v = 600/N satisfy? What year-one count follows?",
  "answer": "The chain rule gives v′ = 1 − v and v(0) = 4. Thus v = 1 + 3 exp(−t) and N(1) = 600/(1 + 3/e) ≈ 285.22 fish. At N = 600 the transformed variable remains finite and equals 1.",
  "keys": [
   "recip",
   "solve",
   "compare",
   "curvature",
   "observe"
  ],
  "range": "92–96"
 },
 {
  "id": "M4.13",
  "group": 4,
  "title": "Alternative crowding laws",
  "page": 97,
  "end": 98,
  "figure": 98,
  "tag": "Extension",
  "exercise": 31,
  "question": "At half capacity, how do the per capita rates r[1 − (N/K)^ν] compare for ν = 1 and ν = 2 with the same r?",
  "answer": "The rates are r/2 and 3r/4. The second is 50% larger. At K both are zero. Above K the squared fraction gives the more negative rate.",
  "keys": [
   "423",
   "424"
  ],
  "range": "97–98"
 },
 {
  "id": "M4.14",
  "group": 4,
  "title": "Peak recruitment",
  "page": 99,
  "end": 99,
  "figure": 99,
  "tag": "Extension",
  "exercise": 31,
  "question": "For N′ = 0.3N[1 − (N/600)²], which stock gives the largest recruitment, and what is that rate?",
  "answer": "Differentiation gives 0.3[1 − 3(N/600)²]. Its positive zero is 600/√3 ≈ 346.41 fish. Recruitment there is about 69.28 fish per year.",
  "keys": [
   "425"
  ],
  "range": "99"
 },
 {
  "id": "M2.27",
  "group": 5,
  "title": "The Essex registers",
  "page": 100,
  "end": 100,
  "figure": 100,
  "tag": "History",
  "exercise": 38,
  "question": "In the Essex table for 1816, which count should be used to test a prediction made from the registers for 1811, 1821 and 1831?",
  "answer": "Use the register count of 270,270. The entry 272,100 is a value from the formula published in 1838. Comparing two model values alone would leave the observation out.",
  "keys": [
   "249"
  ],
  "range": "100"
 },
 {
  "id": "M2.32",
  "group": 5,
  "title": "Fitting three counts",
  "page": 101,
  "end": 102,
  "figure": 102,
  "tag": "Worked example",
  "exercise": 38,
  "question": "The reconstructed Essex count for 1816 is 272,052.89. How far is it from the register count of 270,270 and the published formula value of 272,100?",
  "answer": "The reconstruction is 1,782.89 people above the register and 47.11 below the published formula value. Only the first difference measures error against an observation.",
  "keys": [
   "259",
   "260"
  ],
  "range": "101–102"
 },
 {
  "id": "M2.43",
  "group": 5,
  "title": "An inadmissible capacity",
  "page": 103,
  "end": 105,
  "figure": 105,
  "tag": "Extension",
  "exercise": 39,
  "question": "For the Essex counts 252,473, 270,270 and 289,424 at five-year intervals, which inequality must hold for growth below a fixed logistic capacity?",
  "answer": "The second growth factor must be smaller because the per capita rate decreases. The factors instead rise from 1.07049 to 1.07087. Fitting the reciprocals gives a negative capacity.",
  "keys": [
   "shortfit",
   "forecast",
   "residual"
  ],
  "range": "103–105"
 },
 {
  "id": "M2.33",
  "group": 5,
  "title": "A fixed withdrawal",
  "page": 106,
  "end": 107,
  "figure": 107,
  "tag": "Extension",
  "exercise": 32,
  "question": "For P′ = P(1 − P/10) − 1.6 while P > 0, how do initial stocks of 1 and 3 evolve?",
  "answer": "The net rate is −(P − 2)(P − 8)/10. Starting at 1 the stock falls to zero in finite time and withdrawal stops. Starting at 3 the stock rises towards 8.",
  "keys": [
   "261",
   "262"
  ],
  "range": "106–107"
 },
 {
  "id": "M2.34",
  "group": 5,
  "title": "The threshold",
  "page": 108,
  "end": 109,
  "figure": 109,
  "tag": "Extension",
  "exercise": 32,
  "question": "At the critical withdrawal of 2.5, how do stocks starting at 4 and 6 differ under P′ = −(P − 5)²/10?",
  "answer": "Writing u = P − 5 gives u = u₀/(1 + u₀t/10). Starting at 4 the stock reaches zero at t = 8. Starting at 6 it approaches 5 from above.",
  "keys": [
   "263",
   "264"
  ],
  "range": "108–109"
 },
 {
  "id": "M2.44",
  "group": 5,
  "title": "From Bernoulli to Riccati",
  "page": 110,
  "end": 111,
  "figure": 111,
  "tag": "Core",
  "exercise": 40,
  "question": "For N′ = 0.6N − 0.001N² − 80, why does shifting by 200 before taking a reciprocal give a linear equation?",
  "answer": "At N = 200 the net rate vanishes. Thus D = N − 200 satisfies D′ = 0.2D − 0.001D². For D ≠ 0, w = 1/D gives w′ + 0.2w = 0.001. Keep N = 200 separately.",
  "keys": [
   "426",
   "empty"
  ],
  "range": "110–111"
 },
 {
  "id": "E2.01",
  "group": 6,
  "title": "Two laws, one tangent",
  "page": 112,
  "end": 112,
  "figure": 112,
  "tag": "Problem class",
  "exercise": 1,
  "question": "For E′ = 0.75E and N′ = N(1 − N/600), at which stocks are the total rates equal? Which law gives the larger rate at 300 fish?",
  "answer": "At the same stock P, the exponential rate minus the logistic rate is P(P − 150)/600. The two rates coincide at 0 and 150. At 300 the rates are 225 and 150 fish per year.",
  "keys": [
   "e1"
  ],
  "range": "112"
 },
 {
  "id": "E2.04",
  "group": 6,
  "title": "Constructing a slope field",
  "page": 113,
  "end": 113,
  "figure": 113,
  "tag": "Problem class",
  "exercise": 4,
  "question": "For y′ = t − y, which way do the segments tilt on either side of the line y = t?",
  "answer": "They tilt up below the line and down above it. On the line they are horizontal. The line itself has slope one, so it cannot be a solution.",
  "keys": [
   "e4"
  ],
  "range": "113"
 },
 {
  "id": "E2.05",
  "group": 6,
  "title": "The minimum of a solution",
  "page": 114,
  "end": 114,
  "figure": 114,
  "tag": "Problem class",
  "exercise": 5,
  "question": "When does the solution of y′ = t − y with y(0) = 1 reach its minimum?",
  "answer": "The product rule gives (exp(t)y)′ = t exp(t). Integration gives exp(t)y = (t − 1)exp(t) + C, and y(0) = 1 fixes C = 2. The derivative 1 − 2 exp(−t) changes from negative to positive at t = ln 2. The minimum value is ln 2.",
  "keys": [
   "e5"
  ],
  "range": "114"
 },
 {
  "id": "E2.06",
  "group": 6,
  "title": "A delayed departure from zero",
  "page": 115,
  "end": 115,
  "figure": 115,
  "tag": "Problem class",
  "exercise": 6,
  "question": "How can a solution of y′ = 2√|y| with y(0) = 0 stay at zero until a prescribed time a > 0?",
  "answer": "Set y = 0 up to time a and y = (t − a)² afterwards. Both one-sided derivatives at the join vanish, as the equation requires.",
  "keys": [
   "e6"
  ],
  "range": "115"
 },
 {
  "id": "E2.09",
  "group": 6,
  "title": "The solution lost by division",
  "page": 116,
  "end": 116,
  "figure": 116,
  "tag": "Problem class",
  "exercise": 9,
  "question": "Which solution might disappear when separating y′ = 2t(y − 1)?",
  "answer": "Division by y − 1 excludes the equilibrium y = 1. With y(0) = a, the full answer is y = 1 + (a − 1) exp(t²), including a = 1.",
  "keys": [
   "e9"
  ],
  "range": "116"
 },
 {
  "id": "E2.11",
  "group": 6,
  "title": "The interval through zero",
  "page": 117,
  "end": 117,
  "figure": 117,
  "tag": "Problem class",
  "exercise": 11,
  "question": "How far back can we follow the solution of y′ = y² from y(0) = −1?",
  "answer": "The solution y = −1/(1 + t) has a pole at −1. The interval containing zero is (−1, ∞). For positive times the solution approaches zero from below.",
  "keys": [
   "e11"
  ],
  "range": "117"
 },
 {
  "id": "E2.14",
  "group": 6,
  "title": "Cooling to a target",
  "page": 118,
  "end": 118,
  "figure": 118,
  "tag": "Problem class",
  "exercise": 14,
  "question": "A probe cools from 80 °C to 50 °C in two minutes in a room at 20 °C. Under Newton’s law, when will it reach 35 °C?",
  "answer": "The excess falls from 60 to 30 degrees. Each halving takes two minutes, so the excess reaches 15 degrees at four minutes.",
  "keys": [
   "e14"
  ],
  "range": "118"
 },
 {
  "id": "E2.16",
  "group": 6,
  "title": "Salt in a tank",
  "page": 119,
  "end": 119,
  "figure": 119,
  "tag": "Problem class",
  "exercise": 16,
  "question": "A well-mixed 100 L tank starts with fresh water. Brine at 3 g/L enters at 80 L/min and the mixture leaves at the same rate. When is the concentration 2.7 g/L?",
  "answer": "The balance gives c′ = 0.8(3 − c). The gap 3 − c falls to one tenth of its initial value after ln(10)/0.8 minutes, about 2.88 minutes.",
  "keys": [
   "e16"
  ],
  "range": "119"
 },
 {
  "id": "E2.18",
  "group": 6,
  "title": "Starting at time one",
  "page": 120,
  "end": 120,
  "figure": 120,
  "tag": "Problem class",
  "exercise": 18,
  "question": "For y′ + 2y = 6 with y(1) = 5, which of 3 + 2 exp(−2t) and 3 + 2 exp(−2(t − 1)) satisfies the datum?",
  "answer": "Both functions solve the equation. At time 1 the first gives 3 + 2 exp(−2), whereas the second gives 5. The initial slope is 6 − 10 = −4.",
  "keys": [
   "e18"
  ],
  "range": "120"
 },
 {
  "id": "E2.19",
  "group": 6,
  "title": "Immigration into a colony",
  "page": 121,
  "end": 121,
  "figure": 121,
  "tag": "Problem class",
  "exercise": 19,
  "question": "A colony starts with 100 birds and follows N′ = 60 − 0.2N with time in years. When does it reach 200 birds?",
  "answer": "The equilibrium is 300. The gap falls from 200 to 100 in ln(2)/0.2 ≈ 3.47 years.",
  "keys": [
   "e19"
  ],
  "range": "121"
 },
 {
  "id": "E2.23",
  "group": 6,
  "title": "The leading coefficient vanishes",
  "page": 122,
  "end": 122,
  "figure": 122,
  "tag": "Problem class",
  "exercise": 23,
  "question": "Where is the maximum of the solution of x²y′ + xy = 1 through (1, 0)?",
  "answer": "On x > 0, (xy)′ = 1/x, hence y = ln(x)/x. The derivative has the sign of 1 − ln(x). The maximum is 1/e at x = e.",
  "keys": [
   "e23"
  ],
  "range": "122"
 },
 {
  "id": "E2.27",
  "group": 6,
  "title": "The endpoint of a square-root branch",
  "page": 123,
  "end": 123,
  "figure": 123,
  "tag": "Problem class",
  "exercise": 27,
  "question": "Why must the positive branch of y′ − 3y/(2x) = 2x/y through (1, 1) stop at x = 4/5?",
  "answer": "The substitution v = y² gives v = x²(5x − 4). The positive square root vanishes at 4/5, where the original equation divides by zero.",
  "keys": [
   "e27"
  ],
  "range": "123"
 },
 {
  "id": "E2.28",
  "group": 6,
  "title": "Inverting a fractional power",
  "page": 124,
  "end": 124,
  "figure": 124,
  "tag": "Problem class",
  "exercise": 28,
  "question": "On x > 0, what is the maximal interval through x = 1 for the solution of xy′ + 6y = 3xy^(4/3) with y(1) = 8?",
  "answer": "Setting v = y^(−1/3) gives v = x − x²/2. Its zeros bound the interval (0, 2). The original equation also admits y = 0, which fails this initial condition.",
  "keys": [
   "e28"
  ],
  "range": "124"
 },
 {
  "id": "E2.35",
  "group": 6,
  "title": "The lake by separation",
  "page": 125,
  "end": 125,
  "figure": 125,
  "tag": "Problem class",
  "exercise": 35,
  "question": "Which equilibria must we check before separating u′ = u(1 − u)?",
  "answer": "Check u = 0 and u = 1 directly. At u(0) = 1/4 the initial odds are 1/3. They grow by a factor exp(t), so u = 1/(1 + 3 exp(−t)).",
  "keys": [
   "e35"
  ],
  "range": "125"
 },
 {
  "id": "E2.37",
  "group": 6,
  "title": "A census one year later",
  "page": 126,
  "end": 126,
  "figure": 126,
  "tag": "Problem class",
  "exercise": 37,
  "question": "A census gives 288 ± 5 fish at year one. The two forecasts are 285.22 and 317.55. How large must the error bound be for both to be compatible with the count?",
  "answer": "At five fish only 285.22 lies in [283, 293]. The distances to 288 are 2.78 and 29.55. With the displayed forecasts the bound must be at least 29.55 fish, or 30 fish if a whole number is required.",
  "keys": [
   "e37"
  ],
  "range": "126"
 },
 {
  "id": "E2.39",
  "group": 6,
  "title": "Testing the fitted capacity",
  "page": 127,
  "end": 127,
  "figure": 127,
  "tag": "Problem class",
  "exercise": 39,
  "question": "Can a logistic law with positive growth rate and capacity fit the Essex counts of 252,473, 270,270 and 289,424 at five-year intervals?",
  "answer": "Successive differences of reciprocal counts have ratio q ≈ 0.938843. For vⱼ = 1/Nⱼ the value (v₁ − qv₀)/(1 − q) is negative, giving K near −3.29 million. A positive capacity is impossible for this exact fit.",
  "keys": [
   "e39"
  ],
  "range": "127"
 }
];
const registers = {"1811": 252473, "1812": 255410, "1813": 258393, "1814": 262705, "1815": 266143, "1816": 270270, "1817": 274088, "1818": 278513, "1819": 282232, "1820": 285797, "1821": 289424, "1822": 293085, "1823": 296436, "1824": 299166, "1825": 302302, "1826": 304482, "1827": 306474, "1828": 308877, "1829": 311807, "1830": 314306, "1831": 317233};
const published = {"1811": 252473, "1812": 256600, "1813": 260500, "1814": 264400, "1815": 268300, "1816": 272100, "1817": 275650, "1818": 279300, "1819": 282700, "1820": 286100, "1821": 289424, "1822": 292600, "1823": 295750, "1824": 298800, "1825": 301600, "1826": 304570, "1827": 307300, "1828": 309800, "1829": 312400, "1830": 314900, "1831": 317233};
