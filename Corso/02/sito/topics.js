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
  "question": "What can a slope tell us about next year?",
  "answer": "Both laws start at 150 fish and add 112.5 fish per year at that instant. An independent count later can separate their predictions.",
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
  "question": "Does a cooling body lose the same number of degrees each minute?",
  "answer": "For a fixed room temperature, compare successive temperature excesses at equally spaced times. Constant ratios indicate a fixed fractional loss. A fixed fall in degrees would give constant differences.",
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
  "question": "Why give a velocity as well as an initial height?",
  "answer": "A prescribed acceleration leaves two constants after integration. The initial velocity sets one and the height sets the other.",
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
  "question": "Can a linear equation depend explicitly on time?",
  "answer": "Yes. The equation y′ + y = t is linear in y. At a fixed y the slope changes with t, so the equation is nonautonomous.",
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
  "question": "Which constant does the initial value determine?",
  "answer": "For y′ = 2t the curves have the form t² + C. A point (a,b) fixes C = b − a².",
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
  "question": "What does a short segment represent?",
  "answer": "At (t, y) the segment has slope t − y. Move up the line t = 1 from y = 0 to y = 2. The slopes are 1, 0 and −1.",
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
  "question": "Is the line of zero slope a trajectory?",
  "answer": "Here y = t has slope one while the field assigns zero along that line. Solutions can have a turning point on the line.",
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
  "question": "Can two distinct solutions through the same point separate later?",
  "answer": "Local uniqueness at every point of the common interval prevents separation. If a Lipschitz test fails, the question remains open. For y′ = 2√|y|, the zero solution and a solution that leaves zero after a delay give a counterexample to uniqueness.",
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
  "question": "How can an integral generate the next approximation?",
  "answer": "Insert the previous curve in the integrand and keep the initial value outside the integral. For y′ = y each pass adds a Taylor term.",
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
  "question": "When does separation apply?",
  "answer": "For y′ = a(t)b(y) integrate only along an interval where division by b(y) is legal. Check its zeros in the original equation first.",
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
  "question": "What is lost by dividing by y − 1?",
  "answer": "The constant solution y = 1. Once the nonconstant family has been obtained, substitution restores the excluded case.",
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
  "question": "How long does doubling take?",
  "answer": "For positive initial stock and k > 0, divide the new stock by the initial one. The multiplier exp(kt) reaches 2 when t = ln(2)/k. A zero stock stays at zero.",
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
  "question": "Why is the expression on the other side of a pole a different solution?",
  "answer": "An initial value problem calls for one connected interval containing the initial time. The pole prevents a continuation across it.",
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
  "question": "Where can we solve the implicit cubic locally for y?",
  "answer": "The derivative with respect to y is 3y² − 5. Where it is nonzero the implicit function theorem gives a local graph. On the two lines y = ±√(5/3) the stated differential equation is undefined.",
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
  "question": "Which root of the cubic satisfies the datum?",
  "answer": "The branch through (1,3) lies above the positive singular line. Its valid interval ends at the two contacts with that line.",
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
  "question": "How can a factor introduce a spurious curve?",
  "answer": "Multiplication by a vanishing factor enlarges the zero set. Substitute the added line into the original slope equation.",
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
  "question": "Do two readings fix the law of cooling?",
  "answer": "Both a line and an exponential excess pass through the readings. They give different arrival times for 35 degrees.",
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
  "question": "Which ratio estimates the decay rate?",
  "answer": "Divide the temperature excess at two minutes by its starting value. The ratio is one half, so k = log(2)/2 per minute.",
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
  "question": "How can a third reading test the rate?",
  "answer": "Fit with the first two readings. The model predicts 35 °C, one degree below the separate four-minute reading.",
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
  "question": "Why is the time constant 1.25 minutes?",
  "answer": "The volume is 100 litres and the flow is 80 litres per minute. Their ratio is the time constant in the well-mixed balance.",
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
  "question": "What changes with crowding?",
  "answer": "A loss term proportional to the square of population makes the per capita rate fall linearly with population.",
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
  "question": "How do we infer stability without solving?",
  "answer": "Inspect the sign of growth on both sides. A small positive population moves away from zero and toward the carrying capacity.",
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
  "question": "What happens above capacity?",
  "answer": "With a positive initial count above K the model gives negative growth. The population decreases toward K without crossing it.",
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
  "question": "When is the increase fastest?",
  "answer": "The growth parabola peaks at K/2. A trajectory starting below that value passes through the peak once.",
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
  "question": "When will the lake first reach 450 fish?",
  "answer": "At 150 fish the odds are 1/3. At 450 they are 3. Multiplication by nine takes log(9) years when the intrinsic rate is one per year.",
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
  "question": "Where can we divide by the leading coefficient?",
  "answer": "Choose an interval on which it is nonzero. Any zero of the coefficient requires a separate check in the unnormalised equation.",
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
  "question": "How do we choose a multiplier?",
  "answer": "Expand the derivative of μy and compare coefficients. For y′ + py = g the multiplier must satisfy μ′ = pμ.",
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
  "question": "What fixes the integration constant?",
  "answer": "Anchor the integral at the initial time. With μ equal to one there, the constant in the product μy is exactly the initial value.",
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
  "question": "Can immigration sustain a population with local losses?",
  "answer": "An input of 60 birds per year balances a loss of 0.2N at 300 birds. A colony starting at 100 reaches 200 after 5 log(2) years.",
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
  "question": "Does a higher mortality hazard imply more birds die in the second five years?",
  "answer": "The fractions surviving each period are exp(−1) and exp(−2). The second period loses a larger fraction of its starting cohort, but it begins with only about 368 birds. About 632 die in the first period and 318 in the second.",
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
  "question": "Can spring growth coexist with yearly decline?",
  "answer": "The cosine contributes zero over twelve months. The annual multiplier is exp(−0.24), below one.",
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
  "question": "Why can a constant solve an explicitly time-dependent equation?",
  "answer": "In y′ = 3x²(2 − y) the level y = 2 gives zero for every x. Other solutions approach it as x grows.",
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
  "question": "When does log(x)/x turn?",
  "answer": "Its derivative has the sign of 1 − log(x). The maximum occurs at x = e.",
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
  "question": "Which member extends through zero?",
  "answer": "Only C = 0 in y = x + C/x gives a finite limit. The extension y = x solves xy′ + y = 2x at zero as well. The divided equation y′ + y/x = 2 remains undefined there.",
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
  "question": "When does the probe stop cooling?",
  "answer": "The minimum occurs when probe and room temperatures coincide. With k = 0.6 and a one-degree rise per minute it occurs after log(37)/0.6 minutes.",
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
  "question": "Why use the power 1 − n?",
  "answer": "Its derivative contains the factor y to the power −n. Multiplying by that factor turns the nonlinear forcing into a function of the independent variable.",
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
  "question": "Which equation follows from v = y²?",
  "answer": "Multiplication by 2y yields v′ − 3v/x = 4x. The integrating factor on x > 0 is x to the power −3.",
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
  "question": "Can a continuous limiting value be admitted?",
  "answer": "Here y tends to zero at 4/5. The original right side contains 1/y and excludes that endpoint.",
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
  "question": "What does a zero of the new variable mean?",
  "answer": "With v equal to the inverse cube root of y, inversion gives y = 1/v³. A zero of v gives a pole.",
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
  "question": "How can we recover y = 0?",
  "answer": "Test zero directly before dividing. It solves the original equation independently of the transformed family.",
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
  "question": "How does a power law become linear?",
  "answer": "For positive capital the power 1 − α turns the equation into a linear relaxation. Its positive steady state gives the long-run capital level.",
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
  "question": "Why can growth start after a delay?",
  "answer": "Failure of the Lipschitz test at zero leaves uniqueness undecided. Join the zero solution to a time shift of the positive branch. Both values and both derivatives agree at the join, so each delay gives a solution.",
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
  "question": "How is the sign recovered?",
  "answer": "The transformed variable y to the power −2 cannot encode the sign. Use the original initial value on the selected interval.",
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
  "question": "How can the field check the minimum?",
  "answer": "On the positive solution the slope changes from negative to positive at x = 3/2. The same point maximises the denominator in the explicit solution.",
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
  "question": "With both laws fixed in advance, what would a year-one count of 288 ± 5 tell us?",
  "answer": "The interval [283, 293] contains the logistic prediction 285.22 and excludes the exponential prediction 317.55. This comparison assumes the initial stock and rates are known. A different measurement error could change the decision.",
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
  "question": "What changes when the crowding power doubles?",
  "answer": "Below capacity, the squared fraction is smaller than the fraction itself. Population grows faster at the same stock.",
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
  "question": "Which stock maximises annual recruitment?",
  "answer": "For quadratic crowding the peak moves from K/2 to K divided by the square root of three.",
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
  "question": "Which column contains observations?",
  "answer": "Use the register column. The historical formula column contains calculations that must stay separate from the observations.",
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
  "question": "How does a value omitted from the fit test the curve?",
  "answer": "The reconstruction predicts about 272,053 people in 1816. The register gives 270,270. This is a check between fitted dates.",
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
  "question": "What warning do the Essex counts for 1811, 1816 and 1821 give before we fit a curve?",
  "answer": "The successive five-year growth factors rise from 1.07049 to 1.07087. Below a positive capacity, logistic growth would give decreasing factors. The reciprocal calculation confirms the problem. It gives q ≈ 0.938843 and a negative capacity.",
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
  "question": "Can the same catch allow survival and decline?",
  "answer": "At a catch of 1.6 in the scaled model the lower equilibrium is 2. A stock below it declines. A stock just above it moves toward 8.",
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
  "question": "How do the two equilibria disappear?",
  "answer": "The two roots approach 5 and meet at a removal rate of 2.5. Above that value the net rate is negative at every positive stock.",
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
  "question": "What changes when the catch is fixed, even at very low stocks?",
  "answer": "With z = 1/N the quota contributes Hz². For r = 0.6 and H = 80 the equilibria are 200 and 400 fish. For r = 1 and H = 96 they are 120 and 480. Below the lower threshold the stock falls. At depletion we stop fishing and hold N at zero.",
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
  "question": "Why do the two lake models agree on the slope at 150 fish and disagree at 300?",
  "answer": "The exponential rate is 0.75 per year. The logistic rate per fish is 1 − N/600. It equals 0.75 at 150 and falls to 0.5 at 300. The two slopes there are 225 and 150 fish per year.",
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
  "title": "A moving zero of the slope",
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
  "title": "When can a solution wait?",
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
  "title": "Which side of the pole?",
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
  "question": "A probe cools from 80 °C to 50 °C in two minutes in a room at 20 °C. When will it reach 35 °C?",
  "answer": "The excess above room temperature drops from 60 to 30 degrees. Under Newton cooling each halving takes two minutes. The next halving gives an excess of 15 degrees at four minutes.",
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
  "question": "Fresh water fills a 100 L tank. Brine at 3 g/L enters at 80 L/min and the mixture leaves at the same rate. When is the concentration 2.7 g/L?",
  "answer": "The balance gives c′ = 0.8(3 − c). The gap 3 − c decays to one tenth of its initial value after ln(10)/0.8 minutes, about 2.88 minutes.",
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
  "question": "For y′ + 2y = 6 with y(1) = 5, what does the initial slope tell us?",
  "answer": "The slope is 6 − 10 = −4. The solution y = 3 + 2 exp(−2(t − 1)) begins above equilibrium and falls toward 3.",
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
  "question": "A colony starts at 100 birds and follows N′ = 60 − 0.2N. When does it reach 200?",
  "answer": "The distance to equilibrium falls from 200 to 100. Its half-life is ln(2)/0.2, about 3.47 years.",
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
  "title": "When a square root reaches zero",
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
  "question": "What interval contains x = 1 for the solution of xy′ + 6y = 3xy^(4/3) with y(1) = 8?",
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
  "question": "A new count gives 288 ± 5 fish after one year. Which forecast lies in that interval?",
  "answer": "The logistic estimate of 285.22 lies between 283 and 293. The exponential forecast of 317.55 lies outside. A single check cannot establish a unique growth law.",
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
  "question": "Can a positive-capacity logistic law reproduce the Essex counts for 1811, 1816 and 1821 exactly?",
  "answer": "Successive differences of reciprocal counts have ratio 0.938843. The implied reciprocal capacity is negative, giving K near −3.29 million. The interpolating expression has no interpretation as a positive carrying capacity.",
  "keys": [
   "e39"
  ],
  "range": "127"
 }
];
const registers = {"1811": 252473, "1812": 255410, "1813": 258393, "1814": 262705, "1815": 266143, "1816": 270270, "1817": 274088, "1818": 278513, "1819": 282232, "1820": 285797, "1821": 289424, "1822": 293085, "1823": 296436, "1824": 299166, "1825": 302302, "1826": 304482, "1827": 306474, "1828": 308877, "1829": 311807, "1830": 314306, "1831": 317233};
const published = {"1811": 252473, "1812": 256600, "1813": 260500, "1814": 264400, "1815": 268300, "1816": 272100, "1817": 275650, "1818": 279300, "1819": 282700, "1820": 286100, "1821": 289424, "1822": 292600, "1823": 295750, "1824": 298800, "1825": 301600, "1826": 304570, "1827": 307300, "1828": 309800, "1829": 312400, "1830": 314900, "1831": 317233};
