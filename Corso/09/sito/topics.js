const topics = [
 {
  "id": "Q9.01",
  "group": 1,
  "title": "One recorded bit",
  "page": 3,
  "end": 4,
  "figure": 3,
  "tag": "Worked example",
  "exercise": 1,
  "question": "A detector has probability 0.25 of recording one. Which values can appear on the first trial?",
  "answer": "It records zero or one. Over many independent preparations the fraction of ones tends to 0.25.",
  "keys": [
   "s01",
   "s02"
  ],
  "range": "3–4"
 },
 {
  "id": "Q9.02",
  "group": 1,
  "title": "The basis columns",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "Worked example",
  "exercise": 2,
  "question": "Which entry belongs to outcome zero?",
  "answer": "The first entry. The state labelled zero is the first column of the identity matrix.",
  "keys": [
   "s03",
   "s04"
  ],
  "range": "5–6"
 },
 {
  "id": "Q9.03",
  "group": 1,
  "title": "A pure state",
  "page": 7,
  "end": 8,
  "figure": 7,
  "tag": "Core",
  "exercise": 3,
  "question": "Why is the square of i/2 unsuitable as a probability?",
  "answer": "It equals −1/4. Multiplying by the complex conjugate gives the squared modulus 1/4.",
  "keys": [
   "s05",
   "s06"
  ],
  "range": "7–8"
 },
 {
  "id": "Q9.04",
  "group": 1,
  "title": "The Born rule",
  "page": 9,
  "end": 10,
  "figure": 10,
  "tag": "Worked example",
  "exercise": 4,
  "question": "What is the chance of a one when the lower amplitude is i/2?",
  "answer": "Its squared modulus is 1/4. In a normalised state the other outcome then has probability 3/4.",
  "keys": [
   "s07",
   "s08"
  ],
  "range": "9–10"
 },
 {
  "id": "Q9.05",
  "group": 1,
  "title": "Normalisation",
  "page": 11,
  "end": 12,
  "figure": 12,
  "tag": "Worked example",
  "exercise": 5,
  "question": "Normalise the column with entries 1 and i√3. What is P(1)?",
  "answer": "Its squared norm is four. Divide both entries by two. The lower entry now has squared modulus 3/4.",
  "keys": [
   "s09",
   "s10"
  ],
  "range": "11–12"
 },
 {
  "id": "Q9.06",
  "group": 1,
  "title": "A complex pair",
  "page": 13,
  "end": 14,
  "figure": 13,
  "tag": "Core",
  "exercise": 6,
  "question": "What is the relative phase of the entries (1+i)/2 and (1−i)/2?",
  "answer": "Divide the second by the first. Their ratio is −i, so the relative angle is −π/2 modulo a full turn.",
  "keys": [
   "s11",
   "s12"
  ],
  "range": "13–14"
 },
 {
  "id": "Q9.07",
  "group": 1,
  "title": "The real circle",
  "page": 15,
  "end": 16,
  "figure": 16,
  "tag": "Worked example",
  "exercise": 7,
  "question": "Which two real amplitudes can replace the lower entry when the upper one is √3/2?",
  "answer": "Either 1/2 or −1/2 completes a unit vector. Both give one with probability 1/4.",
  "keys": [
   "s13",
   "s14"
  ],
  "range": "15–16"
 },
 {
  "id": "Q9.08",
  "group": 1,
  "title": "Global and relative phase",
  "page": 17,
  "end": 18,
  "figure": 18,
  "tag": "Extension",
  "exercise": 8,
  "question": "Why can a common phase be removed before applying a gate?",
  "answer": "Linearity carries it through the gate as a common factor. Its squared modulus is one, so it leaves every output probability unchanged.",
  "keys": [
   "s15",
   "s16"
  ],
  "range": "17–18"
 },
 {
  "id": "Q9.09",
  "group": 2,
  "title": "A second measurement",
  "page": 19,
  "end": 20,
  "figure": 19,
  "tag": "Worked example",
  "exercise": 9,
  "question": "The first measurement gives one. When is a second one certain?",
  "answer": "An immediate repeat in the same basis gives one again. A swap gives zero. An independent preparation restores the original probability of one.",
  "keys": [
   "s17",
   "s18"
  ],
  "range": "19–20"
 },
 {
  "id": "Q9.10",
  "group": 2,
  "title": "Immediate and fresh readings",
  "page": 21,
  "end": 22,
  "figure": 21,
  "tag": "Worked example",
  "exercise": 10,
  "question": "The initial P(1) is 1/4. Find P(11) for a repeat, a fresh preparation and a swap.",
  "answer": "After the first one, the conditional probabilities are 1, 1/4 and 0 respectively. Multiply each by 1/4 to obtain 1/4, 1/16 and 0.",
  "keys": [
   "s19",
   "s20"
  ],
  "range": "21–22"
 },
 {
  "id": "Q9.11",
  "group": 2,
  "title": "Agreement",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Worked example",
  "exercise": 11,
  "question": "Can two readings disagree with certainty?",
  "answer": "Yes. Exchange the basis states after the first measurement. With fresh preparations at probability 1/4, disagreement instead has probability 3/8.",
  "keys": [
   "s21",
   "s22"
  ],
  "range": "23–24"
 },
 {
  "id": "Q9.12",
  "group": 2,
  "title": "Counting ones",
  "page": 25,
  "end": 26,
  "figure": 25,
  "tag": "Worked example",
  "exercise": 12,
  "question": "How often do exactly 25 ones occur in a hundred fresh trials at probability 1/4?",
  "answer": "The binomial probability is about 0.0918. The expected count of 25 is only one possible realisation.",
  "keys": [
   "s23",
   "s24"
  ],
  "range": "25–26"
 },
 {
  "id": "Q9.13",
  "group": 2,
  "title": "Sampling uncertainty",
  "page": 27,
  "end": 28,
  "figure": 28,
  "tag": "Core",
  "exercise": 13,
  "question": "What happens to the standard deviation of a frequency when the run count quadruples?",
  "answer": "It halves for independent trials at the same probability. The standard deviation of the count itself doubles.",
  "keys": [
   "s25",
   "s26"
  ],
  "range": "27–28"
 },
 {
  "id": "Q9.14",
  "group": 2,
  "title": "Simulated counts",
  "page": 29,
  "end": 30,
  "figure": 29,
  "tag": "Worked example",
  "exercise": 14,
  "question": "The first 100 trials contain 29 ones and the first 400 contain 108. How many ones occur in trials 101–400?",
  "answer": "The records overlap, so subtract 29 from 108. The next 300 trials contain 79 ones. The two cumulative frequencies are 0.29 and 0.27.",
  "keys": [
   "s27",
   "s28"
  ],
  "range": "29–30"
 },
 {
  "id": "Q9.15",
  "group": 2,
  "title": "Dependence and precision",
  "page": 31,
  "end": 32,
  "figure": 32,
  "tag": "Worked example",
  "exercise": 15,
  "question": "At p = 1/4, compare the count from 100 readings of one preparation with the count from 100 fresh preparations.",
  "answer": "In both cases the mean is 25. Immediate repeats give either zero or 100 ones, with variance 100²p(1−p) = 1,875. Independent trials give variance 100p(1−p) = 18.75.",
  "keys": [
   "s29",
   "s30"
  ],
  "range": "31–32"
 },
 {
  "id": "Q9.16",
  "group": 2,
  "title": "The two signs",
  "page": 33,
  "end": 34,
  "figure": 33,
  "tag": "Extension",
  "exercise": 16,
  "question": "Can any number of fresh direct measurements distinguish the plus state from the minus state?",
  "answer": "Every ordered record has the same probability for either sign. Another measurement setting is required.",
  "keys": [
   "s31",
   "s32"
  ],
  "range": "33–34"
 },
 {
  "id": "Q9.17",
  "group": 3,
  "title": "The circuit wire",
  "page": 35,
  "end": 36,
  "figure": 35,
  "tag": "Circuit",
  "exercise": 17,
  "question": "Which column of a gate matrix gives the output on ket zero?",
  "answer": "The first column. Multiplication by the input (1, 0) selects it.",
  "keys": [
   "s33",
   "s34"
  ],
  "range": "35–36"
 },
 {
  "id": "Q9.18",
  "group": 3,
  "title": "Unitarity",
  "page": 37,
  "end": 38,
  "figure": 38,
  "tag": "Core",
  "exercise": 18,
  "question": "Can two unit columns still fail to form a gate?",
  "answer": "Yes. If their inner product is nonzero, the matrix can change the length of a superposition.",
  "keys": [
   "s35",
   "s36"
  ],
  "range": "37–38"
 },
 {
  "id": "Q9.19",
  "group": 3,
  "title": "The bit flip",
  "page": 39,
  "end": 40,
  "figure": 39,
  "tag": "Circuit",
  "exercise": 19,
  "question": "What happens to an imaginary amplitude under X?",
  "answer": "The amplitude moves to the other entry without conjugation. Applying X again restores the column.",
  "keys": [
   "s37",
   "s38"
  ],
  "range": "39–40"
 },
 {
  "id": "Q9.20",
  "group": 3,
  "title": "The phase flip",
  "page": 41,
  "end": 42,
  "figure": 41,
  "tag": "Circuit",
  "exercise": 20,
  "question": "On which basis input does Z supply a global minus sign?",
  "answer": "On ket one. With two nonzero entries the sign changes only the lower term and shifts the relative phase by π.",
  "keys": [
   "s39",
   "s40"
  ],
  "range": "41–42"
 },
 {
  "id": "Q9.21",
  "group": 3,
  "title": "Sum and difference",
  "page": 43,
  "end": 44,
  "figure": 43,
  "tag": "Circuit",
  "exercise": 21,
  "question": "Which output of H vanishes for equal input amplitudes?",
  "answer": "The lower output is their difference divided by √2. Its vanishing makes zero certain.",
  "keys": [
   "s41",
   "s42"
  ],
  "range": "43–44"
 },
 {
  "id": "Q9.22",
  "group": 3,
  "title": "The inverse of H",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Worked example",
  "exercise": 22,
  "question": "How does a second Hadamard recover the input?",
  "answer": "The sum and difference recombine into the original two entries. The factors 1/√2 multiply to 1/2 and cancel the factors of two.",
  "keys": [
   "s43",
   "s44"
  ],
  "range": "45–46"
 },
 {
  "id": "Q9.23",
  "group": 3,
  "title": "Gate order",
  "page": 47,
  "end": 48,
  "figure": 47,
  "tag": "Circuit",
  "exercise": 23,
  "question": "Start in ket zero. Compare X followed by H with H followed by X. Can a direct measurement distinguish the outputs?",
  "answer": "The first order prepares minus and the second prepares plus. Both give a fair bit. An extra H gives one in the first case and zero in the second.",
  "keys": [
   "s45",
   "s46"
  ],
  "range": "47–48"
 },
 {
  "id": "Q9.24",
  "group": 3,
  "title": "Reversing a circuit",
  "page": 49,
  "end": 50,
  "figure": 50,
  "tag": "Circuit",
  "exercise": 24,
  "question": "How do we undo H followed by S?",
  "answer": "First apply the inverse of S, then H. In the laboratory the complete time sequence is HSDH.",
  "keys": [
   "s47",
   "s48"
  ],
  "range": "49–50"
 },
 {
  "id": "Q9.25",
  "group": 4,
  "title": "Two paths",
  "page": 51,
  "end": 52,
  "figure": 52,
  "tag": "Circuit",
  "exercise": 25,
  "question": "Why does a pair of Hadamards produce no ones from zero?",
  "answer": "The two lower-output contributions are 1/2 and −1/2. Their amplitude sum is zero.",
  "keys": [
   "s49",
   "s50"
  ],
  "range": "51–52"
 },
 {
  "id": "Q9.26",
  "group": 4,
  "title": "An inserted sign",
  "page": 53,
  "end": 54,
  "figure": 54,
  "tag": "Circuit",
  "exercise": 26,
  "question": "Start in ket zero. Insert Z between two Hadamard gates. Which detector output becomes certain?",
  "answer": "Z reverses the sign of the lower amplitude. The upper output cancels and the detector records one with certainty.",
  "keys": [
   "s51",
   "s52"
  ],
  "range": "53–54"
 },
 {
  "id": "Q9.27",
  "group": 4,
  "title": "Conjugating a gate",
  "page": 55,
  "end": 56,
  "figure": 55,
  "tag": "Circuit",
  "exercise": 27,
  "question": "You have computed HZH on ket zero. What else establishes the matrix identity HZH = X?",
  "answer": "Compute the output on ket one as a column, including its phase. The two outputs (0, 1) and (1, 0) give the columns of X. Detector frequencies alone would miss a relative sign.",
  "keys": [
   "s53",
   "s54"
  ],
  "range": "55–56"
 },
 {
  "id": "Q9.28",
  "group": 4,
  "title": "Two fair sources",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Extension",
  "exercise": 28,
  "question": "What happens when a Hadamard precedes detection of a fair mixture of the basis states?",
  "answer": "Either preparation gives a fair final bit. A fixed plus state instead gives zero every time.",
  "keys": [
   "s55",
   "s56"
  ],
  "range": "57–58"
 },
 {
  "id": "Q9.29",
  "group": 4,
  "title": "An intermediate meter",
  "page": 59,
  "end": 60,
  "figure": 59,
  "tag": "Circuit",
  "exercise": 29,
  "question": "Start in ket zero and apply H. Measure in the computational basis, discard the bit and apply H again. Find P(1).",
  "answer": "The meter leaves ket zero or ket one with equal probability. Each gives P(1) = 1/2 after H. Averaging the two branches gives 1/2.",
  "keys": [
   "s57",
   "s58"
  ],
  "range": "59–60"
 },
 {
  "id": "Q9.30",
  "group": 4,
  "title": "Three experiments",
  "page": 61,
  "end": 62,
  "figure": 62,
  "tag": "Circuit",
  "exercise": 30,
  "question": "Starting in ket zero, find P(1) for HH, HZH and HMH. M is a measurement in the computational basis with its result ignored.",
  "answer": "HH restores zero. HZH exchanges zero and one. HMH gives a fair bit. The probabilities are 0, 1 and 1/2 respectively.",
  "keys": [
   "s59",
   "s60"
  ],
  "range": "61–62"
 },
 {
  "id": "Q9.31",
  "group": 4,
  "title": "An adjustable phase",
  "page": 63,
  "end": 65,
  "figure": 65,
  "tag": "Circuit",
  "exercise": 31,
  "question": "Starting in ket zero, apply H, a phase shift φ on the lower amplitude and H again. What is P(1)?",
  "answer": "The lower amplitude is (1−exp(iφ))/2. Its squared modulus gives (1−cos φ)/2.",
  "keys": [
   "s61",
   "s62",
   "s63"
  ],
  "range": "63–65"
 },
 {
  "id": "Q9.32",
  "group": 4,
  "title": "Phase ambiguity",
  "page": 66,
  "end": 67,
  "figure": 67,
  "tag": "Extension",
  "exercise": 32,
  "question": "A phase φ between two Hadamards gives P(1) = 1/4 from ket zero. Which extra setting distinguishes the two possible angles in one turn?",
  "answer": "The angles are 60° and 300°. Insert an inverse quarter turn before the final H. Then P(1) = (1−sin φ)/2, about 0.067 and 0.933 respectively.",
  "keys": [
   "s64",
   "s65"
  ],
  "range": "66–67"
 },
 {
  "id": "Q9.33",
  "group": 5,
  "title": "Three settings",
  "page": 68,
  "end": 69,
  "figure": 69,
  "tag": "Worked example",
  "exercise": 33,
  "question": "The upper and lower amplitudes are a and b. How can we measure the real and imaginary parts of the product of the conjugate of a with b?",
  "answer": "Use independent preparations and compute P(0) − P(1) in each setting. H gives twice the real part. An inverse quarter turn followed by H gives twice the imaginary part.",
  "keys": [
   "s66",
   "s67"
  ],
  "range": "68–69"
 },
 {
  "id": "Q9.34",
  "group": 5,
  "title": "Reconstructing a state",
  "page": 70,
  "end": 71,
  "figure": 71,
  "tag": "Extension",
  "exercise": 34,
  "question": "What state has contrasts x = 0, y = 0.96 and z = −0.28?",
  "answer": "Taking a positive upper amplitude gives 0.6 and 0.8i. Multiplying both by a common phase preserves the contrasts.",
  "keys": [
   "s68",
   "s69"
  ],
  "range": "70–71"
 },
 {
  "id": "Q9.35",
  "group": 5,
  "title": "The Bloch sphere",
  "page": 72,
  "end": 73,
  "figure": 72,
  "tag": "Worked example",
  "exercise": 35,
  "question": "Can a pure qubit have three zero contrasts?",
  "answer": "No. Their squared sum must be one for a pure state. An equal mixture of the two basis states gives three zero contrasts.",
  "keys": [
   "s70",
   "s71"
  ],
  "range": "72–73"
 },
 {
  "id": "Q9.36",
  "group": 5,
  "title": "Sampling and phase",
  "page": 74,
  "end": 75,
  "figure": 75,
  "tag": "Core",
  "exercise": 36,
  "question": "In 100 trials per setting, the counts of ones for x, y and z are 0, 47 and 48. Are the resulting contrasts a physical state?",
  "answer": "The estimates are 1, 0.06 and 0.04. Their squared length is 1.0052, outside the unit ball. Sampling fluctuations can produce such a record. Exact state contrasts have squared length at most one.",
  "keys": [
   "s72",
   "s73"
  ],
  "range": "74–75"
 },
 {
  "id": "Q9.37",
  "group": 5,
  "title": "A real rotation",
  "page": 76,
  "end": 77,
  "figure": 77,
  "tag": "Circuit",
  "exercise": 37,
  "question": "From ket zero, a y rotation by π/3 and a phase of π/3 between two Hadamards both give P(1) = 1/4. Do they prepare the same state?",
  "answer": "The y rotation gives two positive real entries. In the phase circuit the ratio of lower to upper amplitude is −i/√3. A common phase cannot remove that difference.",
  "keys": [
   "s74",
   "s75"
  ],
  "range": "76–77"
 },
 {
  "id": "Q9.38",
  "group": 5,
  "title": "Stock as a probability",
  "page": 78,
  "end": 79,
  "figure": 78,
  "tag": "Core",
  "exercise": 38,
  "question": "Which angle represents 150 fish at capacity 600?",
  "answer": "The target probability is 1/4. Its positive square root is 1/2, so the principal rotation angle is π/3.",
  "keys": [
   "s76",
   "s77"
  ],
  "range": "78–79"
 },
 {
  "id": "Q9.39",
  "group": 5,
  "title": "Precision in fish",
  "page": 80,
  "end": 81,
  "figure": 81,
  "tag": "Core",
  "exercise": 39,
  "question": "With capacity 600 fish, how many fresh preparations give a sampling standard deviation of at most five fish at stock 150? How many cover every stock?",
  "answer": "The variance is 600²p(1−p)/n. At p = 1/4 it takes 2,700 preparations. The maximum at p = 1/2 requires 3,600. These are limits on standard deviation.",
  "keys": [
   "s78",
   "s79"
  ],
  "range": "80–81"
 },
 {
  "id": "Q9.40",
  "group": 5,
  "title": "A time-dependent angle",
  "page": 82,
  "end": 83,
  "figure": 82,
  "tag": "Extension",
  "exercise": 40,
  "question": "A logistic stock starts at 150 fish with capacity 600 and annual growth rate 1. Which initial slope must the circuit reproduce?",
  "answer": "The fraction starts at 1/4 and grows at (1/4)(3/4) = 3/16 per year. Multiplying by 600 gives 112.5 fish per year.",
  "keys": [
   "s80",
   "s81"
  ],
  "range": "82–83"
 },
 {
  "id": "E9.03",
  "group": 6,
  "title": "A conjugate product",
  "page": 84,
  "end": 84,
  "figure": 84,
  "tag": "Problem class",
  "exercise": 3,
  "question": "A lower amplitude is (2−i)/3. How large must the upper amplitude be?",
  "answer": "The lower probability is 5/9. The upper probability is 4/9, so its magnitude must be 2/3.",
  "keys": [
   "e3"
  ],
  "range": "84"
 },
 {
  "id": "E9.05",
  "group": 6,
  "title": "Normalising a pair",
  "page": 85,
  "end": 85,
  "figure": 85,
  "tag": "Problem class",
  "exercise": 5,
  "question": "How do you normalise the entries 1+i and 2i?",
  "answer": "Divide both by √6. Their squared moduli become 1/3 and 2/3.",
  "keys": [
   "e5"
  ],
  "range": "85"
 },
 {
  "id": "E9.07",
  "group": 6,
  "title": "Four real columns",
  "page": 86,
  "end": 86,
  "figure": 86,
  "tag": "Problem class",
  "exercise": 7,
  "question": "How many physically distinct states with real amplitudes give P(1) = 1/4?",
  "answer": "Four signed columns form two pairs related by a global minus sign. Two physically distinct states remain.",
  "keys": [
   "e7"
  ],
  "range": "86"
 },
 {
  "id": "E9.08",
  "group": 6,
  "title": "Removing a phase",
  "page": 87,
  "end": 87,
  "figure": 87,
  "tag": "Problem class",
  "exercise": 8,
  "question": "How can the pair (i,−1)/√2 acquire a real positive upper entry?",
  "answer": "Multiply both entries by −i. The pair becomes (1,i)/√2 without changing the state.",
  "keys": [
   "e8"
  ],
  "range": "87"
 },
 {
  "id": "E9.11",
  "group": 6,
  "title": "Agreement under three protocols",
  "page": 88,
  "end": 88,
  "figure": 88,
  "tag": "Problem class",
  "exercise": 11,
  "question": "At p = 1/4, which gives agreement with probability 5/8 across two readings, a repeat, a fresh preparation or a swap?",
  "answer": "Independent preparations give (3/4)² + (1/4)² = 5/8. A repeat gives agreement with certainty and a swap gives disagreement with certainty.",
  "keys": [
   "e11"
  ],
  "range": "88"
 },
 {
  "id": "E9.12",
  "group": 6,
  "title": "Exactly one success",
  "page": 89,
  "end": 89,
  "figure": 89,
  "tag": "Problem class",
  "exercise": 12,
  "question": "In three independent trials at p = 1/4, compare the probability of exactly one success with that of at least one.",
  "answer": "Three records contribute 9/64 each, giving 27/64 for exactly one. Subtract the probability of no successes from one to obtain 1 − 27/64 = 37/64 for at least one.",
  "keys": [
   "e12"
  ],
  "range": "89"
 },
 {
  "id": "E9.15",
  "group": 6,
  "title": "One preparation read repeatedly",
  "page": 90,
  "end": 90,
  "figure": 90,
  "tag": "Problem class",
  "exercise": 15,
  "question": "At p = 1/4, by what factor does the count variance increase if 100 immediate readings of one preparation replace 100 independent trials?",
  "answer": "The variance rises from 18.75 to 1,875. Repeating the same bit multiplies its variance by 100², while summing independent bits multiplies it by 100. The ratio is 100.",
  "keys": [
   "e15"
  ],
  "range": "90"
 },
 {
  "id": "E9.18",
  "group": 6,
  "title": "Two unit columns",
  "page": 91,
  "end": 91,
  "figure": 91,
  "tag": "Problem class",
  "exercise": 18,
  "question": "Which input can expose a gate with identical columns?",
  "answer": "The minus state subtracts the two columns, giving a zero vector in violation of norm preservation.",
  "keys": [
   "e18"
  ],
  "range": "91"
 },
 {
  "id": "E9.20",
  "group": 6,
  "title": "Global and relative signs",
  "page": 92,
  "end": 92,
  "figure": 92,
  "tag": "Problem class",
  "exercise": 20,
  "question": "Does a phase flip change ket one and ket plus in the same way?",
  "answer": "Ket one gains a global sign. Ket plus becomes the orthogonal minus state.",
  "keys": [
   "e20"
  ],
  "range": "92"
 },
 {
  "id": "E9.21",
  "group": 6,
  "title": "Unequal amplitudes",
  "page": 93,
  "end": 93,
  "figure": 93,
  "tag": "Problem class",
  "exercise": 21,
  "question": "What happens when H acts on the real pair (3,4)/5?",
  "answer": "The two amplitudes become 7/(5√2) and −1/(5√2). The probabilities are 49/50 and 1/50.",
  "keys": [
   "e21"
  ],
  "range": "93"
 },
 {
  "id": "E9.23",
  "group": 6,
  "title": "Order visible at the detector",
  "page": 94,
  "end": 94,
  "figure": 94,
  "tag": "Problem class",
  "exercise": 23,
  "question": "Start in ket zero. With letters in time order, compare XHH and HXH.",
  "answer": "XH prepares minus and HX prepares plus. The last H converts these into ket one and ket zero respectively.",
  "keys": [
   "e23"
  ],
  "range": "94"
 },
 {
  "id": "E9.26",
  "group": 6,
  "title": "An inserted phase flip",
  "page": 95,
  "end": 95,
  "figure": 95,
  "tag": "Problem class",
  "exercise": 26,
  "question": "Starting from one, which circuit flips the bit, HIH or HZH?",
  "answer": "HIH leaves one unchanged. HZH acts as X and returns zero.",
  "keys": [
   "e26"
  ],
  "range": "95"
 },
 {
  "id": "E9.29",
  "group": 6,
  "title": "An ignored measurement",
  "page": 96,
  "end": 96,
  "figure": 96,
  "tag": "Problem class",
  "exercise": 29,
  "question": "The first measurement has P(0) = 0.8. Apply H to the recorded basis state and measure again. What is P(1)?",
  "answer": "The final bit is fair in each branch. The weighted average is 0.8/2 + 0.2/2 = 1/2.",
  "keys": [
   "e29"
  ],
  "range": "96"
 },
 {
  "id": "E9.32",
  "group": 6,
  "title": "Resolving an ambiguous phase",
  "page": 97,
  "end": 97,
  "figure": 97,
  "tag": "Problem class",
  "exercise": 32,
  "question": "A phase has cosine 1/2 and negative sine. Which phase fits within a full turn?",
  "answer": "The negative sine selects 300°, or 5π/3 radians.",
  "keys": [
   "e32"
  ],
  "range": "97"
 },
 {
  "id": "E9.34",
  "group": 6,
  "title": "A state from three differences",
  "page": 98,
  "end": 98,
  "figure": 98,
  "tag": "Problem class",
  "exercise": 34,
  "question": "The x, y and z contrasts are 0, 0.96 and −0.28. Recover a pure state with positive upper entry.",
  "answer": "The upper entry is √((1−0.28)/2) = 0.6. Divide 0.96i by 1.2 to recover 0.8i as the lower entry.",
  "keys": [
   "e34"
  ],
  "range": "98"
 },
 {
  "id": "E9.40",
  "group": 6,
  "title": "Matching the initial slope",
  "page": 99,
  "end": 99,
  "figure": 99,
  "tag": "Problem class",
  "exercise": 40,
  "question": "The fraction sin²(θ/2) starts at 1/4 with slope 3/16 per year. Find the initial angular speed on the principal branch and the stock slope at capacity 600.",
  "answer": "At θ = π/3 the derivative with respect to θ is √3/4. Dividing 3/16 by this derivative gives √3/4 radians per year. The stock slope is 600 × 3/16 = 112.5 fish per year.",
  "keys": [
   "e40"
  ],
  "range": "99"
 }
];
