window.AMM_PATHS = [
  {
    "id":"harvest","title":"A quota for two lakes",
    "question":"Two lakes contain 400 fish in total. How does the split affect the catch that leaves the total unchanged today?",
    "figure":3,"keywords":"population dynamics fishery fishing logistic growth harvesting Riccati migration threshold equilibrium",
    "steps":[
      [2,106,3,"Maximise P(1 − P/10) and find the critical catch. In the next lake the capacity changes to 600 fish."],
      [3,22,5,"For N′ = 0.001(N − 200)(400 − N), test 199, 200 and 201 fish. Decide whether a reading of 200 ± 1 fixes the sign."],
      [4,105,7,"Start at (150, 250). Use the M04 lake experiment to compare totals after one year for m = 0 and 0.2 per year."],
      [4,109,8,"Write the stocks as q − d and q + d. At q = 200 and d = 50 calculate the term omitted by the linear approximation."]
    ],
    "task":"Each lake has net growth f(N) = 0.6N − 0.001N² − 80 fish per year. Compare initial stocks of 200 and 200 with stocks of 160 and 240. Find each initial rate of change of the total. What combined catch would keep each total steady at that instant?",
    "answer":"The balanced pair has f(200) = 0 in each lake. For the other pair, f(160) = −9.6 and f(240) = 6.4. The total falls at 3.2 fish per year. Equivalently, d = 40 gives a loss of 0.002d² = 3.2 relative to the balanced pair. The corresponding catches are 160 and 156.8 fish per year. As the split changes, the catch that balances recruitment may change too.",
    "practice":"W05","related":["lab/5","Vary the quota"]
  },
  {
    "id":"cohort","title":"When to release a cohort",
    "question":"A hatchery will count adults in year five. Should it release all its juveniles today?",
    "figure":3,"keywords":"hatchery two stages population juveniles adult mortality maturation peak stocking birds",
    "steps":[
      [3,58,5,"Use J′ = −0.6J and A′ = 0.4J − 0.2A to compute the adult share of the surviving cohort when A peaks."],
      [4,11,7,"Add the stage equations. Explain why maturation increases the adult count while leaving the total unchanged."],
      [5,112,9,"For fish, express the expected adult contribution of one juvenile in terms of time since release."],
      [5,118,10,"Compare a single batch with gradual release. Move the census from year three to year four and check which schedule leads."]
    ],
    "task":"One juvenile contributes h(a) = exp(−0.2a) − exp(−0.6a) expected adults a years after release. A batch of 600 can be held without loss and released at any time from year zero to year five. Choose its release date for the year-five census.",
    "answer":"Setting h′(a) = 0 gives exp(0.4a) = 3. The derivative changes sign at age ln(3)/0.4 ≈ 2.747 years, from positive to negative. Release the batch at year 5 − 2.747 ≈ 2.253. The expected count is about 231 adults, compared with about 191 after immediate release.",
    "practice":null,"related":["session/10","Compare two transformed balances"]
  },
  {
    "id":"spring","title":"A spring between readings",
    "question":"A position sensor reports zero at every reading. How could a second sensor detect resonance?",
    "figure":2,"keywords":"forced harmonic oscillator aliasing resonance sampling Laplace transforms periodic forcing",
    "steps":[
      [1,51,2,"Compute the turns between readings for 1 Hz and 5 Hz at four samples per second. Compare the positions at one eighth of a second."],
      [3,93,6,"Solve x″ + 4x = cos(2t) with x(0) = x′(0) = 0. Test a multiple of cos(2t) by substitution."],
      [4,78,8,"Use position and velocity as the state. Evaluate both at the sampling times nπ/2."],
      [5,59,9,"Locate the repeated poles of the transformed response. Identify the factor of time that they produce on inversion."]
    ],
    "task":"For x(t) = t sin(2t)/4, a position sensor samples at t = nπ/2. A second sensor can measure either velocity at t = π or position at t = 5π/4. What readings would distinguish the motion from rest?",
    "answer":"Differentiate first. The velocity is sin(2t)/4 + t cos(2t)/2, giving π/2 at t = π. The later position is 5π/16. Either measurement detects motion. The original sensor always samples a zero of the sine.",
    "practice":"W06","related":["oscillator","Follow the oscillator through four modules"]
  },
  {
    "id":"transfer","title":"A hidden transfer rate",
    "question":"Two closed tanks exchange dye. Can a record of the total dye mass determine the pump flow?",
    "figure":1,"keywords":"identifiability inverse problem conservation mixing tanks exchange mass balances rate",
    "steps":[
      [4,85,7,"For equal volumes, find k = q/V from a mass gap that halves in four minutes. Compare V = 100 and 200 litres."],
      [5,78,10,"Find the poles for total mass and mass difference. For unequal volumes, compare concentrations at equilibrium."],
      [6,53,11,"Apply a simultaneous Euler update. Compare both predicted masses with their exact values even when the total agrees."],
      [8,14,13,"Compare the constant total with a population at equilibrium. Identify the observation that loses sensitivity to the parameter."]
    ],
    "task":"Two equal tanks start with 11 and 5 grams of dye. They obey x′ = k(y − x) and y′ = k(x − y). After three minutes x = 9 grams. Find k and x(6). Can you infer the pump flow in litres per minute?",
    "answer":"The sum stays at 16 grams. The difference falls from 6 to 2 grams in three minutes, so exp(−6k) = 1/3 and k = ln(3)/6 per minute. In another three minutes the difference falls to 2/3 gram. The first mass is then 8 + 1/3 grams. The data determine k. To find the flow q = kV we also need the common tank volume V.",
    "practice":"W10","related":["lab/10","Change the observed balance"]
  },
  {
    "id":"price","title":"A price overshoots",
    "question":"A simulated price alternates above and below equilibrium. How can we tell whether the time step caused the cycle?",
    "figure":0,"keywords":"economic applications finance demand forward Euler stability price adjustment parameter inference",
    "steps":[
      [5,100,10,"Express the exact price as the target plus a decaying gap. Check whether the sign of that gap can change."],
      [6,25,11,"Transfer the decay calculation to the price gap. Separate steps that preserve its sign from those that only shrink its magnitude."],
      [7,45,12,"Test a candidate curve between the fitting dates. Explain why even a correct slope at each scheduled test can miss an excursion."],
      [8,14,13,"Apply the equilibrium argument to p′ = k(10 − p). Which initial price makes every k fit the same observations?"]
    ],
    "task":"Suppose p′ = 4(15 − p) with p(0) = 9 and time in years. Compare the first two forward Euler updates with steps of half a year and one fifth of a year. Does either record cross 15?",
    "answer":"For g = p − 15 the multiplier is 1 − 4h. At h = 0.5 the multiplier is −1 and the prices are 21, 9. At h = 0.2 it is 0.2 and the prices are 13.8, 14.76. Only the half-year steps cross 15. The exact gap remains negative at every finite time.",
    "practice":"A2","related":["economics","Compare ten economic applications"]
  },
  {
    "id":"census","title":"The next census",
    "question":"Two growth laws agree at every scheduled census. Where would one extra observation separate them?",
    "figure":3,"keywords":"lake population dynamics logistic equation PINN physics informed neural networks residual collocation seasonal growth forecast",
    "steps":[
      [2,45,4,"For 0 < N₀ < K, separate the logistic equation. Express the log odds as a function of time and identify the intercept."],
      [6,79,11,"Add a sine that vanishes at the observation dates. Compare the initial slopes of the two curves."],
      [7,45,12,"Now add 0.02 sin²(10πt) to the fraction. Show that both the change and its derivative vanish at all 20 test dates."],
      [10,71,15,"Compare integrated growth under the constant and seasonal laws. Choose an extra date using the gap between the predicted counts."]
    ],
    "task":"A field team can count in year one or year three. The model forecasts are 285.22 and 323.36 fish in year one, and 522.03 and 503.07 in year three. With an absolute counting error of at most 18 fish, can a single census separate the models?",
    "answer":"A guaranteed separation needs a gap greater than 36 fish. In year one the gap is 38.14, leaving 2.14 fish between the intervals. In year three the gap is 18.96, so the intervals overlap. Choose year one.",
    "practice":"B2","related":["lab/15","Try another error bound"]
  },
  {
    "id":"phase","title":"From phase to fish",
    "question":"How can a phase change alter a predicted stock even when the two input probabilities stay fixed?",
    "figure":1,"keywords":"complex numbers quantum computing qubit interference phase probability Hadamard measurement readout circuit",
    "steps":[
      [1,105,1,"For output 1, square the modulus of (1 − exp(iφ))/2. Evaluate it at φ = 0 and φ = π before varying the phase."],
      [9,64,14,"Track the output labelled one after the second Hadamard. Check which phase cancels that amplitude."],
      [9,60,14,"Insert an intermediate measurement and discard its result. Calculate the output probability conditional on each possible intermediate bit."],
      [10,3,15,"Convert the probability of one into a stock by multiplying by the capacity. Keep the amplitude and the probability distinct."]
    ],
    "task":"A circuit represents a lake of capacity 600. Its coherent probability of one is sin²(φ/2). At φ = π/3, a measurement is inserted between the two Hadamards on one third of the runs. Those runs give one with probability 1/2. What stock does the mixture represent?",
    "answer":"Coherent runs have probability 1/4. The mixture gives (2/3)(1/4) + (1/3)(1/2) = 1/3. It represents 200 fish. A fully coherent circuit at this phase would represent 150 fish.",
    "practice":"C2","related":["interference","Change the relative phase"]
  }
];
