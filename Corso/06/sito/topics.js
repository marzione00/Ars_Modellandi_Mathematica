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
  "question": "Starting from 100 fish with a steady inflow of 120 fish per year and loss coefficient 0.4 per year, which curve could be exact?",
  "answer": "The increasing curve stays below 300. The balance vanishes at 300 and uniqueness prevents a trajectory starting below that level from crossing it.",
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
  "question": "For N′ = 120 − 0.4N from 100 fish, what stock do you expect at year four?",
  "answer": "The initial shortfall of 200 shrinks by exp(−1.6). Subtracting the remaining 40.3793 from 300 gives about 259.6207 fish.",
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
  "question": "When does the initial tangent for N′ = 120 − 0.4N from 100 meet equilibrium?",
  "answer": "The initial gain is 80 fish per year. Covering the gap of 200 at this rate takes 2.5 years. The actual gain decreases as the stock rises.",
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
  "question": "In the first year of N′ = 120 − 0.4N from 100, which area does Euler replace by a rectangle?",
  "answer": "It replaces the integral of the net rate along the solution. Over the first year the rectangle gives 80 fish and the exact area gives about 65.94.",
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
  "question": "For N′ = 120 − 0.4N from 100, why is the second annual increment 48 fish?",
  "answer": "The numerical stock is now 180, so the annual loss has risen to 72. Subtract that from the inflow of 120.",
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
  "question": "Why do two Euler half-steps from y(0) = 1 for y′ = y underestimate e at time one?",
  "answer": "The function exp(t) lies above each tangent. After the first step the second tangent also begins below the exact curve. The two steps give 2.25.",
  "keys": [
   "s11",
   "s12"
  ],
  "range": "13–14"
 },
 {
  "id": "N6.07",
  "group": 1,
  "title": "A moving clock",
  "page": 15,
  "end": 16,
  "figure": 16,
  "tag": "Worked example",
  "exercise": 7,
  "question": "What changes at the second step of y′ = t + y/5 from y(0) = −3?",
  "answer": "With a unit step, the starting time becomes one and the state becomes −3.6. The new slope is 1 − 3.6/5 = 0.28.",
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
  "question": "For N′ = 120 − 0.4N from 100, how can the annual and four-year runs both report 228 fish and still disagree?",
  "answer": "One reaches 228 at year two and the other at year eight. At year eight the annual run instead gives 296.64. Compare the dates before the heights.",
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
  "question": "How does q = 1 − 0.4h change the motion for steps of 1, 4, 5 and 6 years?",
  "answer": "At 1, 4, 5 and 6 years the factors are 0.6, −0.6, −1 and −1.4. The sign controls crossing and the magnitude controls decay.",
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
  "question": "What do steps of one and four years have in common when q = 1 − 0.4h?",
  "answer": "Both leave 60 percent of the previous distance to equilibrium after one update. The four-year update also changes the sign of the deviation.",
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
  "question": "For N′ = 120 − 0.4N from 100, why is a five-year step bounded while a six-year step produces a negative stock?",
  "answer": "A five-year step has q = −1 and swaps 100 with 500. With six years q = −1.4, giving 580 and then −92 fish.",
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
  "question": "For N′ = 120 − 0.4N from 100, does reaching 300 in one update guarantee an accurate census?",
  "answer": "No. With a 2.5-year step the estimate is already 300, while the actual stock is about 226.42. Stability concerns later perturbations.",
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
  "question": "With q = 1 − 0.4h, do four annual steps or one four-year step remove more of the initial gap?",
  "answer": "Four annual steps leave 0.6⁴ = 0.1296 of the initial distance. A single four-year step leaves 0.6.",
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
  "question": "For N′ = 50 − N from 20, which of the steps 0.5 and 1.5 weeks crosses 50? How do their errors compare at week three?",
  "answer": "The factors are +0.5 and −0.5. Only the longer step crosses 50. Six short steps give 49.53125, two long ones 42.5. Subtracting the exact 48.50639 gives +1.02486 and −6.00639 fish.",
  "keys": [
   "s27",
   "s28"
  ],
  "range": "29–30"
 },
 {
  "id": "N6.15",
  "group": 2,
  "title": "A positive update",
  "page": 31,
  "end": 32,
  "figure": 32,
  "tag": "Core",
  "exercise": 15,
  "question": "For N′ = 120 − 0.4N from 900, can a four-year step produce a negative stock even though deviations decay?",
  "answer": "Yes. From 900 fish with a four-year step the next stock is −60. A negative multiplier can place a large starting stock below zero in one step.",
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
  "question": "Why does backward Euler preserve the sign of a deviation for N′ = a − bN with b > 0?",
  "answer": "The multiplier is 1/(1 + bh). For positive b and h it lies strictly between zero and one.",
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
  "question": "Why is the first Euler defect for N′ = 120 − 0.4N from 100 reported in both fish and fish per year?",
  "answer": "Starting at the true stock gives a defect of order h² in fish. At h = 0.5, Euler minus exact is +3.74615 fish. Dividing by h gives +7.49230 fish per year, of order h.",
  "keys": [
   "s33",
   "s34"
  ],
  "range": "35–36"
 },
 {
  "id": "N6.18",
  "group": 3,
  "title": "An error budget",
  "page": 37,
  "end": 38,
  "figure": 38,
  "tag": "Worked example",
  "exercise": 18,
  "question": "From 100 fish with N′ = 120 − 0.4N, how much of the first annual error reaches year two?",
  "answer": "The first error is 180 − N(1) ≈ +14.0640 fish. The inherited part is 0.6 times this, or +8.4384. Add the fresh defect +9.4274 to get 228 − N(2) ≈ +17.8658 fish.",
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
  "question": "How can a quadratic one-step defect give first-order global accuracy?",
  "answer": "There are T/h contributions on a fixed interval. The Lipschitz bound controls their amplification by a factor independent of h. Their total is bounded by a constant times h.",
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
  "question": "At a common endpoint, what happens to the absolute error ratio when you halve a first-order step?",
  "answer": "The coarse error divided by the fine error tends to two if the leading coefficient is nonzero. Its base-two logarithm tends to one.",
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
  "question": "At year four the estimates are 274.08 and 266.445568 for steps of 1 and 0.5. How do you cancel an error proportional to h?",
  "answer": "Double the half-step endpoint and subtract the coarse endpoint. Both refer to the same date. The result for the lake is 258.811136 fish.",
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
  "question": "For N′ = 120 − 0.4N from 100, why does an annual Heun step accept 164 after predicting 180?",
  "answer": "The initial slope is 80 and the slope at the predicted endpoint is 48. Their mean is 64, so the accepted stock is 100 + 64.",
  "keys": [
   "s43",
   "s44"
  ],
  "range": "45–46"
 },
 {
  "id": "N6.23",
  "group": 3,
  "title": "Equal computational cost",
  "page": 47,
  "end": 48,
  "figure": 47,
  "tag": "Extension",
  "exercise": 23,
  "question": "For N′ = 120 − 0.4N from 100, which method is closer at year four with eight rate calls, Euler or Heun?",
  "answer": "Four Heun steps miss by about 2.38 fish. Eight Euler steps miss by 6.82 fish. This comparison fixes both the cost and the reporting date.",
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
  "question": "A steady release of 120 fish per year stops at year 1.5. How can two annual steps count 60 extra fish?",
  "answer": "The second left rectangle extends the inflow by half a year. Ending a step exactly at year 1.5 removes the excess.",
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
  "question": "Two equal tanks exchange dye at 0.1 per minute. Why does overwriting the first mass before updating the second lose dye from (8, 2) grams?",
  "answer": "The second calculation reads a different concentration. The changes are no longer opposites. Compute the net transfer once and use it twice with opposite signs.",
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
  "question": "At k = 0.1 per minute from (8, 2) grams, can a simultaneous five-minute step conserve the total while missing both masses?",
  "answer": "Yes. A five-minute step predicts 5 and 5 grams. The exact masses are 6.1036 and 3.8964. Both pairs sum to ten.",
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
  "question": "Two tanks of 100 and 200 litres exchange 10 litres per minute. From (10, 0) grams, why can a twelve-minute step give a negative mass?",
  "answer": "A twelve-minute step freezes its initial outflow at one gram per minute. From ten grams it calculates a loss of twelve. The equilibrium mode test alone misses this.",
  "keys": [
   "s53",
   "s54"
  ],
  "range": "55–56"
 },
 {
  "id": "N6.28",
  "group": 4,
  "title": "A disk in the complex plane",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Extension",
  "exercise": 28,
  "question": "What step gives decay for a mode with exponent −1 + 2i?",
  "answer": "The squared multiplier is 1 − 2h + 5h². It is below one for 0 < h < 0.4.",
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
  "question": "For x′ = v, v′ = −4x with positive initial energy, by what factor does Euler multiply the energy in five time units at step 0.1?",
  "answer": "There are 50 steps and each multiplies energy by 1.04. The total factor is about 7.1067.",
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
  "question": "For x′ = v, v′ = −4x, which quadratic stays fixed when the new velocity is used for the position?",
  "answer": "For the spring of frequency two it is v² + 4x² − 4hxv. Completing the square shows why its level sets are bounded when 0 < h < 1.",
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
  "question": "Which quantity should stay fixed when the time grid for delayed feedback is refined?",
  "answer": "Keep the physical delay fixed. Halving the time step doubles the number of grid positions to look back. At rate 0.6 the first linear crossing is near 2.618 years.",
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
  "question": "For x′ = x(1 − y), y′ = y(x − 1), which part of the outward spiral comes from Euler?",
  "answer": "The continuous model conserves x − ln x + y − ln y. Positive forward Euler steps away from equilibrium increase this strictly convex function. The outward drift is numerical.",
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
  "question": "Logistic growth starts at 20 with capacity 100 and weekly rate ln 2. How many individuals does the first half-week step predict?",
  "answer": "With 20 individuals, capacity 100 and weekly rate ln 2, the predicted gain is 8 ln 2. The total is about 25.54518.",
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
  "question": "Why does logistic growth from 20 to 80 in four weeks with capacity 100 suggest second-order accuracy at week four?",
  "answer": "The start and finish have the same logistic growth rate. The first-order error coefficient vanishes at that particular endpoint. The week-two calculation still shows order one.",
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
  "question": "With capacity 600, what is the error in fish if the computed fraction exceeds the exact one by 0.04206?",
  "answer": "Multiply by capacity 600 to obtain roughly 25.24 fish. This is the discrepancy at a single date.",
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
  "question": "Which Euler steps for u′ = u(1 − u) keep every starting fraction in the unit interval?",
  "answer": "For a unit growth rate, all positive steps up to one do. For longer steps take a starting fraction between 1/h and one. The next value then exceeds capacity.",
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
  "question": "What is the difference between a rate error and a differential residual?",
  "answer": "A rate error compares the model at two heights. The residual compares the derivative of one proposed curve with the model evaluated at that curve’s own height.",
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
  "question": "Can a smooth curve match the five annual counts at years 0 to 4 and have the wrong initial derivative?",
  "answer": "Add 0.032 sin(πt) to the exact fraction. At integer years the added height is zero, but at time zero the added slope is 0.032π ≈ 0.10053 per year.",
  "keys": [
   "s76",
   "s77"
  ],
  "range": "78–79"
 },
 {
  "id": "N6.39",
  "group": 5,
  "title": "A test grid with blind spots",
  "page": 80,
  "end": 81,
  "figure": 81,
  "tag": "Extension",
  "exercise": 39,
  "question": "With capacity 600, can a wrong curve pass both value and slope tests at every integer date?",
  "answer": "A perturbation of 0.02 sin²(πt) has zero height and derivative at each integer. Halfway between dates the discrepancy is twelve fish.",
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
  "question": "For u′ = u(1 − u) with u(0) = 1/4, why test the initial value separately?",
  "answer": "Both constant equilibria solve the differential equation. Their initial discrepancies from one quarter are nonzero. A second grid also checks the residual between the training dates.",
  "keys": [
   "s80",
   "s81"
  ],
  "range": "82–83"
 },
 {
  "id": "E6.03",
  "group": 6,
  "title": "The first crossing",
  "page": 84,
  "end": 84,
  "figure": 84,
  "tag": "Problem class",
  "exercise": 3,
  "question": "For N′ = 120 − 0.4N from 100, when does the initial tangent reach 300 and how far below 300 is the true stock then?",
  "answer": "After 2.5 years the computed shortfall is zero. The true shortfall is 200/e, about 73.58 fish.",
  "keys": [
   "e3"
  ],
  "range": "84"
 },
 {
  "id": "E6.05",
  "group": 6,
  "title": "Rebuild the ledger",
  "page": 85,
  "end": 85,
  "figure": 85,
  "tag": "Problem class",
  "exercise": 5,
  "question": "For N′ = 120 − 0.4N, which four annual Euler gains lead from 100 fish to 274.08?",
  "answer": "The model gives 80, 48, 28.8 and 17.28 fish over successive Euler steps. Their sum is 174.08.",
  "keys": [
   "e5"
  ],
  "range": "85"
 },
 {
  "id": "E6.07",
  "group": 6,
  "title": "The clock column",
  "page": 86,
  "end": 86,
  "figure": 86,
  "tag": "Problem class",
  "exercise": 7,
  "question": "For y′ = t + y/5 from −3 with step one, what if you evaluate the second slope at time zero instead of one?",
  "answer": "From the first estimate −3.6 the incorrect rate is −0.72. The incorrect next state is −4.32, exactly one unit below the correct estimate.",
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
  "question": "For N′ = 120 − 0.4N from 100, how far apart are the annual and four-year estimates at year eight?",
  "answer": "The numerical stocks are 296.640768 and 228 fish. The difference is 68.640768 fish, even though the same lake balance generated both.",
  "keys": [
   "e8"
  ],
  "range": "87"
 },
 {
  "id": "E6.11",
  "group": 6,
  "title": "A negative second step",
  "page": 88,
  "end": 88,
  "figure": 88,
  "tag": "Problem class",
  "exercise": 11,
  "question": "For N′ = 120 − 0.4N from 100, which two updates give the first negative count on the six-year grid?",
  "answer": "First add six times 80 to reach 580. Then subtract six times 112. The second update leaves −92.",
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
  "question": "For a loss rate of 0.3 per year, how large a step can preserve a monotone approach?",
  "answer": "The factor 1 − 0.3h must be nonnegative and below one. This permits 0 < h ≤ 10/3 years, including direct arrival at equilibrium.",
  "keys": [
   "e12"
  ],
  "range": "89"
 },
 {
  "id": "E6.16",
  "group": 6,
  "title": "An implicit census",
  "page": 90,
  "end": 90,
  "figure": 90,
  "tag": "Problem class",
  "exercise": 16,
  "question": "For N′ = 120 − 0.4N from 100, what does one four-year backward Euler step predict?",
  "answer": "Solve 2.6Y = 580 for about 223.08 fish. The true stock is 259.62, between the backward and forward estimates.",
  "keys": [
   "e16"
  ],
  "range": "90"
 },
 {
  "id": "E6.18",
  "group": 6,
  "title": "Tracing the second error",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Problem class",
  "exercise": 18,
  "question": "For N′ = 120 − 0.4N from 100 with annual steps, how much of Y₂ − N(2) comes from the second step alone?",
  "answer": "Start the second tangent at N(1). Its endpoint exceeds N(2) by 9.4274 fish. Add the inherited 0.6 × (180 − N(1)) ≈ +8.4384 to get +17.8658 fish.",
  "keys": [
   "e18"
  ],
  "range": "91"
 },
 {
  "id": "E6.20",
  "group": 6,
  "title": "Recover the order",
  "page": 92,
  "end": 92,
  "figure": 92,
  "tag": "Problem class",
  "exercise": 20,
  "question": "For N′ = 120 − 0.4N from 100, estimate the year-four orders for steps 1, 0.5 and 0.25.",
  "answer": "The base-two logarithms of successive error ratios are about 1.0831 and 1.0401. Finer grids bring the estimate closer to one.",
  "keys": [
   "e20"
  ],
  "range": "92"
 },
 {
  "id": "E6.22",
  "group": 6,
  "title": "Predict and correct",
  "page": 93,
  "end": 93,
  "figure": 93,
  "tag": "Problem class",
  "exercise": 22,
  "question": "For N′ = 120 − 0.4N from 100, which slope does Heun use for the second evaluation in an annual step?",
  "answer": "Use the predicted state 180. The second rate is 48. Averaging it with the original 80 gives a gain of 64 fish.",
  "keys": [
   "e22"
  ],
  "range": "93"
 },
 {
  "id": "E6.25",
  "group": 6,
  "title": "Two writes to memory",
  "page": 94,
  "end": 94,
  "figure": 94,
  "tag": "Problem class",
  "exercise": 25,
  "question": "Equal tanks exchange dye at 0.1 per minute from (8, 2) grams. How much dye disappears if you overwrite the first mass during a five-minute step?",
  "answer": "The sequential calculation gives 5 and 3.5 grams. The simultaneous calculation gives 5 and 5, so the overwritten input loses 1.5 grams.",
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
  "question": "What happens to the mode with exponent −1 + 2i on a grid with step 0.4?",
  "answer": "The factor is 0.6 + 0.8i. It rotates the state without changing the amplitude. The continuous solution decays.",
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
  "answer": "Its initial energy is two. Forward Euler multiplies it by 1.04 at each step, leaving about 14.2134 units of energy.",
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
  "question": "For u′(t) = −r u(t − τ) with r > 0, what is the ratio of period to delay at the first imaginary crossing?",
  "answer": "The phase lag is π/2 radians. One period spans 2π radians, so the period equals four delays.",
  "keys": [
   "e31"
  ],
  "range": "97"
 },
 {
  "id": "E6.34",
  "group": 6,
  "title": "A misleading convergence rate",
  "page": 98,
  "end": 98,
  "figure": 98,
  "tag": "Problem class",
  "exercise": 34,
  "question": "Logistic growth starts at 20 with capacity 100 and rate ln 2 per week. Which earlier endpoint reveals the first-order error hidden at week four?",
  "answer": "At week two, halving the step from 0.5 to 0.25 reduces the absolute error from about 2.00835 to 0.98897. The ratio is close to two.",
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
  "question": "With capacity 600, what is the largest discrepancy missed by five annual counts if the fraction changes by 0.032 sin(πt)?",
  "answer": "At each half-year the discrepancy has magnitude 0.032 of capacity. With capacity 600 this is 19.2 fish.",
  "keys": [
   "e38"
  ],
  "range": "99"
 }
];
