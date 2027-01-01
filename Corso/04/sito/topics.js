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
  "question": "Two well-mixed 100 L tanks hold 8 g and 2 g of dye. If 10 L/min flows each way, how fast does the mass in A change?",
  "answer": "The outflow from A carries 10 × 0.08 = 0.8 g/min. The return flow carries 10 × 0.02 = 0.2 g/min. The rate in A is −0.6 g/min.",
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
  "question": "Lakes A and B hold 150 and 250 fish. Their local rates are −12.5 and +7.5 fish per year. With annual movement at rate 0.2 each way, which lake initially gains fish?",
  "answer": "The two flows are 30 from A to B and 50 from B to A. The net transfer adds 20 to the rate in A and subtracts 20 from the rate in B. A gains 7.5 fish per year and B loses 12.5.",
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
  "question": "For a local rate f(N) = 0.001(N − 200)(400 − N), how do the total rates compare at (150, 250) and (200, 200) with the same migration rule?",
  "answer": "The two migration terms cancel in either sum. The unequal stocks lose five fish per year in total. Both local rates vanish at the equal split.",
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
  "question": "There are 800 animals in the west and 200 in the east. Annual movement rates are 0.06 eastward and 0.04 westward. How fast does the western count change?",
  "answer": "The west receives eight animals per year and loses 48. Its initial net rate is −40 animals per year.",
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
  "question": "A cohort starts with 600 juveniles and no adults. Juveniles mature at rate 0.4 per year and both stages lose members at rate 0.2. How do the three counts change initially?",
  "answer": "Maturation moves 240 individuals per year to the adult stage. Deaths remove 120 juveniles per year. The juvenile, adult and total rates are −360, +240 and −120 per year.",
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
  "question": "In the state (J, A), juveniles mature at rate 0.4 per year and die at rate 0.2. What is the first column of the rate matrix and what does its sum measure?",
  "answer": "The column is (−0.6, 0.4). Maturation contributes opposite entries. The sum −0.2 records the loss from the whole cohort per juvenile per year.",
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
  "exercise": 3,
  "question": "In a reserve model, are the two outflows a(t)W and (0.06 + 0.001W)W both linear in the western count W when a(t) is a prescribed seasonal rate?",
  "answer": "The first is linear in W at every time. The second contains 0.001W². Doubling W quadruples this part of the outflow.",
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
  "question": "Can the two modes starting at (3, 2) and (1, 3) represent the initial state (0, 7) uniquely?",
  "answer": "The determinant is 9 − 2 = 7. The coefficients are −1 and 3, since −(3, 2) + 3(1, 3) = (0, 7).",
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
  "exercise": 8,
  "question": "For x′ = M(t)x + b(t), how should a known particular solution p be used to impose x(0) = x₀?",
  "answer": "Set z = x − p. The two inputs cancel, so z′ = M(t)z with z(0) = x₀ − p(0). Add p(t) back after solving for z.",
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
  "question": "For x′ = 4x + 2y and y′ = 3x − y from (5, −1), which two modes determine the sign of y?",
  "answer": "The start is 2(2, 1) + (1, −3). The rates are 5 and −2, hence y = 2 exp(5t) − 3 exp(−2t). It starts negative and changes sign once.",
  "keys": [
   "fit",
   "turn"
  ],
  "range": "25–26"
 },
 {
  "id": "M5.13",
  "group": 1,
  "title": "The sign of an eigenvector",
  "page": 27,
  "end": 28,
  "figure": 28,
  "tag": "Worked example",
  "exercise": 7,
  "question": "For the matrix with rows (3, −2, 0), (−1, 3, −2), (0, −1, 3), which value of c makes (2, 0, c) an eigenvector for 3?",
  "answer": "The first and third rows already agree. The second gives −2 − 2c = 0, so c = −1. The product is then (6, 0, −3).",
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
  "question": "Starting from (800, 200), the limiting counts are (400, 600). If the only decaying direction is (1, −1), what are the counts when its amplitude has halved?",
  "answer": "The initial difference from equilibrium is 400(1, −1). Adding half of that difference to (400, 600) gives (600, 400).",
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
  "exercise": 3,
  "question": "The limiting western share is 0.4 and the excess halves in 10 ln 2 years. Which rates a eastward and b westward fit this closed two-reserve model?",
  "answer": "The decay rate a + b is 0.1 per year. Since b/(a + b) = 0.4, the westward rate is 0.04 and the eastward rate is 0.06 per year.",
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
  "exercise": 8,
  "question": "For constant M and continuous input b, why does differentiating the integral of exp((t − s)M)b(s) from 0 to t supply b(t)?",
  "answer": "At the upper endpoint the exponential is the identity. Differentiating the kernel contributes M times the original integral. The integral vanishes at t = 0.",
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
  "question": "For x′ = −x and y′ = −3y from (2, 2), which point should a phase portrait mark at time ln 2?",
  "answer": "At this time x has halved and y has fallen to one eighth of its initial value. Plot (1, 1/4) in the state plane. Its velocity is (−1, −3/4).",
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
  "question": "In x′ = 4x + 2y and y′ = 3x − y, is (1, −2) an equilibrium or a point of vertical motion?",
  "answer": "At (1, −2) the velocity is (0, 5). The trajectory crosses the line y = −2x with a vertical tangent. Only the origin belongs to both nullclines.",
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
  "exercise": 9,
  "question": "For x′ = −3x and y′ = −y, which initial states approach the origin along the fast direction?",
  "answer": "The horizontal axis is invariant. For a nonzero start on it, y stays zero. When y₀ is nonzero, x/y tends to zero and the limiting tangent is vertical.",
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
  "question": "If (x, y) = u(2, 1) + v(1, −3), u′ = 5u and v′ = −2v, which line in the measured plane approaches the origin?",
  "answer": "Convergence requires u = 0. The remaining points are v(1, −3), the line y = −3x.",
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
  "question": "In the basis (2, 1), (1, −3), how much growing amplitude does a change from (1, −3) to (1.002, −2.999) introduce if the first direction grows?",
  "answer": "The perturbation is (0.002, 0.001), exactly 0.001 times the first vector. The decaying coefficient stays at one.",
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
  "question": "For z′ = (4 + 3i)z with z(0) = 1, how large is the radius after a quarter turn?",
  "answer": "The angle advances by 3t. At t = π/6 the angle is π/2 and the radius is exp(4t) = exp(2π/3).",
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
  "question": "For exp((4 − 3i)t)(1, i), what sign should the first entry of the imaginary column have for small positive times?",
  "answer": "The first entry is −exp(4t) sin(3t), so it starts negative. The real and imaginary columns start at (1, 0) and (0, 1).",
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
  "question": "In z′ = (a + 3i)z, how does changing a from 0 to −1 affect the angle and radius after one turn from a nonzero start?",
  "answer": "Both angles increase by 2π in 2π/3 time units. The first radius is constant. The second falls to exp(−2π/3) times its initial value.",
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
  "question": "The diagonal entries of a lower triangular matrix are both −0.4. How does changing the lower left entry from zero to 0.3 affect the eigenspace?",
  "answer": "With zero coupling every vector is in the eigenspace. At 0.3 the first component of an eigenvector must vanish. Only the vertical direction remains.",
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
  "question": "For H with rows (−0.4, 0) and (0.3, −0.4), why does the solution from (1000, 0) contain a term proportional to time?",
  "answer": "For K = H + 0.4I, K² = 0 and K(1000, 0) = (0, 300). The exponential is exp(−0.4t)(I + tK), giving 300t exp(−0.4t) seedlings.",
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
  "question": "At fixed t > 0, is (1 − exp(−ht))/h above or below its limit when h is small and positive?",
  "answer": "The expansion starts with t − ht²/2. The quotient is below t. Subtracting nearly equal floating point numbers can disguise this sign, so evaluate −expm1(−ht)/h.",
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
  "question": "Two real planar matrices have trace −4 and determinant 4. Must they have the same number of independent eigenvectors?",
  "answer": "Both have the repeated root −2. The matrix −2I has two independent eigenvectors. Placing 1 above its diagonal leaves just one eigendirection.",
  "keys": [
   "557",
   "558"
  ],
  "range": "57–58"
 },
 {
  "id": "M5.29",
  "group": 2,
  "title": "A spiral becoming a centre",
  "page": 59,
  "end": 60,
  "figure": 60,
  "tag": "Core",
  "exercise": 14,
  "question": "For the matrix with rows (a, −3), (3, a), where does the family cross the vertical axis of the trace–determinant diagram?",
  "answer": "The trace is 2a and the determinant is a² + 9. At a = 0 the point is (0, 9) and the nonzero orbits have period 2π/3.",
  "keys": [
   "559",
   "560"
  ],
  "range": "59–60"
 },
 {
  "id": "M5.30",
  "group": 2,
  "title": "An ellipse and its invariant",
  "page": 61,
  "end": 62,
  "figure": 62,
  "tag": "Worked example",
  "exercise": 14,
  "question": "With x′ = −2x + y and y′ = −5x + 2y, which quadratic expression stays constant?",
  "answer": "Set u = x and v = y − 2x. Then u′ = v and v′ = −u. Hence x² + (y − 2x)² is constant.",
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
  "question": "For x′ = −x + 6y and y′ = −2y from (0, 1), is the norm largest at the maximum of x?",
  "answer": "At t = ln 2, x reaches 1.5 and y = 0.25. The derivative of x² + y² is then −4y² < 0. The norm is already decreasing.",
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
  "exercise": 32,
  "question": "If the radial equation is r′ = r³ and the angular speed is one, how long does the solution from r₀ > 0 exist in forward time?",
  "answer": "The derivative of 1/r² is −2. The radius diverges at 1/(2r₀²), although the linearised motion is a rotation.",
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
  "exercise": 17,
  "question": "For y″ + 4y′ + 3y = 0, two trajectories start at y = 1 with velocities −1 and −3. Where are they at t = ln 2?",
  "answer": "The displacements are exp(−t) and exp(−3t). At ln 2 the values are 1/2 and 1/8.",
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
  "question": "Given A′ = 0.4J − 0.2A, how many juveniles are present when the adult count peaks at 230 animals?",
  "answer": "At an interior peak, 0.4J = 0.2A. Thus J = A/2 = 115. A zero maturation rate would prevent this reconstruction.",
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
  "question": "For x″ + 4x = 0, which way does the state leave (1, 0) in the plane of position and velocity?",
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
  "question": "For the free oscillator x″ + 4x = 0 in coordinates (x, v), what map advances the state by a quarter period?",
  "answer": "The columns are the images of (1, 0) and (0, 1). At π/4 they are (0, −2) and (1/2, 0), so the map sends (x, v) to (v/2, −2x).",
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
  "question": "For x″ + 4x = 0 a kick at time s increases the velocity by one. What is its contribution to x at t ≥ s?",
  "answer": "The change in position is sin(2(t − s))/2. At s it is zero and its right derivative is one.",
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
  "question": "A mass starts at rest at the origin. For x″ + 4x = f(t), can samples of position at nπ/2 distinguish f = 0 from f = cos(2t)?",
  "answer": "Both records are identically zero. At π/2 the velocity is zero without forcing and −π/4 under the periodic force.",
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
  "question": "For a forward Euler step of size h in x′ = v, v′ = −4x, how much does the energy v²/2 + 2x² increase?",
  "answer": "Use x + hv and v − 4hx together. The cross terms cancel and the increase is 4h² times the old energy.",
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
  "question": "With time in years, how long after the peak arrivals does the periodic solution of N′ + 0.5N = 60 + 30 cos(2πt) peak?",
  "answer": "The phase lag is arctan(4π). Dividing by 2π gives about 0.237 years, or 87 days. A monthly loss rate of 0.5 would give a different lag.",
  "keys": [
   "581",
   "582"
  ],
  "range": "81–82"
 },
 {
  "id": "M5.56",
  "group": 4,
  "title": "Total mass and mass difference",
  "page": 83,
  "end": 84,
  "figure": 84,
  "tag": "Core",
  "exercise": 23,
  "question": "Two pumps exchange 10 L/min between two well-mixed 100 L tanks. The initial masses are 8 g and 2 g. How fast does the difference decay?",
  "answer": "The pumps give x′ = −0.1(x − y) and y′ = 0.1(x − y). Subtracting gives D′ = −0.2D, so the gap is 6 exp(−0.2t) grams after t minutes.",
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
  "question": "In an equal-volume pair of tanks, the mass difference halves every four minutes. What can we infer if the common volume V is unknown?",
  "answer": "The observation fixes 2q/V = ln(2)/4 per minute. At 100 L this gives 8.66 L/min, while 200 L requires 17.33 L/min. The observation identifies only the ratio.",
  "keys": [
   "half",
   "unequal"
  ],
  "range": "85–86"
 },
 {
  "id": "M5.58",
  "group": 4,
  "title": "Estimating transfer rates",
  "page": 87,
  "end": 88,
  "figure": 88,
  "tag": "Extension",
  "exercise": 26,
  "question": "Two well-mixed 100 L tanks begin at 8 and 2 g. Both pumps run at either 5 or 10 L/min. How could a reading at five minutes distinguish the settings?",
  "answer": "In tank A the predicted mass is 5 + 3 exp(−10q/100) grams. It is about 6.82 g for q = 5 and 6.10 g for q = 10. The total is 10 g in either trial.",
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
  "question": "Tank B holds 100 L and drains 5 L/min, replaced by pure water. If the total dye mass decreases at 0.1 g/min, how much dye is in B?",
  "answer": "The internal transfers cancel in the total. The drain removes 0.05 times the mass in B per minute, so B holds 0.1/0.05 = 2 g.",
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
  "question": "A chain of three mixed tanks initially holds 15 lb in the first tank alone. Its final outlet removes 0.2 times the third mass per minute. How fast does the total initially fall?",
  "answer": "Initially the outlet carries pure water. The total has zero derivative at that instant although the first two tanks exchange salt.",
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
  "question": "For x₃′ = 0.25x₂ − 0.20x₃, how can the second tank confirm a maximum in the third?",
  "answer": "At a stationary point x₃ = 1.25x₂. Differentiating gives x₃″ = 0.25x₂′ there. A falling second mass gives a strict local maximum in the third.",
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
  "question": "Three well-mixed tanks of 50, 25 and 50 gallons form a closed circuit carrying 15 pounds of salt. If the same positive flow crosses each pipe, how much salt ends up in each tank?",
  "answer": "At equilibrium the common concentration is 15/125 = 0.12 pounds per gallon. Multiplying by the three volumes gives 6, 3 and 6 pounds.",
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
  "title": "Release at an end or in the middle",
  "page": 99,
  "end": 100,
  "figure": 100,
  "tag": "Worked example",
  "exercise": 29,
  "question": "Three sites in a line exchange animals at rate 0.1 per year along each edge in either direction. Starting at (500, 200, 200), which measurement isolates the slow mode?",
  "answer": "Subtract the two end counts. The middle contribution cancels, leaving D′ = −0.1D with D(0) = 300. After ten years the end counts still differ by about 110.",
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
  "question": "With J′ = 0.25A − 0.6J and A′ = 0.4J − 0.2A, can an initially growing population eventually decline?",
  "answer": "Starting with adults alone gives T′ = 0.05T. The matrix has trace −0.8 and determinant 0.02. Both modes decay, so the initial increase is temporary.",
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
  "question": "For J′ = 0.3A − 0.6J and A′ = 0.4J − 0.2A from (600, 0), how many adults survive in the limit?",
  "answer": "The weighted count 2J + 3A stays at 1200. The mode with rate −0.8 dies away, leaving A = 2J. The limiting counts are 150 juveniles and 300 adults.",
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
  "exercise": 32,
  "question": "With symmetric migration, can (200, 400) be stationary if each lake has rate 0.001(N − 200)(400 − N) and the transfer coefficient m is positive?",
  "answer": "The local rates are both zero. Migration still transfers 200m fish per year towards the smaller lake. Equal stocks of 200 or equal stocks of 400 do give equilibria.",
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
  "question": "At 200 fish per lake the local slope is 0.2 per year. With symmetric migration at rate 0.2 per year, how do equal and opposite perturbations evolve in the linear system?",
  "answer": "An equal change in both lakes grows at rate 0.2. Opposite changes decay at rate 0.2 because migration subtracts twice its coefficient from the local slope.",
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
  "exercise": 32,
  "question": "For G(N) = 0.6N − 0.001N², how much recruitment is lost by changing the stocks from (q, q) to (q − d, q + d)?",
  "answer": "The combined loss is 2G(q) − G(q − d) − G(q + d) = 0.002d². At d = 50 the loss is five fish per year. The loss in the mean rate is half as large.",
  "keys": [
   "595",
   "596"
  ],
  "range": "109–110"
 },
 {
  "id": "M5.48",
  "group": 4,
  "title": "First depletion in the linked lakes",
  "page": 111,
  "end": 112,
  "figure": 112,
  "tag": "Worked example",
  "exercise": 32,
  "question": "Starting from (150, 250), the local net rate is 0.001(N − 200)(400 − N) and the two migration rates are 0.2 per year. What is the earliest discrepancy between the full model and its linearisation at (200, 200)?",
  "answer": "The linearised total stays at 400. The full model starts with total rate −5 fish per year because the squared half-gap reduces the mean rate by 2.5. At year ten the full total is about 328.53 fish.",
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
  "exercise": 33,
  "question": "For x′ = x(1 − y) and y′ = y(x − 1), which population has a maximum at (1.2, 1)?",
  "answer": "At that point x′ = 0 and y′ = 0.2. Differentiating the first equation gives x″ = −1.2 × 0.2 = −0.24. The prey have a local maximum while predators are still increasing.",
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
  "question": "For x′ = x(1 − y), y′ = y(x − 1) with x, y positive, why does an orbit with H = x − ln x + y − ln y > 2 return in finite time?",
  "answer": "Differentiation gives H′ = 0. Each such level is a smooth compact oval around the unique minimum. The field is tangent and never vanishes there, so its speed has a positive minimum on the oval.",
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
  "question": "Two landings contain 80 prey and 20 predators, then 60 prey and 20 predators. How does the predator share change in percentage points?",
  "answer": "The shares are 20/100 and 20/80. The rise is five percentage points, or 25 per cent of the first share. The count of predators in the catch has stayed fixed.",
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
  "question": "For x′ = x(0.8 − y), y′ = y(x − 1) on a positive periodic orbit, which derivative gives the mean prey density?",
  "answer": "Integrate (ln y)′ = x − 1 over one period. The log change is zero, so the mean of x is 1. Applying the same argument to ln x gives mean y = 0.8.",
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
  "question": "For y′ = y(x − 1) with y positive, what can be inferred from a mean prey density of 0.9478 over two time units?",
  "answer": "The log predator ratio is 2(0.9478 − 1) = −0.1044. Therefore y(2) is about 0.901 times y(0). This record cannot span an entire period.",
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
  "question": "In a closed population, s′ = −F, i′ = F − H and r′ = H. If only s + i is reported, what is the rate of change of the reported sum?",
  "answer": "Adding the first two equations gives −H. Adding the removed class as well gives zero, so the decline in s + i equals the increase in r.",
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
  "question": "In the closed SIR equations s′ = −βsi and i′ = i(βs − γ) with positive rates and i₀ > 0, why is a threshold below s₀ reached in finite time?",
  "answer": "Write c = γ/β. While s ≥ c, the infectious fraction stays at least i₀. Thus s ≤ s₀ exp(−βi₀t). The crossing must occur by ln(s₀/c)/(βi₀).",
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
  "question": "For the closed SIR model with s₀ = 0.4, i₀ = 0.1 and γ/β = 0.5, where is the maximum of i in forward time?",
  "answer": "The susceptible fraction decreases from 0.4 and stays below 0.5. The derivative of i is negative, so the maximum is 0.1 at time zero.",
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
  "question": "For s′ = −F, e′ = F − K, i′ = K − H and r′ = H, which flows can change the total e + i?",
  "answer": "F adds members and H removes them. K transfers members between the two reported stages and cancels in the sum.",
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
  "question": "With e′ = F − K and i′ = K − H, is K = H enough to prove a peak if K = 0.5e and H = i?",
  "answer": "Equality gives i′ = 0. With F = 0.08 and K = H = 0.05, differentiation gives i″ = 0.5e′ − i′ = 0.015. This stationary point is a local minimum.",
  "keys": [
   "delay",
   "aggregate"
  ],
  "range": "131–132"
 },
 {
  "id": "E4.01",
  "group": 6,
  "title": "Dye exchange between two tanks",
  "page": 133,
  "end": 133,
  "figure": 133,
  "tag": "Problem class",
  "exercise": 1,
  "question": "With 8 g in A and 2 g in B, two well-mixed 100 L tanks exchange 10 L/min each way. How fast does x − y change for the respective dye masses x and y?",
  "answer": "The net loss from A is 10(0.08 − 0.02) = 0.6 g/min. Tank B gains the same amount, so the difference decreases at 1.2 g/min.",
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
  "question": "Local rates in A and B are −12.5 and +7.5 fish per year. How does a net transfer of 20 fish per year from B to A affect the derivative of B − A?",
  "answer": "Before the transfer B − A increases by 20 fish per year. The transfer lowers B′ by 20 and raises A′ by 20, so the gap now decreases by 20 per year.",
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
  "question": "For the matrix with rows (4, 2) and (3, −1), which slopes m make y = mx invariant?",
  "answer": "Require y′ = mx′ along the line. The equation 3 − m = m(4 + 2m) gives m = 1/2 or −3. The first direction grows and the second decays.",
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
  "question": "For x′ = 4x + 2y and y′ = 3x − y from (5, −1), which way does the path cross y = 0?",
  "answer": "The second coordinate vanishes at ln(3/2)/7. The first is 4 exp(5t) + exp(−2t), always positive. At the crossing y′ = 3x > 0.",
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
  "question": "For x′ = −x + 1 and x(0) = 2, when are the contributions from the initial state and the constant input equal?",
  "answer": "Set 2 exp(−t) = 1 − exp(−t). At t = ln 3 each contributes 2/3 and the state is 4/3.",
  "keys": [
   "e8"
  ],
  "range": "137"
 },
 {
  "id": "E4.10",
  "group": 6,
  "title": "Growth of an initial error",
  "page": 138,
  "end": 138,
  "figure": 138,
  "tag": "Problem class",
  "exercise": 10,
  "question": "For u = 0.001 exp(5t) and v = exp(−2t), is the distance from the origin in the amplitude plane smallest when u = v?",
  "answer": "The minimum occurs when 10u² = 4v², at t ≈ 0.921. The amplitudes become equal at t ≈ 0.987, when the distance is already increasing.",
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
  "question": "For z′ = (−1 + 3i)z with z(0) = 1, how much of the original squared radius remains after one turn?",
  "answer": "One turn takes 2π/3 time units. The squared radius is exp(−2t), so the remaining fraction is exp(−4π/3).",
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
  "question": "With trace −4 and determinant 5, can the direction of rotation be recovered from the characteristic polynomial?",
  "answer": "The roots are −2 ± i. The matrices with rows (−2, −1), (1, −2) and (−2, 1), (−1, −2) have this same pair, yet their vertical velocities at (1, 0) have opposite signs.",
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
  "question": "For x″ + 4x = 0 starting at (1, 0) in position and velocity, how far apart are the first two crossings of x = 0?",
  "answer": "The first two zero crossings occur at π/4 and 3π/4, separated by π/2. Their velocities are −2 and +2.",
  "keys": [
   "e17"
  ],
  "range": "141"
 },
 {
  "id": "E4.20",
  "group": 6,
  "title": "Energy at successive zero crossings",
  "page": 142,
  "end": 142,
  "figure": 142,
  "tag": "Problem class",
  "exercise": 20,
  "question": "With x = t sin(2t)/4 and v = x′, how much does v²/2 + 2x² increase between times 3π/2 and 2π?",
  "answer": "The energy rises from 9π²/32 to π²/2. The increase is 7π²/32, all accounted for by the change in kinetic energy at these two zero crossings.",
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
  "question": "Two equal tanks have k = 0.1 per minute and initial masses 8 and 2 grams. When is the mass difference one gram and how fast is it then changing?",
  "answer": "D = 6 exp(−0.2t) reaches one after 5 ln 6 minutes. At that time D′ = −0.2 g/min.",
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
  "question": "In well-mixed tanks of 100 and 200 L with 10 g of dye in total, how fast does the first mass approach its limiting value when the flow is 10 L/min each way?",
  "answer": "The two fractional rates are 0.1 and 0.05 per minute. Thus x − 10/3 decays at rate 0.15 per minute. Its half-life is ln(2)/0.15 minutes.",
  "keys": [
   "e25"
  ],
  "range": "144"
 },
 {
  "id": "E4.30",
  "group": 6,
  "title": "Growth of a breeding population",
  "page": 145,
  "end": 145,
  "figure": 145,
  "tag": "Problem class",
  "exercise": 30,
  "question": "For J′ = bA − 0.6J and A′ = 0.4J − 0.2A, which combination of J and A stays fixed when the dominant growth rate vanishes?",
  "answer": "The determinant vanishes at b = 0.3. At this value 2J′ + 3A′ = 0, so 2J + 3A stays fixed.",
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
  "question": "For x′ = x(0.8 − y), y′ = y(x − 1), how does a period average of the product xy check the individual means on a positive periodic orbit?",
  "answer": "Integrate both equations over the period. The mean product equals both 0.8 times the mean of x and the mean of y. With means 1 and 0.8 this gives 0.8 in both calculations.",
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
  "question": "In the closed SIR equations s′ = −βsi and i′ = i(βs − γ), if i₀ > 0 and s₀ = γ/β with positive rates, is the maximum later than the initial time?",
  "answer": "No. At the start i′ = 0 and i″ = βi₀s′ < 0. The susceptible fraction immediately falls below the threshold and i then decreases.",
  "keys": [
   "e37"
  ],
  "range": "147"
 },
 {
  "id": "E4.40",
  "group": 6,
  "title": "Two compositions of the same total",
  "page": 148,
  "end": 148,
  "figure": 148,
  "tag": "Problem class",
  "exercise": 40,
  "question": "With e + i = 0.2 and i′ = e − i, what range of derivatives is consistent with the total when both fractions are nonnegative?",
  "answer": "Since i′ = 0.2 − 2i with 0 ≤ i ≤ 0.2, the possible derivatives range from −0.2 to 0.2 per time unit.",
  "keys": [
   "e40"
  ],
  "range": "148"
 }
];
