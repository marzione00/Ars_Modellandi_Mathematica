const topics = [
 {
  "id": "N6.01",
  "group": 1,
  "title": "The opening census",
  "page": 3,
  "end": 4,
  "figure": 3,
  "tag": "Worked example",
  "exercise": 1,
  "question": "A lake starts at 100 fish with inflow 120 fish per year and loss coefficient 0.4 per year. Can the exact stock ever reach 420?",
  "answer": "At 300 the flows balance. A solution reaching that level at a finite time would coincide with the constant solution through that point, including at the initial census. The stock therefore stays below 300.",
  "keys": [
   "s01",
   "s02"
  ],
  "range": "3–4"
 },
 {
  "id": "N6.02",
  "group": 1,
  "title": "An exact reference",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "Core",
  "exercise": 2,
  "question": "For N′ = 120 − 0.4N from 100 fish, how many of the fish present at year four came from the initial stock?",
  "answer": "About 100 exp(−1.6) = 20.19 fish survive from the initial stock. The other 300(1 − exp(−1.6)) ≈ 239.43 come from the inflow. These expected counts add to 259.62.",
  "keys": [
   "s03",
   "s04"
  ],
  "range": "5–6"
 },
 {
  "id": "N6.03",
  "group": 1,
  "title": "The first tangent",
  "page": 7,
  "end": 8,
  "figure": 8,
  "tag": "Worked example",
  "exercise": 3,
  "question": "At the date when the initial tangent for N′ = 120 − 0.4N from 100 reaches 300, how fast is the exact stock growing?",
  "answer": "The tangent takes 200/80 = 2.5 years to reach 300. The true rate is still 80/e ≈ 29.43 fish per year. The exact stock is about 226.42 fish.",
  "keys": [
   "s05",
   "s06"
  ],
  "range": "7–8"
 },
 {
  "id": "N6.04",
  "group": 1,
  "title": "An integral over one step",
  "page": 9,
  "end": 10,
  "figure": 9,
  "tag": "Core",
  "exercise": 4,
  "question": "In the first year of N′ = 120 − 0.4N from 100, what does the area between the rate curve and its left rectangle measure?",
  "answer": "The rectangle has area 80 fish and the exact gain is 200(1 − exp(−0.4)) ≈ 65.9360 fish. The excess of 14.0640 fish is the first annual error.",
  "keys": [
   "s07",
   "s08"
  ],
  "range": "9–10"
 },
 {
  "id": "N6.05",
  "group": 1,
  "title": "Recomputing the slope",
  "page": 11,
  "end": 12,
  "figure": 12,
  "tag": "Worked example",
  "exercise": 5,
  "question": "For N′ = 120 − 0.4N from 100, how much lower is the rate at the first Euler estimate than at the true year-one stock?",
  "answer": "At 180 fish the rate is 48 fish per year. At the exact stock it is 80 exp(−0.4) ≈ 53.63. Excess losses of about 5.63 fish over the second step reduce the inherited error.",
  "keys": [
   "s09",
   "s10"
  ],
  "range": "11–12"
 },
 {
  "id": "M2.13",
  "group": 1,
  "title": "Euler and exponential growth",
  "page": 13,
  "end": 14,
  "figure": 14,
  "tag": "History",
  "exercise": 6,
  "question": "Starting from y(0) = 1 with y′ = y, why do two half-steps give less than four quarter-steps?",
  "answer": "One half-step multiplies by 1.5. Two quarter-steps multiply by 1.25² = 1.5625 over the same time. Repeating each calculation gives 2.25 and 2.44140625 at time one.",
  "keys": [
   "s11",
   "s12"
  ],
  "range": "13–14"
 },
 {
  "id": "N6.07",
  "group": 1,
  "title": "Time-dependent rates",
  "page": 15,
  "end": 16,
  "figure": 16,
  "tag": "Worked example",
  "exercise": 7,
  "question": "With y′ = t + y/5, y(0) = −3 and unit steps, when does the computed rate first turn positive?",
  "answer": "The first rate is −0.6. At t = 1 the state is −3.6, so the second rate is 1 − 3.6/5 = 0.28. The estimate rises to −3.32.",
  "keys": [
   "s13",
   "s14"
  ],
  "range": "15–16"
 },
 {
  "id": "N6.08",
  "group": 1,
  "title": "Common reporting dates",
  "page": 17,
  "end": 18,
  "figure": 18,
  "tag": "Worked example",
  "exercise": 8,
  "question": "How can estimates of 228 fish from N′ = 120 − 0.4N, N(0) = 100, give opposite signs of error on the annual and four-year grids?",
  "answer": "Two annual steps give 228 at year two, about 17.87 above the exact stock. Two four-year steps give 228 at year eight, about 63.85 below the exact stock. Both estimates have deviation −72 from equilibrium.",
  "keys": [
   "s15",
   "s16"
  ],
  "range": "17–18"
 },
 {
  "id": "N6.09",
  "group": 2,
  "title": "A choice of four steps",
  "page": 19,
  "end": 20,
  "figure": 20,
  "tag": "Core",
  "exercise": 9,
  "question": "Starting below equilibrium with q = 1 − 0.4h, which of the steps 1, 4, 5 and 6 years crosses equilibrium and reduces the gap?",
  "answer": "The factors are 0.6, −0.6, −1 and −1.4. Crossing requires a negative sign and contraction requires magnitude below one. Only the four-year step satisfies both.",
  "keys": [
   "s17",
   "s18"
  ],
  "range": "19–20"
 },
 {
  "id": "N6.10",
  "group": 2,
  "title": "One year and four years",
  "page": 21,
  "end": 22,
  "figure": 22,
  "tag": "Worked example",
  "exercise": 10,
  "question": "For N′ = 120 − 0.4N from 100, why do the first annual and four-year estimates lie equally far from 300 on opposite sides?",
  "answer": "With a loss coefficient of 0.4 per year, the two factors are −0.6 and +0.6. From a stock of 100 and equilibrium 300 the new stocks are 420 and 180. The dates are four years and one year.",
  "keys": [
   "s19",
   "s20"
  ],
  "range": "21–22"
 },
 {
  "id": "N6.11",
  "group": 2,
  "title": "Five years and six years",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Worked example",
  "exercise": 11,
  "question": "On the six-year grid for N′ = 120 − 0.4N from 100, what would clipping the negative estimate to zero do to the next prediction?",
  "answer": "The two first estimates are 580 and −92. Starting again at zero gives 720 at year eighteen. The unaltered recurrence gives 848.8. Both calculations keep the unstable factor −1.4 in the underlying Euler step.",
  "keys": [
   "s21",
   "s22"
  ],
  "range": "23–24"
 },
 {
  "id": "N6.12",
  "group": 2,
  "title": "Stability and accuracy",
  "page": 25,
  "end": 26,
  "figure": 26,
  "tag": "Core",
  "exercise": 12,
  "question": "For N′ = 120 − 0.4N from 100, how accurate is the Euler step that reaches equilibrium immediately?",
  "answer": "A step of 2.5 years makes the deviation multiplier zero. At that date the true shortfall is still 200/e ≈ 73.58 fish. This is the error of the first estimate.",
  "keys": [
   "s23",
   "s24"
  ],
  "range": "25–26"
 },
 {
  "id": "N6.13",
  "group": 2,
  "title": "Contraction per year",
  "page": 27,
  "end": 28,
  "figure": 28,
  "tag": "Worked example",
  "exercise": 13,
  "question": "Two initial stocks differ by ten fish. For q = 1 − 0.4h, how much separation remains after four years on each of the one- and four-year grids?",
  "answer": "Four annual steps leave 10 × 0.6⁴ = 1.296 fish. One four-year step leaves six fish and reverses the order of the stocks.",
  "keys": [
   "s25",
   "s26"
  ],
  "range": "27–28"
 },
 {
  "id": "N6.14",
  "group": 2,
  "title": "Units and time scales",
  "page": 29,
  "end": 30,
  "figure": 29,
  "tag": "Worked example",
  "exercise": 14,
  "question": "For N′ = 50 − N from 20, at what dates do Euler steps of 0.5 and 1.5 weeks both give 42.5?",
  "answer": "The short steps give 35 and then 42.5 at week one. The long steps give 65 and then 42.5 at week three. At week three the short steps have reached 49.53125.",
  "keys": [
   "s27",
   "s28"
  ],
  "range": "29–30"
 },
 {
  "id": "N6.15",
  "group": 2,
  "title": "Nonnegative stocks",
  "page": 31,
  "end": 32,
  "figure": 32,
  "tag": "Core",
  "exercise": 15,
  "question": "For N′ = 120 − 0.4N, which nonnegative initial stocks give a negative estimate after one four-year Euler step?",
  "answer": "For starting stock N₀ the new stock is 480 − 0.6N₀. It vanishes for 800 fish and is negative above 800. The gap multiplier still has magnitude less than one.",
  "keys": [
   "s29",
   "s30"
  ],
  "range": "31–32"
 },
 {
  "id": "N6.16",
  "group": 2,
  "title": "Backward Euler",
  "page": 33,
  "end": 34,
  "figure": 33,
  "tag": "Extension",
  "exercise": 16,
  "question": "With N′ = a − bN, a,b > 0, how does a backward Euler step act on the distance to a/b?",
  "answer": "Subtract a/b from (Y + ha)/(1 + hb). The old deviation is divided by 1 + hb. Every positive step shrinks a nonzero distance and preserves its sign.",
  "keys": [
   "s31",
   "s32"
  ],
  "range": "33–34"
 },
 {
  "id": "N6.17",
  "group": 3,
  "title": "Units of local error",
  "page": 35,
  "end": 36,
  "figure": 36,
  "tag": "Core",
  "exercise": 17,
  "question": "For the first half-year step in N′ = 120 − 0.4N from 100, how does the rate defect in Lecture 11 convert to the state defect here?",
  "answer": "Lecture 11 uses exact minus predicted. Its rate defect is about −7.49230 fish per year. Multiply by −0.5 years to obtain our state defect of +3.74615 fish.",
  "keys": [
   "s33",
   "s34"
  ],
  "range": "35–36"
 },
 {
  "id": "N6.18",
  "group": 3,
  "title": "The error at year two",
  "page": 37,
  "end": 38,
  "figure": 38,
  "tag": "Worked example",
  "exercise": 18,
  "question": "From 100 fish with N′ = 120 − 0.4N, what would the second annual update predict if the first census were exact?",
  "answer": "Starting at N(1) ≈ 165.9360 gives 219.5616. The difference from 228 is 8.4384 fish inherited from the first update. The remaining excess over N(2) is the new defect of 9.4274 fish.",
  "keys": [
   "s35",
   "s36"
  ],
  "range": "37–38"
 },
 {
  "id": "N6.19",
  "group": 3,
  "title": "A global bound",
  "page": 39,
  "end": 40,
  "figure": 40,
  "tag": "Core",
  "exercise": 19,
  "question": "If the rate depends only on time and each state defect has magnitude at most 3h², what bound holds up to time two with an exact start?",
  "answer": "Every defect has weight one. At most 2/h terms contribute, giving an error bound of 6h. At h = 0.1 this is 0.6.",
  "keys": [
   "s37",
   "s38"
  ],
  "range": "39–40"
 },
 {
  "id": "N6.20",
  "group": 3,
  "title": "Observed order",
  "page": 41,
  "end": 42,
  "figure": 41,
  "tag": "Worked example",
  "exercise": 20,
  "question": "Given absolute errors of 14.459304 and 6.824872 fish at year four for steps of 1 and 0.5 years, what order does this pair suggest?",
  "answer": "The ratio is about 2.119. Its base-two logarithm is about 1.083. Another halving gives an estimate near 1.040. Each calculation uses the same terminal date.",
  "keys": [
   "s39",
   "s40"
  ],
  "range": "41–42"
 },
 {
  "id": "N6.21",
  "group": 3,
  "title": "Extrapolating an endpoint",
  "page": 43,
  "end": 44,
  "figure": 44,
  "tag": "Extension",
  "exercise": 21,
  "question": "At year four two Euler estimates are 274.08 and 266.445568 fish for steps of 1 and 0.5 years. If the leading error is linear in h, how large is the finer error estimated to be?",
  "answer": "Subtracting the fine result from the coarse one gives +7.634432 fish. Subtract that estimate from the fine result to obtain 258.811136 fish.",
  "keys": [
   "s41",
   "s42"
  ],
  "range": "43–44"
 },
 {
  "id": "N6.22",
  "group": 3,
  "title": "Heun’s correction",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Worked example",
  "exercise": 22,
  "question": "For N′ = 120 − 0.4N, what error would arise from adding Heun’s first annual correction to the predicted 180 fish instead of the original 100?",
  "answer": "The mean of 80 and 48 is 64 fish per year. Starting from the prediction would give 244, counting the first 80 twice. The accepted value is 164.",
  "keys": [
   "s43",
   "s44"
  ],
  "range": "45–46"
 },
 {
  "id": "N6.23",
  "group": 3,
  "title": "Eight evaluations of the rate",
  "page": 47,
  "end": 48,
  "figure": 47,
  "tag": "Extension",
  "exercise": 23,
  "question": "For N′ = 120 − 0.4N from 100, which steps allow Euler and Heun to use eight rate evaluations each by year four?",
  "answer": "Euler uses eight half-year steps. Heun uses four annual steps with two rates each. The absolute errors are 6.82 and 2.38 fish respectively.",
  "keys": [
   "s45",
   "s46"
  ],
  "range": "47–48"
 },
 {
  "id": "N6.24",
  "group": 3,
  "title": "A known switch",
  "page": 49,
  "end": 50,
  "figure": 50,
  "tag": "Worked example",
  "exercise": 24,
  "question": "A release of 120 fish per year stops at year 1.5. Which rate should a left rectangle use from year 1.5 to year two?",
  "answer": "Use zero from the closing instant. The first 1.5 years contribute 180 fish. Extending the old rate over the final half-year would add 60.",
  "keys": [
   "s47",
   "s48"
  ],
  "range": "49–50"
 },
 {
  "id": "N6.25",
  "group": 4,
  "title": "Simultaneous transfers",
  "page": 51,
  "end": 52,
  "figure": 52,
  "tag": "Worked example",
  "exercise": 25,
  "question": "Two tanks start with 8 and 2 grams and exchange at k = 0.1 per minute. How can one five-minute step preserve the total exactly?",
  "answer": "Compute the net transfer once as 5 × 0.1 × (8 − 2) = 3 grams. Subtract it from the first mass and add it to the second. Both reach 5 grams.",
  "keys": [
   "s49",
   "s50"
  ],
  "range": "51–52"
 },
 {
  "id": "N6.26",
  "group": 4,
  "title": "A conserved total",
  "page": 53,
  "end": 54,
  "figure": 53,
  "tag": "Core",
  "exercise": 26,
  "question": "At k = 0.1 per minute from (8, 2) grams in equal tanks, how far is each five-minute Euler mass from its exact value?",
  "answer": "The Euler pair is (5, 5). The exact masses are 5 ± 3/e, so the errors are about −1.1036 and +1.1036 grams. They cancel in the total.",
  "keys": [
   "s51",
   "s52"
  ],
  "range": "53–54"
 },
 {
  "id": "N6.27",
  "group": 4,
  "title": "Different volumes",
  "page": 55,
  "end": 56,
  "figure": 56,
  "tag": "Worked example",
  "exercise": 27,
  "question": "Tanks of 100 and 200 litres exchange 10 litres per minute in both directions. Why does a twelve-minute step from (10, 0) grams give a negative first mass?",
  "answer": "The initial net flow from A is one gram per minute. Euler transfers 12 grams from 10. The transient multiplier is −0.8, so the transient decays even though the first prediction is inadmissible.",
  "keys": [
   "s53",
   "s54"
  ],
  "range": "55–56"
 },
 {
  "id": "N6.28",
  "group": 4,
  "title": "The disc in the complex plane",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Extension",
  "exercise": 28,
  "question": "For y′ = (−1 + 2i)y, what positive steps give a decaying Euler approximation?",
  "answer": "The squared modulus of 1 − h + 2hi is 1 − 2h + 5h². It is below one for 0 < h < 0.4. At 0.4 the multiplier lies on the stability circle.",
  "keys": [
   "s55",
   "s56"
  ],
  "range": "57–58"
 },
 {
  "id": "N6.29",
  "group": 4,
  "title": "Energy of a free spring",
  "page": 59,
  "end": 60,
  "figure": 60,
  "tag": "Worked example",
  "exercise": 29,
  "question": "For x′ = v, v′ = −4x with positive initial energy, how does halving the forward step from 0.1 to 0.05 affect the energy ratio at time five?",
  "answer": "With 50 steps the ratio is 1.04⁵⁰ ≈ 7.1067. With 100 steps it is 1.01¹⁰⁰ ≈ 2.7048. The exact ratio is one.",
  "keys": [
   "s57",
   "s58"
  ],
  "range": "59–60"
 },
 {
  "id": "N6.30",
  "group": 4,
  "title": "Symplectic Euler",
  "page": 61,
  "end": 62,
  "figure": 62,
  "tag": "Extension",
  "exercise": 30,
  "question": "For x′ = v, v′ = −4x from (1, 0), how can the energy change in one velocity-first step of length 0.2 while the quadratic Q stays fixed?",
  "answer": "The new pair is (0.84, −0.8). The energy ratio is 0.8656. The mixed term in Q = v² + 4x² − 4hxv restores Q to four.",
  "keys": [
   "s59",
   "s60"
  ],
  "range": "61–62"
 },
 {
  "id": "N6.31",
  "group": 4,
  "title": "Delayed feedback",
  "page": 63,
  "end": 65,
  "figure": 65,
  "tag": "Extension",
  "exercise": 31,
  "question": "A delay of three years takes 384 steps at 128 steps per year. What happens if the resolution doubles while the delay index stays at 384?",
  "answer": "The delay becomes 384/256 = 1.5 years. That changes the model and moves the delay below the first threshold of 2.618 years for a rate of 0.6 per year. Use 768 steps to preserve the delay.",
  "keys": [
   "s61",
   "s62",
   "s63"
  ],
  "range": "63–65"
 },
 {
  "id": "N6.32",
  "group": 4,
  "title": "A predator and its prey",
  "page": 66,
  "end": 67,
  "figure": 67,
  "tag": "Extension",
  "exercise": 32,
  "question": "For x′ = x(1 − y), y′ = y(x − 1) from (1.2, 1), how can one detect drift after just one forward step of length 0.1?",
  "answer": "The new pair is (1.2, 1.02). The conserved quantity x − ln x + y − ln y increases by 0.02 − ln(1.02) ≈ 0.0001974. The continuous solution stays on the original level curve.",
  "keys": [
   "s64",
   "s65"
  ],
  "range": "66–67"
 },
 {
  "id": "N6.33",
  "group": 5,
  "title": "A weekly population",
  "page": 68,
  "end": 69,
  "figure": 69,
  "tag": "Worked example",
  "exercise": 33,
  "question": "Logistic growth starts at 20 with capacity 100 and rate ln 2 per week. What is the sign of the first half-week error?",
  "answer": "The initial stock and the exact endpoint both lie below 50. The rate increases over the interval. Euler predicts 25.54518 against 26.12039, giving about −0.57521 individuals.",
  "keys": [
   "s66",
   "s67"
  ],
  "range": "68–69"
 },
 {
  "id": "N6.34",
  "group": 5,
  "title": "Cancellation at week four",
  "page": 70,
  "end": 71,
  "figure": 70,
  "tag": "Extension",
  "exercise": 34,
  "question": "Why does logistic growth from 20 to 80 with capacity 100 have an unusually small Euler error at week four?",
  "answer": "Both endpoints have the same rate, 16 ln 2 individuals per week. The coefficient of h in the endpoint error vanishes. At week two the rate is 25 ln 2 and the coefficient is negative.",
  "keys": [
   "s68",
   "s69"
  ],
  "range": "70–71"
 },
 {
  "id": "N6.35",
  "group": 5,
  "title": "Scaling a census",
  "page": 72,
  "end": 73,
  "figure": 73,
  "tag": "Worked example",
  "exercise": 35,
  "question": "For u′ = u(1 − u) from 1/4 at capacity 600, why is the year-four error with a quarter-year step smaller than the reported maximum on 400 test dates?",
  "answer": "The year-four error is about +5.123 fish. Interpolating the same Euler polygon at 400 midpoints gives a maximum absolute error of about 5.649 fish. The two statistics use different dates.",
  "keys": [
   "s70",
   "s71"
  ],
  "range": "72–73"
 },
 {
  "id": "N6.36",
  "group": 5,
  "title": "Staying below capacity",
  "page": 74,
  "end": 75,
  "figure": 74,
  "tag": "Core",
  "exercise": 36,
  "question": "At a two-year step the derivative of the logistic Euler map at capacity is −1. Does a start at 0.8 return to 0.8 after two updates?",
  "answer": "For u′ = u(1 − u) the map is u + 2u(1 − u). The next two fractions are 1.12 and 0.8512. The distance from one falls from 0.2 to 0.1488 across the pair.",
  "keys": [
   "s72",
   "s73"
  ],
  "range": "74–75"
 },
 {
  "id": "N6.37",
  "group": 5,
  "title": "Two kinds of slope error",
  "page": 76,
  "end": 77,
  "figure": 77,
  "tag": "Core",
  "exercise": 37,
  "question": "For f(u) = u(1 − u), how can a state error of 0.2 produce zero rate error?",
  "answer": "The rates at 0.4 and 0.6 both equal 0.24. A residual test requires the derivative of a proposed curve as well as the rate at its own height.",
  "keys": [
   "s74",
   "s75"
  ],
  "range": "76–77"
 },
 {
  "id": "N6.38",
  "group": 5,
  "title": "Five matching counts",
  "page": 78,
  "end": 79,
  "figure": 78,
  "tag": "Worked example",
  "exercise": 38,
  "question": "A trial curve adds 0.032 sin(πt) to the exact fraction. How far apart are the slopes at the first two annual counts?",
  "answer": "The signed discrepancies are +0.032π at zero and −0.032π at year one, in fraction units per year. The two stocks agree at both dates.",
  "keys": [
   "s76",
   "s77"
  ],
  "range": "78–79"
 },
 {
  "id": "N6.39",
  "group": 5,
  "title": "Checks at intermediate dates",
  "page": 80,
  "end": 81,
  "figure": 81,
  "tag": "Extension",
  "exercise": 39,
  "question": "A trial adds 0.02 sin²(πt) to the exact fraction. Which observation between years one and two reveals the largest stock discrepancy for capacity 600?",
  "answer": "At 1.5 years the sine has magnitude one. The trial exceeds the reference by 12 fish. Both the added height and its derivative vanish at the adjacent annual dates.",
  "keys": [
   "s78",
   "s79"
  ],
  "range": "80–81"
 },
 {
  "id": "N6.40",
  "group": 5,
  "title": "The initial condition in a loss",
  "page": 82,
  "end": 83,
  "figure": 83,
  "tag": "Core",
  "exercise": 40,
  "question": "For u′ = u(1 − u), u(0) = 1/4, how does the constant g = 1/4 score on squared initial error plus mean squared residual?",
  "answer": "The initial term is zero. At every date the residual is −3/16, so the loss is 9/256. The exact logistic curve has zero loss.",
  "keys": [
   "s80",
   "s81"
  ],
  "range": "82–83"
 },
 {
  "id": "E6.03",
  "group": 6,
  "title": "A tangent through equilibrium",
  "page": 84,
  "end": 84,
  "figure": 84,
  "tag": "Problem class",
  "exercise": 3,
  "question": "At a net rate of 80 fish per year, how long would the tangent from 100 take to reach 300, and how large is the exact shortfall under N′ = 120 − 0.4N?",
  "answer": "Covering 200 fish at that rate takes 2.5 years. The actual shortfall is 200 exp(−1), about 73.58 fish.",
  "keys": [
   "e3"
  ],
  "range": "84"
 },
 {
  "id": "E6.05",
  "group": 6,
  "title": "Four annual increments",
  "page": 85,
  "end": 85,
  "figure": 85,
  "tag": "Problem class",
  "exercise": 5,
  "question": "For N′ = 120 − 0.4N from 100, how can the four annual Euler increments be recovered from the first without computing all four stocks?",
  "answer": "The net rate falls by two fifths on each annual step. Multiply the first gain of 80 by successive powers of 0.6 to get 48, 28.8 and 17.28 fish.",
  "keys": [
   "e5"
  ],
  "range": "85"
 },
 {
  "id": "E6.07",
  "group": 6,
  "title": "Time in the rate evaluation",
  "page": 86,
  "end": 86,
  "figure": 86,
  "tag": "Problem class",
  "exercise": 7,
  "question": "For y′ = t + y/5 from −3 with step one, how can you tell that the second estimate of −4.32 used the wrong time?",
  "answer": "At (1, −3.6) the rate is positive. A fall to −4.32 uses the rate −0.72 at (0, −3.6). Restoring the time term adds one unit and gives −3.32.",
  "keys": [
   "e7"
  ],
  "range": "86"
 },
 {
  "id": "E6.08",
  "group": 6,
  "title": "The common grid",
  "page": 87,
  "end": 87,
  "figure": 87,
  "tag": "Problem class",
  "exercise": 8,
  "question": "At year eight two estimates have signed errors +4.7932 and −63.8476 fish. How far apart are the estimates?",
  "answer": "The common reference cancels on subtraction. The difference is about 68.6408 fish. In the first lake these estimates come from eight annual and two four-year steps.",
  "keys": [
   "e8"
  ],
  "range": "87"
 },
 {
  "id": "E6.11",
  "group": 6,
  "title": "A cycle and a negative estimate",
  "page": 88,
  "end": 88,
  "figure": 88,
  "tag": "Problem class",
  "exercise": 11,
  "question": "With N′ = 120 − 0.4N from 100, which of the five- and six-year Euler grids returns to 100 after two steps?",
  "answer": "At five years the factor is −1. Two reflections give 500 and then 100. At six years the factor is −1.4 and the second estimate is −92 fish.",
  "keys": [
   "e11"
  ],
  "range": "88"
 },
 {
  "id": "E6.12",
  "group": 6,
  "title": "Choosing a time step",
  "page": 89,
  "end": 89,
  "figure": 89,
  "tag": "Problem class",
  "exercise": 12,
  "question": "For N′ = 90 − 0.3N, why is 10/3 years included in the monotone range while 20/3 is excluded from decay?",
  "answer": "At 10/3 the factor vanishes, so the first estimate reaches 300 and stays there. At 20/3 the factor is −1 and every nonzero gap keeps its size.",
  "keys": [
   "e12"
  ],
  "range": "89"
 },
 {
  "id": "E6.16",
  "group": 6,
  "title": "A four-year backward step",
  "page": 90,
  "end": 90,
  "figure": 90,
  "tag": "Problem class",
  "exercise": 16,
  "question": "With N′ = 120 − 0.4N from 100, what net rate does backward Euler use over four years?",
  "answer": "The implicit endpoint solves 2.6Y = 580. Substitution gives 120 − 0.4Y ≈ 30.7692 fish per year. The gain over four years is about 123.08 fish.",
  "keys": [
   "e16"
  ],
  "range": "90"
 },
 {
  "id": "E6.18",
  "group": 6,
  "title": "The second annual error",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Problem class",
  "exercise": 18,
  "question": "For N′ = 120 − 0.4N from 100, how can the first annual defect of 14.0640 fish predict the second local defect?",
  "answer": "The exact shortfall shrinks by exp(−0.4) in a year. A local defect at fixed step is proportional to the starting shortfall. Multiply by exp(−0.4) to get about 9.4274 fish.",
  "keys": [
   "e18"
  ],
  "range": "91"
 },
 {
  "id": "E6.20",
  "group": 6,
  "title": "Order estimated from three grids",
  "page": 92,
  "end": 92,
  "figure": 92,
  "tag": "Problem class",
  "exercise": 20,
  "question": "At year four the absolute error divided by step falls from 14.46 to 13.65 to 13.28 fish per year. What limit would indicate a nonzero first-order term?",
  "answer": "A finite positive limit. For N′ = 120 − 0.4N from 100 the expansion gives 64 exp(−1.6) ≈ 12.92 fish per year.",
  "keys": [
   "e20"
  ],
  "range": "92"
 },
 {
  "id": "E6.22",
  "group": 6,
  "title": "The two slopes in Heun’s method",
  "page": 93,
  "end": 93,
  "figure": 93,
  "tag": "Problem class",
  "exercise": 22,
  "question": "For N′ = 120 − 0.4N from 100, how do two Euler half-steps compare with one annual Heun step?",
  "answer": "Two half-steps give 140 and 172 fish. Heun averages the rates at 100 and 180 to obtain 164 fish. Both use two rate evaluations.",
  "keys": [
   "e22"
  ],
  "range": "93"
 },
 {
  "id": "E6.25",
  "group": 6,
  "title": "Order of the tank updates",
  "page": 94,
  "end": 94,
  "figure": 94,
  "tag": "Problem class",
  "exercise": 25,
  "question": "Equal tanks exchange dye at 0.1 per minute from (8, 2) grams. If B is updated before A in a five-minute step and A reads the new B, how much dye is gained?",
  "answer": "B rises to 5 grams. A then falls to 8 + 0.5(5 − 8) = 6.5 grams. The total reaches 11.5 grams, a spurious gain of 1.5.",
  "keys": [
   "e25"
  ],
  "range": "94"
 },
 {
  "id": "E6.28",
  "group": 6,
  "title": "A complex exponent",
  "page": 95,
  "end": 95,
  "figure": 95,
  "tag": "Problem class",
  "exercise": 28,
  "question": "For y′ = (−1 + 2i)y, what fraction of the amplitude remains after five Euler steps of length 0.4 and after the same time under the exact law?",
  "answer": "The factor 0.6 + 0.8i has modulus one, so Euler retains the entire amplitude. The exact fraction at time two is exp(−2) ≈ 0.1353.",
  "keys": [
   "e28"
  ],
  "range": "95"
 },
 {
  "id": "E6.29",
  "group": 6,
  "title": "Artificial spring energy",
  "page": 96,
  "end": 96,
  "figure": 96,
  "tag": "Problem class",
  "exercise": 29,
  "question": "For x′ = v, v′ = −4x from (1, 0), what is the energy after 50 forward Euler steps of length 0.1?",
  "answer": "Initially E = 2. The method multiplies E by 1.04 on every step, giving about 14.2134 units of energy. The exact spring retains its original energy.",
  "keys": [
   "e29"
  ],
  "range": "96"
 },
 {
  "id": "E6.31",
  "group": 6,
  "title": "A biological delay",
  "page": 97,
  "end": 97,
  "figure": 97,
  "tag": "Problem class",
  "exercise": 31,
  "question": "For u′(t) = −0.6u(t − τ) with time in years, what is the period at the first imaginary crossing?",
  "answer": "The angular frequency is 0.6 radians per year. One period takes 2π/0.6 ≈ 10.472 years, four times the delay π/1.2.",
  "keys": [
   "e31"
  ],
  "range": "97"
 },
 {
  "id": "E6.34",
  "group": 6,
  "title": "Order at the fourth week",
  "page": 98,
  "end": 98,
  "figure": 98,
  "tag": "Problem class",
  "exercise": 34,
  "question": "With capacity 100 and weekly rate ln 2, the stock rises from 20 to 80 in four weeks. What do errors 2.00835 and 0.98897 at week two for steps 0.5 and 0.25 suggest?",
  "answer": "The observed order is log₂(2.00835/0.98897) ≈ 1.02. The order near 2.10 at week four comes from cancellation at that endpoint.",
  "keys": [
   "e34"
  ],
  "range": "98"
 },
 {
  "id": "E6.38",
  "group": 6,
  "title": "Five correct measurements",
  "page": 99,
  "end": 99,
  "figure": 99,
  "tag": "Problem class",
  "exercise": 38,
  "question": "With capacity 600, the trial fraction differs from the exact one by 0.032 sin(πt). How large are the stock and slope errors at year one?",
  "answer": "The stock error vanishes. The slope error is −600 × 0.032π ≈ −60.32 fish per year. The next annual census has the opposite slope error.",
  "keys": [
   "e38"
  ],
  "range": "99"
 }
];
