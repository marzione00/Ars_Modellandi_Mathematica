const topics = [
 {
  "id": "M6.49",
  "group": 1,
  "title": "The spring at release",
  "page": 3,
  "end": 4,
  "figure": 4,
  "tag": "Worked example",
  "exercise": 21,
  "question": "For x″ + 4x = cos(2t) and x(0) = 1, how does changing the initial velocity from 0 to −1 change the motion?",
  "answer": "The free sine has coefficient −1/2. The forced term is unchanged. With initial position 1 the full response is cos 2t − sin(2t)/2 + t sin(2t)/4.",
  "keys": [
   "release",
   "direct"
  ],
  "range": "3–4"
 },
 {
  "id": "M6.50",
  "group": 1,
  "title": "Laplace and the geometric sum",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "History",
  "exercise": 14,
  "question": "Why does the infinite weighted sum need the factor h?",
  "answer": "The weights give heights. Multiplication by the time interval h turns them into areas. The sum is h/(1 − exp(−sh)) and tends to 1/s for s positive.",
  "keys": [
   "history",
   "mesh"
  ],
  "range": "5–6"
 },
 {
  "id": "M6.02",
  "group": 1,
  "title": "Weighting a time record",
  "page": 7,
  "end": 8,
  "figure": 8,
  "tag": "Core",
  "exercise": 14,
  "question": "If time is in years and s = 0.5 per year, how much weight does a reading at year four receive relative to one at year two?",
  "answer": "The ratio is exp(−0.5 × (4 − 2)) = exp(−1), about 0.368. The weight depends on the time difference.",
  "keys": [
   "605",
   "606"
  ],
  "range": "7–8"
 },
 {
  "id": "M6.03",
  "group": 1,
  "title": "Convergence and growth",
  "page": 9,
  "end": 10,
  "figure": 10,
  "tag": "Core",
  "exercise": 15,
  "question": "For f(t) = exp(2t), why does substituting s = 1 into 1/(s − 2) give an impossible answer for the integral?",
  "answer": "The integrand becomes exp(t), so the integral diverges. The value −1 comes from evaluating the rational expression outside its region of convergence.",
  "keys": [
   "607",
   "608"
  ],
  "range": "9–10"
 },
 {
  "id": "M6.51",
  "group": 1,
  "title": "Boundary and truncation error",
  "page": 11,
  "end": 12,
  "figure": 12,
  "tag": "Core",
  "exercise": 15,
  "question": "How much longer a record is needed when s moves from 3 to 2.1 for the signal exp(2t)?",
  "answer": "The required time for a given relative tail is proportional to 1/(s − 2). The time increases by a factor of ten.",
  "keys": [
   "border",
   "tail"
  ],
  "range": "11–12"
 },
 {
  "id": "M6.04",
  "group": 1,
  "title": "Linearity and inversion",
  "page": 13,
  "end": 14,
  "figure": 14,
  "tag": "Core",
  "exercise": 14,
  "question": "Do two inputs that differ only at the instant t = 2 necessarily have different transforms?",
  "answer": "No. Changing one value leaves every defining integral unchanged. At a switch the model must specify the value by a separate convention.",
  "keys": [
   "609",
   "610"
  ],
  "range": "13–14"
 },
 {
  "id": "M6.05",
  "group": 1,
  "title": "Powers and the gamma integral",
  "page": 15,
  "end": 16,
  "figure": 16,
  "tag": "Core",
  "exercise": 14,
  "question": "For real s greater than zero, what is the transform of 3t² − 2t?",
  "answer": "The power formula gives 3 × 2/s³ − 2/s². At s = 1 the weighted integral is 4.",
  "keys": [
   "611",
   "612"
  ],
  "range": "15–16"
 },
 {
  "id": "M6.06",
  "group": 1,
  "title": "Sine and cosine",
  "page": 17,
  "end": 18,
  "figure": 18,
  "tag": "Core",
  "exercise": 19,
  "question": "What is the inverse of 5/(s² + 9) for a causal signal?",
  "answer": "The sine with frequency 3 has numerator 3. Multiplying it by 5/3 gives the desired inverse, (5/3) sin(3t).",
  "keys": [
   "613",
   "614"
  ],
  "range": "17–18"
 },
 {
  "id": "M6.07",
  "group": 1,
  "title": "Exponential weighting",
  "page": 19,
  "end": 20,
  "figure": 20,
  "tag": "Core",
  "exercise": 19,
  "question": "Which way does the pole of 1/(s + 1) move when the time signal is multiplied by exp(−3t)?",
  "answer": "Replace s by s + 3. The pole moves from −1 to −4 because the time signal decays four times as fast as exp(−t).",
  "keys": [
   "615",
   "616"
  ],
  "range": "19–20"
 },
 {
  "id": "M6.14",
  "group": 1,
  "title": "Initial conditions",
  "page": 21,
  "end": 22,
  "figure": 22,
  "tag": "Core",
  "exercise": 16,
  "question": "For x(0) = 2 and x′(0) = −1, what is the transform of x″?",
  "answer": "Applying the derivative rule twice gives s²X(s) − 2s + 1. The final plus sign comes from subtracting the negative initial velocity.",
  "keys": [
   "629",
   "630"
  ],
  "range": "21–22"
 },
 {
  "id": "M6.15",
  "group": 1,
  "title": "Two differentiation rules",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Core",
  "exercise": 13,
  "question": "Why does the transform of t sin(2t) have a squared denominator?",
  "answer": "Multiplication by t gives minus the s derivative. Differentiating 2/(s² + 4) and changing the sign gives 4s/(s² + 4)².",
  "keys": [
   "631",
   "632"
  ],
  "range": "23–24"
 },
 {
  "id": "M6.52",
  "group": 1,
  "title": "Checking the initial signs",
  "page": 25,
  "end": 26,
  "figure": 26,
  "tag": "Core",
  "exercise": 16,
  "question": "For x(0) = 1 and x′(0) = −1, what should s²[X(s) − 1/s] approach as real s grows?",
  "answer": "For this smooth solution of exponential order, X(s) = 1/s − 1/s² + O(1/s³). The limit is −1. A plus sign would give the wrong initial velocity.",
  "keys": [
   "ledger",
   "large"
  ],
  "range": "25–26"
 },
 {
  "id": "M6.08",
  "group": 2,
  "title": "Two simple poles",
  "page": 27,
  "end": 28,
  "figure": 27,
  "tag": "Worked example",
  "exercise": 17,
  "question": "How can a nonzero transform with two simple poles have an inverse that starts at zero?",
  "answer": "The two exponential coefficients can sum to zero. For 5/((s + 1)(s + 2)) the coefficients are 5 and −5.",
  "keys": [
   "617",
   "618"
  ],
  "range": "27–28"
 },
 {
  "id": "M6.09",
  "group": 2,
  "title": "A pole at the origin",
  "page": 29,
  "end": 30,
  "figure": 30,
  "tag": "Worked example",
  "exercise": 4,
  "question": "The inverse of (3s + 7)/(s(s + 1)) tends to 7. What value does it take at zero?",
  "answer": "Its inverse is 7 − 4 exp(−t), so the initial value is 3. The transient contributes −4 at zero and disappears in the long run.",
  "keys": [
   "619",
   "620"
  ],
  "range": "29–30"
 },
 {
  "id": "M6.10",
  "group": 2,
  "title": "Repeated factors and division",
  "page": 31,
  "end": 32,
  "figure": 32,
  "tag": "Core",
  "exercise": 18,
  "question": "Can (s² + 3s + 5)/(s + 1) be the transform of an ordinary piecewise continuous function of exponential order?",
  "answer": "No. Division gives s + 2 + 3/(s + 1). The polynomial grows as s increases, whereas an ordinary transform under these assumptions tends to zero.",
  "keys": [
   "621",
   "622"
  ],
  "range": "31–32"
 },
 {
  "id": "M6.11",
  "group": 2,
  "title": "Quadratic factors",
  "page": 33,
  "end": 34,
  "figure": 33,
  "tag": "Worked example",
  "exercise": 19,
  "question": "Why begin with a linear numerator over s² + 1 if the coefficient of s eventually vanishes?",
  "answer": "A real quadratic allows both a sine and a cosine term. Matching coefficients decides whether either contribution vanishes.",
  "keys": [
   "623",
   "624"
  ],
  "range": "33–34"
 },
 {
  "id": "M6.53",
  "group": 2,
  "title": "Completing a square",
  "page": 35,
  "end": 36,
  "figure": 36,
  "tag": "Core",
  "exercise": 19,
  "question": "Which part of 2s + 7 supplies the sine in the inverse with denominator s² + 4s + 13?",
  "answer": "Write the numerator as 2(s + 2) + 3. The second term supplies one copy of exp(−2t) sin(3t).",
  "keys": [
   "square",
   "quadratic"
  ],
  "range": "35–36"
 },
 {
  "id": "M6.12",
  "group": 2,
  "title": "A constant or a ramp",
  "page": 37,
  "end": 38,
  "figure": 38,
  "tag": "Worked example",
  "exercise": 9,
  "question": "What change in the denominator introduces a ramp into the inverse of a rational function?",
  "answer": "A genuine double pole at zero contributes a nonzero multiple of 1/s². Its inverse is a multiple of t.",
  "keys": [
   "625",
   "626"
  ],
  "range": "37–38"
 },
 {
  "id": "M6.13",
  "group": 2,
  "title": "Coefficients at a double pole",
  "page": 39,
  "end": 40,
  "figure": 40,
  "tag": "Worked example",
  "exercise": 18,
  "question": "Let F(s) have a double pole at −1 and set R(s) = (s + 1)²F(s). What do R(−1) and R′(−1) recover?",
  "answer": "R(−1) is the coefficient of the double term. Its derivative at −1 gives the coefficient of the simple term at that pole.",
  "keys": [
   "627",
   "628"
  ],
  "range": "39–40"
 },
 {
  "id": "M6.16",
  "group": 2,
  "title": "A first initial value problem",
  "page": 41,
  "end": 42,
  "figure": 42,
  "tag": "Worked example",
  "exercise": 4,
  "question": "For x′ + 2x = 4, suppose the initial value changes from 1 to 3. Which part of the solution changes?",
  "answer": "The equilibrium stays at 2. The transient changes from −exp(−2t) to +exp(−2t), so the solution approaches from above.",
  "keys": [
   "633",
   "634"
  ],
  "range": "41–42"
 },
 {
  "id": "M6.17",
  "group": 2,
  "title": "A growing mode",
  "page": 43,
  "end": 44,
  "figure": 44,
  "tag": "Worked example",
  "exercise": 1,
  "question": "If x″ − x′ − 6x = 0 starts from (2, −1), how long does the initial decline last?",
  "answer": "The solution is (3 exp(3t) + 7 exp(−2t))/5. Its slope changes sign when 9 exp(5t) = 14, at t = ln(14/9)/5.",
  "keys": [
   "635",
   "636"
  ],
  "range": "43–44"
 },
 {
  "id": "M6.54",
  "group": 2,
  "title": "Removing a growing pole",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Extension",
  "exercise": 20,
  "question": "For x″ − x′ − 6x = 0 and x(0) = 2, which velocity removes the growing mode? At v = −3.99, when do the two contributions to position agree?",
  "answer": "The growing coefficient (4 + v)/5 vanishes at v = −4. At −3.99 the coefficients are 0.002 and 1.998. Equality requires exp(5t) = 999, after the minimum at ln(666)/5.",
  "keys": [
   "cancel",
   "residue"
  ],
  "range": "45–46"
 },
 {
  "id": "M6.18",
  "group": 2,
  "title": "Two decaying modes",
  "page": 47,
  "end": 48,
  "figure": 48,
  "tag": "Worked example",
  "exercise": 11,
  "question": "Why can an exponential sum with a negative coefficient stay positive for every t ≥ 0?",
  "answer": "Here x(t) = exp(−2t)(3 − 2 exp(−t)). The factor in parentheses is at least one, so x(t) remains positive.",
  "keys": [
   "637",
   "638"
  ],
  "range": "47–48"
 },
 {
  "id": "M6.19",
  "group": 2,
  "title": "Initial velocity",
  "page": 49,
  "end": 50,
  "figure": 50,
  "tag": "Worked example",
  "exercise": 5,
  "question": "If x″ + x = 0 starts from zero with unit velocity, what are its amplitude and period?",
  "answer": "The transform is 1/(s² + 1). Its inverse is sin t, with amplitude 1 and period 2π.",
  "keys": [
   "639",
   "640"
  ],
  "range": "49–50"
 },
 {
  "id": "M6.20",
  "group": 2,
  "title": "A constant force",
  "page": 51,
  "end": 52,
  "figure": 52,
  "tag": "Worked example",
  "exercise": 6,
  "question": "For x″ + 4x = 8 with x(0) = 1 and x′(0) = 0, why does the mass keep moving about the new equilibrium at 2?",
  "answer": "There is no damping. Relative to the new equilibrium the solution is −cos(2t), which retains its amplitude.",
  "keys": [
   "641",
   "642"
  ],
  "range": "51–52"
 },
 {
  "id": "M6.21",
  "group": 3,
  "title": "Two forcing frequencies",
  "page": 53,
  "end": 54,
  "figure": 54,
  "tag": "Worked example",
  "exercise": 2,
  "question": "Why is the coefficient of sin(2t) equal to 3/10 in the solution of x″ + 4x = sin(3t) from rest?",
  "answer": "The partial fraction at s² + 4 has numerator 3/5. Inverting 1/(s² + 4) divides that coefficient by 2.",
  "keys": [
   "643",
   "644"
  ],
  "range": "53–54"
 },
 {
  "id": "M6.22",
  "group": 3,
  "title": "A second forced oscillator",
  "page": 55,
  "end": 56,
  "figure": 55,
  "tag": "Worked example",
  "exercise": 12,
  "question": "At t = π/2, what is the response of x″ + x = sin(2t) with zero initial data?",
  "answer": "Substitute in (2 sin t − sin(2t))/3. The second sine vanishes and the first equals one, giving 2/3.",
  "keys": [
   "645",
   "646"
  ],
  "range": "55–56"
 },
 {
  "id": "M6.23",
  "group": 3,
  "title": "Resonance at unit frequency",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Worked example",
  "exercise": 8,
  "question": "How large is x(t) = t sin(t)/2 at the times π/2 and 5π/2?",
  "answer": "The sine equals one at both instants. The values are π/4 and 5π/4, so the displacement increases by π over one cycle.",
  "keys": [
   "647",
   "648"
  ],
  "range": "57–58"
 },
 {
  "id": "M6.24",
  "group": 3,
  "title": "Resonance at frequency two",
  "page": 59,
  "end": 60,
  "figure": 60,
  "tag": "Worked example",
  "exercise": 13,
  "question": "For a positive natural frequency a, solve x″ + a²x = cos(at) with zero initial data.",
  "answer": "Write S(s) = a/(s² + a²) for the sine transform. Then −S′(s) = 2as/(s² + a²)². Hence X = −S′/(2a) and x(t) = t sin(at)/(2a).",
  "keys": [
   "649",
   "650"
  ],
  "range": "59–60"
 },
 {
  "id": "M6.55",
  "group": 3,
  "title": "Returning to the spring",
  "page": 61,
  "end": 62,
  "figure": 61,
  "tag": "Worked example",
  "exercise": 21,
  "question": "For x″ + 4x = cos(2t) from (1, −1), what changes if we set the velocity to zero as in W09?",
  "answer": "The initial numerator changes from s − 1 to s. The position increases by the signed amount sin(2t)/2. Both experiments have the forced term t sin(2t)/4.",
  "keys": [
   "again",
   "match"
  ],
  "range": "61–62"
 },
 {
  "id": "M6.56",
  "group": 3,
  "title": "A third route to resonance",
  "page": 63,
  "end": 64,
  "figure": 64,
  "tag": "Extension",
  "exercise": 22,
  "question": "Why does the integral of sin(2(t − u)) cos(2u)/2 from 0 to t reduce to t sin(2t)/4?",
  "answer": "The product is [sin(2t) + sin(2t − 4u)]/4. Reflection u ↦ t − u reverses the second term, so it integrates to zero.",
  "keys": [
   "kernel",
   "integral"
  ],
  "range": "63–64"
 },
 {
  "id": "M6.25",
  "group": 3,
  "title": "Exponential inputs",
  "page": 65,
  "end": 66,
  "figure": 66,
  "tag": "Worked example",
  "exercise": 10,
  "question": "For x′ + 2x = exp(−t) with x(0) = 0, when does the output peak?",
  "answer": "The solution is exp(−t) − exp(−2t). Its derivative vanishes when exp(t) = 2. At t = ln 2 the maximum equals 1/4.",
  "keys": [
   "651",
   "652"
  ],
  "range": "65–66"
 },
 {
  "id": "M6.26",
  "group": 3,
  "title": "Tracking a ramp",
  "page": 67,
  "end": 68,
  "figure": 68,
  "tag": "Worked example",
  "exercise": 9,
  "question": "At what time does the tracking error for x′ + x = t, x(0) = 0 reach 90% of its limiting value?",
  "answer": "The error t − x is 1 − exp(−t). Solving 1 − exp(−t) = 0.9 gives t = ln 10, about 2.303.",
  "keys": [
   "653",
   "654"
  ],
  "range": "67–68"
 },
 {
  "id": "M6.27",
  "group": 3,
  "title": "A coupled system",
  "page": 69,
  "end": 70,
  "figure": 70,
  "tag": "Worked example",
  "exercise": 3,
  "question": "For x″ = −3x + y and y″ = 2x − 2y, why are the natural frequencies 1 and 2?",
  "answer": "The determinant is (s² + 3)(s² + 2) − 2 = (s² + 1)(s² + 4). Its zeros give frequencies 1 and 2. Coupling changes both modes.",
  "keys": [
   "655",
   "656"
  ],
  "range": "69–70"
 },
 {
  "id": "M6.28",
  "group": 3,
  "title": "Recovering both displacements",
  "page": 71,
  "end": 72,
  "figure": 72,
  "tag": "Worked example",
  "exercise": 23,
  "question": "How do the coefficients 5, −8 and 3 for X change when recovering Y = (s² + 3)X?",
  "answer": "At s² = −1, −4 and −9 multiply by 2, −1 and −6. This gives 10, 8 and −18. The constant terms cancel because 5 − 8 + 3 = 0.",
  "keys": [
   "657",
   "658"
  ],
  "range": "71–72"
 },
 {
  "id": "M6.29",
  "group": 3,
  "title": "Modes and the resolvent",
  "page": 73,
  "end": 74,
  "figure": 74,
  "tag": "Core",
  "exercise": 24,
  "question": "Why can a pole of the resolvent (sI − B)⁻¹ be absent from an observed output?",
  "answer": "The input may fail to excite that mode, or the observation may cancel it. In either case its coefficient in the output is zero.",
  "keys": [
   "659",
   "660"
  ],
  "range": "73–74"
 },
 {
  "id": "M6.57",
  "group": 3,
  "title": "Two transformed balances",
  "page": 75,
  "end": 76,
  "figure": 75,
  "tag": "Core",
  "exercise": 24,
  "question": "Where do the initial 8 and 2 grams appear in the two transformed equations?",
  "answer": "They form the right column after the derivative terms move to the left. The common determinant is s(s + 2k).",
  "keys": [
   "balances",
   "det"
  ],
  "range": "75–76"
 },
 {
  "id": "M6.58",
  "group": 3,
  "title": "Two sensors and two poles",
  "page": 77,
  "end": 78,
  "figure": 78,
  "tag": "Core",
  "exercise": 25,
  "question": "Two equal tanks hold 8 and 2 g of dye and exchange at rate k each way. Which sensor can identify k?",
  "answer": "The total is 10 g for every k. The difference D(t) = 6 exp(−2kt) gives k = −ln[D(t)/6]/(2t) at a known t > 0. Equal initial masses would give no information.",
  "keys": [
   "tankinv",
   "contrast"
  ],
  "range": "77–78"
 },
 {
  "id": "M6.59",
  "group": 3,
  "title": "Unequal volumes",
  "page": 79,
  "end": 80,
  "figure": 79,
  "tag": "Worked example",
  "exercise": 26,
  "question": "Tank A holds 100 L and B holds 200 L. With 10 g of dye and equal positive flows each way, how much dye ends up in A?",
  "answer": "Equal concentrations give x/100 = (10 − x)/200. Thus x tends to 10/3 g. Equivalently, if the exit rates are a and b, then ax = b(10 − x).",
  "keys": [
   "unequal",
   "equalconc"
  ],
  "range": "79–80"
 },
 {
  "id": "M6.60",
  "group": 3,
  "title": "A pulse and an outlet",
  "page": 81,
  "end": 82,
  "figure": 82,
  "tag": "Extension",
  "exercise": 27,
  "question": "A closed exchange starts with 10 g of dye. Add a drain to B at rate 0.05 per minute, replacing the loss with fresh water. If both masses tend to zero, what is the integral of the dye mass y in B?",
  "answer": "The total satisfies (x + y)′ = −0.05y. The integral of y is 200 gram-minutes. Multiplying it by the drain rate gives the 10 g discharged.",
  "keys": [
   "transfer",
   "leak"
  ],
  "range": "81–82"
 },
 {
  "id": "M6.30",
  "group": 4,
  "title": "A delayed input",
  "page": 83,
  "end": 84,
  "figure": 84,
  "tag": "Core",
  "exercise": 28,
  "question": "What is the inverse of exp(−3s)/(s + 2)?",
  "answer": "It is zero before time three. From time three onwards it equals exp(−2(t − 3)). The exponential starts at one when the switch closes.",
  "keys": [
   "661",
   "662"
  ],
  "range": "83–84"
 },
 {
  "id": "M6.31",
  "group": 4,
  "title": "A pulse of finite duration",
  "page": 85,
  "end": 86,
  "figure": 86,
  "tag": "Worked example",
  "exercise": 28,
  "question": "For x′ + x = 1 − H₂ and x(0) = 0, what happens at time two?",
  "answer": "The state reaches 1 − exp(−2) and stays continuous. Its derivative decreases by one when the input stops. Thereafter the state decays exponentially.",
  "keys": [
   "663",
   "664"
  ],
  "range": "85–86"
 },
 {
  "id": "M6.32",
  "group": 4,
  "title": "An impulse and a jump",
  "page": 87,
  "end": 88,
  "figure": 88,
  "tag": "Extension",
  "exercise": 29,
  "question": "A unit impulse enters x′ + 2x at t = 1. If x(1−) = 3, what is x(1+)?",
  "answer": "Integrate over a shrinking interval around one. The bounded loss contributes zero in the limit. The jump equals the impulse area, so x(1+) = 4.",
  "keys": [
   "665",
   "666"
  ],
  "range": "87–88"
 },
 {
  "id": "M6.61",
  "group": 4,
  "title": "Stopping a motion with two kicks",
  "page": 89,
  "end": 90,
  "figure": 90,
  "tag": "Extension",
  "exercise": 29,
  "question": "A positive unit kick starts x″ + 4x = 0 from (0, 0). Which kick stops the mass half a period later?",
  "answer": "It is positive. Just before the kick the velocity is −1 and the position is zero. Adding one to the velocity brings the system to rest.",
  "keys": [
   "kick",
   "brake"
  ],
  "range": "89–90"
 },
 {
  "id": "M6.33",
  "group": 4,
  "title": "Adding responses over time",
  "page": 91,
  "end": 92,
  "figure": 92,
  "tag": "Core",
  "exercise": 30,
  "question": "If the input u is constant at 2 and the response to a unit impulse is exp(−t), what is the output from zero initial stock?",
  "answer": "Integrate 2 exp(−(t − τ)) from τ = 0 to τ = t. The answer is 2(1 − exp(−t)). It starts at zero and tends to two.",
  "keys": [
   "667",
   "668"
  ],
  "range": "91–92"
 },
 {
  "id": "M6.34",
  "group": 4,
  "title": "Two consecutive stages",
  "page": 93,
  "end": 94,
  "figure": 94,
  "tag": "Worked example",
  "exercise": 30,
  "question": "What happens to the convolution of exp(−at) and exp(−bt) when the rates become equal?",
  "answer": "At a = b the integrand is exp(−at), independent of the integration variable. The integral is t exp(−at), the inverse of 1/(s + a)².",
  "keys": [
   "669",
   "670"
  ],
  "range": "93–94"
 },
 {
  "id": "M6.62",
  "group": 4,
  "title": "Nearly equal rates",
  "page": 95,
  "end": 96,
  "figure": 96,
  "tag": "Extension",
  "exercise": 30,
  "question": "What replaces the difference of two close exponentials at equal unit rates?",
  "answer": "The exact limit is t exp(−t). The maximum occurs at one time unit and has height 1/e.",
  "keys": [
   "near",
   "equalrate"
  ],
  "range": "95–96"
 },
 {
  "id": "M6.35",
  "group": 4,
  "title": "Periodic releases",
  "page": 97,
  "end": 98,
  "figure": 98,
  "tag": "Extension",
  "exercise": 31,
  "question": "A hatchery supplies 100 fish per month for one month every four months. What is the average input rate?",
  "answer": "Each period supplies 100 fish. Dividing by four months gives an average of 25 fish per month. That average alone cannot determine a census count.",
  "keys": [
   "671",
   "672"
  ],
  "range": "97–98"
 },
 {
  "id": "M6.36",
  "group": 4,
  "title": "Price adjustment",
  "page": 99,
  "end": 100,
  "figure": 100,
  "tag": "Worked example",
  "exercise": 32,
  "question": "If the initial price is 14 and the target remains 10, how long does the initial gap take to halve when the rate is 2?",
  "answer": "The gap is 4 exp(−2t). It halves after ln(2)/2, about 0.347 time units, exactly as for an initial price of 6.",
  "keys": [
   "673",
   "674"
  ],
  "range": "99–100"
 },
 {
  "id": "M6.37",
  "group": 4,
  "title": "Capital adjustment",
  "page": 101,
  "end": 102,
  "figure": 102,
  "tag": "Worked example",
  "exercise": 32,
  "question": "How long does the model K(t) = 100 − 40 exp(−t/2) take to close 95% of the original gap?",
  "answer": "The remaining fraction is exp(−t/2). Setting it equal to 0.05 gives t = 2 ln 20, about 5.99 time units.",
  "keys": [
   "675",
   "676"
  ],
  "range": "101–102"
 },
 {
  "id": "M6.38",
  "group": 4,
  "title": "A temporary inflation shock",
  "page": 103,
  "end": 104,
  "figure": 104,
  "tag": "Worked example",
  "exercise": 33,
  "question": "In the model π′ + π = exp(−t), π(0) = 0, what is the maximum deviation and when does it occur?",
  "answer": "The deviation is t exp(−t). Its derivative is (1 − t) exp(−t), so the unique maximum occurs at one time unit and equals 1/e.",
  "keys": [
   "677",
   "678"
  ],
  "range": "103–104"
 },
 {
  "id": "M6.39",
  "group": 4,
  "title": "Participation and trust",
  "page": 105,
  "end": 106,
  "figure": 106,
  "tag": "Worked example",
  "exercise": 32,
  "question": "Which model closes 90% of its initial gap sooner, participation with rate 3 or trust with rate 1?",
  "answer": "The remaining fractions are exp(−3t) and exp(−t). Participation needs ln(10)/3 time units and trust needs ln(10), three times as long.",
  "keys": [
   "679",
   "680"
  ],
  "range": "105–106"
 },
 {
  "id": "M6.40",
  "group": 4,
  "title": "Testing a final value",
  "page": 107,
  "end": 108,
  "figure": 108,
  "tag": "Core",
  "exercise": 34,
  "question": "For x(t) = 2 − cos(2t) we have lim sX(s) = 2 as s approaches zero from above. Why is that answer unsafe as a final value?",
  "answer": "The poles of sX at ±2i produce an undamped oscillation. The displacement keeps moving between 1 and 3. The required pole condition fails.",
  "keys": [
   "681",
   "682"
  ],
  "range": "107–108"
 },
 {
  "id": "M6.01",
  "group": 5,
  "title": "Two release schedules",
  "page": 109,
  "end": 110,
  "figure": 110,
  "tag": "Worked example",
  "exercise": 36,
  "question": "A hatchery releases 300 of its 600 juveniles per year for two years. What are the units of 300 and how many fish enter in 18 months?",
  "answer": "It is a rate in fish per year. Over 1.5 years the hatchery releases 300 × 1.5 = 450 fish. The other 150 have yet to enter the lake.",
  "keys": [
   "602",
   "603"
  ],
  "range": "109–110"
 },
 {
  "id": "M6.41",
  "group": 5,
  "title": "One cohort of juveniles",
  "page": 111,
  "end": 112,
  "figure": 112,
  "tag": "Core",
  "exercise": 35,
  "question": "With annual maturation rate 0.4 and mortality rate 0.2 in both stages, how many adults are expected two years after releasing 600 juveniles?",
  "answer": "The adult count is 600 times the difference exp(−0.4) − exp(−1.2). This gives 221.48 expected adults, or about 221 fish.",
  "keys": [
   "683",
   "684"
  ],
  "range": "111–112"
 },
 {
  "id": "M6.42",
  "group": 5,
  "title": "A constant stream of arrivals",
  "page": 113,
  "end": 114,
  "figure": 114,
  "tag": "Core",
  "exercise": 36,
  "question": "Each juvenile contributes h(u) = exp(−0.2u) − exp(−0.6u) adults after u years. For 300 juveniles per year entering an empty lake, how many adults are expected after one year?",
  "answer": "The expected count is 300 times the integral of h from zero to one. The integral is about 0.15437 years, giving 46.31 expected adults.",
  "keys": [
   "685",
   "686"
  ],
  "range": "113–114"
 },
 {
  "id": "M6.43",
  "group": 5,
  "title": "Stopping the releases",
  "page": 115,
  "end": 116,
  "figure": 116,
  "tag": "Core",
  "exercise": 36,
  "question": "At year four, what are the integration limits in time since release if 300 juveniles entered per year during the first two years?",
  "answer": "The earliest arrivals have spent four years in the lake and the latest two. The count is 300 times the integral of h from 2 to 4.",
  "keys": [
   "687",
   "688"
  ],
  "range": "115–116"
 },
 {
  "id": "M6.44",
  "group": 5,
  "title": "Two census dates",
  "page": 117,
  "end": 118,
  "figure": 118,
  "tag": "Worked example",
  "exercise": 36,
  "question": "Compare 600 juveniles now with 300 per year for two years, using h(u) = exp(−0.2u) − exp(−0.6u). Does the same schedule win at years three and four?",
  "answer": "No. At year three the batch gives about 230 adults against 213. At year four the gradual schedule gives about 226 against 215. The objective must specify a date or a weighting of dates.",
  "keys": [
   "689",
   "690"
  ],
  "range": "117–118"
 },
 {
  "id": "M6.45",
  "group": 5,
  "title": "The crossover and the peaks",
  "page": 119,
  "end": 120,
  "figure": 120,
  "tag": "Worked example",
  "exercise": 37,
  "question": "Does the positive crossing of the adult counts for the immediate batch and the two-year stream coincide with either peak?",
  "answer": "No. The batch peaks near 2.747 years, the curves cross at 3.507 years and the gradual release peaks near 3.878 years. Equality of levels and zero slope are different conditions.",
  "keys": [
   "691",
   "692"
  ],
  "range": "119–120"
 },
 {
  "id": "M6.46",
  "group": 5,
  "title": "Expected time as an adult",
  "page": 121,
  "end": 122,
  "figure": 122,
  "tag": "Extension",
  "exercise": 38,
  "question": "Maturation occurs at rate 0.4 per year and both stages have mortality rate 0.2 per year. How many adult-years does one released juvenile contribute on average?",
  "answer": "The probability of reaching adulthood is 0.4/0.6 = 2/3. Conditional on maturing, the mean adult lifetime is five years. Multiplying gives 10/3 years per released juvenile.",
  "keys": [
   "693",
   "694"
  ],
  "range": "121–122"
 },
 {
  "id": "M6.47",
  "group": 5,
  "title": "Checking the prediction",
  "page": 123,
  "end": 124,
  "figure": 123,
  "tag": "Worked example",
  "exercise": 36,
  "question": "How can we verify the adult count for 300 releases per year over two years using h(u) = exp(−0.2u) − exp(−0.6u)?",
  "answer": "Divide the release interval into short batches and add the expected contribution of each batch at its midpoint age. Halving the time step tests convergence. A separate check integrates the two balance equations directly.",
  "keys": [
   "695",
   "696"
  ],
  "range": "123–124"
 },
 {
  "id": "M6.48",
  "group": 5,
  "title": "Choosing a release date",
  "page": 125,
  "end": 126,
  "figure": 125,
  "tag": "Worked example",
  "exercise": 39,
  "question": "For a year-four census and costless holding, when should one batch enter if the adult response u years after release is h(u) = exp(−0.2u) − exp(−0.6u)?",
  "answer": "The age that maximises h is ln(3)/0.4, about 2.747 years. Release the batch at 4 − 2.747 = 1.253 years, assuming no cost or mortality before release.",
  "keys": [
   "697",
   "698"
  ],
  "range": "125–126"
 },
 {
  "id": "M6.63",
  "group": 5,
  "title": "Survival during a delay",
  "page": 127,
  "end": 128,
  "figure": 128,
  "tag": "Extension",
  "exercise": 39,
  "question": "For h(u) = exp(−0.2u) − exp(−0.6u), which delay τ in [0, 4] maximises 600 exp(−0.1τ) h(4 − τ)?",
  "answer": "The unconstrained time in the lake is ln(5)/0.4, just over four years. Release immediately. A delay helps only for holding loss rates below about 0.09881 per year at this census.",
  "keys": [
   "holding",
   "optimal"
  ],
  "range": "127–128"
 },
 {
  "id": "M6.64",
  "group": 5,
  "title": "An observation or an integral",
  "page": 129,
  "end": 130,
  "figure": 130,
  "tag": "Extension",
  "exercise": 40,
  "question": "With costless holding and h(u) = exp(−0.2u) − exp(−0.6u), can one release date maximise both the adult count at year four and the adult-years accumulated by then?",
  "answer": "With costless holding, the year-four count peaks for a delay of about 1.253 years. The accumulated adult-years are highest for immediate release.",
  "keys": [
   "area",
   "audit"
  ],
  "range": "129–130"
 },
 {
  "id": "E5.01",
  "group": 6,
  "title": "An initially falling motion",
  "page": 131,
  "end": 131,
  "figure": 131,
  "tag": "Problem class",
  "exercise": 1,
  "question": "A mass starts at 2 with velocity −1 and satisfies x″ − x′ − 6x = 0. When does it turn?",
  "answer": "Its velocity is (9 exp(3t) − 14 exp(−2t))/5. It first reaches zero at ln(14/9)/5. The positive exponential then dominates.",
  "keys": [
   "e1"
  ],
  "range": "131"
 },
 {
  "id": "E5.02",
  "group": 6,
  "title": "An off-resonant sine",
  "page": 132,
  "end": 132,
  "figure": 132,
  "tag": "Problem class",
  "exercise": 2,
  "question": "A mass with natural frequency 2 starts from rest at zero under a force sin 3t. Why does the frequency 2 survive?",
  "answer": "The displacement is 3 sin(2t)/10 − sin(3t)/5. The natural motion supplies the initial velocity needed to cancel that of the particular solution.",
  "keys": [
   "e2"
  ],
  "range": "132"
 },
 {
  "id": "E5.03",
  "group": 6,
  "title": "Two coupled masses",
  "page": 133,
  "end": 133,
  "figure": 133,
  "tag": "Problem class",
  "exercise": 3,
  "question": "For x″ = −3x + y and y″ = 2x − 2y + 40 sin(3t) from zero initial data, how can the first mass move if the force acts only on the second?",
  "answer": "The coupling contributes the second displacement to the first acceleration. Elimination gives X = 120/[(s² + 1)(s² + 4)(s² + 9)], so the first mass follows both natural modes and the driving frequency.",
  "keys": [
   "e3"
  ],
  "range": "133"
 },
 {
  "id": "E5.04",
  "group": 6,
  "title": "A nonzero initial value",
  "page": 134,
  "end": 134,
  "figure": 134,
  "tag": "Problem class",
  "exercise": 4,
  "question": "Where does x(0) = 1 enter the transform of x′ + 2x = 4?",
  "answer": "The derivative becomes sX − 1. Hence X = 2/s − 1/(s + 2) and the initial displacement from equilibrium is −1.",
  "keys": [
   "e4"
  ],
  "range": "134"
 },
 {
  "id": "E5.06",
  "group": 6,
  "title": "Constant force and a persistent oscillation",
  "page": 135,
  "end": 135,
  "figure": 135,
  "tag": "Problem class",
  "exercise": 6,
  "question": "A mass obeys x″ + 4x = 8 and starts from rest at 1. Will it approach 2?",
  "answer": "It moves between 1 and 3 according to x = 2 − cos 2t. The poles at ±2i remain in sX, so the final value theorem does not apply.",
  "keys": [
   "e6"
  ],
  "range": "135"
 },
 {
  "id": "E5.10",
  "group": 6,
  "title": "A peak after a fading input",
  "page": 136,
  "end": 136,
  "figure": 136,
  "tag": "Problem class",
  "exercise": 10,
  "question": "The input exp(−t) to x′ + 2x falls from the start. When is the output greatest if x(0) = 0?",
  "answer": "At t = ln 2. At that time the input is 1/2 and the loss 2x is also 1/2. The output peaks at 1/4.",
  "keys": [
   "e10"
  ],
  "range": "136"
 },
 {
  "id": "E5.13",
  "group": 6,
  "title": "Resonance at frequency two",
  "page": 137,
  "end": 137,
  "figure": 137,
  "tag": "Problem class",
  "exercise": 13,
  "question": "A resonantly forced spring has displacement t sin(2t)/4. What would a velocity sensor record at t = π?",
  "answer": "The velocity is sin(2t)/4 + t cos(2t)/2, giving π/2. A displacement sensor reads zero at the same instant.",
  "keys": [
   "e13"
  ],
  "range": "137"
 },
 {
  "id": "E5.15",
  "group": 6,
  "title": "A convergence boundary",
  "page": 138,
  "end": 138,
  "figure": 138,
  "tag": "Problem class",
  "exercise": 15,
  "question": "At s = 2.1, how long a record of exp(2t) leaves one percent of the transform unobserved?",
  "answer": "The missing fraction is exp(−0.1T), so T = 10 ln 100, about 46.05 time units.",
  "keys": [
   "e15"
  ],
  "range": "138"
 },
 {
  "id": "E5.18",
  "group": 6,
  "title": "A double factor",
  "page": 139,
  "end": 139,
  "figure": 139,
  "tag": "Problem class",
  "exercise": 18,
  "question": "How do you recover both coefficients at the double pole of (3s + 5)/[(s + 1)²(s + 2)]?",
  "answer": "Remove the double factor from the denominator. The remaining function has value 2 and derivative 1 at −1. The contribution in time is (2t + 1) exp(−t).",
  "keys": [
   "e18"
  ],
  "range": "139"
 },
 {
  "id": "E5.19",
  "group": 6,
  "title": "A shifted quadratic",
  "page": 140,
  "end": 140,
  "figure": 140,
  "tag": "Problem class",
  "exercise": 19,
  "question": "Which part of (2s + 7)/(s² + 4s + 13) sets the amplitude of the sine?",
  "answer": "The constant 3 left after subtracting 2(s + 2) matches the frequency 3. The inverse is exp(−2t)(2 cos 3t + sin 3t).",
  "keys": [
   "e19"
  ],
  "range": "140"
 },
 {
  "id": "E5.21",
  "group": 6,
  "title": "The same force from a different state",
  "page": 141,
  "end": 141,
  "figure": 141,
  "tag": "Problem class",
  "exercise": 21,
  "question": "For x″ + 4x = cos 2t, what changes when the initial state moves from rest at zero to (1, −1)?",
  "answer": "Add the free motion cos 2t − sin(2t)/2 to t sin(2t)/4. It has exactly the required position and velocity at zero.",
  "keys": [
   "e21"
  ],
  "range": "141"
 },
 {
  "id": "E5.24",
  "group": 6,
  "title": "Two transformed balances",
  "page": 142,
  "end": 142,
  "figure": 142,
  "tag": "Problem class",
  "exercise": 24,
  "question": "Two equal tanks start with 8 g and 2 g and exchange at rate 0.1 per minute each way. What does the pole at zero represent?",
  "answer": "The ten grams of dye are conserved. Each mass tends to five grams. The difference decays at twice the rate of either transfer.",
  "keys": [
   "e24"
  ],
  "range": "142"
 },
 {
  "id": "E5.25",
  "group": 6,
  "title": "Which measurement identifies the pump?",
  "page": 143,
  "end": 143,
  "figure": 143,
  "tag": "Problem class",
  "exercise": 25,
  "question": "The dye difference falls from six grams to one in 5 ln 6 minutes. What is the rate of each transfer for equal tanks?",
  "answer": "If each transfer rate is k, the difference falls as 6 exp(−2kt). The observation gives k = 0.1 per minute.",
  "keys": [
   "e25"
  ],
  "range": "143"
 },
 {
  "id": "E5.29",
  "group": 6,
  "title": "Two kicks",
  "page": 144,
  "end": 144,
  "figure": 144,
  "tag": "Problem class",
  "exercise": 29,
  "question": "A unit kick reaches a resting oscillator of frequency 2 at t = 1. When can an identical kick bring it to rest at zero?",
  "answer": "Wait half a period. At t = 1 + π/2 the velocity is −1 and the displacement is zero. The second kick cancels that velocity.",
  "keys": [
   "e29"
  ],
  "range": "144"
 },
 {
  "id": "E5.36",
  "group": 6,
  "title": "The census changes the decision",
  "page": 145,
  "end": 145,
  "figure": 145,
  "tag": "Problem class",
  "exercise": 36,
  "question": "Release 600 fish now or 300 a year for two years. With h(u) = exp(−0.2u) − exp(−0.6u), which policy gives more adults at a year-four census?",
  "answer": "The two-year stream gives about 226.25 adults against 215.17 for the batch. At year three the same comparison favours the batch.",
  "keys": [
   "e36"
  ],
  "range": "145"
 },
 {
  "id": "E5.39",
  "group": 6,
  "title": "Losses before release",
  "page": 146,
  "end": 146,
  "figure": 146,
  "tag": "Problem class",
  "exercise": 39,
  "question": "For a holding loss rate of 0.1 per year and h(u) = exp(−0.2u) − exp(−0.6u), should the hatchery delay its batch for a year-four census?",
  "answer": "Release immediately. With losses, the preferred age at census would be ln(5)/0.4 years, slightly more than the four years available.",
  "keys": [
   "e39"
  ],
  "range": "146"
 }
];
