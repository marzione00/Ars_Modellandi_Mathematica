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
  "question": "At what stocks does 0.6N − 0.001N² equal a quota of 80 fish per year?",
  "answer": "The net rate is 0.001(N − 200)(400 − N). Recruitment exactly meets the quota at 200 and 400 fish. Between those stocks the lake gains fish.",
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
  "question": "Why do two lakes with K = 600 have different fishing thresholds?",
  "answer": "The scaled quota h = H/(rK) is 0.16 for r = 1 and H = 96, but 2/9 for r = 0.6 and H = 80. The fraction of peak recruitment removed is 4h. The lower equilibria are 120 and 200 fish respectively.",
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
  "question": "What happens when the initial value lies on the reference solution?",
  "answer": "The reciprocal difference is undefined. Uniqueness gives the reference solution itself.",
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
  "question": "Which constant solution corresponds to u = −1/3 when y = 1 + 1/u?",
  "answer": "It gives y = −2. The other constant solution y = 1 must be included separately.",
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
  "question": "When does the solution starting at 3 diverge for y′ = (y − 1)²?",
  "answer": "The reciprocal difference starts at 1/2 and declines at unit speed. It reaches zero at t = 1/2.",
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
  "question": "For y′ = y² + 2y/x + 2/x², why is the integrating factor one after subtracting −1/x?",
  "answer": "With the reference −1/x the coefficient is 2(−1/x) + 2/x = 0. Hence u′ = −1, so u = C − x.",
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
  "question": "What slope does y = −1/x + 1/(2 − x) have at (1, 0)?",
  "answer": "The derivative is 1/x² + 1/(2 − x)². At 1 it equals 2. Substituting y = 0 into the original rate gives the same value.",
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
  "question": "For y′ = y² − 1, how long does the solution starting at 2 last?",
  "answer": "The transformed solution is −1/2 + 3 exp(−2t)/2. Its first zero gives t = ln(3)/2, about 0.549.",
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
  "question": "Why can a lake support 700 fish with a natural capacity of 600?",
  "answer": "At 700, natural change is −70 fish per year. The annual inflow of 70 balances the loss at the new equilibrium.",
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
  "question": "With N′ = 0.001(N − 200)(400 − N), what changes if a census counts 199 fish instead of 200?",
  "answer": "A stock of 199 lies below the unstable threshold. The fixed catch then exceeds natural recruitment, so the deterministic path declines further.",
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
  "question": "For N′ = 0.6N − 0.001N² − 80 starting at 150 fish, why is the tangent estimate of 12 years too long?",
  "answer": "Recruitment falls as the stock falls, increasing the net loss. The exact depletion time is 5 ln(5/2), about 4.58 years.",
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
  "question": "How long does a fall from 350 to 250 fish take when N′ = −ε − 0.001(N − 300)² and ε > 0?",
  "answer": "With a quota 90 + ε and a positive excess ε, the passage from 350 down to 250 takes 2 arctan(50√(0.001/ε))/√(0.001ε) years. The time diverges as ε approaches zero.",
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
  "question": "At 250 fish both a fixed quota of 80 and a catch of 0.32N remove 80 fish per year. What would a survey five years later show?",
  "answer": "With annual recruitment 0.6N − 0.001N² the initial net rate is 7.5 under both rules. Five years later the stocks are about 295 and 272. The catches are 80 and about 87 fish per year.",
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
  "title": "What a square loses",
  "page": 34,
  "end": 34,
  "figure": 34,
  "tag": "Worked example",
  "exercise": 14,
  "question": "Can transformed observations of 4 + (y/x)² identify the sign of y?",
  "answer": "The sign disappears in the square. A signed original observation or initial value is needed to choose the branch.",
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
  "question": "Where does the solution of y′ = y/x + (y/x)² through (1, 1) cease to exist on the right?",
  "answer": "Its denominator is 1 − ln x. The first positive zero to the right of 1 is e. The original coefficients remain regular there.",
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
  "question": "Where is the pole of y′ = y/x + (y/x)² when y(1) = −1?",
  "answer": "With x₀ = 1 and v₀ = −1 the reciprocal is −1 − ln x. The pole lies at 1/e. The maximal interval containing one extends from 1/e to infinity.",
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
  "question": "Why is the line y = −x excluded from y′ = y/(x + y)?",
  "answer": "The denominator vanishes. In ratio coordinates this is v = −1. It is not a stationary ratio.",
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
  "question": "Where does x = y(1 + ln(−y)) have a vertical tangent for negative y?",
  "answer": "Set dx/dy = 2 + ln(−y) equal to zero. This gives y = −exp(−2) and x = exp(−2), on the forbidden diagonal.",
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
  "question": "Why does y′ = √(1 + (y/x)²) have no invariant ray?",
  "answer": "The required equality √(1 + v²) = v would imply 1 = 0 after squaring. The ratio increases throughout its domain.",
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
  "question": "For y′ = √(1 + (y/x)²), how does the parameter v = y/x recover (1, 0)?",
  "answer": "At v = 0 the integral H vanishes. Then x = exp(0) = 1 and y = vx = 0. The slope there is 1.",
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
  "question": "On y = x√(1 − 2 ln x), can y increase while y/x decreases?",
  "answer": "Yes. For 0 < x < 1 on this branch the ratio exceeds one and is falling, while y′ = v − 1/v is positive.",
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
  "question": "For X′ = aX and Y′ = bY, what does a doubling of X and a rise of Y by a factor √2 identify?",
  "answer": "The ratio of logarithmic changes is 1/2. This determines b/a but does not fix a or b without elapsed time.",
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
  "question": "For y′ = y/x + (y/x)², how are the two transformed variables related?",
  "answer": "If z = 1/y and v = y/x then xz = 1/v. Both methods give the same derivative −1/x for this expression.",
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
  "question": "What happens when the exponential trial is substituted in y″ − 4y = 0?",
  "answer": "The common exponential cancels and leaves r² − 4 = 0. The independent modes are exp(2t) and exp(−2t).",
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
  "question": "What is the Wronskian of exp(−t) and exp(−3t) at zero?",
  "answer": "The two state columns are (1, −1) and (1, −3). Their determinant is −2, so every pair of initial values determines unique coefficients.",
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
  "question": "If A′ = 0.4J − 0.2A, what fraction of the surviving cohort are adults at the adult peak?",
  "answer": "The peak condition is 0.4J = 0.2A, hence A = 2J. Adults form two thirds of the surviving cohort.",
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
  "question": "How does doubling the seed supply change the peak time when L′ + 0.4L = 300 exp(−0.4t) and L(0) = 0?",
  "answer": "It doubles the seedling curve to 600t exp(−0.4t). The derivative still changes sign at 2.5 months, so peak height doubles at the same time.",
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
  "question": "For a double characteristic root r, which solution starts at zero with slope one?",
  "answer": "The function t exp(rt) has the required data. Applying D − r once gives exp(rt) and applying it again gives zero.",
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
  "question": "Does the motion with roots 3 ± 2i repeat after π time units?",
  "answer": "The sine and cosine repeat, but the exponential multiplies the position and velocity by exp(3π). Only the zero solution returns to its initial state.",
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
  "question": "Are two roots with zero real part enough to guarantee bounded motion?",
  "answer": "No. A double zero root gives y = A + Bt, which grows without bound for nonzero B. Distinct purely imaginary roots give bounded oscillations.",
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
  "question": "Which initial data for x″ + 4x = 0 select a cosine with no sine term?",
  "answer": "For x″ + 4x = 0 the sine coefficient is half the initial velocity. Zero initial velocity removes the sine term. Both initial data determine the energy.",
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
  "question": "What happens to the seedling peak when the loss rate rises from 0.4 to 0.6 per month?",
  "answer": "For input 300 exp(−0.4t) and initially no seedlings, the equal-rate peak is at 2.5 months. Raising the loss rate by δ gives a peak at ln(1 + δ/0.4)/δ. At δ = 0.2 it comes earlier, after 2.03 months.",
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
  "question": "Why can one particular solution be replaced by another?",
  "answer": "The difference solves the homogeneous equation. Its two constants can be absorbed into the homogeneous correction.",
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
  "question": "Why does the quadratic trial for y″ + y′ − 2y = t² include a constant?",
  "answer": "Differentiation of the quadratic and linear terms produces constants. Matching the constant coefficient requires 2A + B − 2C = 0, giving C = −3/4.",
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
  "question": "For y″ + y′ − 2y = t², how does the vector field at (0, 0) depend on the clock?",
  "answer": "For the input t², the state derivative at (0,0) is (0,t²). It vanishes at time zero and equals (0,4) at time two.",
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
  "question": "Why does y″ + 4y = exp(3t) give unbounded motion despite purely imaginary roots?",
  "answer": "The input exp(3t) generates exp(3t)/13. Every homogeneous correction remains bounded, so the growing term is forced.",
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
  "question": "Why does t exp(−t) fail as a trial for (D + 1)²y = exp(−t)?",
  "answer": "It already belongs to the free solution. Write y = u exp(−t) to obtain u″ = 1. Choosing u = t²/2 gives a particular solution that starts from rest.",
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
  "question": "What is the amplitude of the periodic part of y″ + y′ − 2y = sin t?",
  "answer": "The cosine and sine coefficients are −1/10 and −3/10. Their Euclidean length is √10/10.",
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
  "question": "For y″ + y′ − 2y = sin t with y(0) = 0, which velocity gives a bounded response?",
  "answer": "Cancel the growing mode. A decaying coefficient of 0.1 cancels the initial position of the periodic part. The initial slope is −0.3 − 0.2 = −0.5.",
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
  "question": "How do the responses from rest at zero to cos t and cos 2t differ when the natural frequency is 2?",
  "answer": "The first is bounded by 2/3. The second is t sin(2t)/4 and attains successively larger magnitudes because the input matches the natural frequency.",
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
  "question": "For angular frequencies 1.8 and 2, when does the slow modulation first vanish after zero?",
  "answer": "The half-difference is 0.1. The first positive zero of sin(0.1t) is at 10π.",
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
  "question": "Why might six time units of displacement data at ν = 1.98 look resonant when the natural frequency is 2?",
  "answer": "The driving phases differ by just 0.12 radians at t = 6. The first envelope zero after the start is at 100π. For ν = 1.8 it comes at 10π. At that time the two drives at 1.8 and 2 give equal positions but different velocities.",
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
  "question": "At unit frequency, which damping ratio gives a repeated root?",
  "answer": "The discriminant is 4(ζ² − 1). For positive damping the repeated root occurs at ζ = 1 and equals −1.",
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
  "question": "For ωd = √15/4, how long after the deepest shortage does the next positive maximum occur?",
  "answer": "Adjacent extrema are separated by π/ωd. With ωd = √15/4 this is 4π/√15, about 3.24 time units.",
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
  "question": "In free underdamped motion, what does a ratio of 0.197 between consecutive positive peaks imply?",
  "answer": "The logarithmic decrement is ln(1/0.197) ≈ 1.625. Dividing by √(4π² + 1.625²) gives a damping ratio near 0.25.",
  "keys": [
   "363",
   "364"
  ],
  "range": "107–108"
 },
 {
  "id": "M3.57",
  "group": 5,
  "title": "Which frequency maximises displacement?",
  "page": 109,
  "end": 110,
  "figure": 110,
  "tag": "Core",
  "exercise": 39,
  "question": "For x″ + 2γx′ + 4x = cos(νt) with γ > 0, where is the largest steady displacement?",
  "answer": "For 0 < γ < √2 the peak frequency is √(4 − 2γ²). For γ ≥ √2 it is zero, including equality. Free oscillations persist for γ < 2. At γ = 1 the undamped, free damped and peak frequencies are 2, √3 and √2.",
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
  "question": "Why does the largest flock occur after the arrival rate has peaked?",
  "answer": "At peak arrivals the flock is still gaining birds. The maximum comes when arrivals fall to equal departures, about 1.54 months later in the settled cycle.",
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
  "question": "Why is the forcing amplitude 6k when the outdoor swing is six degrees?",
  "answer": "Expanding T′ = k(Q − T) gives T′ + kT = kQ. Multiplication by k changes the amplitude of the rate input to 6k.",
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
  "question": "For x″ + 4x = 0 starting at (1, 0), what is the state each time x crosses zero?",
  "answer": "The two crossings per period are (0, −2) and (0, 2). The energy stays at 2, so the orbit never passes through (0, 0). With an external periodic force, the acceleration also depends on the phase of the drive.",
  "keys": [
   "portrait",
   "transfer"
  ],
  "range": "117–118"
 },
 {
  "id": "E3.01",
  "group": 6,
  "title": "Two surveys and one quota",
  "page": 119,
  "end": 119,
  "figure": 119,
  "tag": "Problem class",
  "exercise": 1,
  "question": "For N′ = 0.6N − 0.001N² − 80, what ten-year changes would the initial tangents at 150 and 250 fish predict?",
  "answer": "The stocks begin at 150 and 250 fish. Subtract the quota of 80 from 67.5 and 87.5. Extending those slopes for ten years gives changes of −125 and +75 fish. The exact law updates the slope with the stock. The stopped model gives about 0 and 342 fish at year ten.",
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
  "question": "How does the reciprocal of the difference from a known solution become linear?",
  "answer": "For y′ = ay² + by + c write z = y − p, where p is a solution. Subtraction gives z′ = (2ap + b)z + az². On z ≠ 0, v = 1/z satisfies v′ + (2ap + b)v = −a.",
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
  "question": "Which solution is lost from y′ = (y − 1)² by division? Where does the solution from 2 stop?",
  "answer": "The missing equilibrium is y = 1. From y(0) = 2 the solution is 1 + 1/(1 − t) on the interval t < 1.",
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
  "question": "How far can we follow y′ = y² + 2y/x + 2/x² through (1, 0)?",
  "answer": "Use p = −1/x. The reciprocal difference has derivative −1 and starts at one. Thus y = −1/x + 1/(2 − x) on (0, 2). The left endpoint comes from the coefficients and the right from a pole.",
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
  "question": "For N′ = 0.001(N − 200)(400 − N), how many years does recovery from 250 to 350 fish take?",
  "answer": "The ratio (N − 200)/(400 − N) grows from 1/3 to 3 at an exponential rate of 0.2 per year. The time is 5 ln 9, about 10.99 years.",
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
  "question": "For N′ = 0.001(N − 200)(400 − N), when must fishing stop if N(0) = 150?",
  "answer": "The ratio (N − 200)/(400 − N) falls from −1/5 to −1/2. Its magnitude increases by a factor 2.5. Fishing must stop after 5 ln(2.5), about 4.58 years.",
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
  "question": "How can we test whether the ray y = mx solves y′ = F(y/x)?",
  "answer": "The slope along the ray is m. The field assigns F(m). Check that m belongs to the domain and that F(m) = m.",
  "keys": [
   "e13"
  ],
  "range": "125"
 },
 {
  "id": "E3.15",
  "group": 6,
  "title": "A pole at a predictable scale",
  "page": 126,
  "end": 126,
  "figure": 126,
  "tag": "Problem class",
  "exercise": 15,
  "question": "Solve y′ = y/x + (y/x)² through (1, 1). Where is the pole?",
  "answer": "Setting v = y/x gives xv′ = v². The reciprocal is 1 − ln x, so y = x/(1 − ln x) on (0, e). The separate solution y = 0 does not pass through the given point.",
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
  "question": "For y′ = y/x + (y/x)² through (1, −1), where are the pole and the maximum?",
  "answer": "The reciprocal ratio is −1 − ln x. The pole moves to 1/e. The branch through the starting point has a maximum at x = 1 and extends indefinitely to the right.",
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
  "question": "How can two decaying modes produce an initial rise?",
  "answer": "Take y = exp(−t) − exp(−3t). At zero the two terms cancel but the derivative is 2. The maximum occurs at ln(3)/2.",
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
  "question": "When does L = 300t exp(−0.4t) reach its maximum?",
  "answer": "The derivative changes sign at 2.5 months, when both recruitment and loss equal 300/e seedlings per month. The peak count is 750/e.",
  "keys": [
   "e24"
  ],
  "range": "129"
 },
 {
  "id": "E3.25",
  "group": 6,
  "title": "A complex pair",
  "page": 130,
  "end": 130,
  "figure": 130,
  "tag": "Problem class",
  "exercise": 25,
  "question": "For the roots 3 ± 2i, how does the amplitude change over one half-turn?",
  "answer": "The envelope grows as exp(3t) and a half-turn takes π/2. The amplitude grows by a factor exp(3π/2).",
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
  "question": "Why is exp(3t)/13 only part of the solution of y″ + 4y = exp(3t) from rest?",
  "answer": "At zero the exponential term has displacement 1/13 and velocity 3/13. Subtract cos(2t)/13 and 3 sin(2t)/26 to cancel both.",
  "keys": [
   "e31"
  ],
  "range": "131"
 },
 {
  "id": "E3.32",
  "group": 6,
  "title": "Twice in the kernel",
  "page": 132,
  "end": 132,
  "figure": 132,
  "tag": "Problem class",
  "exercise": 32,
  "question": "How do we solve y″ + 2y′ + y = exp(−t) from rest?",
  "answer": "Substitute y = exp(−t)u. Then u″ = 1. The initial data give u = t²/2 and the maximum displacement occurs at t = 2.",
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
  "question": "Which sinusoidal trial solves x″ + 4x = cos(2t) with x(0) = x′(0) = 0?",
  "answer": "For x″ + 4x = cos(2t) try At sin(2t). The free operator gives 4A cos(2t), so A = 1/4. The trial already satisfies both zero initial data.",
  "keys": [
   "e34"
  ],
  "range": "133"
 },
 {
  "id": "E3.36",
  "group": 6,
  "title": "A misleading snapshot",
  "page": 134,
  "end": 134,
  "figure": 134,
  "tag": "Problem class",
  "exercise": 36,
  "question": "For x″ + 4x = cos(νt) starting at (0, 0), how can we distinguish ν = 1.8 and ν = 2 after ten natural periods?",
  "answer": "At 10π both displacements vanish. The detuned motion has zero velocity while the resonant velocity is 5π. Measuring velocity separates the two states.",
  "keys": [
   "e36"
  ],
  "range": "134"
 }
];
