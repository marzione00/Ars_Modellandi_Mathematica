const topics = [
 {
  "id": "I8.01",
  "group": 1,
  "title": "The unknown quantity",
  "page": 3,
  "end": 4,
  "figure": 3,
  "tag": "Worked example",
  "exercise": 1,
  "question": "Which measurements can help estimate the rate in a lake with capacity 600 and initial stock 150?",
  "answer": "Every rate gives 150 fish at year zero. Each later count determines a rate under the exact law. Comparing those rates tests whether the three readings agree.",
  "keys": [
   "s01",
   "s02"
  ],
  "range": "3–4"
 },
 {
  "id": "I8.02",
  "group": 1,
  "title": "A weekly population",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "Worked example",
  "exercise": 2,
  "question": "Can the initial stock of 20 distinguish two weekly growth rates?",
  "answer": "Every candidate starts at 20. At week two a rate of ln 2 gives 50, while half that rate gives about 33.33.",
  "keys": [
   "s03",
   "s04"
  ],
  "range": "5–6"
 },
 {
  "id": "I8.03",
  "group": 1,
  "title": "Log odds",
  "page": 7,
  "end": 8,
  "figure": 8,
  "tag": "Core",
  "exercise": 3,
  "question": "Why do log odds grow linearly along an interior logistic trajectory?",
  "answer": "Write the occupied fraction as p. Differentiating ln p − ln(1−p) gives p′/[p(1−p)]. Substituting p′ = rp(1−p) gives r.",
  "keys": [
   "s05",
   "s06"
  ],
  "range": "7–8"
 },
 {
  "id": "I8.04",
  "group": 1,
  "title": "One reserved count",
  "page": 9,
  "end": 10,
  "figure": 9,
  "tag": "Worked example",
  "exercise": 4,
  "question": "If a population grows from 20 to 50 in two weeks at capacity 100, what does the model predict at week four?",
  "answer": "The odds quadruple every two weeks. At week four the odds are four and the predicted stock is 80.",
  "keys": [
   "s07",
   "s08"
  ],
  "range": "9–10"
 },
 {
  "id": "I8.05",
  "group": 1,
  "title": "Two arbitrary dates",
  "page": 11,
  "end": 12,
  "figure": 12,
  "tag": "Worked example",
  "exercise": 5,
  "question": "How do two interior counts five weeks apart determine the weekly rate at a known capacity?",
  "answer": "Convert each count to log odds. Subtract the earlier value from the later one and divide by five.",
  "keys": [
   "s09",
   "s10"
  ],
  "range": "11–12"
 },
 {
  "id": "I8.06",
  "group": 1,
  "title": "Structural identifiability",
  "page": 13,
  "end": 14,
  "figure": 14,
  "tag": "Core",
  "exercise": 6,
  "question": "Which initial populations give the same trajectory for every rate?",
  "answer": "An empty habitat stays empty. A population at capacity stays there. The factor N(1−N/K) vanishes in both cases.",
  "keys": [
   "s11",
   "s12"
  ],
  "range": "13–14"
 },
 {
  "id": "I8.07",
  "group": 1,
  "title": "A changed count",
  "page": 15,
  "end": 16,
  "figure": 16,
  "tag": "Worked example",
  "exercise": 7,
  "question": "What happens to the weekly forecast when the second count falls to 48?",
  "answer": "The estimated rate drops to about 0.653126 per week. The week-four forecast falls to 77.32 individuals.",
  "keys": [
   "s13",
   "s14"
  ],
  "range": "15–16"
 },
 {
  "id": "I8.08",
  "group": 1,
  "title": "Local sensitivity",
  "page": 17,
  "end": 18,
  "figure": 17,
  "tag": "Extension",
  "exercise": 8,
  "question": "Where do count errors have the least effect on log odds for fixed capacity?",
  "answer": "The derivative K divided by N(K−N) is smallest at half capacity. It grows near either boundary.",
  "keys": [
   "s15",
   "s16"
  ],
  "range": "17–18"
 },
 {
  "id": "I8.09",
  "group": 2,
  "title": "The annual record",
  "page": 19,
  "end": 20,
  "figure": 19,
  "tag": "Worked example",
  "exercise": 9,
  "question": "Which odds are common to the three annual calculations?",
  "answer": "The initial stock of 150 leaves 450 available places. All three comparisons use initial odds of one third.",
  "keys": [
   "s17",
   "s18"
  ],
  "range": "19–20"
 },
 {
  "id": "I8.10",
  "group": 2,
  "title": "Years one and two",
  "page": 21,
  "end": 22,
  "figure": 22,
  "tag": "Worked example",
  "exercise": 10,
  "question": "Which of the first two counts suggests a higher annual rate?",
  "answer": "The count of 432 at year two suggests 1.021537 per year. The first count suggests 0.978468.",
  "keys": [
   "s19",
   "s20"
  ],
  "range": "21–22"
 },
 {
  "id": "I8.11",
  "group": 2,
  "title": "Three slope estimates",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Worked example",
  "exercise": 11,
  "question": "Do all three dates agree with one exact constant coefficient?",
  "answer": "The estimates from years one and three are close. The middle date gives a distinctly larger slope. No single line through the fixed intercept contains the three points.",
  "keys": [
   "s21",
   "s22"
  ],
  "range": "23–24"
 },
 {
  "id": "I8.12",
  "group": 2,
  "title": "The middle observation",
  "page": 25,
  "end": 26,
  "figure": 25,
  "tag": "Worked example",
  "exercise": 12,
  "question": "Why do the two log-odds fits using years one and three predict different stocks at year two?",
  "answer": "The line through the two readings gives 421.79 fish and implies 149.64 at year zero. Fixing the initial stock at 150 and fitting the slope by least squares gives 421.87 fish.",
  "keys": [
   "s23",
   "s24"
  ],
  "range": "25–26"
 },
 {
  "id": "I8.13",
  "group": 2,
  "title": "One fitted line",
  "page": 27,
  "end": 28,
  "figure": 27,
  "tag": "Core",
  "exercise": 13,
  "question": "How do the three counts determine a common slope when the initial stock is 150?",
  "answer": "Let zᵢ be the change in log odds since year zero. The least-squares slope is (z₁ + 2z₂ + 3z₃)/14, or 0.992159 per year.",
  "keys": [
   "s25",
   "s26"
  ],
  "range": "27–28"
 },
 {
  "id": "I8.14",
  "group": 2,
  "title": "Weights in the line",
  "page": 29,
  "end": 30,
  "figure": 30,
  "tag": "Worked example",
  "exercise": 14,
  "question": "Why does the third one-count rate carry nine times the weight of the first?",
  "answer": "A given slope error creates three times the log-odds error after three years. Squaring introduces a factor of nine.",
  "keys": [
   "s27",
   "s28"
  ],
  "range": "29–30"
 },
 {
  "id": "I8.15",
  "group": 2,
  "title": "One extra fish",
  "page": 31,
  "end": 32,
  "figure": 31,
  "tag": "Worked example",
  "exercise": 15,
  "question": "How does one extra fish at year two affect the estimate from years zero and two?",
  "answer": "At 432 fish the derivative is 600/(2 × 432 × 168), about 0.00413 per year per fish. Compare the estimates at 431 and 433.",
  "keys": [
   "s29",
   "s30"
  ],
  "range": "31–32"
 },
 {
  "id": "I8.16",
  "group": 2,
  "title": "Measurement precision",
  "page": 33,
  "end": 34,
  "figure": 33,
  "tag": "Extension",
  "exercise": 16,
  "question": "What happens if the assumed standard deviation is four times larger?",
  "answer": "The same squared error divided by the variance then contributes one sixteenth of the former cost.",
  "keys": [
   "s31",
   "s32"
  ],
  "range": "33–34"
 },
 {
  "id": "I8.17",
  "group": 3,
  "title": "The forward fit",
  "page": 35,
  "end": 36,
  "figure": 36,
  "tag": "Core",
  "exercise": 17,
  "question": "Which readings after time zero enter the forward network fit?",
  "answer": "None. The rate is given, and the twenty other tests compare the network derivative with the prescribed growth law.",
  "keys": [
   "s33",
   "s34"
  ],
  "range": "35–36"
 },
 {
  "id": "I8.18",
  "group": 3,
  "title": "A trainable rate",
  "page": 37,
  "end": 38,
  "figure": 37,
  "tag": "Core",
  "exercise": 18,
  "question": "Where does the unknown rate enter the joint objective?",
  "answer": "It multiplies g(1−g) in the slope residual g′ − rg(1−g). The ten other coefficients determine the predicted fraction g and its derivative.",
  "keys": [
   "s35",
   "s36"
  ],
  "range": "37–38"
 },
 {
  "id": "I8.19",
  "group": 3,
  "title": "The joint loss",
  "page": 39,
  "end": 40,
  "figure": 40,
  "tag": "Core",
  "exercise": 19,
  "question": "How many discrepancies enter the joint fit and what does each group measure?",
  "answer": "Twenty compare slopes with the growth law. One compares the initial fraction with 0.25. Three compare fitted fractions with census counts divided by 600.",
  "keys": [
   "s37",
   "s38"
  ],
  "range": "39–40"
 },
 {
  "id": "I8.20",
  "group": 3,
  "title": "Twenty-four entries",
  "page": 41,
  "end": 42,
  "figure": 41,
  "tag": "Worked example",
  "exercise": 20,
  "question": "Why are the three fractional data errors divided by the square root of three?",
  "answer": "Squaring and summing those entries then gives their mean square. This preserves the intended relative scale of the data term.",
  "keys": [
   "s39",
   "s40"
  ],
  "range": "41–42"
 },
 {
  "id": "I8.21",
  "group": 3,
  "title": "A fixed curve",
  "page": 43,
  "end": 44,
  "figure": 44,
  "tag": "Extension",
  "exercise": 21,
  "question": "For a fixed curve, when does the sum of squared slope errors determine a unique rate?",
  "answer": "Let b collect the sampled growth factors and v the slopes. If b·b is positive, the minimiser is (b·v)/(b·b), clipped to the allowed interval. If b vanishes, every allowed rate has the same cost.",
  "keys": [
   "s41",
   "s42"
  ],
  "range": "43–44"
 },
 {
  "id": "I8.22",
  "group": 3,
  "title": "Two local rates",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Worked example",
  "exercise": 22,
  "question": "Why does the projection give more weight to the second of the two slopes?",
  "answer": "The growth factors are 0.16 and 0.25. Squaring gives weights proportional to 0.0256 and 0.0625. The second local rate therefore has about 2.44 times the weight of the first.",
  "keys": [
   "s43",
   "s44"
  ],
  "range": "45–46"
 },
 {
  "id": "I8.23",
  "group": 3,
  "title": "Positive coefficients",
  "page": 47,
  "end": 48,
  "figure": 48,
  "tag": "Core",
  "exercise": 23,
  "question": "How do the two experiments restrict the growth rate?",
  "answer": "The weekly fit sets r = exp(ρ) with ρ between −6 and 6. The annual fit bounds r directly between 0.1 and 2 per year.",
  "keys": [
   "s45",
   "s46"
  ],
  "range": "47–48"
 },
 {
  "id": "I8.24",
  "group": 3,
  "title": "The selected run",
  "page": 49,
  "end": 50,
  "figure": 50,
  "tag": "Worked example",
  "exercise": 24,
  "question": "Which of the five joint fits has the lowest training loss?",
  "answer": "Seed 23 gives a rate of 1.00094909 per year. Projecting the slopes of that fitted curve onto its growth factors reproduces the rate to eight decimal places.",
  "keys": [
   "s47",
   "s48"
  ],
  "range": "49–50"
 },
 {
  "id": "I8.25",
  "group": 4,
  "title": "The generating law",
  "page": 51,
  "end": 52,
  "figure": 51,
  "tag": "Worked example",
  "exercise": 25,
  "question": "How large is the rate error against the synthetic reference?",
  "answer": "The generating rate is one per year. The joint estimate is higher by about 0.000949 per year, a relative error of about 0.095 per cent.",
  "keys": [
   "s49",
   "s50"
  ],
  "range": "51–52"
 },
 {
  "id": "I8.26",
  "group": 4,
  "title": "The training record",
  "page": 53,
  "end": 54,
  "figure": 54,
  "tag": "Worked example",
  "exercise": 26,
  "question": "How well does the joint network reproduce the three counts?",
  "answer": "The predicted stocks differ by about +2.37, −3.90 and +2.98 fish. The root mean square discrepancy is about 3.15 fish.",
  "keys": [
   "s51",
   "s52"
  ],
  "range": "53–54"
 },
 {
  "id": "I8.27",
  "group": 4,
  "title": "Reserved dates",
  "page": 55,
  "end": 56,
  "figure": 55,
  "tag": "Core",
  "exercise": 27,
  "question": "At which reserved date is the absolute stock error largest?",
  "answer": "At year 1.985 it reaches 1.35928 fish. This maximum refers to the 400 sampled dates. The largest error over the continuous interval could be larger.",
  "keys": [
   "s53",
   "s54"
  ],
  "range": "55–56"
 },
 {
  "id": "I8.28",
  "group": 4,
  "title": "A slope check",
  "page": 57,
  "end": 58,
  "figure": 57,
  "tag": "Extension",
  "exercise": 28,
  "question": "Where does the fitted curve depart most from the prescribed slope on the check grid?",
  "answer": "At year 2.555 the absolute value of g′ − rg(1−g) reaches 0.005914 per year. The RMS over all 400 dates is 0.003088 per year.",
  "keys": [
   "s55",
   "s56"
  ],
  "range": "57–58"
 },
 {
  "id": "I8.29",
  "group": 4,
  "title": "Splitting the error",
  "page": 59,
  "end": 60,
  "figure": 60,
  "tag": "Worked example",
  "exercise": 29,
  "question": "Why evaluate the exact solution at the fitted rate as well as at the generating rate?",
  "answer": "Subtract the exact stock at the fitted rate from the network prediction. Then add the difference between the two exact stocks at that date. These two signed terms give the total stock error.",
  "keys": [
   "s57",
   "s58"
  ],
  "range": "59–60"
 },
 {
  "id": "I8.30",
  "group": 4,
  "title": "Beyond the last count",
  "page": 61,
  "end": 62,
  "figure": 61,
  "tag": "Extension",
  "exercise": 30,
  "question": "How does a prediction at year 3.5 differ from one at year six in the full fit?",
  "answer": "Both dates follow the last count. Year 3.5 lies within the interval used for slope tests. Year six requires extrapolation beyond that interval.",
  "keys": [
   "s59",
   "s60"
  ],
  "range": "61–62"
 },
 {
  "id": "I8.31",
  "group": 4,
  "title": "Omitting a census",
  "page": 63,
  "end": 65,
  "figure": 65,
  "tag": "Worked example",
  "exercise": 31,
  "question": "Which omission gives the largest absolute prediction error against the omitted count?",
  "answer": "With year two withheld, the network interpolates 421.75 fish between years one and three. The count was 432, so the signed error is about −10.25 fish.",
  "keys": [
   "s61",
   "s62",
   "s63"
  ],
  "range": "63–65"
 },
 {
  "id": "I8.32",
  "group": 4,
  "title": "Sources of variation",
  "page": 66,
  "end": 67,
  "figure": 67,
  "tag": "Extension",
  "exercise": 32,
  "question": "What do the five starting networks tell us about the fitted rate?",
  "answer": "Their range measures the variation across five starts with the same observations. To construct a confidence interval we would also need a model for the observations.",
  "keys": [
   "s64",
   "s65"
  ],
  "range": "66–67"
 },
 {
  "id": "I8.33",
  "group": 5,
  "title": "Two weekly habitats",
  "page": 68,
  "end": 69,
  "figure": 69,
  "tag": "Worked example",
  "exercise": 33,
  "question": "Which observation separates the two weekly capacities?",
  "answer": "The two models agree at weeks zero and two. Week four gives 71.43 at capacity 80 and 80 at capacity 100.",
  "keys": [
   "s66",
   "s67"
  ],
  "range": "68–69"
 },
 {
  "id": "I8.34",
  "group": 5,
  "title": "A family of rates",
  "page": 70,
  "end": 71,
  "figure": 70,
  "tag": "Extension",
  "exercise": 34,
  "question": "Why does the inferred rate fall as the annual capacity increases?",
  "answer": "At a given stock a larger capacity increases the available fraction 1−N/K. A smaller rate can then carry the population from 150 to 432 in the same two years.",
  "keys": [
   "s68",
   "s69"
  ],
  "range": "70–71"
 },
 {
  "id": "I8.35",
  "group": 5,
  "title": "Three annual capacities",
  "page": 72,
  "end": 73,
  "figure": 73,
  "tag": "Worked example",
  "exercise": 35,
  "question": "Which proposed habitat gives the closest prediction to the count of 518?",
  "answer": "Of the three candidates 500, 600 and 900, the middle capacity gives the closest prediction at about 526.31 fish.",
  "keys": [
   "s70",
   "s71"
  ],
  "range": "72–73"
 },
 {
  "id": "I8.36",
  "group": 5,
  "title": "The Essex series",
  "page": 74,
  "end": 75,
  "figure": 74,
  "tag": "History",
  "exercise": 36,
  "question": "Which column in the historical table supplies the observations?",
  "answer": "Use the registers. The other column contains the results of a population formula. Treating those values as measurements would mix the model with its evidence.",
  "keys": [
   "s72",
   "s73"
  ],
  "range": "74–75"
 },
 {
  "id": "I8.37",
  "group": 5,
  "title": "A sign test",
  "page": 76,
  "end": 77,
  "figure": 77,
  "tag": "History",
  "exercise": 37,
  "question": "Why check the reciprocal limit after computing the geometric ratio?",
  "answer": "The ratio can lie between zero and one while the implied reciprocal capacity is negative. The 1811, 1816 and 1821 counts illustrate that failure.",
  "keys": [
   "s74",
   "s75"
  ],
  "range": "76–77"
 },
 {
  "id": "I8.38",
  "group": 5,
  "title": "A wider interval",
  "page": 78,
  "end": 79,
  "figure": 78,
  "tag": "History",
  "exercise": 38,
  "question": "Why does the second Essex fit give a different conclusion?",
  "answer": "The 1811, 1821 and 1831 triple has decreasing growth multipliers. Its reciprocal limit gives a positive capacity near 370,384.",
  "keys": [
   "s76",
   "s77"
  ],
  "range": "78–79"
 },
 {
  "id": "I8.39",
  "group": 5,
  "title": "Unused register dates",
  "page": 80,
  "end": 81,
  "figure": 81,
  "tag": "History",
  "exercise": 39,
  "question": "Can the 1831 count test a forecast from the ten-year fit?",
  "answer": "The counts for 1811, 1821 and 1831 determine the fitted curve. All 18 unused dates test interpolation. A forecast test would require a later observation.",
  "keys": [
   "s78",
   "s79"
  ],
  "range": "80–81"
 },
 {
  "id": "I8.40",
  "group": 5,
  "title": "The next measurement",
  "page": 82,
  "end": 83,
  "figure": 82,
  "tag": "Extension",
  "exercise": 40,
  "question": "Would another census and a habitat survey answer the same question?",
  "answer": "A habitat survey constrains capacity. A new census can test a trajectory. Repeated counts at one date can help quantify observation scatter.",
  "keys": [
   "s80",
   "s81"
  ],
  "range": "82–83"
 },
 {
  "id": "E8.03",
  "group": 6,
  "title": "The log-odds derivative",
  "page": 84,
  "end": 84,
  "figure": 84,
  "tag": "Problem class",
  "exercise": 3,
  "question": "How does differentiating ln p − ln(1−p) recover the growth rate?",
  "answer": "The two terms are p′/p and p′/(1−p). For 0 < p < 1 they sum to p′/[p(1−p)], which equals r under the logistic law.",
  "keys": [
   "e3"
  ],
  "range": "84"
 },
 {
  "id": "E8.05",
  "group": 6,
  "title": "Two later readings",
  "page": 85,
  "end": 85,
  "figure": 85,
  "tag": "Problem class",
  "exercise": 5,
  "question": "Counts of 50 and 80 occur at weeks two and four. What was the starting stock at capacity 100?",
  "answer": "The odds quadruple every two weeks. At week zero the odds were one quarter and the stock was 20.",
  "keys": [
   "e5"
  ],
  "range": "85"
 },
 {
  "id": "E8.07",
  "group": 6,
  "title": "A revised week-two count",
  "page": 86,
  "end": 86,
  "figure": 86,
  "tag": "Problem class",
  "exercise": 7,
  "question": "At capacity 100 a population starts at 20 and reaches 48 at week two. What stock does the model predict at week four?",
  "answer": "The odds multiply by 48/13 in two weeks, giving a rate of ½ ln(48/13) per week. The week-four forecast is about 77.32 individuals.",
  "keys": [
   "e7"
  ],
  "range": "86"
 },
 {
  "id": "E8.08",
  "group": 6,
  "title": "The effect of one individual",
  "page": 87,
  "end": 87,
  "figure": 87,
  "tag": "Problem class",
  "exercise": 8,
  "question": "At capacity 100, which of the counts 5, 50 and 95 gives the smallest local sensitivity of log odds to the count?",
  "answer": "At 50 the derivative is 0.04 per individual. It is about 0.2105 at each of the other counts.",
  "keys": [
   "e8"
  ],
  "range": "87"
 },
 {
  "id": "E8.11",
  "group": 6,
  "title": "Three slopes through one point",
  "page": 88,
  "end": 88,
  "figure": 88,
  "tag": "Problem class",
  "exercise": 11,
  "question": "Could rounding explain the gap between the first and third one-count rates?",
  "answer": "At six decimals the maximum combined rounding effect is 0.000001. The displayed gap is 0.002155.",
  "keys": [
   "e11"
  ],
  "range": "88"
 },
 {
  "id": "E8.12",
  "group": 6,
  "title": "A missing middle count",
  "page": 89,
  "end": 89,
  "figure": 89,
  "tag": "Problem class",
  "exercise": 12,
  "question": "At capacity 600, what year-two stock follows from a line through the log odds for 282 fish at year one and 518 at year three?",
  "answer": "The geometric mean of the outer odds is about 2.36684. Multiplying the corresponding fraction by 600 gives 421.79 fish.",
  "keys": [
   "e12"
  ],
  "range": "89"
 },
 {
  "id": "E8.16",
  "group": 6,
  "title": "Weighting by variance",
  "page": 90,
  "end": 90,
  "figure": 90,
  "tag": "Problem class",
  "exercise": 16,
  "question": "How do standard deviations of 0.01 and 0.04 weight the same discrepancy of 0.02?",
  "answer": "The two squared standardised discrepancies are 4 and 0.25. Their ratio is sixteen.",
  "keys": [
   "e16"
  ],
  "range": "90"
 },
 {
  "id": "E8.18",
  "group": 6,
  "title": "A clock error",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Problem class",
  "exercise": 18,
  "question": "At half capacity the derivative with respect to s = t/2 − 1 is 0.4. What growth rate matches this slope?",
  "answer": "The fractional slope per year is 0.4/2 = 0.2. Dividing by 0.25 gives 0.8 per year. Omitting the factor ½ doubles the inferred rate.",
  "keys": [
   "e18"
  ],
  "range": "91"
 },
 {
  "id": "E8.20",
  "group": 6,
  "title": "One altered reading",
  "page": 92,
  "end": 92,
  "figure": 92,
  "tag": "Problem class",
  "exercise": 20,
  "question": "A trial at capacity 600 predicts 426 fish against 432 at year two and matches the other two counts. What is the data term?",
  "answer": "The fractional discrepancy is −0.01 and the corresponding entry is −0.01/√3. Squaring gives a data term of about 0.00003333.",
  "keys": [
   "e20"
  ],
  "range": "92"
 },
 {
  "id": "E8.22",
  "group": 6,
  "title": "Two slope readings",
  "page": 93,
  "end": 93,
  "figure": 93,
  "tag": "Problem class",
  "exercise": 22,
  "question": "What rate best fits growth factors 0.16 and 0.25 with fractional slopes 0.12 and 0.25 per year?",
  "answer": "The ratio 0.0817/0.0881 gives about 0.92736 per year. The arithmetic mean of the local rates is 0.875 per year. The larger growth factor carries more weight in the projection.",
  "keys": [
   "e22"
  ],
  "range": "93"
 },
 {
  "id": "E8.25",
  "group": 6,
  "title": "Two differences at year two",
  "page": 94,
  "end": 94,
  "figure": 94,
  "tag": "Problem class",
  "exercise": 25,
  "question": "At year two the observation is 432, the reference is 426.740757 and the prediction is 428.098980 fish. What are the two signed discrepancies?",
  "answer": "Observation minus reference is +5.259243 fish. Prediction minus observation is −3.901020 fish. The sum is the prediction error against the reference.",
  "keys": [
   "e25"
  ],
  "range": "94"
 },
 {
  "id": "E8.28",
  "group": 6,
  "title": "Units of a residual",
  "page": 95,
  "end": 95,
  "figure": 95,
  "tag": "Problem class",
  "exercise": 28,
  "question": "At capacity 600, what does an RMS fractional residual of 0.0030878655 per year correspond to in fish per year?",
  "answer": "Multiplication by 600 gives about 1.85272 fish per year. The RMS stock error has units of fish, so the two quantities measure different discrepancies.",
  "keys": [
   "e28"
  ],
  "range": "95"
 },
 {
  "id": "E8.29",
  "group": 6,
  "title": "Two sources of error",
  "page": 96,
  "end": 96,
  "figure": 96,
  "tag": "Problem class",
  "exercise": 29,
  "question": "How do the printed year-two stocks 428.098980, 426.974572 and 426.740757 split the error?",
  "answer": "The curve contributes +1.124408 fish and the rate contributes +0.233815, a total of +1.358223 fish. Subtraction before rounding gives +1.358224 to six decimal places.",
  "keys": [
   "e29"
  ],
  "range": "96"
 },
 {
  "id": "E8.31",
  "group": 6,
  "title": "A withheld observation",
  "page": 97,
  "end": 97,
  "figure": 97,
  "tag": "Problem class",
  "exercise": 31,
  "question": "With year two withheld the network predicts 421.750310 fish. How does this compare with 432 recorded and 426.740757 on the generating curve?",
  "answer": "The interpolated stock lies 10.249690 fish below the count and 4.990447 below the reference. Only the first comparison uses the withheld observation.",
  "keys": [
   "e31"
  ],
  "range": "97"
 },
 {
  "id": "E8.34",
  "group": 6,
  "title": "An unknown habitat",
  "page": 98,
  "end": 98,
  "figure": 98,
  "tag": "Problem class",
  "exercise": 34,
  "question": "Can capacities 500 and 900 both explain 432 after two years from 150?",
  "answer": "Yes. Their respective coefficients are approximately 1.348108 and 0.764698 per year.",
  "keys": [
   "e34"
  ],
  "range": "98"
 },
 {
  "id": "E8.38",
  "group": 6,
  "title": "A second sign test",
  "page": 99,
  "end": 99,
  "figure": 99,
  "tag": "Problem class",
  "exercise": 38,
  "question": "For the Essex counts 252473, 270270 and 289424, do the five-year multipliers decrease?",
  "answer": "They increase from about 1.07049 to 1.07087. Under positive logistic growth below a finite capacity the relative growth rate falls as stock rises, so the multipliers must decrease.",
  "keys": [
   "e38"
  ],
  "range": "99"
 }
];
