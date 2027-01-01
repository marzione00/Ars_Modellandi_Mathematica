window.AMM_REVISION_TASKS = {
  "W01": {
    "title": "Undoing a complex multiplication",
    "setup": "A map multiplies every point in the plane by 2 − i.",
    "parts": [
      {
        "question": "By what factor does the area of a triangle change?",
        "quantity": "Area factor",
        "value": 5,
        "hint": "Both lengths in a base–height calculation change by the modulus.",
        "solution": "The length factor is √5. Multiplying base and height by √5 scales the area by 5."
      },
      {
        "question": "Find the imaginary part of the multiplier that reverses the map.",
        "quantity": "Imaginary part",
        "value": 0.2,
        "hint": "Multiply numerator and denominator of the reciprocal by 2 + i.",
        "solution": "The reciprocal is (2 + i)/5. Its imaginary part is 1/5. The conjugate alone would leave a factor of 5."
      }
    ]
  },
  "W02": {
    "title": "First crossings and first returns",
    "setup": "Start at z₀ = 0 and iterate zₙ₊₁ = zₙ² + c. Count the first update as step 1.",
    "parts": [
      {
        "question": "For c = 1, at which step does the modulus first exceed 2?",
        "quantity": "Step",
        "value": 3,
        "hint": "Check whether the condition is strict. Compare the second and third updates.",
        "solution": "The orbit starts 0, 1, 2, 5. Only the third update gives a modulus strictly greater than 2."
      },
      {
        "question": "Now take c = −1. What is the smallest positive number of steps needed to return to zero?",
        "quantity": "Steps",
        "value": 2,
        "hint": "Square the previous value first, then subtract 1.",
        "solution": "The first update gives −1. The next gives (−1)² − 1 = 0. This exact return forces repetition."
      }
    ]
  },
  "W03": {
    "title": "Matching the initial slope",
    "setup": "A different lake starts with 100 fish. Compare N′ = aN with N′ = 0.8N(1 − N/400). Time is in years.",
    "parts": [
      {
        "question": "Choose a so that both initial slopes agree.",
        "quantity": "Rate per year",
        "value": 0.6,
        "hint": "Compare growth per fish at the initial stock.",
        "solution": "At N = 100, the second law gives 0.8(1 − 100/400) = 0.6 per year. Both initial slopes are 60 fish per year."
      },
      {
        "question": "Subtract the logistic forecast from the exponential forecast after one year.",
        "quantity": "Difference in fish",
        "value": 11.85317773838625,
        "hint": "The initial odds under logistic growth are 1/3. Advance the odds by one year.",
        "solution": "The forecasts are 100 exp(0.6) and 400/[1 + 3 exp(−0.8)]. Subtract before rounding. Equal slopes at the start do not fix later growth."
      }
    ]
  },
  "W04": {
    "title": "The reciprocal at a new initial value",
    "setup": "Let u′ = u(1 − u) with u(0) = 1/5. Write v = 1/u along a positive solution.",
    "parts": [
      {
        "question": "What is v′ at t = 0?",
        "quantity": "Initial slope",
        "value": -4,
        "hint": "Differentiate the reciprocal before substituting the initial value.",
        "solution": "From v′ = −u′/u² = 1 − v and v(0) = 5, the slope is −4."
      },
      {
        "question": "What is u at t = ln 4?",
        "quantity": "Fraction",
        "value": 0.5,
        "hint": "Solve for v − 1, then take the reciprocal.",
        "solution": "The solution is v = 1 + 4 exp(−t), so v(ln 4) = 2 and u = 1/2. The substitution excludes the separate equilibrium u = 0."
      }
    ]
  },
  "W05": {
    "title": "Recovery after a harvest",
    "setup": "For u′ = u(1 − u) − h, use the scaled quota 0.16 from Module 02, slide 111. W05 used 3/16.",
    "parts": [
      {
        "question": "With h = 0.16, find the smaller equilibrium.",
        "quantity": "Stock fraction",
        "value": 0.2,
        "hint": "The equilibria are symmetric about 1/2.",
        "solution": "The roots of u² − u + 0.16 = 0 are 0.2 and 0.8. The lower root separates initial decline from recovery."
      },
      {
        "question": "The quota rises to 0.25. What is u′ at u = 0.4?",
        "quantity": "Rate of change",
        "value": -0.01,
        "hint": "Complete the square at the critical quota.",
        "solution": "At h = 1/4, u′ = −(u − 1/2)². At 0.4 the rate is −0.01, carrying the stock away from 1/2."
      }
    ]
  },
  "W06": {
    "title": "A zero reading during resonance",
    "setup": "For x(t) = t sin(2t)/4 the sensor samples from t = 0 at intervals of π/2. Compare the original and shifted schedules.",
    "parts": [
      {
        "question": "What velocity accompanies the zero displacement at t = π/2?",
        "quantity": "Velocity",
        "value": -0.7853981633974483,
        "hint": "Apply the product rule before inserting the sampling time.",
        "solution": "The derivative is sin(2t)/4 + t cos(2t)/2. At π/2 the first term vanishes and the second is −π/4."
      },
      {
        "question": "Shift the reading at π by π/4. What displacement does the sensor record at 5π/4?",
        "quantity": "Displacement",
        "value": 0.9817477042468103,
        "hint": "The sine now has argument 5π/2.",
        "solution": "The sine equals 1, so x = 5π/16. The shifted sampling time reveals the growing envelope."
      }
    ]
  },
  "W07": {
    "title": "Two modes of a saddle",
    "setup": "Keep x′ = x + 2y and y′ = 2x + y from W07. Change the start to (1.01, −0.99).",
    "parts": [
      {
        "question": "Find x + y at t = ln 2.",
        "quantity": "Sum",
        "value": 0.16,
        "hint": "Add the equations. The sum grows at a rate of 3 times itself.",
        "solution": "The sum starts at 0.02 and grows by exp(3 ln 2) = 8. Its new value is 0.16."
      },
      {
        "question": "At the same time, what is x − y?",
        "quantity": "Difference",
        "value": 1,
        "hint": "Subtract the equations and track the sign of the eigenvalue.",
        "solution": "The difference satisfies d′ = −d. It falls from 2 to 2 exp(−ln 2) = 1 while the sum grows."
      }
    ]
  },
  "W08": {
    "title": "The sign of a growth rate",
    "setup": "Change both rates from W08. Use i′ = i(0.5s − 0.15) per day in a closed SIR model with i positive.",
    "parts": [
      {
        "question": "At what susceptible fraction does the sign of i′ change?",
        "quantity": "Fraction",
        "value": 0.3,
        "hint": "Divide by i and set the remaining factor equal to zero.",
        "solution": "The threshold solves 0.5s = 0.15, giving s = 0.30. A peak inside the time interval requires s to cross that threshold."
      },
      {
        "question": "If s = 0.24 and i = 0.05, find the instantaneous change in i in percentage points per day.",
        "quantity": "Percentage points per day",
        "value": -0.15,
        "hint": "Compute i′ as a fraction per day, then multiply by 100.",
        "solution": "The per capita rate is −0.03. Multiplication by 0.05 gives −0.0015 per day, or −0.15 percentage points per day."
      }
    ]
  },
  "W09": {
    "title": "The coefficient of a resonant term",
    "setup": "Let x″ + 9x = cos(3t), x(0) = 2 and x′(0) = 0. Write x(t) = 2 cos(3t) + a t sin(3t).",
    "parts": [
      {
        "question": "Find a.",
        "quantity": "Coefficient",
        "value": 0.16666666666666666,
        "hint": "Apply the operator d²/dt² + 9 to t sin(3t).",
        "solution": "The terms in t sin(3t) cancel. The remaining term is 6 cos(3t), so 6a = 1."
      },
      {
        "question": "Replace the initial displacement by 5. What is x at t = π/6?",
        "quantity": "Displacement",
        "value": 0.08726646259971647,
        "hint": "The free response vanishes at this time.",
        "solution": "The cosine is zero and the sine is 1. The forced contribution is (π/6)/6 = π/36 for either initial displacement."
      }
    ]
  },
  "W10": {
    "title": "Two balances and one transfer rate",
    "setup": "Two accounts satisfy x′ = k(y − x), y′ = k(x − y). They start at 90 and 10. After one year x = 70.",
    "parts": [
      {
        "question": "Find k in inverse years.",
        "quantity": "Rate per year",
        "value": 0.34657359027997264,
        "hint": "The total is fixed. The difference decays at twice the rate k.",
        "solution": "The difference falls from 80 to 40 in a year. Hence exp(−2k) = 1/2 and k = ln 2 / 2."
      },
      {
        "question": "What is the first balance after three years?",
        "quantity": "First balance",
        "value": 55,
        "hint": "Advance the difference for three half-lives, then recover x from the sum and difference.",
        "solution": "The difference is 80/8 = 10. Since the total stays at 100, the first account holds (100 + 10)/2 = 55."
      }
    ]
  },
  "W11": {
    "title": "Convergence with overshoot",
    "setup": "Keep the start at 100 fish and the four-year step from W11. Change the balance to N′ = 90 − 0.3N as in Exercise 12. The equilibrium remains 300.",
    "parts": [
      {
        "question": "What stock does the first update predict?",
        "quantity": "Fish",
        "value": 340,
        "hint": "Multiply the initial growth rate by four years.",
        "solution": "The initial slope is 90 − 30 = 60 fish per year. The first update gives 100 + 4 × 60 = 340 fish."
      },
      {
        "question": "What stock does the second update predict?",
        "quantity": "Fish",
        "value": 292,
        "hint": "Recompute the slope at the updated stock, or multiply the gap from 300 by 1 − 0.3h.",
        "solution": "The multiplier is now −0.2. The deviation changes from +40 to −8, giving 292 fish. With the original rates in W11 the second estimate was 228."
      }
    ]
  },
  "W12": {
    "title": "A residual that misses the peaks",
    "setup": "Change the lake to 500 fish and add w(t) = 0.03 sin²(4πt) to its exact fraction. Use years and radians.",
    "parts": [
      {
        "question": "How many excess fish does the trial curve predict at t = 1/8?",
        "quantity": "Excess fish",
        "value": 15,
        "hint": "Convert the fraction difference to a count using the capacity.",
        "solution": "At t = 1/8 the sine squared equals 1, giving 500 × 0.03 = 15 excess fish."
      },
      {
        "question": "What is w′ at t = 1/4?",
        "quantity": "Fraction per year",
        "value": 0,
        "hint": "Differentiate sin²(4πt) using the chain rule.",
        "solution": "The derivative is 0.12π sin(8πt), which vanishes at 1/4. Both the value and slope errors vanish there despite the earlier peak."
      }
    ]
  },
  "W13": {
    "title": "Interpolating the log odds",
    "setup": "A lake holds at most 500 fish. Counts of 100 at year 1 and 250 at year 3 lie on a fitted straight line in log odds.",
    "parts": [
      {
        "question": "What odds does the line predict at year 2?",
        "quantity": "Odds",
        "value": 0.5,
        "hint": "The midpoint of the logs corresponds to a geometric mean.",
        "solution": "The endpoint odds are 1/4 and 1. Their geometric mean is 1/2."
      },
      {
        "question": "Convert the year-two odds to a stock.",
        "quantity": "Fish",
        "value": 166.66666666666666,
        "hint": "An odds value O corresponds to fraction O/(1 + O).",
        "solution": "The fitted stock is 500 × (1/2)/(1 + 1/2) = 500/3 fish. This is a prediction inside the observed interval."
      }
    ]
  },
  "W14": {
    "title": "Relative phase and a common sign",
    "setup": "A qubit starts in |0⟩. Apply H, add a phase φ to the amplitude of |1⟩, then apply H again.",
    "parts": [
      {
        "question": "For φ = π/3, find the probability of measuring one.",
        "quantity": "Probability",
        "value": 0.25,
        "hint": "After the last H the amplitude of one is (1 − exp(iφ))/2.",
        "solution": "The squared modulus is (1 − cos φ)/2. For π/3 this gives 1/4."
      },
      {
        "question": "Now take φ = 2π/3 and multiply both amplitudes by −1 before the final H. What is the probability of one?",
        "quantity": "Probability",
        "value": 0.75,
        "hint": "A common sign changes the outgoing amplitudes by the same sign.",
        "solution": "The common sign disappears on taking squared moduli. With cos(2π/3) = −1/2 the probability is 3/4."
      }
    ]
  },
  "W15": {
    "title": "When two forecasts are compatible",
    "setup": "Two models predict 310 and 342 fish. A census has absolute error at most 18 fish.",
    "parts": [
      {
        "question": "What is the smallest reported count compatible with both forecasts?",
        "quantity": "Fish",
        "value": 324,
        "hint": "Take the larger of the two lower bounds.",
        "solution": "The ranges are [292, 328] and [324, 360]. Their intersection starts at 324."
      },
      {
        "question": "What is the largest integer error bound for which the ranges would be disjoint?",
        "quantity": "Fish",
        "value": 15,
        "hint": "Touching at one endpoint still allows a common reading.",
        "solution": "Disjointness requires 2e < 32. The greatest integer e is 15. At 16 both ranges include 326."
      }
    ]
  },
  "A1": {
    "title": "The gap from a price target",
    "setup": "The price satisfies p′ = k(12 − p) with p(0) = 4. After two years p = 10.",
    "parts": [
      {
        "question": "Estimate k assuming the observation is exact.",
        "quantity": "Rate per year",
        "value": 0.6931471805599453,
        "hint": "Compare the gap at year 2 with the initial gap.",
        "solution": "The gap falls from 8 to 2, so exp(−2k) = 1/4. The rate is ln 2 per year."
      },
      {
        "question": "How many years after the start does the price first reach 11.5?",
        "quantity": "Years",
        "value": 4,
        "hint": "Follow the remaining gap through successive half-lives.",
        "solution": "The gap must fall from 8 to 0.5. This takes four halvings, hence four years. The price stays below 12 at every finite time."
      }
    ]
  },
  "A2": {
    "title": "The sign of the Euler multiplier",
    "setup": "A price starts at 4 and satisfies p′ = 3(12 − p), with time in years.",
    "parts": [
      {
        "question": "With a step of half a year, what price does forward Euler give at the end of one year?",
        "quantity": "Price",
        "value": 10,
        "hint": "The gap from 12 changes sign twice during the year.",
        "solution": "The multiplier is 1 − 3/2 = −1/2. The price goes from 4 to 16 to 10."
      },
      {
        "question": "Instead take four equal steps over the year. What price do you obtain?",
        "quantity": "Price",
        "value": 11.96875,
        "hint": "Apply the quarterly multiplier to the gap four times.",
        "solution": "The multiplier is 1/4. After four steps the price is 12 − 8/256 = 11.96875. All four prices remain below the target."
      }
    ]
  },
  "A3": {
    "title": "Rounding before inversion",
    "setup": "A price follows p(t) = 20 − 8 exp(−kt), with time in years. The year-one reading is 18.0, rounded to the nearest tenth.",
    "parts": [
      {
        "question": "Use 18.0 as the exact reading to estimate k.",
        "quantity": "Rate per year",
        "value": 1.3862943611198906,
        "hint": "Divide the remaining gap by its initial value before taking the logarithm.",
        "solution": "The gap ratio is 2/8, so k = −ln(1/4) = ln 4 per year."
      },
      {
        "question": "Assume ties round upward. What is the smallest rate consistent with the rounded reading?",
        "quantity": "Rate per year",
        "value": 1.3616017485295193,
        "hint": "A smaller k gives a smaller price at a fixed positive time.",
        "solution": "The lowest possible price is 17.95. The upper gap is 2.05, giving k = ln(8/2.05) per year."
      }
    ]
  },
  "A4": {
    "title": "Separating two coefficients",
    "setup": "Excess demand is D = b(15 − p) and p′ = cD. The price path identifies bc = 3. A survey gives D = 10 at p = 11.",
    "parts": [
      {
        "question": "Find b.",
        "quantity": "Demand coefficient",
        "value": 2.5,
        "hint": "Use the survey to divide demand by the price gap.",
        "solution": "The gap at the survey is 4, so b = 10/4 = 2.5."
      },
      {
        "question": "Suppose a revised survey gives D = 8 at the same price and bc stays at 3. What is c now?",
        "quantity": "Adjustment coefficient",
        "value": 1.5,
        "hint": "Update b before using the product measured from the price path.",
        "solution": "The revised demand coefficient is 8/4 = 2. The product constraint gives c = 3/2."
      }
    ]
  },
  "B1": {
    "title": "A deadline between censuses",
    "setup": "A stock is N(t) = 400/[1 + 3 exp(−A(t))]. Compare A(t) = t with A(t) = t + 0.2 sin(πt). Time is in years.",
    "parts": [
      {
        "question": "The two models agree at integer dates. At t = 1.5, what stock does the seasonal law predict?",
        "quantity": "Fish",
        "value": 220.07098202330127,
        "hint": "The sine has argument 3π/2. Check its sign.",
        "solution": "At 1.5 the seasonal value of A is 1.3. The stock is 400/[1 + 3 exp(−1.3)]."
      },
      {
        "question": "For a target of 230 fish, how many of the two models predict that the target has been reached by year 1.5?",
        "quantity": "Models",
        "value": 1,
        "hint": "Check the sign of A′ before using the stock at the deadline.",
        "solution": "Both stocks increase because 1 − 0.2π > 0. The constant law gives about 239.61 fish, while the seasonal stock is below 230. Only one reaches the target."
      }
    ]
  },
  "B2": {
    "title": "A census with an error bound",
    "setup": "At year 1 two forecasts are 220 and 258 fish. At year 3 they are 388 and 412 fish. A counting error of up to 14 fish is possible.",
    "parts": [
      {
        "question": "At year 1, find the distance between the nearest endpoints of the two forecast intervals.",
        "quantity": "Fish",
        "value": 10,
        "hint": "Subtract both error allowances from the separation of the predictions.",
        "solution": "The first range ends at 234 and the next starts at 244. The gap is 10 fish."
      },
      {
        "question": "At year 3, how many distinct integer readings fit both models?",
        "quantity": "Readings",
        "value": 5,
        "hint": "Include the endpoints when counting integers in the intersection.",
        "solution": "The ranges intersect on [398, 402]. The readings are 398, 399, 400, 401 and 402."
      }
    ]
  },
  "B3": {
    "title": "Converting a crossing error to days",
    "setup": "A stock is N(t) = 500/[1 + 4 exp(−t)], with time in years. A numerical scheme puts the crossing of 250 fish at t = 1.36.",
    "parts": [
      {
        "question": "When does the exact solution reach 250 fish?",
        "quantity": "Years",
        "value": 1.3862943611198906,
        "hint": "The target is half the capacity, so its odds are one.",
        "solution": "Setting the denominator equal to 2 gives 4 exp(−t) = 1. The crossing time is ln 4 years."
      },
      {
        "question": "Find the signed delay in days using a 365-day year. Subtract the exact date from the numerical date.",
        "quantity": "Days",
        "value": -9.597441808760024,
        "hint": "Retain the full precision of the logarithm until the last step.",
        "solution": "The delay is 365(1.36 − ln 4) days. It is negative because the numerical scheme predicts an earlier crossing."
      }
    ]
  },
  "B4": {
    "title": "Repeated counts at a withheld date",
    "setup": "A model fitted to years 0 and 4 predicts 315 fish at year 2. Two independent counts at year 2 give 308 and 318.",
    "parts": [
      {
        "question": "Find the signed prediction error relative to the first count.",
        "quantity": "Fish",
        "value": 7,
        "hint": "Use prediction minus observation.",
        "solution": "The model overpredicts the first observation by 315 − 308 = 7 fish."
      },
      {
        "question": "Now use the mean count as the reference. What is the new signed error?",
        "quantity": "Fish",
        "value": 2,
        "hint": "Average the two observations before subtracting.",
        "solution": "The mean is 313. The signed difference becomes +2 fish. The change shows how the choice of reference affects the error."
      }
    ]
  },
  "C1": {
    "title": "An independent residual check",
    "setup": "A candidate curve adds w(t) = 0.04 sin²(5πt) to the exact stock fraction. Capacity is 750 fish. Time is in years.",
    "parts": [
      {
        "question": "How many excess fish appear at t = 0.1?",
        "quantity": "Fish",
        "value": 30,
        "hint": "Calculate the angle before converting fractions to fish.",
        "solution": "At t = 0.1 the angle is π/2. The added stock is 750 × 0.04 = 30 fish."
      },
      {
        "question": "What is the excess rate of change in fish per year at t = 0.05?",
        "quantity": "Fish per year",
        "value": 471.23889803846896,
        "hint": "Multiply w′ by the capacity. The derivative of sin² x is sin(2x).",
        "solution": "The added slope is 750 × 0.2π sin(10πt). At 0.05 this equals 150π fish per year."
      }
    ]
  },
  "C2": {
    "title": "A measurement on some runs",
    "setup": "The circuit HZH starts in |0⟩. On a fraction r of runs, measure in the computational basis just after the first H and ignore that result.",
    "parts": [
      {
        "question": "For r = 0.4, find the final probability of one.",
        "quantity": "Probability",
        "value": 0.8,
        "hint": "Separate the fully coherent runs from the measured runs.",
        "solution": "The coherent runs give one with probability 1. The measured runs give one with probability 1/2. The mixture gives 0.6 + 0.4/2 = 0.8."
      },
      {
        "question": "If the exact final probability is 0.65, what fraction r of runs included the measurement?",
        "quantity": "Fraction",
        "value": 0.7,
        "hint": "Solve the mixture equation for r.",
        "solution": "The probability is (1 − r) + r/2 = 1 − r/2. Hence r = 2(1 − 0.65) = 0.70."
      }
    ]
  },
  "C3": {
    "title": "A shifted rotation and its speed",
    "setup": "A circuit returns probability f(q) = sin²(q/2). At the observation time q = π/6.",
    "parts": [
      {
        "question": "Evaluate [f(q + π/2) − f(q − π/2)]/2.",
        "quantity": "Derivative per radian",
        "value": 0.25,
        "hint": "Halve each shifted angle inside the sine.",
        "solution": "The shifted probabilities are sin²(π/3) = 3/4 and sin²(−π/6) = 1/4. Half their difference is 1/4."
      },
      {
        "question": "If the angle decreases at 1.2 radians per year, find the time derivative of the probability.",
        "quantity": "Rate per year",
        "value": -0.3,
        "hint": "Retain the sign of the angular velocity in the chain rule.",
        "solution": "Multiplying the angular derivative 1/4 by −1.2 gives −0.30 per year."
      }
    ]
  },
  "C4": {
    "title": "Choosing a fit before forecasting",
    "setup": "Start A has training loss 0.004 and start B has loss 0.006. At two later dates A has signed errors +6 and −8 fish. B has errors −3 and +4 fish.",
    "parts": [
      {
        "question": "Choose by training loss only. Find the mean absolute error of the selected fit at the two later dates.",
        "quantity": "Fish",
        "value": 7,
        "hint": "Choose the lower training loss before looking at forecast errors.",
        "solution": "Start A has the smaller training loss. Its mean absolute error is (6 + 8)/2 = 7 fish."
      },
      {
        "question": "Suppose you use both later dates to choose the fit with the smaller mean absolute error. How many of those two dates remain independent tests?",
        "quantity": "Dates",
        "value": 0,
        "hint": "A date used for model selection contributes to validation.",
        "solution": "B has the lower mean absolute error, 3.5 fish. Both dates informed the choice, so an independent test requires fresh observations."
      }
    ]
  }
};
