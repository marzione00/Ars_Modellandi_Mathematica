window.AMM_REVIEW = {
  "A1": {
    "title":"The continuous price path",
    "meeting":10,"page":100,
    "criteria":[
      "I wrote the differential equation for the gap from the target.",
      "I used the initial price to determine the constant in the solution.",
      "I used the sign of the gap to rule out a crossing at any finite time."
    ],
    "prompt":"Keep bc = 2 and start at 12. On which side of 10 does the price lie after six months?",
    "answer":"The initial gap is +2. After half a year the gap is 2 exp(−1), so the price is about 10.736. It approaches 10 from above."
  },
  "A2": {
    "title":"Choosing an Euler step",
    "meeting":11,"page":25,
    "criteria":[
      "I derived the gap recurrence and reproduced both annual steps.",
      "I used the gap multiplier to explain why the price stays at 10 after the first half-year step.",
      "I found the full interval for strict monotonicity and checked four quarterly steps."
    ],
    "prompt":"Take a step of nine months. Starting at 6, find the next two prices. Does the sequence converge?",
    "answer":"The multiplier is 1 − 2(0.75) = −0.5. The successive gaps are −4, 2 and −1, giving prices 6, 12 and 9. The gap changes sign at each step and its magnitude halves."
  },
  "A3": {
    "title":"Precision of a fitted rate",
    "meeting":13,"page":15,
    "criteria":[
      "I inverted the one-year observation and reported the rate in inverse years.",
      "I included 9.455 and excluded 9.465, then converted both limits into rates."
    ],
    "prompt":"Suppose the price after six months is exactly 8. What rate does this imply? What would you infer if you mistook six months for a year?",
    "answer":"The gap has halved, so exp(−k/2) = 1/2. The rate is 2 ln 2 ≈ 1.386 per year. Using one year instead gives ln 2 ≈ 0.693 per year."
  },
  "A4": {
    "title":"Separating the two rate parameters",
    "meeting":13,"page":14,
    "criteria":[
      "I explained why different positive pairs with the same product fit the whole price history.",
      "I specified a measurement away from equilibrium and showed how it separates the two parameters."
    ],
    "prompt":"Suppose bc = 2 and the excess demand at price 8 is 6. Find both parameters. Would a reading at price 10 suffice?",
    "answer":"Since 6 = b(10 − 8), b = 3 and c = 2/3. At price 10 the excess demand is zero whatever the value of b."
  },
  "B1": {
    "title":"A decision between observations",
    "meeting":15,"page":70,
    "criteria":[
      "I showed why the two laws agree at every scheduled census.",
      "I established that each stock increases throughout the interval.",
      "I computed both stocks at the deadline and decided which law meets the target."
    ],
    "prompt":"Move the deadline to year 2.5. Do the two models now give the same decision about 450 fish?",
    "answer":"At 2.5 the two accumulated rates are 2.5 and 2.5 − 0.4√2/π. They give about 481.44 and 463.38 fish. Both populations have reached 450."
  },
  "B2": {
    "title":"Choosing a census date",
    "meeting":15,"page":71,
    "criteria":[
      "I computed the absolute gap between the year-one predictions.",
      "I computed the corresponding gap at year three.",
      "I compared each gap with 30 fish and chose the date with disjoint intervals."
    ],
    "prompt":"Suppose each reading can be off by 20 fish. Can either proposed census date guarantee that the two models can be distinguished?",
    "answer":"The two intervals are disjoint only if the gap exceeds 40 fish. The gaps are about 38.14 and 18.96, so each date admits a reading compatible with both laws."
  },
  "B3": {
    "title":"Signed delays at two thresholds",
    "meeting":4,"page":53,
    "criteria":[
      "I recovered both exact crossing dates from the population odds.",
      "I subtracted each exact date from its numerical estimate and converted both differences to days."
    ],
    "prompt":"For the constant law, suppose a numerical forecast places the crossing of 400 fish at 1.8 years. Is the forecast early or late?",
    "answer":"The odds rise from 1/3 to 2, so the exact crossing time is ln 6 years. The signed delay is 365(1.8 − ln 6) ≈ +3.01 days. The forecast is late."
  },
  "B4": {
    "title":"A withheld observation",
    "meeting":13,"page":64,
    "criteria":[
      "I classified the withheld date and computed prediction minus observation in fish.",
      "I proposed an independent repeat count to investigate measurement noise."
    ],
    "prompt":"Fit a model to years 0 through 3. It predicts 552 fish at year 4, when 560 are observed. How does this test differ from the original one?",
    "answer":"Year 4 lies beyond the fitted interval. This is a forecast with signed error −8 fish. A withheld year inside the fitting interval tests interpolation."
  },
  "C1": {
    "title":"An oscillation between tests",
    "meeting":12,"page":45,
    "criteria":[
      "I verified that the perturbation preserves the initial value.",
      "I evaluated both the perturbation and its derivative at every test date.",
      "I converted the fraction error at year 0.05 into a count."
    ],
    "prompt":"Add a test at year 0.15. What is the error in the stock? Does the derivative of the perturbation vanish there?",
    "answer":"The angle is 3π/2, so sin²(10πt) = 1. The error is +12 fish. The added derivative vanishes because sin(3π) = 0. The measured slope agrees with u′. The equation residual still changes because v(1 − v) differs from u(1 − u)."
  },
  "C2": {
    "title":"Interference and measurement",
    "meeting":14,"page":54,
    "criteria":[
      "I computed both coherent probabilities and explained the effect of the relative sign.",
      "I accounted for both possible outcomes of the intermediate measurement."
    ],
    "prompt":"Prepare |1⟩ for each of HH, HZH and HMH. For HMH, ignore the intermediate result in the computational basis. Which of the three probabilities change when the input is switched from zero to one?",
    "answer":"HH is the identity and HZH flips the basis state, so the first two probabilities are 1 and 0. After an intermediate measurement, either outcome gives probability 1/2 at the final meter."
  },
  "C3": {
    "title":"From a rotation to a time derivative",
    "meeting":15,"page":39,
    "criteria":[
      "I evaluated the probabilities at both shifted angles.",
      "I took half the difference in the correct order.",
      "I multiplied by the angular speed and included time units."
    ],
    "prompt":"For f(q) = sin²(q/2), the angle decreases at 3 radians per year as it passes π/2. What is the time derivative of the probability?",
    "answer":"The shifted probabilities are f(π) = 1 and f(0) = 0, so f′(π/2) = 1/2. Multiplying by −3 gives −1.5 per year. This is an instantaneous rate."
  },
  "C4": {
    "title":"Selecting a circuit fit",
    "meeting":15,"page":66,
    "criteria":[
      "I selected a start using the stated training criterion.",
      "I explained how using the year-six result to select a start changes its role."
    ],
    "prompt":"You use year 6 to choose a start and can afford one more census. How would you obtain an independent forecast check?",
    "answer":"Fix the chosen start, fitted parameters and evaluation rule before observing year 7. Record the year-seven forecast, then compare it with the new count. Year 6 remains part of model selection."
  }
};
