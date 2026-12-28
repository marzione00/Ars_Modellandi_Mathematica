const topics = [
 {
  "id": "N7.01",
  "group": 1,
  "title": "Five censuses",
  "page": 3,
  "end": 4,
  "figure": 3,
  "tag": "Worked example",
  "exercise": 1,
  "question": "How much can the two proposed stocks differ after six months?",
  "answer": "The perturbation adds 0.032 of capacity at half a year. With room for 600 fish that is 19.2 fish.",
  "keys": [
   "s01",
   "s02"
  ],
  "range": "3–4"
 },
 {
  "id": "N7.02",
  "group": 1,
  "title": "The weekly record",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "Core",
  "exercise": 2,
  "question": "Why do three counts at weeks 0, 2 and 4 leave the week-one stock uncertain?",
  "answer": "A straight line and a logistic curve both give 20, 50 and 80. At week one they give 35 and 33⅓ respectively.",
  "keys": [
   "s03",
   "s04"
  ],
  "range": "5–6"
 },
 {
  "id": "N7.03",
  "group": 1,
  "title": "Regression loss",
  "page": 7,
  "end": 8,
  "figure": 8,
  "tag": "Worked example",
  "exercise": 3,
  "question": "What happens to the mean squared error of the line after adding week one?",
  "answer": "The new fractional error is 1/60. Only one of four errors is nonzero, giving a mean square of 1/14,400.",
  "keys": [
   "s05",
   "s06"
  ],
  "range": "7–8"
 },
 {
  "id": "N7.04",
  "group": 1,
  "title": "The required tangent",
  "page": 9,
  "end": 10,
  "figure": 9,
  "tag": "Core",
  "exercise": 4,
  "question": "What does a residual of −0.125 mean if the required slope is 0.25?",
  "answer": "The actual slope is 0.125. The curve is rising at half the prescribed rate.",
  "keys": [
   "s07",
   "s08"
  ],
  "range": "9–10"
 },
 {
  "id": "N7.05",
  "group": 1,
  "title": "Annual interpolation",
  "page": 11,
  "end": 12,
  "figure": 12,
  "tag": "Worked example",
  "exercise": 5,
  "question": "What is the derivative of the added sine at an integer year?",
  "answer": "It is 0.032π times an alternating sign. The disturbance is zero in height at each annual census.",
  "keys": [
   "s09",
   "s10"
  ],
  "range": "11–12"
 },
 {
  "id": "N7.06",
  "group": 1,
  "title": "Two activations",
  "page": 13,
  "end": 14,
  "figure": 14,
  "tag": "Core",
  "exercise": 6,
  "question": "Which transformation puts the output strictly between zero and one?",
  "answer": "The logistic sigmoid does this for any finite real input. A shifted and scaled hyperbolic tangent gives the same function.",
  "keys": [
   "s11",
   "s12"
  ],
  "range": "13–14"
 },
 {
  "id": "N7.07",
  "group": 1,
  "title": "Centre and width",
  "page": 15,
  "end": 16,
  "figure": 16,
  "tag": "Worked example",
  "exercise": 7,
  "question": "Where does tanh(as+b) cross zero on the annual clock?",
  "answer": "For nonzero a, solve as+b=0 with s=t/2−1. The time is 2(1−b/a) years. It may fall outside the four-year interval.",
  "keys": [
   "s13",
   "s14"
  ],
  "range": "15–16"
 },
 {
  "id": "N7.08",
  "group": 1,
  "title": "Output range",
  "page": 17,
  "end": 18,
  "figure": 17,
  "tag": "Worked example",
  "exercise": 8,
  "question": "Does a bounded hidden activation enforce capacity?",
  "answer": "The outer weight and bias set the range. With bias 0.5 and weight 0.7 the upper limiting fraction can be 1.2.",
  "keys": [
   "s15",
   "s16"
  ],
  "range": "17–18"
 },
 {
  "id": "N7.09",
  "group": 2,
  "title": "Three hidden units",
  "page": 19,
  "end": 20,
  "figure": 19,
  "tag": "Core",
  "exercise": 9,
  "question": "How many adjustable numbers are in the annual network?",
  "answer": "Each unit has a scale, a bias and an output weight. Three triples and the output bias give ten parameters.",
  "keys": [
   "s17",
   "s18"
  ],
  "range": "19–20"
 },
 {
  "id": "N7.10",
  "group": 2,
  "title": "A forward pass",
  "page": 21,
  "end": 22,
  "figure": 22,
  "tag": "Worked example",
  "exercise": 10,
  "question": "Why does the hand network give half capacity at year two?",
  "answer": "The scaled time and all three biases vanish. Each hidden value is zero and only the output bias 0.5 remains.",
  "keys": [
   "s19",
   "s20"
  ],
  "range": "21–22"
 },
 {
  "id": "N7.11",
  "group": 2,
  "title": "The time derivative",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Worked example",
  "exercise": 11,
  "question": "Which slopes enter the output at the centre?",
  "answer": "The three weighted slopes are 0.15, −0.10 and 0.10 per year. Their sum is 0.15.",
  "keys": [
   "s21",
   "s22"
  ],
  "range": "23–24"
 },
 {
  "id": "N7.12",
  "group": 2,
  "title": "A numerical check",
  "page": 25,
  "end": 26,
  "figure": 25,
  "tag": "Core",
  "exercise": 12,
  "question": "Why test several increments when estimating a derivative?",
  "answer": "Centred truncation error normally falls quadratically. Subtracting nearly equal floating point numbers can spoil the smallest increments.",
  "keys": [
   "s23",
   "s24"
  ],
  "range": "25–26"
 },
 {
  "id": "N7.13",
  "group": 2,
  "title": "Automatic differentiation",
  "page": 27,
  "end": 28,
  "figure": 27,
  "tag": "Worked example",
  "exercise": 13,
  "question": "Which input direction supplies the curve’s time derivative?",
  "answer": "Start with time derivative one. Each operation propagates its value and its local derivative by the chain rule.",
  "keys": [
   "s25",
   "s26"
  ],
  "range": "27–28"
 },
 {
  "id": "N7.14",
  "group": 2,
  "title": "Weight sensitivity",
  "page": 29,
  "end": 30,
  "figure": 30,
  "tag": "Worked example",
  "exercise": 14,
  "question": "Can a weight affect a slope while leaving a height unchanged?",
  "answer": "Yes. At zero activation, the output weight has zero influence on that height. Its influence on the slope equals the hidden slope.",
  "keys": [
   "s27",
   "s28"
  ],
  "range": "29–30"
 },
 {
  "id": "N7.15",
  "group": 2,
  "title": "Two clocks",
  "page": 31,
  "end": 32,
  "figure": 31,
  "tag": "Core",
  "exercise": 15,
  "question": "How does the annual derivative relate to the derivative in scaled time?",
  "answer": "The scaled time changes by half a unit per year. Multiply the scaled derivative by one half.",
  "keys": [
   "s29",
   "s30"
  ],
  "range": "31–32"
 },
 {
  "id": "N7.16",
  "group": 2,
  "title": "The weekly network",
  "page": 33,
  "end": 34,
  "figure": 33,
  "tag": "Extension",
  "exercise": 16,
  "question": "What changes when the output is a sigmoid?",
  "answer": "Multiply the derivative of its input by p(1−p). The weekly time transformation contributes another factor of one quarter.",
  "keys": [
   "s31",
   "s32"
  ],
  "range": "33–34"
 },
 {
  "id": "N7.17",
  "group": 3,
  "title": "The equation residual",
  "page": 35,
  "end": 36,
  "figure": 36,
  "tag": "Core",
  "exercise": 17,
  "question": "Where should the right side of the equation be evaluated?",
  "answer": "Use the height predicted by the trial curve at the chosen date. That height determines the prescribed slope.",
  "keys": [
   "s33",
   "s34"
  ],
  "range": "35–36"
 },
 {
  "id": "N7.18",
  "group": 3,
  "title": "Two sets of dates",
  "page": 37,
  "end": 38,
  "figure": 37,
  "tag": "Worked example",
  "exercise": 18,
  "question": "Why do the two midpoint grids share no dates?",
  "answer": "In units of 0.005 years the twenty fitting dates have even indices and the four hundred checking dates have odd indices.",
  "keys": [
   "s35",
   "s36"
  ],
  "range": "37–38"
 },
 {
  "id": "N7.19",
  "group": 3,
  "title": "The two loss terms",
  "page": 39,
  "end": 40,
  "figure": 40,
  "tag": "Core",
  "exercise": 19,
  "question": "How much of the hand network loss comes from its initial value?",
  "answer": "The initial term is about 0.001183 out of 0.007386, or roughly 16 percent.",
  "keys": [
   "s37",
   "s38"
  ],
  "range": "39–40"
 },
 {
  "id": "N7.20",
  "group": 3,
  "title": "An initial observation",
  "page": 41,
  "end": 42,
  "figure": 41,
  "tag": "Worked example",
  "exercise": 20,
  "question": "Which constant predictions can make the slope loss vanish?",
  "answer": "Both an empty lake and a full lake solve the equation. The initial count excludes both.",
  "keys": [
   "s39",
   "s40"
  ],
  "range": "41–42"
 },
 {
  "id": "N7.21",
  "group": 3,
  "title": "An exact constraint",
  "page": 43,
  "end": 44,
  "figure": 44,
  "tag": "Extension",
  "exercise": 21,
  "question": "How can the model start at 150 fish for every choice of weights?",
  "answer": "Solve the initial condition for the output bias and recompute it after each change in the other nine coefficients.",
  "keys": [
   "s41",
   "s42"
  ],
  "range": "43–44"
 },
 {
  "id": "N7.22",
  "group": 3,
  "title": "An unseen oscillation",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Worked example",
  "exercise": 22,
  "question": "Can a perturbation preserve both height and slope at the fitting times?",
  "answer": "Yes. A squared sine has a double zero at each selected time. Between the zeros its effect can reach twelve fish.",
  "keys": [
   "s43",
   "s44"
  ],
  "range": "45–46"
 },
 {
  "id": "N7.23",
  "group": 3,
  "title": "Two kinds of error",
  "page": 47,
  "end": 48,
  "figure": 48,
  "tag": "Extension",
  "exercise": 23,
  "question": "Why report a stock error and a residual separately?",
  "answer": "A stock error records a difference in expected individuals. A residual measures a current mismatch in the rate equation.",
  "keys": [
   "s45",
   "s46"
  ],
  "range": "47–48"
 },
 {
  "id": "N7.24",
  "group": 3,
  "title": "An interval estimate",
  "page": 49,
  "end": 50,
  "figure": 50,
  "tag": "Worked example",
  "exercise": 24,
  "question": "What does the bound at year four assume about the residual?",
  "answer": "It needs a bound throughout the interval, along with control of the initial discrepancy and the range of the two curves.",
  "keys": [
   "s47",
   "s48"
  ],
  "range": "49–50"
 },
 {
  "id": "N7.25",
  "group": 4,
  "title": "Neural trial functions",
  "page": 51,
  "end": 52,
  "figure": 51,
  "tag": "History",
  "exercise": 25,
  "question": "How does the initial condition appear in the least-squares vector?",
  "answer": "In the penalty formulation the last entry is the initial fractional mismatch. Its square is added once to the mean squared equation residual.",
  "keys": [
   "s49",
   "s50"
  ],
  "range": "51–52"
 },
 {
  "id": "N7.26",
  "group": 4,
  "title": "A parameter Jacobian",
  "page": 53,
  "end": 54,
  "figure": 54,
  "tag": "Worked example",
  "exercise": 26,
  "question": "Why does the annual Jacobian have 21 rows?",
  "answer": "There is one row for each of twenty scaled equation residuals and one for the initial condition. Each of ten columns represents a parameter.",
  "keys": [
   "s51",
   "s52"
  ],
  "range": "53–54"
 },
 {
  "id": "N7.27",
  "group": 4,
  "title": "One gradient step",
  "page": 55,
  "end": 56,
  "figure": 55,
  "tag": "Worked example",
  "exercise": 27,
  "question": "What happens when the initial bias of one is reduced by the gradient?",
  "answer": "With learning rate one the bias becomes 0.75. The initial fraction falls from 0.5 to about 0.37754.",
  "keys": [
   "s53",
   "s54"
  ],
  "range": "55–56"
 },
 {
  "id": "N7.28",
  "group": 4,
  "title": "Five starts",
  "page": 57,
  "end": 58,
  "figure": 57,
  "tag": "Extension",
  "exercise": 28,
  "question": "Why preserve the solver status alongside each loss?",
  "answer": "A run can exhaust its evaluation budget before meeting a stopping tolerance. A loss value alone does not say why the solver stopped.",
  "keys": [
   "s55",
   "s56"
  ],
  "range": "57–58"
 },
 {
  "id": "N7.29",
  "group": 4,
  "title": "The selected fit",
  "page": 59,
  "end": 60,
  "figure": 60,
  "tag": "Worked example",
  "exercise": 29,
  "question": "What selects the constant-rate run with seed 37?",
  "answer": "It has the smallest recorded training loss among five starts. The reserved predictions play no part in this choice.",
  "keys": [
   "s57",
   "s58"
  ],
  "range": "59–60"
 },
 {
  "id": "N7.30",
  "group": 4,
  "title": "An exact representation",
  "page": 61,
  "end": 62,
  "figure": 61,
  "tag": "Extension",
  "exercise": 30,
  "question": "Why can one changing unit represent the annual solution?",
  "answer": "The log odds are affine in time. Rewriting the logistic sigmoid as a shifted hyperbolic tangent produces the required unit.",
  "keys": [
   "s59",
   "s60"
  ],
  "range": "61–62"
 },
 {
  "id": "N7.31",
  "group": 4,
  "title": "Checking the forecast",
  "page": 63,
  "end": 65,
  "figure": 65,
  "tag": "Extension",
  "exercise": 31,
  "question": "How are the Euler and network predictions compared?",
  "answer": "Interpolate successive Euler values linearly and evaluate both methods on the same 400 independent dates. Computational costs differ.",
  "keys": [
   "s61",
   "s62",
   "s63"
  ],
  "range": "63–65"
 },
 {
  "id": "N7.32",
  "group": 4,
  "title": "Other initial conditions",
  "page": 66,
  "end": 67,
  "figure": 67,
  "tag": "Extension",
  "exercise": 32,
  "question": "What makes week four a test of extrapolation?",
  "answer": "The weekly example uses equation points only up to week three. The prediction at week four lies outside that interval.",
  "keys": [
   "s64",
   "s65"
  ],
  "range": "66–67"
 },
 {
  "id": "N7.33",
  "group": 5,
  "title": "A seasonal coefficient",
  "page": 68,
  "end": 69,
  "figure": 69,
  "tag": "Worked example",
  "exercise": 33,
  "question": "Can the stock decline merely because the seasonal rate falls?",
  "answer": "For a fraction strictly between zero and one the growth rate remains positive throughout this example. The stock keeps increasing.",
  "keys": [
   "s66",
   "s67"
  ],
  "range": "68–69"
 },
 {
  "id": "N7.34",
  "group": 5,
  "title": "Cumulative growth",
  "page": 70,
  "end": 71,
  "figure": 70,
  "tag": "Extension",
  "exercise": 34,
  "question": "Why are the seasonal and constant populations equal at year two?",
  "answer": "Their integrated growth rates coincide then. The instantaneous rates differ by 0.4 per year.",
  "keys": [
   "s68",
   "s69"
  ],
  "range": "70–71"
 },
 {
  "id": "N7.35",
  "group": 5,
  "title": "Seasonal fitting",
  "page": 72,
  "end": 73,
  "figure": 73,
  "tag": "Worked example",
  "exercise": 35,
  "question": "What do the five stopping codes tell us?",
  "answer": "All five seasonal fits reached the 500-evaluation limit. Seed 59 gives the lowest recorded loss at this budget.",
  "keys": [
   "s70",
   "s71"
  ],
  "range": "72–73"
 },
 {
  "id": "N7.36",
  "group": 5,
  "title": "Independent errors",
  "page": 74,
  "end": 75,
  "figure": 74,
  "tag": "Core",
  "exercise": 36,
  "question": "Which dates show the largest sampled stock and slope discrepancies?",
  "answer": "The stock error peaks in magnitude at year 1.175. The largest absolute equation residual occurs at year 0.005.",
  "keys": [
   "s72",
   "s73"
  ],
  "range": "74–75"
 },
 {
  "id": "N7.37",
  "group": 5,
  "title": "Extrapolation",
  "page": 76,
  "end": 77,
  "figure": 77,
  "tag": "Core",
  "exercise": 37,
  "question": "Does this network approach exactly 600 fish?",
  "answer": "Its limiting weighted sum gives about 599.22 fish. The exact seasonal solution tends to 600.",
  "keys": [
   "s74",
   "s75"
  ],
  "range": "76–77"
 },
 {
  "id": "N7.38",
  "group": 5,
  "title": "Changing units",
  "page": 78,
  "end": 79,
  "figure": 78,
  "tag": "Worked example",
  "exercise": 38,
  "question": "How can the annual objective be preserved with time in months?",
  "answer": "Multiply the mean squared monthly equation residual by 144. The initial state term already has the desired scale.",
  "keys": [
   "s76",
   "s77"
  ],
  "range": "78–79"
 },
 {
  "id": "N7.39",
  "group": 5,
  "title": "A reproducible record",
  "page": 80,
  "end": 81,
  "figure": 81,
  "tag": "Extension",
  "exercise": 39,
  "question": "Which observations enter the annual fit?",
  "answer": "Only the initial stock of 150 enters as a population observation. The twenty other entries check the equation at specified dates.",
  "keys": [
   "s78",
   "s79"
  ],
  "range": "80–81"
 },
 {
  "id": "N7.40",
  "group": 5,
  "title": "An unknown rate",
  "page": 82,
  "end": 83,
  "figure": 82,
  "tag": "Core",
  "exercise": 40,
  "question": "What information is missing if only the initial stock is known?",
  "answer": "The initial stock fixes the initial odds. Later observations are needed to infer an unknown growth rate.",
  "keys": [
   "s80",
   "s81"
  ],
  "range": "82–83"
 },
 {
  "id": "E7.03",
  "group": 6,
  "title": "One more observation",
  "page": 84,
  "end": 84,
  "figure": 84,
  "tag": "Problem class",
  "exercise": 3,
  "question": "One out of four readings has fractional error 1/60. What is the RMS error at capacity 100?",
  "answer": "Square, divide by four and take the square root. Multiplication by 100 gives 5/6 of an individual.",
  "keys": [
   "e3"
  ],
  "range": "84"
 },
 {
  "id": "E7.05",
  "group": 6,
  "title": "The wrong tangent",
  "page": 85,
  "end": 85,
  "figure": 85,
  "tag": "Problem class",
  "exercise": 5,
  "question": "Which integer dates have excess slope after adding 0.032 sin(πt)?",
  "answer": "At years zero, two and four the slope increases by 19.2π fish per year. It decreases by that amount at years one and three.",
  "keys": [
   "e5"
  ],
  "range": "85"
 },
 {
  "id": "E7.07",
  "group": 6,
  "title": "Moving the centre",
  "page": 86,
  "end": 86,
  "figure": 86,
  "tag": "Problem class",
  "exercise": 7,
  "question": "Where does tanh(2s+0.5) vanish when s=t/2−1?",
  "answer": "The argument reduces to t−1.5. At year 1.5 the unit crosses zero with slope one per year.",
  "keys": [
   "e7"
  ],
  "range": "86"
 },
 {
  "id": "E7.08",
  "group": 6,
  "title": "Respecting capacity",
  "page": 87,
  "end": 87,
  "figure": 87,
  "tag": "Problem class",
  "exercise": 8,
  "question": "How large can the absolute weight be for 0.5+w tanh(2s) on −1 ≤ s ≤ 1?",
  "answer": "The largest activation magnitude is tanh(2). Divide 0.5 by that magnitude to obtain about 0.51866.",
  "keys": [
   "e8"
  ],
  "range": "87"
 },
 {
  "id": "E7.11",
  "group": 6,
  "title": "A changed weight",
  "page": 88,
  "end": 88,
  "figure": 88,
  "tag": "Problem class",
  "exercise": 11,
  "question": "Increase the first hand weight from 0.30 to 0.32. What changes at year two?",
  "answer": "The hidden value is zero and its slope is 0.5. The fractional height stays at 0.5 while the time slope becomes 0.16.",
  "keys": [
   "e11"
  ],
  "range": "88"
 },
 {
  "id": "E7.12",
  "group": 6,
  "title": "Halving the increment",
  "page": 89,
  "end": 89,
  "figure": 89,
  "tag": "Problem class",
  "exercise": 12,
  "question": "A centred derivative error is 0.00000125. What should halving the increment achieve?",
  "answer": "When quadratic truncation error dominates, divide the error by four. Expect about 0.0000003125.",
  "keys": [
   "e12"
  ],
  "range": "89"
 },
 {
  "id": "E7.16",
  "group": 6,
  "title": "A sigmoid output",
  "page": 90,
  "end": 90,
  "figure": 90,
  "tag": "Problem class",
  "exercise": 16,
  "question": "The sigmoid input has slope 0.6 per week. What is the output slope at half capacity?",
  "answer": "Multiply by one quarter to obtain 0.15 per week.",
  "keys": [
   "e16"
  ],
  "range": "90"
 },
 {
  "id": "E7.18",
  "group": 6,
  "title": "Disjoint dates",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Problem class",
  "exercise": 18,
  "question": "How can we prove that the two midpoint grids do not intersect?",
  "answer": "Multiply both time expressions by 200. One gives 40j+20 and the other 2k+1, an even and an odd integer.",
  "keys": [
   "e18"
  ],
  "range": "91"
 },
 {
  "id": "E7.20",
  "group": 6,
  "title": "An empty lake",
  "page": 92,
  "end": 92,
  "figure": 92,
  "tag": "Problem class",
  "exercise": 20,
  "question": "Which of the three constants 0, 1 and 1/4 gives the lowest total loss?",
  "answer": "The respective losses are 16/256, 144/256 and 9/256. The quarter-full lake wins this limited comparison.",
  "keys": [
   "e20"
  ],
  "range": "92"
 },
 {
  "id": "E7.22",
  "group": 6,
  "title": "Twelve hidden fish",
  "page": 93,
  "end": 93,
  "figure": 93,
  "tag": "Problem class",
  "exercise": 22,
  "question": "How much extra stock does the squared sine hide at year 0.05?",
  "answer": "Its squared sine equals one. The fractional excess of 0.02 gives twelve fish at capacity 600.",
  "keys": [
   "e22"
  ],
  "range": "93"
 },
 {
  "id": "E7.25",
  "group": 6,
  "title": "Scaling a column",
  "page": 94,
  "end": 94,
  "figure": 94,
  "tag": "Problem class",
  "exercise": 25,
  "question": "Twenty slopes each miss by 0.1 and the initial fraction misses by 0.02. What is the solver cost?",
  "answer": "The mean square plus initial penalty is 0.0104. The reported cost is half of this, or 0.0052.",
  "keys": [
   "e25"
  ],
  "range": "94"
 },
 {
  "id": "E7.28",
  "group": 6,
  "title": "A stopping decision",
  "page": 95,
  "end": 95,
  "figure": 95,
  "tag": "Problem class",
  "exercise": 28,
  "question": "What does status zero mean for seed 23 in the constant-rate fit?",
  "answer": "It reached the evaluation limit. Seed 37 met the gradient criterion and has a lower recorded loss.",
  "keys": [
   "e28"
  ],
  "range": "95"
 },
 {
  "id": "E7.29",
  "group": 6,
  "title": "An effective bias",
  "page": 96,
  "end": 96,
  "figure": 96,
  "tag": "Problem class",
  "exercise": 29,
  "question": "What is the effective bias when the first channel adds 0.000358 to 0.499642?",
  "answer": "The fixed part is 0.5 to six decimals. Adding the second channel gives about 0.711235 at year two.",
  "keys": [
   "e29"
  ],
  "range": "96"
 },
 {
  "id": "E7.31",
  "group": 6,
  "title": "Comparing numerical grids",
  "page": 97,
  "end": 97,
  "figure": 97,
  "tag": "Problem class",
  "exercise": 31,
  "question": "What order follows from errors of 5.648697 and 2.773319 after step halving?",
  "answer": "The base-two logarithm of their ratio is about 1.026, consistent with first-order accuracy.",
  "keys": [
   "e31"
  ],
  "range": "97"
 },
 {
  "id": "E7.34",
  "group": 6,
  "title": "A useful census",
  "page": 98,
  "end": 98,
  "figure": 98,
  "tag": "Problem class",
  "exercise": 34,
  "question": "Would a year-one or year-two census separate the given growth laws better?",
  "answer": "At year one the predictions differ by about 38.14 fish. At year two they coincide.",
  "keys": [
   "e34"
  ],
  "range": "98"
 },
 {
  "id": "E7.38",
  "group": 6,
  "title": "A change of time unit",
  "page": 99,
  "end": 99,
  "figure": 99,
  "tag": "Problem class",
  "exercise": 38,
  "question": "What becomes of an annual equation loss of 0.0144 in monthly units?",
  "answer": "The unweighted monthly term is 0.0001. Multiplying it by 144 restores the original balance with the initial term.",
  "keys": [
   "e38"
  ],
  "range": "99"
 }
];
