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
  "question": "Which quantity should be multiplied by 600 to recover the stock?",
  "answer": "Use the probability of one. A lower amplitude of 1/2 has squared modulus 1/4, which gives 150 fish.",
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
  "question": "Why does the weekly reference reach 50 at week two?",
  "answer": "The odds start at 1/4. Doubling twice makes them one, so the population is at half capacity.",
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
  "question": "Can one straight angle law pass through all three weekly counts?",
  "answer": "Yes. The two endpoint angles add to π, so their midpoint is π/2 and the stock is 50. Its slope there is too small by about 1.24 individuals per week.",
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
  "question": "Why would an angle obtained from the full reference curve invalidate the test?",
  "answer": "That input already contains the solution at every date. A forward fit must infer a trajectory using the equation and the initial value.",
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
  "question": "What does a z rotation change before the last gate?",
  "answer": "It shifts the relative phase by its angle. Both computational probabilities remain unchanged at this stage.",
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
  "question": "Which term permits the final probability to depend on the phase?",
  "answer": "The two lower-amplitude contributions produce a cross term twice their real coefficients multiplied together and by the cosine of the phase.",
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
  "question": "For two outer quarter turns, why is a zero middle phase special?",
  "answer": "The two rotations add to a half turn. The lower amplitude has unit magnitude and the final one is certain.",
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
  "question": "How does the probability change near a middle phase of π/2?",
  "answer": "An increase of 0.02 radians reduces the probability by about 0.01. This linear approximation uses the local derivative.",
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
  "question": "Why does the chain rule have a different factor in the two experiments?",
  "answer": "The weekly coordinate is t/4. The centred annual coordinate is t/2−1. Their derivatives are 1/4 and 1/2 in their respective time units.",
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
  "question": "What stock corresponds to a final z coordinate of 0.5?",
  "answer": "The one-probability is (1−0.5)/2 = 0.25, so the stock is 150 fish.",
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
  "question": "Why use a half-difference of probabilities at shifts of π/2?",
  "answer": "For a single occurrence the dependence is constant plus sine and cosine terms. The half-difference exactly differentiates these terms.",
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
  "question": "What is the time derivative of a one-gate readout at angle π/3 if the angular speed is 1/2 per week?",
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
  "question": "What distinguishes the shift identity from a central time difference?",
  "answer": "A shift changes one gate angle by a fixed quarter turn. A time difference changes every moving angle and approximates a derivative for a small step.",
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
  "question": "What stock does the three-gate circuit predict at week four?",
  "answer": "It predicts 79.96166 individuals. This is roughly 0.03834 below the reference at a date one week beyond the last equation test.",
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
  "question": "When does the reference trajectory enter the annual comparison?",
  "answer": "The five runs are ranked by training loss first. Only the subsequent evaluation uses the analytic trajectory for scoring.",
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
  "question": "How is the Euler stock evaluated at a time between two steps?",
  "answer": "Use the linear interpolant of the two neighbouring Euler values. All models can then be checked at the same dates.",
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
  "question": "What is the largest circuit error on the constant-rate grid?",
  "answer": "About 0.000416 fish at year 1.635. The circuit is slightly below the reference there.",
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
  "question": "Did the selected circuit converge before its evaluation limit?",
  "answer": "Both selected annual circuits reached 500 reported evaluations. Their errors describe the stored runs at that budget.",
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
  "question": "What happens when the selected constant-rate circuit is used at year six?",
  "answer": "It predicts 585.63 fish against 595.57 from the reference. Its slope has become negative despite the positive growth law.",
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
  "question": "How does the seasonal rate change the log odds?",
  "answer": "Its integral adds a sine term with amplitude 0.8/π to the constant-rate line. The difference vanishes at years zero, two and four.",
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
  "question": "Which of years one and two would better separate the two proposed growth laws?",
  "answer": "Year one separates them by about 38.14 fish. At year two their integrated rates agree, so the predicted stocks coincide.",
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
  "question": "Which errors increase when the rate varies?",
  "answer": "All three maximum grid errors increase. At Euler step 0.25 the maxima are 8.217483 fish for Euler, 0.042511 for the PINN and 0.135687 for the circuit.",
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
  "question": "Can twenty small residuals guarantee a small error between the sampled dates?",
  "answer": "A continuous bound needs additional control between samples. A sampled residual alone cannot provide that guarantee.",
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
  "question": "At half capacity what is the sampling standard deviation with 1,000 shots?",
  "answer": "About 9.49 fish. It decreases with the inverse square root of the number of preparations. A fixed approximation bias remains.",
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
  "question": "How does the shift rule change the variance of a difference?",
  "answer": "With independent batches the two probability variances add and the squared factor of one half divides the result by four.",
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
  "question": "What is needed before comparing the cost of the different representations?",
  "answer": "Fix the target error, interval, number of queries and uncertainty model. Separate training work, evaluation work and the measurement budget.",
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
  "question": "How far does the angle line miss the logistic slope at week two?",
  "answer": "It gives 16.088 individuals per week against 25 ln 2 ≈ 17.329. The difference is about −1.241 per week.",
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
  "question": "How fast must the angle move at π/3 if the rate is one?",
  "answer": "Differentiating p = sin²(a/2) gives a′ = sin(a)/2 in the interior. Here a′ = √3/4.",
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
  "question": "Both outer angles are π/2. Which phases give probability 3/4?",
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
  "question": "With no intervening phases, what if the four slopes sum to zero and the offsets sum to π/3?",
  "answer": "The combined rotation is fixed. It gives a stock of 150 at every date.",
  "keys": [
   "e14"
  ],
  "range": "90"
 },
 {
  "id": "E10.18",
  "group": 6,
  "title": "Why a half-difference?",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Problem class",
  "exercise": 18,
  "question": "Two shifted probabilities are 0.7 and 0.3. What is the angle derivative?",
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
  "title": "The reserved week",
  "page": 94,
  "end": 94,
  "figure": 94,
  "tag": "Problem class",
  "exercise": 24,
  "question": "Which model comes closer to 80 at the reserved fourth week?",
  "answer": "The PINN misses by about −0.00244 individuals and the circuit by −0.03834. Both predictions fall below 80.",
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
  "question": "How can you show that the two annual grids have no common date?",
  "answer": "Multiply by 200. The training dates become even integers and the evaluation dates become odd integers.",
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
  "question": "Can one tanh unit represent the entire constant-rate solution?",
  "answer": "Yes. For s = t/2 − 1 use 1/2 + tanh(s + 1 − ln(3)/2)/2. This equals the exact logistic fraction.",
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
  "question": "Why is the fall from 587.48 fish to 585.63 suspect even without a reference count?",
  "answer": "A positive rate and a stock strictly between zero and capacity imply positive growth. The year-six prediction is also about 9.94 fish low.",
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
  "question": "With zero initial error and a residual bounded by 0.0001 throughout, what does the year-four error bound give for L = 1?",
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
  "question": "How many preparations does one loss evaluation require at 1,000 shots per setting?",
  "answer": "Twenty dates each require nine settings. Add the separate initial setting and multiply by 1,000 to obtain 181,000.",
  "keys": [
   "e39"
  ],
  "range": "99"
 }
];
