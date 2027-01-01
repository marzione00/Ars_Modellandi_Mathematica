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
  "question": "The trial adds 0.032 sin(πt) to the reference fraction. At capacity 600, how far apart are the predictions at six and eighteen months?",
  "answer": "The signed differences are +19.2 and −19.2 fish, since the sine changes from 1 to −1. The absolute gap is 19.2 fish on both dates.",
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
  "question": "At weeks 0, 2 and 4 a census gives 20, 50 and 80. Do these values fix the week-one count?",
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
  "question": "At capacity 100 a line fits three counts exactly. At a fourth date it gives 35 instead of 33⅓. What is the new mean squared fractional error?",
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
  "question": "At a crossing the prescribed slope is 0.25 per year and the trial residual is −0.125 per year. Is the trial population decreasing?",
  "answer": "Adding the residual to the required rate gives +0.125 per year. The trial fraction rises at half the prescribed rate.",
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
  "question": "The trial fraction adds 0.032 sin(πt) to an exact solution. At integer year n, what are the changes in height and slope?",
  "answer": "The height change vanishes. The slope change is 0.032π cos(πn) per year, positive in even years and negative in odd years.",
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
  "question": "Which input to the logistic sigmoid gives a stock of 20 at capacity 100?",
  "answer": "The fraction is 1/5 and its odds are 1/4. The sigmoid input is the logarithm of these odds, −ln 4.",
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
  "question": "With s=t/2−1, when does tanh(as+b) cross zero during the four years?",
  "answer": "For a≠0 the crossing is at t=2(1−b/a). It lies in [0,4] if |b|≤|a|. For a=0 the unit is constant, identically zero only when b=0.",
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
  "question": "At year four take s=t/2−1 and g=0.5+0.7 tanh(2s). How far does the predicted fraction lie above capacity?",
  "answer": "The predicted fraction is about 1.1748. This exceeds one by about 0.1748, or roughly 105 fish at capacity 600.",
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
  "question": "How many free parameters does a three-unit tanh network with a linear output and a free output bias have?",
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
  "question": "With s=t/2−1, zero hidden biases and output bias 0.5, what do the fractions at years one and three sum to?",
  "answer": "The inputs have opposite signs. Each weighted tanh term cancels with its value at the other date. The two copies of the output bias sum to one.",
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
  "question": "At year two all activations vanish. With scales 1, 2, −1 and weights 0.3, −0.1, −0.2, what is the slope if s=t/2−1?",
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
  "question": "A centred difference is less accurate with a step of 10⁻¹² than with 10⁻⁴. How can that happen for a smooth curve?",
  "answer": "The two function values can agree to many digits. Dividing their small difference by twice the step magnifies the effect of rounding even as the truncation error falls.",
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
  "question": "At year two, which pair of value and time derivative reaches tanh when z=2s and s=t/2−1?",
  "answer": "Start with (2,1). Scaling the time gives (0,½). Multiplying both entries by two gives (0,1) at the input to tanh.",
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
  "question": "For the output term w tanh(s+b) with s=t/2−1, how does the sensitivity of the height to w differ from its sensitivity to b at s+b=0?",
  "answer": "The derivative with respect to w vanishes. The derivative with respect to b is w because tanh has unit slope at zero.",
  "keys": [
   "s27",
   "s28"
  ],
  "range": "29–30"
 },
 {
  "id": "N7.15",
  "group": 2,
  "title": "Scaled and physical time",
  "page": 31,
  "end": 32,
  "figure": 31,
  "tag": "Core",
  "exercise": 15,
  "question": "A fit gives Gₛ=2G(1−G) in scaled time s=t/2−1. What is the rate coefficient per year?",
  "answer": "Since ds/dt=½ per year, the coefficient in the annual equation is 2×½=1 per year.",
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
  "question": "The weekly model uses x=t/4 and p=σ(z(x)). What multiplies dz/dx in dp/dt?",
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
  "question": "At year two the hand network predicts 300 fish and the exact model about 426.74. Which stock enters the rate law in the network residual?",
  "answer": "Use the predicted 300. The required rate is 150 fish per year there. Subtract it from the network slope of 90 to get −60 fish per year.",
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
  "question": "Are the 20 training midpoints still disjoint from the checks if the four-year interval is divided into 60 equal parts for testing?",
  "answer": "No. Every third check starting with the second lands on a training date. The second check alone gives 1.5 × 4/60 = 0.1 years.",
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
  "question": "The hand network gives g(0)=0.215606, Jᵣ=0.00620349 and initial target 0.25. What share of the loss comes from the initial value?",
  "answer": "The squared initial difference contributes about 0.001183 to a total of 0.007386. Its share is roughly 16 per cent.",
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
  "question": "The unit-rate logistic curves g=1/(1+Ce⁻ᵗ) have zero equation residual. Which one gives 150 fish at capacity 600?",
  "answer": "At time zero the fraction is 1/(1+C). Setting this equal to ¼ gives C=3. The other curves fail the initial condition.",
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
  "question": "For g(t)=¼+t v(t), which value of v(0) makes the trial satisfy the unit-rate equation at zero?",
  "answer": "The product rule gives g′(0)=v(0). The equation requires (¼)(¾)=3/16 per year. The initial height alone leaves v(0) free.",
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
  "question": "At t=(j+½)/5 why does adding 0.02 sin²(10πt) to the exact fraction leave the equation residual zero?",
  "answer": "The angle 10πt is an odd multiple of π. Both the added fraction and its derivative 0.2π sin(20πt) vanish. The trial has the exact height and the exact slope.",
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
  "question": "Two exact solutions have fractions 0.2 and 0.3. Can their difference grow even though both residuals vanish?",
  "answer": "Their rates under the unit logistic law are 0.16 and 0.21 per year. The larger fraction is growing faster, so the gap increases by 0.05 per year at that instant.",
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
  "question": "Does a residual below 0.001 per year at 400 dates justify the 32.16-fish bound at year four?",
  "answer": "The bound requires |R| ≤ 0.001 throughout the four years, exact initial agreement and both fractions in [0,1]. A finite sample can miss a peak.",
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
  "question": "The residual vector has twenty equation rows and one initial row. How many remain after imposing the initial value through the output bias?",
  "answer": "Twenty equation rows remain. The initial discrepancy vanishes identically and its row can be removed. Nine parameters remain free.",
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
  "question": "A Jacobian has 21 rows and 10 columns for the penalty fit. Which dimensions change when the output bias enforces the first count?",
  "answer": "Removing the initial row leaves twenty equations. Computing the bias from the other coefficients leaves nine columns. The Jacobian is 20 by 9.",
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
  "question": "For g=0.5+0.5 tanh(t/2−1+b), take b=1 and gradient 0.25. What does a unit step do to b and the initial fraction?",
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
  "figure": 58,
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
  "question": "Why was seed 37 chosen for the constant-rate fit with a free output bias?",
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
  "question": "For u=1/(1+3 exp(−t)), what input gives the exact curve in the form ½ + ½ tanh(input)?",
  "answer": "The input is half the log odds, (t−ln 3)/2. With s=t/2−1 this becomes s+1−ln(3)/2.",
  "keys": [
   "s59",
   "s60"
  ],
  "range": "61–62"
 },
 {
  "id": "N7.31",
  "group": 4,
  "title": "Euler and network errors",
  "page": 63,
  "end": 65,
  "figure": 65,
  "tag": "Extension",
  "exercise": 31,
  "question": "How can an Euler polygon with a quarter-year step be compared with the network at year 0.1?",
  "answer": "Interpolate 40% of the way from the initial stock to the first Euler value. Test both predictions against the reference at year 0.1. This date belongs to the training grid. The reported maxima use the separate 400-date grid.",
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
  "title": "Two validation protocols",
  "page": 66,
  "end": 67,
  "figure": 67,
  "tag": "Extension",
  "exercise": 32,
  "question": "Lecture 12 gives 79.997560 at week four. The printed coefficients give 79.997573. Is the difference compatible with rounding?",
  "answer": "Yes. Changing just the second bias from −0.794959 to −0.7949594 preserves its printed value and gives 79.997541. The reported forecast lies between the two results. The archived weights give 79.99756028, which rounds to the reported forecast.",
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
  "question": "Can the population decline merely because the coefficient 1+0.4 cos(πt/2) is falling?",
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
  "question": "Why do r=1 and r=1+0.4 cos(πt/2) give the same stock at year two from the same initial stock?",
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
  "question": "All five seasonal runs stopped after 500 reported evaluations. On what basis was seed 59 selected?",
  "answer": "It had the smallest recorded training loss, about 2.82 × 10⁻⁸. All five reached the evaluation limit. A different budget could change their ranking.",
  "keys": [
   "s70",
   "s71"
  ],
  "range": "72–73"
 },
 {
  "id": "N7.36",
  "group": 5,
  "title": "Errors on reserved dates",
  "page": 74,
  "end": 75,
  "figure": 74,
  "tag": "Core",
  "exercise": 36,
  "question": "For seasonal seed 59, do the peak absolute stock error and peak absolute residual occur at the same reserved date?",
  "answer": "The stock error peaks at year 1.175. The largest absolute equation residual occurs at year 0.005. The stock error depends on the earlier residuals as well as the initial discrepancy.",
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
  "question": "The selected seasonal network gives about 599.22 fish in the limit. Why must the exact population tend to 600?",
  "answer": "The coefficient is at least 0.6 per year. Its integral grows without bound, so the odds tend to infinity and the exact fraction tends to one.",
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
  "question": "The year-one count is 282. The reference gives 285.22 and the hand network 207.06. What is prediction minus observation for each curve?",
  "answer": "The discrepancies are +3.22 and −74.94 fish. Neither enters the fifteen forward fits. To score a later count, divide the corresponding discrepancy by 600 before squaring.",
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
  "figure": 83,
  "tag": "Core",
  "exercise": 40,
  "question": "With capacity 600 and later counts 282, 432 and 518, how would you score a trial fraction g while reserving year two?",
  "answer": "Use J_D = [(g(1)−282/600)² + (g(3)−518/600)²]/2. Add λ_D J_D to the equation loss and initial penalty. After fitting compare 600g(2) with the reserved count.",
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
  "question": "At capacity 600, which integer years from 0 to 4 have excess slope after adding 0.032 sin(πt) to the fraction?",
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
  "question": "How large can the absolute weight be if 0.5+w tanh(2s) must stay in [0,1] for −1 ≤ s ≤ 1?",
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
  "question": "At year two the network has height 0.5 and slope 0.15 per year. Increase the weight of tanh(t/2−1) from 0.30 to 0.32. What are the new height and slope?",
  "answer": "The hidden value is zero and its slope is 0.5 per year. The height stays at 0.5. The slope increases by 0.02 × 0.5 to 0.16 per year.",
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
  "question": "Can (j+½)/5 ever equal (k+½)/100 for integer indices j and k?",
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
  "question": "For a constant fraction g, which of 0, 1 and ¼ gives the smallest value of [g(1−g)]²+(g−¼)²?",
  "answer": "The three losses are 16/256, 144/256 and 9/256. The smallest is 9/256 at g=¼, where the initial error vanishes.",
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
  "question": "At capacity 600, how many extra fish does 0.02 sin²(10πt) hide at year 0.05?",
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
  "question": "Twenty slopes each miss by 0.1 and the initial fraction by 0.02. With residuals divided by √20 and the initial row unscaled, what is half the sum of squares?",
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
  "question": "Add 0.000358 to 0.499642, then include the contribution 0.5 tanh(1−ln(3)/2). What fraction does the network predict at year two?",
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
  "question": "Starting from 150 fish at capacity 600, which census better distinguishes r=1 from r=1+0.4 cos(πt/2), year one or year two?",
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
  "question": "The annual equation term is 0.0144. If the time unit changes to months, what weight preserves its contribution?",
  "answer": "The monthly mean square is 0.0144/144=0.0001. Multiplying it by 144 restores the original balance with the initial term.",
  "keys": [
   "e38"
  ],
  "range": "99"
 }
];
