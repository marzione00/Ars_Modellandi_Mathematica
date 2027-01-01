const topics = [
 {
  "id": "C10.01",
  "group": 1,
  "title": "The population readout",
  "page": 3,
  "end": 4,
  "figure": 3,
  "tag": "Worked example",
  "exercise": 1,
  "question": "Capacity is 600 fish. The lower amplitude is 1/2. What stock does the state represent?",
  "answer": "The probability of one is the squared modulus, 1/4. The stock is 600 × 1/4 = 150 fish.",
  "keys": [
   "s01",
   "s02"
  ],
  "range": "3–4"
 },
 {
  "id": "C10.02",
  "group": 1,
  "title": "The principal angle",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "Worked example",
  "exercise": 2,
  "question": "How can a rotation represent a prescribed population fraction?",
  "answer": "Set the angle to twice the arcsine of the square root of the fraction. The interval from zero to π selects one solution.",
  "keys": [
   "s03",
   "s04"
  ],
  "range": "5–6"
 },
 {
  "id": "C10.03",
  "group": 1,
  "title": "Weekly growth",
  "page": 7,
  "end": 8,
  "figure": 7,
  "tag": "Core",
  "exercise": 3,
  "question": "A population starts at 20 out of 100 and its odds double each week. When does it reach half capacity?",
  "answer": "The initial odds are 20/80 = 1/4. Doubling twice gives odds of one, hence 50 individuals at week two.",
  "keys": [
   "s05",
   "s06"
  ],
  "range": "7–8"
 },
 {
  "id": "C10.04",
  "group": 1,
  "title": "An interpolating angle",
  "page": 9,
  "end": 10,
  "figure": 10,
  "tag": "Worked example",
  "exercise": 4,
  "question": "At capacity 100 the counts at weeks zero, two and four are 20, 50 and 80. Does a straight line between the principal endpoint angles reproduce the middle count?",
  "answer": "The endpoint angles sum to π. Their midpoint π/2 gives exactly 50. For rate ln 2 per week, the line predicts a growth rate about 1.24 individuals per week too low.",
  "keys": [
   "s07",
   "s08"
  ],
  "range": "9–10"
 },
 {
  "id": "C10.05",
  "group": 1,
  "title": "Encoding and solving",
  "page": 11,
  "end": 12,
  "figure": 11,
  "tag": "Worked example",
  "exercise": 5,
  "question": "What information would a fit use if it set a(t) = 2 arcsin √p(t) from the exact solution at every date?",
  "answer": "It would use the whole trajectory. In the forward problem the known data are the equation and the initial fraction. The later exact heights serve as checks.",
  "keys": [
   "s09",
   "s10"
  ],
  "range": "11–12"
 },
 {
  "id": "C10.06",
  "group": 1,
  "title": "The middle phase",
  "page": 13,
  "end": 14,
  "figure": 14,
  "tag": "Circuit",
  "exercise": 6,
  "question": "Apply a z rotation through b to two nonzero amplitudes. How does their lower-to-upper ratio change?",
  "answer": "The upper phase decreases by b/2 and the lower phase increases by b/2. Their ratio gains the factor exp(ib). Each squared modulus stays fixed.",
  "keys": [
   "s11",
   "s12"
  ],
  "range": "13–14"
 },
 {
  "id": "C10.07",
  "group": 1,
  "title": "Two complex contributions",
  "page": 15,
  "end": 16,
  "figure": 15,
  "tag": "Circuit",
  "exercise": 7,
  "question": "Let the lower amplitude be u exp(−ib/2) + v exp(ib/2) for real u and v. Which term carries the phase into P(1)?",
  "answer": "Multiplying by the complex conjugate gives u² + v² + 2uv cos b. The last term records interference. With either coefficient zero, the phase has no effect.",
  "keys": [
   "s13",
   "s14"
  ],
  "range": "15–16"
 },
 {
  "id": "C10.08",
  "group": 1,
  "title": "Combining rotations",
  "page": 17,
  "end": 18,
  "figure": 18,
  "tag": "Circuit",
  "exercise": 8,
  "question": "When can the outer y rotations be replaced by one rotation through their sum?",
  "answer": "If the middle phase gate is the identity, the two rotations become adjacent. The sine and cosine addition laws give the result.",
  "keys": [
   "s15",
   "s16"
  ],
  "range": "17–18"
 },
 {
  "id": "C10.09",
  "group": 2,
  "title": "A balanced circuit",
  "page": 19,
  "end": 20,
  "figure": 20,
  "tag": "Circuit",
  "exercise": 9,
  "question": "Apply two y rotations of π/2 to ket zero, with zero phase between them. Which bit is certain?",
  "answer": "The two rotations add to π. The lower amplitude is sin(π/2) = 1, so one is certain.",
  "keys": [
   "s17",
   "s18"
  ],
  "range": "19–20"
 },
 {
  "id": "C10.10",
  "group": 2,
  "title": "The quarter turn",
  "page": 21,
  "end": 22,
  "figure": 21,
  "tag": "Circuit",
  "exercise": 10,
  "question": "At which middle phase is the balanced readout most sensitive on the interval from zero to π?",
  "answer": "At π/2 its derivative is −1/2 per radian. Both endpoint derivatives vanish.",
  "keys": [
   "s19",
   "s20"
  ],
  "range": "21–22"
 },
 {
  "id": "C10.11",
  "group": 2,
  "title": "Interference and sensitivity",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Circuit",
  "exercise": 11,
  "question": "At outer angles π/2, increase the middle phase from π/2 by 0.02 radians. Compare the linear prediction with the exact P(1).",
  "answer": "The derivative is −1/2 per radian. The linear prediction is 0.49 and the exact value is (1−sin 0.02)/2 ≈ 0.49000067.",
  "keys": [
   "s21",
   "s22"
  ],
  "range": "23–24"
 },
 {
  "id": "C10.12",
  "group": 2,
  "title": "Two input clocks",
  "page": 25,
  "end": 26,
  "figure": 26,
  "tag": "Worked example",
  "exercise": 12,
  "question": "For input t/4 in weeks and t/2 − 1 in years, which factor converts an angle slope into a time derivative?",
  "answer": "Multiply the first slope by 1/4 per week and the second by 1/2 per year. The constant shift of −1 has zero derivative.",
  "keys": [
   "s23",
   "s24"
  ],
  "range": "25–26"
 },
 {
  "id": "C10.13",
  "group": 2,
  "title": "Seven rotations",
  "page": 27,
  "end": 28,
  "figure": 27,
  "tag": "Circuit",
  "exercise": 13,
  "question": "Why does the annual circuit have eleven parameters?",
  "answer": "Four y angles each have a slope and offset. Three intervening z angles each supply a constant phase.",
  "keys": [
   "s25",
   "s26"
  ],
  "range": "27–28"
 },
 {
  "id": "C10.14",
  "group": 2,
  "title": "Redundant gates",
  "page": 29,
  "end": 30,
  "figure": 29,
  "tag": "Circuit",
  "exercise": 14,
  "question": "Could a final trainable z rotation improve this readout?",
  "answer": "No. It changes the lower amplitude by a factor of unit modulus immediately before the computational measurement.",
  "keys": [
   "s27",
   "s28"
  ],
  "range": "29–30"
 },
 {
  "id": "C10.15",
  "group": 2,
  "title": "The Bloch readout",
  "page": 31,
  "end": 32,
  "figure": 32,
  "tag": "Worked example",
  "exercise": 15,
  "question": "At capacity 600 a circuit gives final Bloch coordinate z = 0.5. What stock does it represent?",
  "answer": "The probability of one is (1−0.5)/2 = 0.25, so the stock is 150 fish.",
  "keys": [
   "s29",
   "s30"
  ],
  "range": "31–32"
 },
 {
  "id": "C10.16",
  "group": 2,
  "title": "Two simulations",
  "page": 33,
  "end": 34,
  "figure": 33,
  "tag": "Circuit",
  "exercise": 16,
  "question": "What does agreement of the column and Bloch calculations verify?",
  "answer": "They evaluate the same gate sequence consistently. An independent comparison with the differential equation is still needed.",
  "keys": [
   "s31",
   "s32"
  ],
  "range": "33–34"
 },
 {
  "id": "C10.17",
  "group": 3,
  "title": "The time derivative",
  "page": 35,
  "end": 36,
  "figure": 36,
  "tag": "Core",
  "exercise": 17,
  "question": "Which angles move with time in the weekly example?",
  "answer": "Both y rotations and the intervening phase depend on the weekly input. Each partial derivative is weighted by its angle slope divided by four.",
  "keys": [
   "s33",
   "s34"
  ],
  "range": "35–36"
 },
 {
  "id": "C10.18",
  "group": 3,
  "title": "A shifted gate",
  "page": 37,
  "end": 38,
  "figure": 37,
  "tag": "Core",
  "exercise": 18,
  "question": "For one rotation with f(q) = A + B cos q + C sin q, why does half the difference between the plus and minus π/2 shifts give the derivative?",
  "answer": "The constants cancel. The shifted cosine terms give −2B sin q and the sine terms give 2C cos q. Dividing by two gives f′(q). A parameter shared by several gates needs a contribution from each occurrence.",
  "keys": [
   "s35",
   "s36"
  ],
  "range": "37–38"
 },
 {
  "id": "C10.19",
  "group": 3,
  "title": "From angle to time",
  "page": 39,
  "end": 40,
  "figure": 39,
  "tag": "Circuit",
  "exercise": 19,
  "question": "For a y rotation on ket zero at angle π/3, the angular speed is 1/2 radian per week. Find the time derivative of P(1).",
  "answer": "The angle derivative is √3/4. Multiplication by the angular speed gives √3/8 per week.",
  "keys": [
   "s37",
   "s38"
  ],
  "range": "39–40"
 },
 {
  "id": "C10.20",
  "group": 3,
  "title": "Four moving angles",
  "page": 41,
  "end": 42,
  "figure": 42,
  "tag": "Circuit",
  "exercise": 20,
  "question": "How many shifted settings give the time derivative of the annual circuit directly?",
  "answer": "Eight. Each of four moving angles requires two shifts. The three fixed phases influence the values without adding time derivatives.",
  "keys": [
   "s39",
   "s40"
  ],
  "range": "41–42"
 },
 {
  "id": "C10.21",
  "group": 3,
  "title": "The propagated tangent",
  "page": 43,
  "end": 44,
  "figure": 43,
  "tag": "Circuit",
  "exercise": 21,
  "question": "Why must the Bloch velocity be perpendicular to the state?",
  "answer": "The state has squared length one for every date. Differentiating gives twice the inner product of state and velocity equal to zero.",
  "keys": [
   "s41",
   "s42"
  ],
  "range": "43–44"
 },
 {
  "id": "C10.22",
  "group": 3,
  "title": "Three numerical checks",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Worked example",
  "exercise": 22,
  "question": "A gate has q(t) = 3t. Compare a gate shift with a central difference in time. Which input changes in each calculation?",
  "answer": "Shift just q by ±π/2 for the exact angle derivative. Moving the date by ±δ changes q by ±3δ and also moves any other time-dependent gate. The time difference approximates the full derivative.",
  "keys": [
   "s43",
   "s44"
  ],
  "range": "45–46"
 },
 {
  "id": "C10.23",
  "group": 3,
  "title": "Weekly training",
  "page": 47,
  "end": 48,
  "figure": 48,
  "tag": "Core",
  "exercise": 23,
  "question": "Which dates determine the weekly loss?",
  "answer": "Thirteen dates from week zero to week three at quarter-week intervals supply equation terms. A separate term penalises any initial mismatch.",
  "keys": [
   "s45",
   "s46"
  ],
  "range": "47–48"
 },
 {
  "id": "C10.24",
  "group": 3,
  "title": "An extrapolated week",
  "page": 49,
  "end": 50,
  "figure": 49,
  "tag": "Worked example",
  "exercise": 24,
  "question": "Week three is the last equation test. At week four the fitted probability is 0.79961664. Find the stock error at capacity 100 against a count of 80.",
  "answer": "The circuit predicts 79.961664 individuals. Its signed error is −0.038336 individuals. Week four tests extrapolation.",
  "keys": [
   "s47",
   "s48"
  ],
  "range": "49–50"
 },
 {
  "id": "C10.25",
  "group": 4,
  "title": "The annual objective",
  "page": 51,
  "end": 52,
  "figure": 52,
  "tag": "Worked example",
  "exercise": 25,
  "question": "Why divide twenty residuals by √20?",
  "answer": "Squaring and summing the scaled entries gives the mean squared equation residual. The initial discrepancy is included separately.",
  "keys": [
   "s49",
   "s50"
  ],
  "range": "51–52"
 },
 {
  "id": "C10.26",
  "group": 4,
  "title": "Choosing a start",
  "page": 53,
  "end": 54,
  "figure": 53,
  "tag": "Worked example",
  "exercise": 26,
  "question": "How should five annual runs be ranked before testing on the exact trajectory?",
  "answer": "Compare the mean squared equation residual plus the squared initial discrepancy within one model and growth law. Only after selecting the lowest loss use the reference at the 400 test dates.",
  "keys": [
   "s51",
   "s52"
  ],
  "range": "53–54"
 },
 {
  "id": "C10.27",
  "group": 4,
  "title": "An error in fish",
  "page": 55,
  "end": 56,
  "figure": 55,
  "tag": "Core",
  "exercise": 27,
  "question": "How do we compare predictions when the four curves almost coincide?",
  "answer": "Subtract the exact fraction at each common time, multiply by 600 and plot the signed errors separately. Report both maximum magnitude and root mean square.",
  "keys": [
   "s53",
   "s54"
  ],
  "range": "55–56"
 },
 {
  "id": "C10.28",
  "group": 4,
  "title": "Euler between nodes",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Extension",
  "exercise": 28,
  "question": "Euler gives fractions 0.4375 and 0.68359375 at years one and two. What stock does linear interpolation give at year 1.5 for capacity 600?",
  "answer": "Average the fractions to get 0.560546875. Multiplying by 600 gives 336.328125 fish.",
  "keys": [
   "s55",
   "s56"
  ],
  "range": "57–58"
 },
 {
  "id": "C10.29",
  "group": 4,
  "title": "The exact tanh identity",
  "page": 59,
  "end": 60,
  "figure": 59,
  "tag": "Worked example",
  "exercise": 29,
  "question": "Why is a very small PINN error plausible at constant rate?",
  "answer": "The exact solution is a constant plus one scaled tanh of an affine argument. It belongs to the trial family even before adding the other two units.",
  "keys": [
   "s57",
   "s58"
  ],
  "range": "59–60"
 },
 {
  "id": "C10.30",
  "group": 4,
  "title": "The circuit discrepancy",
  "page": 61,
  "end": 62,
  "figure": 61,
  "tag": "Extension",
  "exercise": 30,
  "question": "At which of the 400 dates does the selected constant-rate circuit have its largest absolute stock error?",
  "answer": "At year 1.635 the fitted expectation is low by about 0.000416 fish. This maximum refers to the test grid.",
  "keys": [
   "s59",
   "s60"
  ],
  "range": "61–62"
 },
 {
  "id": "C10.31",
  "group": 4,
  "title": "Stopping and selection",
  "page": 63,
  "end": 65,
  "figure": 65,
  "tag": "Circuit",
  "exercise": 31,
  "question": "What does status zero mean for the selected annual circuits?",
  "answer": "Both reached the limit of 500 reported evaluations. The stored errors describe this budget. Status zero leaves open whether a longer run would reduce the loss.",
  "keys": [
   "s61",
   "s62",
   "s63"
  ],
  "range": "63–65"
 },
 {
  "id": "C10.32",
  "group": 4,
  "title": "Beyond year four",
  "page": 66,
  "end": 67,
  "figure": 66,
  "tag": "Extension",
  "exercise": 32,
  "question": "The selected constant-rate circuit predicts 587.48 fish at year five and 585.63 at year six. Which property of the logistic law fails?",
  "answer": "At positive rate and an interior stock the exact solution is increasing. The forecast declines by about 1.85 fish and is 9.94 fish low at year six.",
  "keys": [
   "s64",
   "s65"
  ],
  "range": "66–67"
 },
 {
  "id": "C10.33",
  "group": 5,
  "title": "A periodic rate",
  "page": 68,
  "end": 69,
  "figure": 69,
  "tag": "Worked example",
  "exercise": 33,
  "question": "The annual rate is 1 + 0.4 cos(πt/2). At which integer years from zero to four do the log odds agree with those at constant rate one for the same initial stock?",
  "answer": "The difference is (0.8/π) sin(πt/2). It vanishes at years zero, two and four.",
  "keys": [
   "s66",
   "s67"
  ],
  "range": "68–69"
 },
 {
  "id": "C10.34",
  "group": 5,
  "title": "An extra census",
  "page": 70,
  "end": 71,
  "figure": 70,
  "tag": "Extension",
  "exercise": 34,
  "question": "The two laws predict 285.22 and 323.36 fish at year one, then 522.03 and 503.07 at year three. Which census separates the predictions with a 15-fish error bound?",
  "answer": "Year one. Its gap of 38.14 fish exceeds twice the bound. At year three the gap is 18.96 fish and the admissible intervals overlap.",
  "keys": [
   "s68",
   "s69"
  ],
  "range": "70–71"
 },
 {
  "id": "C10.35",
  "group": 5,
  "title": "The seasonal comparison",
  "page": 72,
  "end": 73,
  "figure": 72,
  "tag": "Worked example",
  "exercise": 35,
  "question": "On the 400 annual dates, how do the maximum errors change when the seasonal rate replaces the constant rate? Use Euler step 0.25 and the fits selected by loss.",
  "answer": "All three maxima increase. With seasonal growth they are 8.217483 fish for Euler, 0.042511 for the PINN and 0.135687 for the circuit.",
  "keys": [
   "s70",
   "s71"
  ],
  "range": "72–73"
 },
 {
  "id": "C10.36",
  "group": 5,
  "title": "An error equation",
  "page": 74,
  "end": 75,
  "figure": 75,
  "tag": "Core",
  "exercise": 36,
  "question": "The residual vanishes at twenty dates. Can the corresponding stock still be wrong between those dates?",
  "answer": "Yes. A smooth perturbation can vanish with its derivative at every test date and have a peak between them. The continuous bound needs control over the entire interval.",
  "keys": [
   "s72",
   "s73"
  ],
  "range": "74–75"
 },
 {
  "id": "C10.37",
  "group": 5,
  "title": "Bias and sampling",
  "page": 76,
  "end": 77,
  "figure": 76,
  "tag": "Core",
  "exercise": 37,
  "question": "At half of a capacity of 600 fish, what is the sampling standard deviation with 1,000 independent shots?",
  "answer": "It is 300/√1000 ≈ 9.49 fish. Quadrupling the budget halves the deviation. A fixed approximation bias remains.",
  "keys": [
   "s74",
   "s75"
  ],
  "range": "76–77"
 },
 {
  "id": "C10.38",
  "group": 5,
  "title": "Uncertainty in a derivative",
  "page": 78,
  "end": 79,
  "figure": 79,
  "tag": "Core",
  "exercise": 38,
  "question": "Two independent batches estimate probabilities at opposite quarter-turn shifts. How do their variances enter the derivative estimate?",
  "answer": "Add the two variances and divide by four. With M shots per batch each variance is at most 1/(4M), so the estimated derivative has variance at most 1/(8M).",
  "keys": [
   "s76",
   "s77"
  ],
  "range": "78–79"
 },
 {
  "id": "C10.39",
  "group": 5,
  "title": "Counting settings",
  "page": 80,
  "end": 81,
  "figure": 80,
  "tag": "Circuit",
  "exercise": 39,
  "question": "How many settings are required for one annual residual pass using separate gate shifts?",
  "answer": "Twenty dates each require eight shifts and one direct probability. A separate initial reading makes 181 settings before any parameter update.",
  "keys": [
   "s78",
   "s79"
  ],
  "range": "80–81"
 },
 {
  "id": "C10.40",
  "group": 5,
  "title": "Choosing a measurement",
  "page": 82,
  "end": 83,
  "figure": 83,
  "tag": "Extension",
  "exercise": 40,
  "question": "The two laws give 455.86 and 444.92 fish at year 2.25. Which meets a target of 450 by that date? How could a census at year one settle the decision?",
  "answer": "Only the constant law meets the target. At year one the predictions differ by 38.14 fish. An absolute error bound of 15 fish makes their possible reading intervals disjoint.",
  "keys": [
   "s80",
   "s81"
  ],
  "range": "82–83"
 },
 {
  "id": "E10.02",
  "group": 6,
  "title": "Two rotations for one count",
  "page": 84,
  "end": 84,
  "figure": 84,
  "tag": "Problem class",
  "exercise": 2,
  "question": "Which two angles in one full turn give a stock of 450 out of 600?",
  "answer": "The required probability is 3/4. Both 2π/3 and 4π/3 give that squared half-angle sine.",
  "keys": [
   "e2"
  ],
  "range": "84"
 },
 {
  "id": "E10.04",
  "group": 6,
  "title": "Three counts and a slope",
  "page": 85,
  "end": 85,
  "figure": 85,
  "tag": "Problem class",
  "exercise": 4,
  "question": "Capacity is 100. At week two the angle is π/2 and rises at approximately 0.3217505544 radians per week. Compare the stock slope with the logistic rate ln 2 per week.",
  "answer": "For N = 100 sin²(a/2) the slope is 16.08753 individuals per week. The logistic law gives 25 ln 2 ≈ 17.32868. The difference is about −1.24115 individuals per week.",
  "keys": [
   "e4"
  ],
  "range": "85"
 },
 {
  "id": "E10.05",
  "group": 6,
  "title": "An equation for the angle",
  "page": 86,
  "end": 86,
  "figure": 86,
  "tag": "Problem class",
  "exercise": 5,
  "question": "Let p = sin²(a/2) and p′ = p(1−p) with time in years. Find a′ at a = π/3.",
  "answer": "For an interior angle, division by sin(a)/2 gives a′ = sin(a)/2. Here the speed is √3/4 radians per year.",
  "keys": [
   "e5"
  ],
  "range": "86"
 },
 {
  "id": "E10.07",
  "group": 6,
  "title": "Adding before squaring",
  "page": 87,
  "end": 87,
  "figure": 87,
  "tag": "Problem class",
  "exercise": 7,
  "question": "Two equal paths each have amplitude magnitude 1/2. What probability results if their phases differ by 2π/3?",
  "answer": "Their two squares sum to 1/2. The cross term subtracts 1/4, leaving 1/4.",
  "keys": [
   "e7"
  ],
  "range": "87"
 },
 {
  "id": "E10.09",
  "group": 6,
  "title": "Balanced outer gates",
  "page": 88,
  "end": 88,
  "figure": 88,
  "tag": "Problem class",
  "exercise": 9,
  "question": "A z rotation lies between two y rotations of π/2 on ket zero. Which phases in one turn give P(1) = 3/4?",
  "answer": "The middle phase b must have cosine 1/2. In one turn b is π/3 or 5π/3.",
  "keys": [
   "e9"
  ],
  "range": "88"
 },
 {
  "id": "E10.12",
  "group": 6,
  "title": "Changing the clock",
  "page": 89,
  "end": 89,
  "figure": 89,
  "tag": "Problem class",
  "exercise": 12,
  "question": "Does the slope change if t/2 + 0.1 is written using s = t/2 − 1?",
  "answer": "The angle becomes s + 1.1. Its slope with respect to t stays at 1/2.",
  "keys": [
   "e12"
  ],
  "range": "89"
 },
 {
  "id": "E10.14",
  "group": 6,
  "title": "Removing all phases",
  "page": 90,
  "end": 90,
  "figure": 90,
  "tag": "Problem class",
  "exercise": 14,
  "question": "Four y rotations act on ket zero with no intervening phases. Their slopes sum to zero and their offsets to π/3. Find the stock curve at capacity 600.",
  "answer": "The combined angle stays at π/3. Squaring the lower amplitude gives 1/4, so the stock stays at 150 fish.",
  "keys": [
   "e14"
  ],
  "range": "90"
 },
 {
  "id": "E10.18",
  "group": 6,
  "title": "The factor in the shift rule",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Problem class",
  "exercise": 18,
  "question": "The values at q + π/2 and q − π/2 are 0.7 and 0.3 for one rotation. What is the angle derivative?",
  "answer": "Half their difference gives 0.2 per radian.",
  "keys": [
   "e18"
  ],
  "range": "91"
 },
 {
  "id": "E10.19",
  "group": 6,
  "title": "Shifting a rotation",
  "page": 92,
  "end": 92,
  "figure": 92,
  "tag": "Problem class",
  "exercise": 19,
  "question": "At π/3 the angle moves at half a radian per week. What is the probability slope for one y rotation?",
  "answer": "The angle derivative is √3/4. Multiply by 1/2 to obtain √3/8 per week.",
  "keys": [
   "e19"
  ],
  "range": "92"
 },
 {
  "id": "E10.21",
  "group": 6,
  "title": "Tangency at a pole",
  "page": 93,
  "end": 93,
  "figure": 93,
  "tag": "Problem class",
  "exercise": 21,
  "question": "Can a unit Bloch vector at the north pole have velocity (1, 2, 0.01)?",
  "answer": "Its velocity must be orthogonal to the vector. The dot product is 0.01, so that motion would change the length.",
  "keys": [
   "e21"
  ],
  "range": "93"
 },
 {
  "id": "E10.24",
  "group": 6,
  "title": "Signed errors at week four",
  "page": 94,
  "end": 94,
  "figure": 94,
  "tag": "Problem class",
  "exercise": 24,
  "question": "At capacity 100 the week-four probabilities are 0.79961664 for the circuit and 0.79997560 for the PINN. Which comes closer to 80?",
  "answer": "The PINN has a signed stock error of −0.00244 individuals and the circuit −0.038336. The PINN is closer by 0.035896 individuals.",
  "keys": [
   "e24"
  ],
  "range": "94"
 },
 {
  "id": "E10.26",
  "group": 6,
  "title": "Two disjoint grids",
  "page": 95,
  "end": 95,
  "figure": 95,
  "tag": "Problem class",
  "exercise": 26,
  "question": "Can (j + 1/2)/5 equal (k + 1/2)/100 for integer indices j and k?",
  "answer": "Multiplying by 200 gives 40j + 20 on one side and 2k + 1 on the other. An even integer cannot equal an odd one.",
  "keys": [
   "e26"
  ],
  "range": "95"
 },
 {
  "id": "E10.29",
  "group": 6,
  "title": "One sufficient unit",
  "page": 96,
  "end": 96,
  "figure": 96,
  "tag": "Problem class",
  "exercise": 29,
  "question": "Represent 1/(1 + 3 exp(−t)) with one tanh unit using input s = t/2 − 1.",
  "answer": "Use 1/2 + tanh(s + 1 − ln(3)/2)/2. At t = ln 3 the argument is zero and the fraction is 1/2.",
  "keys": [
   "e29"
  ],
  "range": "96"
 },
 {
  "id": "E10.32",
  "group": 6,
  "title": "Forecasting beyond training",
  "page": 97,
  "end": 97,
  "figure": 97,
  "tag": "Problem class",
  "exercise": 32,
  "question": "A positive logistic rate acts at capacity 600. A model predicts 587.48 fish at year five and 585.63 a year later. Can it satisfy the law throughout that year?",
  "answer": "No. A stock strictly between zero and capacity must increase. This prediction falls by 1.85 fish.",
  "keys": [
   "e32"
  ],
  "range": "97"
 },
 {
  "id": "E10.36",
  "group": 6,
  "title": "A residual bound",
  "page": 98,
  "end": 98,
  "figure": 98,
  "tag": "Problem class",
  "exercise": 36,
  "question": "At capacity 600 both fractions lie in [0,1]. Assume zero initial error, L = 1 and a uniform residual bound of 0.0001 per year. Bound the absolute stock error at year four.",
  "answer": "Multiplying 0.0001 by exp(4) − 1 and by 600 gives about 3.216 fish.",
  "keys": [
   "e36"
  ],
  "range": "98"
 },
 {
  "id": "E10.39",
  "group": 6,
  "title": "Counting preparations",
  "page": 99,
  "end": 99,
  "figure": 99,
  "tag": "Problem class",
  "exercise": 39,
  "question": "With four moving angles, twenty dates, one extra initial reading and 1,000 shots per setting, how many preparations does a direct pass with separate shifts require?",
  "answer": "Each date uses eight shifts and one direct readout. The extra initial setting gives 181 settings and hence 181,000 preparations.",
  "keys": [
   "e39"
  ],
  "range": "99"
 }
];
