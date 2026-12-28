const topics = [
 {
  "id": "M5.49",
  "group": 1,
  "title": "Two tanks and two fluxes",
  "page": 3,
  "end": 4,
  "figure": 4,
  "tag": "Worked example",
  "exercise": 1,
  "question": "If both pumps move 10 litres per minute, why does one tank lose dye?",
  "answer": "The initial concentrations are 0.08 and 0.02 grams per litre. The two dye fluxes are 0.8 and 0.2 grams per minute, so A loses 0.6.",
  "keys": [
   "water",
   "flux"
  ],
  "range": "3–4"
 },
 {
  "id": "M5.01",
  "group": 1,
  "title": "A channel between two lakes",
  "page": 5,
  "end": 6,
  "figure": 6,
  "tag": "Worked example",
  "exercise": 2,
  "question": "If 20 fish per year move from B to A on balance, how does migration change the initial total rate?",
  "answer": "It adds 20 to A and subtracts 20 from B. The rates become 7.5 and −12.5 fish per year. Their sum is still −5.",
  "keys": [
   "502",
   "503"
  ],
  "range": "5–6"
 },
 {
  "id": "M5.02",
  "group": 1,
  "title": "Choosing a state",
  "page": 7,
  "end": 8,
  "figure": 8,
  "tag": "Core",
  "exercise": 2,
  "question": "Can the total of 400 fish determine its own derivative?",
  "answer": "No. A split of 200 and 200 gives zero change. A split of 150 and 250 gives a loss of five fish per year under the same rules.",
  "keys": [
   "505",
   "506"
  ],
  "range": "7–8"
 },
 {
  "id": "M5.03",
  "group": 1,
  "title": "Two connected reserves",
  "page": 9,
  "end": 10,
  "figure": 10,
  "tag": "Worked example",
  "exercise": 3,
  "question": "With 800 animals in the west and 200 in the east, what are the gross and net westward flows?",
  "answer": "Eight animals per year enter the west and 48 leave it. The net westward rate is −40 animals per year.",
  "keys": [
   "507",
   "508"
  ],
  "range": "9–10"
 },
 {
  "id": "M5.04",
  "group": 1,
  "title": "Life stages and losses",
  "page": 11,
  "end": 12,
  "figure": 12,
  "tag": "Worked example",
  "exercise": 4,
  "question": "How can the adult count rise by 240 per year while the whole cohort shrinks?",
  "answer": "Maturation transfers 240 juveniles per year into adulthood at the start. Only mortality changes the total, initially by −120 per year.",
  "keys": [
   "509",
   "510"
  ],
  "range": "11–12"
 },
 {
  "id": "M5.05",
  "group": 1,
  "title": "Reading a matrix by columns",
  "page": 13,
  "end": 14,
  "figure": 14,
  "tag": "Core",
  "exercise": 4,
  "question": "Where does the rate of maturation appear in the juvenile column?",
  "answer": "It contributes −0.4 to the juvenile row and +0.4 to the adult row. The additional juvenile mortality of 0.2 makes the diagonal entry −0.6.",
  "keys": [
   "511",
   "512"
  ],
  "range": "13–14"
 },
 {
  "id": "M5.06",
  "group": 1,
  "title": "Inputs and interactions",
  "page": 15,
  "end": 16,
  "figure": 16,
  "tag": "Core",
  "exercise": 4,
  "question": "Does a seasonal rate make the reserve equations nonlinear?",
  "answer": "A prescribed rate depending only on time still multiplies the state linearly. A rate depending on the current population can produce a nonlinear term.",
  "keys": [
   "513",
   "514"
  ],
  "range": "15–16"
 },
 {
  "id": "M5.09",
  "group": 1,
  "title": "Superposition and independence",
  "page": 17,
  "end": 18,
  "figure": 18,
  "tag": "Core",
  "exercise": 5,
  "question": "Why do two trajectories on the same line fail to describe every initial state?",
  "answer": "Their initial vectors span only one direction. No choice of coefficients can reach an initial vector outside that line.",
  "keys": [
   "519",
   "520"
  ],
  "range": "17–18"
 },
 {
  "id": "M5.10",
  "group": 1,
  "title": "A particular solution",
  "page": 19,
  "end": 20,
  "figure": 20,
  "tag": "Worked example",
  "exercise": 5,
  "question": "If two solutions have the same input, what equation does their difference satisfy?",
  "answer": "Subtract their equations. The inputs cancel and the difference z solves z′ = Mz.",
  "keys": [
   "521",
   "522"
  ],
  "range": "19–20"
 },
 {
  "id": "M5.11",
  "group": 1,
  "title": "Exponential solutions",
  "page": 21,
  "end": 22,
  "figure": 22,
  "tag": "Core",
  "exercise": 5,
  "question": "Why is the zero vector excluded as an eigenvector?",
  "answer": "Every matrix maps zero to zero. That identity imposes no condition on the growth rate and supplies no direction for a solution.",
  "keys": [
   "523",
   "524"
  ],
  "range": "21–22"
 },
 {
  "id": "M5.12",
  "group": 1,
  "title": "A growing and a decaying mode",
  "page": 23,
  "end": 24,
  "figure": 24,
  "tag": "Worked example",
  "exercise": 6,
  "question": "For the matrix with rows (4, 2) and (3, −1), which direction decays?",
  "answer": "Multiplying (1, −3) by the matrix gives (−2, 6), which is −2 times the original vector. Its amplitude decays as exp(−2t).",
  "keys": [
   "525",
   "526"
  ],
  "range": "23–24"
 },
 {
  "id": "M5.50",
  "group": 1,
  "title": "Fitting a saddle trajectory",
  "page": 25,
  "end": 26,
  "figure": 26,
  "tag": "Worked example",
  "exercise": 6,
  "question": "When does the solution from (5, −1) meet the horizontal axis?",
  "answer": "The growing and decaying coefficients are 2 and 1. Set 2 exp(5t) = 3 exp(−2t). The crossing is at ln(3/2)/7.",
  "keys": [
   "fit",
   "turn"
  ],
  "range": "25–26"
 },
 {
  "id": "M5.13",
  "group": 1,
  "title": "Checking the third mode",
  "page": 27,
  "end": 28,
  "figure": 28,
  "tag": "Worked example",
  "exercise": 7,
  "question": "For the matrix on slide 20, why does (2, 0, 1) fail at λ = 3?",
  "answer": "The middle component of the product is −4. It must be zero. Replacing the last entry by −1 makes the two terms cancel.",
  "keys": [
   "527",
   "528"
  ],
  "range": "27–28"
 },
 {
  "id": "M5.14",
  "group": 1,
  "title": "Resolving the reserve counts",
  "page": 29,
  "end": 30,
  "figure": 30,
  "tag": "Worked example",
  "exercise": 3,
  "question": "How much of (800, 200) lies in the decaying direction (1, −1)?",
  "answer": "Subtract the equilibrium (400, 600). The difference is (400, −400), so its coefficient is 400.",
  "keys": [
   "529",
   "530"
  ],
  "range": "29–30"
 },
 {
  "id": "M5.15",
  "group": 1,
  "title": "Timing the redistribution",
  "page": 31,
  "end": 32,
  "figure": 32,
  "tag": "Worked example",
  "exercise": 8,
  "question": "When is the western excess one quarter of its initial value?",
  "answer": "Solve exp(−0.1t) = 1/4 to obtain 10 ln 4, about 13.86 years. West then holds 500 animals.",
  "keys": [
   "531",
   "532"
  ],
  "range": "31–32"
 },
 {
  "id": "M5.16",
  "group": 1,
  "title": "The matrix exponential",
  "page": 33,
  "end": 34,
  "figure": 34,
  "tag": "Core",
  "exercise": 19,
  "question": "For constant M, what is the initial value of the matrix exponential and what is its derivative at zero?",
  "answer": "The constant term is the identity matrix and the linear term is tM. Hence the initial value is I and the initial derivative is M.",
  "keys": [
   "533",
   "534"
  ],
  "range": "33–34"
 },
 {
  "id": "M5.17",
  "group": 2,
  "title": "Reading a phase portrait",
  "page": 35,
  "end": 36,
  "figure": 36,
  "tag": "Core",
  "exercise": 9,
  "question": "What distinguishes a point in the phase plane from a point on a time series?",
  "answer": "A phase point records both state coordinates at one instant. Time is implicit and arrows indicate increasing time.",
  "keys": [
   "535",
   "536"
  ],
  "range": "35–36"
 },
 {
  "id": "M5.18",
  "group": 2,
  "title": "Nullclines and equilibria",
  "page": 37,
  "end": 38,
  "figure": 38,
  "tag": "Core",
  "exercise": 9,
  "question": "At a point with x′ = 0 and y′ positive, which way does the trajectory move?",
  "answer": "The velocity has no horizontal component. It points straight up at that instant.",
  "keys": [
   "537",
   "538"
  ],
  "range": "37–38"
 },
 {
  "id": "M5.19",
  "group": 2,
  "title": "Stable and unstable nodes",
  "page": 39,
  "end": 40,
  "figure": 40,
  "tag": "Core",
  "exercise": 10,
  "question": "For x′ = −3x and y′ = −y, what is the final approach direction when y starts nonzero?",
  "answer": "The ratio x/y decays by a factor exp(−2t). The path becomes tangent to the vertical axis at the origin.",
  "keys": [
   "539",
   "540"
  ],
  "range": "39–40"
 },
 {
  "id": "M5.20",
  "group": 2,
  "title": "The two directions of a saddle",
  "page": 41,
  "end": 42,
  "figure": 42,
  "tag": "Worked example",
  "exercise": 10,
  "question": "For x′ = 5x and y′ = −2y, which initial states reach the origin in the limit?",
  "answer": "Exactly those with x₀ = 0. Every nonzero horizontal component grows exponentially.",
  "keys": [
   "541",
   "542"
  ],
  "range": "41–42"
 },
 {
  "id": "M5.21",
  "group": 2,
  "title": "Initial data near a saddle",
  "page": 43,
  "end": 44,
  "figure": 44,
  "tag": "Core",
  "exercise": 10,
  "question": "If the growing coefficient is 0.001 and the decaying coefficient is 1, when are their magnitudes equal?",
  "answer": "Solve 0.001 exp(5t) = exp(−2t). The crossing is at ln(1000)/7, roughly 0.987 time units.",
  "keys": [
   "543",
   "544"
  ],
  "range": "43–44"
 },
 {
  "id": "M5.22",
  "group": 2,
  "title": "Complex conjugate modes",
  "page": 45,
  "end": 46,
  "figure": 46,
  "tag": "Core",
  "exercise": 11,
  "question": "What does an eigenvalue 4 + 3i tell us about the corresponding exponential?",
  "answer": "Its modulus grows as exp(4t) and its phase advances by three radians per time unit. A full turn takes 2π/3 time units.",
  "keys": [
   "545",
   "546"
  ],
  "range": "45–46"
 },
 {
  "id": "M5.23",
  "group": 2,
  "title": "Two real solutions",
  "page": 47,
  "end": 48,
  "figure": 48,
  "tag": "Worked example",
  "exercise": 11,
  "question": "What are the two initial vectors obtained from the real and imaginary parts of (1, i)?",
  "answer": "They are (1, 0) and (0, 1). They already form a basis, so both real solutions are needed.",
  "keys": [
   "547",
   "548"
  ],
  "range": "47–48"
 },
 {
  "id": "M5.24",
  "group": 2,
  "title": "Spirals and centres",
  "page": 49,
  "end": 50,
  "figure": 50,
  "tag": "Core",
  "exercise": 12,
  "question": "Which parameter changes a centre into a stable spiral for z′ = (a + 3i)z?",
  "answer": "Any negative a makes the radius decay as exp(at). The angular frequency stays at three.",
  "keys": [
   "549",
   "550"
  ],
  "range": "49–50"
 },
 {
  "id": "M5.25",
  "group": 2,
  "title": "A repeated root",
  "page": 51,
  "end": 52,
  "figure": 52,
  "tag": "Core",
  "exercise": 13,
  "question": "Do two equal eigenvalues always produce a factor of t?",
  "answer": "No. A scalar multiple of the identity has two independent directions in the plane. A defective matrix has only one and requires a second construction.",
  "keys": [
   "551",
   "552"
  ],
  "range": "51–52"
 },
 {
  "id": "M5.26",
  "group": 2,
  "title": "The missing direction",
  "page": 53,
  "end": 54,
  "figure": 54,
  "tag": "Worked example",
  "exercise": 13,
  "question": "For H on slide 51, what does (H + 0.4I) do to (1, 0)?",
  "answer": "It returns (0, 0.3). Applying the same matrix once more gives zero.",
  "keys": [
   "553",
   "554"
  ],
  "range": "53–54"
 },
 {
  "id": "M5.27",
  "group": 2,
  "title": "Approaching equal rates",
  "page": 55,
  "end": 56,
  "figure": 56,
  "tag": "Extension",
  "exercise": 13,
  "question": "What limit replaces (1 − exp(−ht))/h as h tends to zero?",
  "answer": "For fixed t, the exponential expansion gives t. The limit generates the factor multiplying the common exponential.",
  "keys": [
   "555",
   "556"
  ],
  "range": "55–56"
 },
 {
  "id": "M5.28",
  "group": 2,
  "title": "Trace and determinant",
  "page": 57,
  "end": 58,
  "figure": 58,
  "tag": "Core",
  "exercise": 14,
  "question": "A matrix has trace −4 and determinant 3. What type of equilibrium does it have?",
  "answer": "The polynomial is λ² + 4λ + 3. The roots are −1 and −3, so the origin is a stable node.",
  "keys": [
   "557",
   "558"
  ],
  "range": "57–58"
 },
 {
  "id": "M5.29",
  "group": 2,
  "title": "Moving across the diagram",
  "page": 59,
  "end": 60,
  "figure": 60,
  "tag": "Core",
  "exercise": 14,
  "question": "What happens at a = 0 in the family with eigenvalues a ± 3i?",
  "answer": "The trace vanishes and the determinant is nine. The linear motion is periodic with period 2π/3.",
  "keys": [
   "559",
   "560"
  ],
  "range": "59–60"
 },
 {
  "id": "M5.30",
  "group": 2,
  "title": "A chance to classify a system",
  "page": 61,
  "end": 62,
  "figure": 62,
  "tag": "Worked example",
  "exercise": 17,
  "question": "For the matrix with rows (−2, 1) and (−5, 2), what are the trace and determinant?",
  "answer": "They are zero and one. The eigenvalues are ±i and every nonzero orbit is a closed ellipse.",
  "keys": [
   "561",
   "562"
  ],
  "range": "61–62"
 },
 {
  "id": "M5.31",
  "group": 2,
  "title": "Transient growth",
  "page": 63,
  "end": 64,
  "figure": 64,
  "tag": "Worked example",
  "exercise": 15,
  "question": "If both modes decay, must every component decrease from the start?",
  "answer": "No. Transfer from a large component can make another component rise temporarily. In the example the receiving component peaks at ln 2.",
  "keys": [
   "563",
   "564"
  ],
  "range": "63–64"
 },
 {
  "id": "M5.32",
  "group": 2,
  "title": "From slopes to a Jacobian",
  "page": 65,
  "end": 66,
  "figure": 66,
  "tag": "Extension",
  "exercise": 16,
  "question": "For a single lake with f(N) = 0.6N − 0.001N² − 80, what are the slopes at 200 and 400?",
  "answer": "The derivative is 0.6 − 0.002N. It gives +0.2 at the lower threshold and −0.2 at the upper equilibrium.",
  "keys": [
   "565",
   "566"
  ],
  "range": "65–66"
 },
 {
  "id": "M5.07",
  "group": 3,
  "title": "From order two to dimension two",
  "page": 67,
  "end": 68,
  "figure": 68,
  "tag": "Core",
  "exercise": 16,
  "question": "What initial state corresponds to y(0) = 3 and y′(0) = −1?",
  "answer": "Using position followed by velocity gives the column (3, −1). The first equation must read x₁′ = x₂.",
  "keys": [
   "515",
   "516"
  ],
  "range": "67–68"
 },
 {
  "id": "M5.08",
  "group": 3,
  "title": "Recovering a second-order law",
  "page": 69,
  "end": 70,
  "figure": 70,
  "tag": "Worked example",
  "exercise": 4,
  "question": "Why must we specify the initial derivative when we eliminate the juveniles?",
  "answer": "The adult count alone loses the juvenile count. Recover the missing datum from A′(0) = 0.4J(0) − 0.2A(0).",
  "keys": [
   "517",
   "518"
  ],
  "range": "69–70"
 },
 {
  "id": "M5.51",
  "group": 3,
  "title": "A free oscillator",
  "page": 71,
  "end": 72,
  "figure": 71,
  "tag": "Core",
  "exercise": 17,
  "question": "Which way does the state leave (1, 0) in the plane of position and velocity?",
  "answer": "The field there is (0, −4). It points downwards along the ellipse 4x² + v² = 4.",
  "keys": [
   "clock",
   "energy"
  ],
  "range": "71–72"
 },
 {
  "id": "M5.52",
  "group": 3,
  "title": "Basis solutions and drag",
  "page": 73,
  "end": 74,
  "figure": 74,
  "tag": "Core",
  "exercise": 18,
  "question": "Why is the first column of the evolution matrix enough for a release from (1, 0)?",
  "answer": "This initial state is the first basis vector. Its trajectory is the first column. At a quarter period it reaches (0, −2).",
  "keys": [
   "prop",
   "diss"
  ],
  "range": "73–74"
 },
 {
  "id": "M5.53",
  "group": 3,
  "title": "A kick and a continuous input",
  "page": 75,
  "end": 76,
  "figure": 75,
  "tag": "Core",
  "exercise": 19,
  "question": "Where does the factor one half in the displacement response come from?",
  "answer": "Differentiating sin(2t) gives 2 cos(2t). The initial velocity will be one if the factor is one half.",
  "keys": [
   "kick",
   "drive"
  ],
  "range": "75–76"
 },
 {
  "id": "M5.54",
  "group": 3,
  "title": "Resonance and observation times",
  "page": 77,
  "end": 78,
  "figure": 78,
  "tag": "Worked example",
  "exercise": 20,
  "question": "Which observation distinguishes the resonant motion from rest at multiples of π/2?",
  "answer": "The velocities are (−1)ⁿ nπ/4. The displacement vanishes at every one of these times.",
  "keys": [
   "res",
   "sample"
  ],
  "range": "77–78"
 },
 {
  "id": "M5.55",
  "group": 3,
  "title": "A forward Euler step",
  "page": 79,
  "end": 80,
  "figure": 80,
  "tag": "Extension",
  "exercise": 21,
  "question": "How can a numerical orbit move outwards while the exact orbit closes?",
  "answer": "A tangent step multiplies energy by 1 + 4h². Repeating n steps multiplies energy by the nth power of that factor.",
  "keys": [
   "step",
   "fixedtime"
  ],
  "range": "79–80"
 },
 {
  "id": "M5.40",
  "group": 3,
  "title": "Seasonal arrivals",
  "page": 81,
  "end": 82,
  "figure": 82,
  "tag": "Worked example",
  "exercise": 22,
  "question": "If the mean arrival rate is 60 per year and the per capita exit rate is 0.5 per year, what is the long-run annual mean count?",
  "answer": "Over one complete periodic year the net change vanishes. The mean count is 60/0.5 = 120.",
  "keys": [
   "581",
   "582"
  ],
  "range": "81–82"
 },
 {
  "id": "M5.56",
  "group": 4,
  "title": "Total mass and contrast",
  "page": 83,
  "end": 84,
  "figure": 84,
  "tag": "Core",
  "exercise": 23,
  "question": "When does the mass gap first fall to one gram?",
  "answer": "The gap is 6 exp(−0.2t). Its first passage to one gram occurs after 5 ln 6 minutes.",
  "keys": [
   "sum",
   "recover"
  ],
  "range": "83–84"
 },
 {
  "id": "M5.57",
  "group": 4,
  "title": "Estimating the pump rate",
  "page": 85,
  "end": 86,
  "figure": 85,
  "tag": "Worked example",
  "exercise": 24,
  "question": "What does a four-minute half-life tell us for two equal 100-litre tanks?",
  "answer": "Twice the rate constant is ln 2 divided by four minutes. Each pump carries 100 ln(2)/8 litres per minute.",
  "keys": [
   "half",
   "unequal"
  ],
  "range": "85–86"
 },
 {
  "id": "M5.58",
  "group": 4,
  "title": "What a sensor can identify",
  "page": 87,
  "end": 88,
  "figure": 88,
  "tag": "Extension",
  "exercise": 26,
  "question": "Can a perfect record of total mass identify the two rates?",
  "answer": "All rates give the same total. Instead measure the equilibrium fraction in one tank and how quickly its deviation decays.",
  "keys": [
   "infer",
   "hidden"
  ],
  "range": "87–88"
 },
 {
  "id": "M5.59",
  "group": 4,
  "title": "An external drain",
  "page": 89,
  "end": 90,
  "figure": 90,
  "tag": "Extension",
  "exercise": 27,
  "question": "Which column sum records the outlet from tank B?",
  "answer": "The second column sums to −0.05 per minute. All transfers internal to the pair cancel.",
  "keys": [
   "leak",
   "drain"
  ],
  "range": "89–90"
 },
 {
  "id": "M5.33",
  "group": 4,
  "title": "Three tanks in series",
  "page": 91,
  "end": 92,
  "figure": 92,
  "tag": "Extension",
  "exercise": 28,
  "question": "Why does the rate constant for a tank equal the flow divided by the volume?",
  "answer": "The outflow carries the current concentration x/V. Multiplying by the volume flow r gives the salt flux rx/V, so r/V is a rate per minute.",
  "keys": [
   "567",
   "568"
  ],
  "range": "91–92"
 },
 {
  "id": "M5.34",
  "group": 4,
  "title": "Delayed peaks in an open chain",
  "page": 93,
  "end": 94,
  "figure": 94,
  "tag": "Worked example",
  "exercise": 28,
  "question": "At the peak in tank 3, how do the two masses in tanks 2 and 3 compare?",
  "answer": "The balance 0.25x₂ = 0.20x₃ gives x₃ = 1.25x₂. Equal fluxes need not mean equal masses.",
  "keys": [
   "569",
   "570"
  ],
  "range": "93–94"
 },
 {
  "id": "M5.35",
  "group": 4,
  "title": "Closing the circuit",
  "page": 95,
  "end": 96,
  "figure": 96,
  "tag": "Extension",
  "exercise": 25,
  "question": "If the closed system contains 15 pounds and volumes are 50, 25 and 50 gallons, what is the equilibrium distribution?",
  "answer": "At equilibrium the concentration is 15/125 = 0.12 pounds per gallon throughout. The three masses are 6, 3 and 6 pounds.",
  "keys": [
   "571",
   "572"
  ],
  "range": "95–96"
 },
 {
  "id": "M5.36",
  "group": 4,
  "title": "Three connected habitats",
  "page": 97,
  "end": 98,
  "figure": 98,
  "tag": "Extension",
  "exercise": 29,
  "question": "A line of three habitats has symmetric movement at rate 0.1 along each edge. What is the equilibrium for 900 animals?",
  "answer": "Equal neighbouring counts give zero net movement on each edge. The equilibrium is (300, 300, 300).",
  "keys": [
   "573",
   "574"
  ],
  "range": "97–98"
 },
 {
  "id": "M5.37",
  "group": 4,
  "title": "Where to release animals",
  "page": 99,
  "end": 100,
  "figure": 100,
  "tag": "Worked example",
  "exercise": 29,
  "question": "What initial redistribution isolates the fast mode while keeping 900 animals?",
  "answer": "For example, start at (200, 500, 200). Subtracting (300, 300, 300) leaves 100 times (−1, 2, −1).",
  "keys": [
   "575",
   "576"
  ],
  "range": "99–100"
 },
 {
  "id": "M5.38",
  "group": 4,
  "title": "Adding reproduction",
  "page": 101,
  "end": 102,
  "figure": 102,
  "tag": "Extension",
  "exercise": 30,
  "question": "What birth rate per adult balances mortality for a population with twice as many adults as juveniles?",
  "answer": "With A = 2J, births bA must equal 0.2(J + A). Hence b = 0.3 per year.",
  "keys": [
   "577",
   "578"
  ],
  "range": "101–102"
 },
 {
  "id": "M5.39",
  "group": 4,
  "title": "Persistence and composition",
  "page": 103,
  "end": 104,
  "figure": 104,
  "tag": "Worked example",
  "exercise": 31,
  "question": "At b = 0.3, which weighted count stays constant even while the total changes?",
  "answer": "Differentiate 2J + 3A. The coefficients of J and A both cancel. This conserved quantity fixes the final level.",
  "keys": [
   "579",
   "580"
  ],
  "range": "103–104"
 },
 {
  "id": "M5.45",
  "group": 4,
  "title": "The lake equilibrium",
  "page": 105,
  "end": 106,
  "figure": 106,
  "tag": "Core",
  "exercise": 2,
  "question": "Why is (200, 200) an equilibrium even when fish move between lakes?",
  "answer": "At 200 fish recruitment equals the catch in each lake. Equal stocks also give equal transfers, so both net rates vanish.",
  "keys": [
   "591",
   "592"
  ],
  "range": "105–106"
 },
 {
  "id": "M5.46",
  "group": 4,
  "title": "A saddle at the lower threshold",
  "page": 107,
  "end": 108,
  "figure": 108,
  "tag": "Extension",
  "exercise": 32,
  "question": "At q = 200 and m = 0.2, what are the two linear rates?",
  "answer": "The common rate is +0.2 per year and the difference rate is −0.2. The equilibrium is a saddle.",
  "keys": [
   "593",
   "594"
  ],
  "range": "107–108"
 },
 {
  "id": "M5.47",
  "group": 4,
  "title": "The cost of an uneven split",
  "page": 109,
  "end": 110,
  "figure": 110,
  "tag": "Worked example",
  "exercise": 2,
  "question": "At fixed mean stock q, how much recruitment is lost when the two stocks are q − d and q + d?",
  "answer": "Expanding the two quadratic terms gives 2G(q) − 0.002d². At d = 50 the loss is five fish per year.",
  "keys": [
   "595",
   "596"
  ],
  "range": "109–110"
 },
 {
  "id": "M5.48",
  "group": 4,
  "title": "Testing the prediction",
  "page": 111,
  "end": 112,
  "figure": 112,
  "tag": "Worked example",
  "exercise": 2,
  "question": "What does a total near 329 at year ten tell us about the linear prediction of 400?",
  "answer": "The linear model overestimates the total by about 71 fish. Its stable direction misses the loss of recruitment caused by the initial imbalance.",
  "keys": [
   "597",
   "598"
  ],
  "range": "111–112"
 },
 {
  "id": "M5.43",
  "group": 5,
  "title": "Predators and prey",
  "page": 113,
  "end": 114,
  "figure": 114,
  "tag": "Core",
  "exercise": 32,
  "question": "For x′ = x(1 − y) and y′ = y(x − 1), which population grows at (1.2, 1)?",
  "answer": "The prey rate is zero and the predator rate is 0.2. The path moves upward at the prey maximum.",
  "keys": [
   "587",
   "588"
  ],
  "range": "113–114"
 },
 {
  "id": "M5.44",
  "group": 5,
  "title": "Local rotation and a first integral",
  "page": 115,
  "end": 116,
  "figure": 116,
  "tag": "Core",
  "exercise": 33,
  "question": "Why do imaginary eigenvalues alone fail to establish periodic motion in a nonlinear system?",
  "answer": "The neglected terms can change the radius. Here an additional conserved quantity confines positive solutions to closed curves.",
  "keys": [
   "589",
   "590"
  ],
  "range": "115–116"
 },
 {
  "id": "M5.60",
  "group": 5,
  "title": "Fishing and catch composition",
  "page": 117,
  "end": 118,
  "figure": 117,
  "tag": "History",
  "exercise": 34,
  "question": "Why might the predator share rise while the predator catch stays fixed?",
  "answer": "The share is a ratio. Keeping 20 predators and reducing the prey catch from 80 to 60 raises it from 20 to 25 percent.",
  "keys": [
   "landing",
   "harvest"
  ],
  "range": "117–118"
 },
 {
  "id": "M5.61",
  "group": 5,
  "title": "An average over one period",
  "page": 119,
  "end": 120,
  "figure": 120,
  "tag": "Extension",
  "exercise": 35,
  "question": "With a prey removal coefficient of 0.2, what are the mean densities?",
  "answer": "Integrate the logarithmic derivatives over a complete turn. The two endpoint changes vanish and the means are 1 for prey and 0.8 for predators.",
  "keys": [
   "level",
   "means"
  ],
  "range": "119–120"
 },
 {
  "id": "M5.62",
  "group": 5,
  "title": "Short surveys and return times",
  "page": 121,
  "end": 122,
  "figure": 121,
  "tag": "Extension",
  "exercise": 36,
  "question": "Which endpoint measurement checks the average prey density over a short record?",
  "answer": "Subtract the initial log predator density from the final value and divide by the record length. Add one to get mean prey density.",
  "keys": [
   "window",
   "periods"
  ],
  "range": "121–122"
 },
 {
  "id": "M5.41",
  "group": 5,
  "title": "Closed compartments",
  "page": 123,
  "end": 124,
  "figure": 124,
  "tag": "Core",
  "exercise": 37,
  "question": "In a closed SIR model, where do individuals go once they leave the infectious compartment?",
  "answer": "They enter the removed compartment R. They remain part of the total S + I + R.",
  "keys": [
   "583",
   "584"
  ],
  "range": "123–124"
 },
 {
  "id": "M5.63",
  "group": 5,
  "title": "An interior maximum in SIR",
  "page": 125,
  "end": 126,
  "figure": 125,
  "tag": "Core",
  "exercise": 37,
  "question": "When does the infectious fraction have a positive peak after the start?",
  "answer": "With a positive initial infectious fraction, the susceptible fraction must start above γ/β. It decreases across γ/β, where the infectious derivative changes sign.",
  "keys": [
   "peak",
   "height"
  ],
  "range": "125–126"
 },
 {
  "id": "M5.64",
  "group": 5,
  "title": "Height and direction of time",
  "page": 127,
  "end": 128,
  "figure": 127,
  "tag": "Worked example",
  "exercise": 38,
  "question": "Why can the peak formula place a point outside the future orbit?",
  "answer": "Susceptible fraction decreases. A point with a larger susceptible fraction than the starting one belongs to an earlier part of the curve.",
  "keys": [
   "numbers",
   "edge"
  ],
  "range": "127–128"
 },
 {
  "id": "M5.42",
  "group": 5,
  "title": "An intermediate compartment",
  "page": 129,
  "end": 130,
  "figure": 130,
  "tag": "Core",
  "exercise": 39,
  "question": "Does adding a compartment between S and I destroy conservation?",
  "answer": "No. Its incoming flow is subtracted from S and its outgoing flow is added to I. Both terms cancel in the full balance.",
  "keys": [
   "585",
   "586"
  ],
  "range": "129–130"
 },
 {
  "id": "M5.65",
  "group": 5,
  "title": "Hidden stages in SEIR",
  "page": 131,
  "end": 132,
  "figure": 132,
  "tag": "Worked example",
  "exercise": 40,
  "question": "Can two records with the same exposed plus infectious fraction predict opposite trends?",
  "answer": "Yes. At equal unit rates the derivative i′ is e − i. Exchanging 0.15 and 0.05 reverses its sign without changing their sum.",
  "keys": [
   "delay",
   "aggregate"
  ],
  "range": "131–132"
 },
 {
  "id": "E4.01",
  "group": 6,
  "title": "Two pumps and a dye",
  "page": 133,
  "end": 133,
  "figure": 133,
  "tag": "Problem class",
  "exercise": 1,
  "question": "What is the initial rate of the difference between the two dye masses?",
  "answer": "The first mass loses 0.6 g/min and the second gains 0.6 g/min. The gap decreases by 1.2 g/min.",
  "keys": [
   "e1"
  ],
  "range": "133"
 },
 {
  "id": "E4.02",
  "group": 6,
  "title": "Opening the channel",
  "page": 134,
  "end": 134,
  "figure": 134,
  "tag": "Problem class",
  "exercise": 2,
  "question": "What happens to the combined lake stock just after the channel opens?",
  "answer": "Migration adds 20 to the first rate and subtracts it from the second. The total still falls by five fish per year.",
  "keys": [
   "e2"
  ],
  "range": "134"
 },
 {
  "id": "E4.05",
  "group": 6,
  "title": "Two invariant lines",
  "page": 135,
  "end": 135,
  "figure": 135,
  "tag": "Problem class",
  "exercise": 5,
  "question": "Which initial line leads to the origin for the matrix with rows (4, 2) and (3, −1)?",
  "answer": "The vector (1, −3) has eigenvalue −2. The line y = −3x is the entire stable set.",
  "keys": [
   "e5"
  ],
  "range": "135"
 },
 {
  "id": "E4.06",
  "group": 6,
  "title": "Crossing an axis",
  "page": 136,
  "end": 136,
  "figure": 136,
  "tag": "Problem class",
  "exercise": 6,
  "question": "How soon does the saddle trajectory from (5, −1) cross the horizontal axis?",
  "answer": "The second component is 2 exp(5t) − 3 exp(−2t). It first vanishes at ln(3/2)/7.",
  "keys": [
   "e6"
  ],
  "range": "136"
 },
 {
  "id": "E4.08",
  "group": 6,
  "title": "A constant input",
  "page": 137,
  "end": 137,
  "figure": 137,
  "tag": "Problem class",
  "exercise": 8,
  "question": "How much of x′ = −x + 1 from x(0) = 2 comes from the input?",
  "answer": "The input contributes 1 − exp(−t) and the initial state contributes 2 exp(−t). Adding gives 1 + exp(−t).",
  "keys": [
   "e8"
  ],
  "range": "137"
 },
 {
  "id": "E4.10",
  "group": 6,
  "title": "An error near the stable line",
  "page": 138,
  "end": 138,
  "figure": 138,
  "tag": "Problem class",
  "exercise": 10,
  "question": "When does an initial growing amplitude of 0.001 catch a decaying amplitude of one at rates 5 and −2?",
  "answer": "The ratio is 0.001 exp(7t). It reaches one after ln(1000)/7 time units.",
  "keys": [
   "e10"
  ],
  "range": "138"
 },
 {
  "id": "E4.12",
  "group": 6,
  "title": "One turn of a spiral",
  "page": 139,
  "end": 139,
  "figure": 139,
  "tag": "Problem class",
  "exercise": 12,
  "question": "How much radius remains after one turn for the complex rate −1 + 3i?",
  "answer": "The turn takes 2π/3 time units. The initial radius is multiplied by exp(−2π/3).",
  "keys": [
   "e12"
  ],
  "range": "139"
 },
 {
  "id": "E4.14",
  "group": 6,
  "title": "Trace and determinant",
  "page": 140,
  "end": 140,
  "figure": 140,
  "tag": "Problem class",
  "exercise": 14,
  "question": "At trace −4, how does raising the determinant from 3 to 5 change a linear portrait?",
  "answer": "The roots change from −1 and −3 to −2 ± i. The stable node becomes a stable spiral.",
  "keys": [
   "e14"
  ],
  "range": "140"
 },
 {
  "id": "E4.17",
  "group": 6,
  "title": "A quarter turn",
  "page": 141,
  "end": 141,
  "figure": 141,
  "tag": "Problem class",
  "exercise": 17,
  "question": "Where does a release from (1, 0) arrive after a quarter period for x″ + 4x = 0?",
  "answer": "At t = π/4 the state is (0, −2). The motion is clockwise and its energy is two.",
  "keys": [
   "e17"
  ],
  "range": "141"
 },
 {
  "id": "E4.20",
  "group": 6,
  "title": "A hidden resonance",
  "page": 142,
  "end": 142,
  "figure": 142,
  "tag": "Problem class",
  "exercise": 20,
  "question": "What is the energy of the resonant response at time 2π?",
  "answer": "The position is zero but the velocity is π. The energy is π²/2.",
  "keys": [
   "e20"
  ],
  "range": "142"
 },
 {
  "id": "E4.23",
  "group": 6,
  "title": "The one-gram criterion",
  "page": 143,
  "end": 143,
  "figure": 143,
  "tag": "Problem class",
  "exercise": 23,
  "question": "When is the dye gap one gram for two equal tanks with k = 0.1 and initial masses 8 and 2 grams?",
  "answer": "After 5 ln 6 minutes the masses are 5.5 and 4.5 grams. The difference is one and their sum is ten.",
  "keys": [
   "e23"
  ],
  "range": "143"
 },
 {
  "id": "E4.25",
  "group": 6,
  "title": "Equilibrium in unequal tanks",
  "page": 144,
  "end": 144,
  "figure": 144,
  "tag": "Problem class",
  "exercise": 25,
  "question": "How is ten grams of dye divided at equilibrium between tanks of 100 and 200 litres?",
  "answer": "With identical pump rates each litre contains 1/30 gram. The masses are 10/3 and 20/3 grams.",
  "keys": [
   "e25"
  ],
  "range": "144"
 },
 {
  "id": "E4.30",
  "group": 6,
  "title": "Persistence of a breeding cohort",
  "page": 145,
  "end": 145,
  "figure": 145,
  "tag": "Problem class",
  "exercise": 30,
  "question": "At which birth rate does the breeding cohort acquire a zero growth rate?",
  "answer": "The determinant 0.12 − 0.4b vanishes at b = 0.3. The other eigenvalue is −0.8.",
  "keys": [
   "e30"
  ],
  "range": "145"
 },
 {
  "id": "E4.35",
  "group": 6,
  "title": "A full turn under fishing",
  "page": 146,
  "end": 146,
  "figure": 146,
  "tag": "Problem class",
  "exercise": 35,
  "question": "What are the period averages when the harvest coefficient for prey is 0.2?",
  "answer": "Both logarithmic changes vanish over a complete turn. The mean prey density is 1 and the mean predator density is 0.8.",
  "keys": [
   "e35"
  ],
  "range": "146"
 },
 {
  "id": "E4.37",
  "group": 6,
  "title": "An interior SIR maximum",
  "page": 147,
  "end": 147,
  "figure": 147,
  "tag": "Problem class",
  "exercise": 37,
  "question": "When does an SIR trajectory with positive initial infectious fraction reach a later maximum?",
  "answer": "It must start with s above γ/β. Then s decreases through γ/β and the sign of i′ changes from positive to negative.",
  "keys": [
   "e37"
  ],
  "range": "147"
 },
 {
  "id": "E4.40",
  "group": 6,
  "title": "Two hidden splits",
  "page": 148,
  "end": 148,
  "figure": 148,
  "tag": "Problem class",
  "exercise": 40,
  "question": "How can a combined fraction of 0.2 hide two opposite trends?",
  "answer": "With unit stage rates i′ = e − i. Interchanging 0.15 and 0.05 reverses the sign without changing their sum.",
  "keys": [
   "e40"
  ],
  "range": "148"
 }
];
