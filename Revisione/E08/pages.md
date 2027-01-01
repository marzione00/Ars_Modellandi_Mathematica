# E08 · Reading the 128 pairs

[Report](README.md) · [Study questions](topics.md) · [Exercise changes](exercises.csv)

Each row gives a check for the paired pages. The last columns compare rendered images with the [edition before E08](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/78e7964d1dbdcc52b2055c39e73749123906d351). A changed source line can alter the note even when the diagram and lecture are unchanged.

## Lecture and teaching notes

| Page | Title | Check | Slide | Notes |
| ---: | --- | --- | --- | --- |
| 1 | Forward and inverse problems | Use the annual experiment as the question and specify which coefficient is unknown. | Changed | Changed |
| 2 | Contents | Follow the five parts to the problem class. Keep the two synthetic populations separate from the registers. | Changed | Changed |
| 3 | Three counts from the lake | The starting count is 150. Later counts 282, 432 and 518 enter only the inverse run. | Changed | Changed |
| 4 | Predicting stock and estimating growth | Given the rate, solve an initial value problem. Given counts, state which inputs remain fixed before fitting. | Changed | Changed |
| 5 | Two counts in a weekly population | A capacity of 100 and a count of 20 give initial odds 1/4. The later count is 50. | Changed | Changed |
| 6 | Moving forward by two weeks | Changing the rate to half its value delays half capacity from two to four weeks. | Changed | Changed |
| 7 | Occupied and remaining capacity | Use the remaining capacity of 80 as denominator. The occupied fraction is 1/5. | Same | Changed |
| 8 | Log odds under constant growth | The two derivative terms give r(1−p) and rp. Their sum has units of inverse time. | Changed | Changed |
| 9 | Recovering the weekly rate | A fourfold increase in odds over two weeks gives ln 2 per week. | Same | Changed |
| 10 | A forecast for week four | The third count, at week four, tests the prediction of 80. The calculation uses weeks zero and two. | Changed | Changed |
| 11 | A prediction inside the interval | Week one gives a third of capacity. Its odds are the geometric mean of the endpoint odds. | Same | Changed |
| 12 | Two observations at arbitrary dates | Subtract the earlier log odds and divide by elapsed time, even when the first date is positive. | Same | Changed |
| 13 | When one later count suffices | An interior starting count and a distinct later date determine r when K is fixed. | Same | Changed |
| 14 | Equilibria and the unknown rate | At either equilibrium all rates give the same record. An unchanged interior count requires rate zero. | Changed | Changed |
| 15 | A count of 48 instead of 50 | Replacing 50 by 48 gives an odds multiplier of 48/13. | Same | Changed |
| 16 | A two-week error becomes a forecast error | The revised prediction is 77.3154 individuals. Against 80 the change is negative. | Same | Changed |
| 17 | Changing the rate at a fixed date | At a fixed time the rate sensitivity has the factor t. It vanishes at time zero. | Same | Changed |
| 18 | Changing the count at a fixed capacity | The count derivative reaches 0.04 at half capacity and grows towards either endpoint. | Same | Changed |
| 19 | Annual growth from 150 fish | Annual fraction 1/4 gives odds 1/3 and log odds −ln 3. Distinguish the weekly initial odds. | Changed | Changed |
| 20 | Choose a census | Each two-point estimate uses year zero and just one later reading. | Same | Changed |
| 21 | The first year | The odds 47/53 give a rate of 0.978468 per year. | Same | Changed |
| 22 | The second year | Divide the log change by two. With 432 fish the rate is 1.021537 per year. | Same | Changed |
| 23 | The third year | At year three use odds 259/41 and divide by three. | Same | Changed |
| 24 | Three estimates of the annual rate | The difference of 0.002155 between the outer estimates exceeds rounding uncertainty. | Changed | Changed |
| 25 | A test without the initial reading | Squared middle odds 6.6122 differ from the product 5.6019. This test leaves the intercept free. | Same | Changed |
| 26 | Interpolation between years one and three | Years one and three alone give 421.791367 at year two and imply 149.64 at year zero. | Changed | Changed |
| 27 | One slope for all three readings | Fixing the initial reading changes the problem. The three residuals are in log odds. | Changed | Changed |
| 28 | The least-squares line | Divide by 14 with all counts. With years one and three alone divide by 10. | Same | Changed |
| 29 | Squared times as weights | The weights 1, 4 and 9 apply to the individual rate estimates. The normal equation uses the times. | Changed | Changed |
| 30 | Back in population units | Converting the fitted line to fish gives errors about +2.05, −7.20 and +2.42. | Same | Changed |
| 31 | A one-fish perturbation | Differentiate the rate at a fixed time. Sensitivity depends on time and distance to capacity. | Changed | Changed |
| 32 | A check with neighbouring integers | The centred difference from 431 and 433 agrees with the derivative near 432. | Same | Changed |
| 33 | Weighting by measurement variance | A fourfold increase in standard deviation divides the contribution by 16 for a fixed discrepancy. | Changed | Changed |
| 34 | Fitting log odds and fitting a curve | Changing the discrepancy from log odds to counts changes the objective and units. | Changed | Changed |
| 35 | The forward calculation | The forward fit has the same initial stock and 20 equation tests as M07. | Changed | Changed |
| 36 | Testing a known law | A prescribed coefficient and the initial penalty suffice for this forward calculation. | Changed | Changed |
| 37 | An eleventh unknown | At fixed curve parameters r enters the required slope. It is the eleventh variable. | Same | Changed |
| 38 | The derivative inside the residual | Changing from s to years halves the derivative. The three network units share that clock. | Same | Changed |
| 39 | Three sources of information | Separate the initial row, the annual survey dates and the twenty midpoints. | Same | Changed |
| 40 | Three terms in the objective | The full inverse loss combines three blocks with different denominators. | Changed | Changed |
| 41 | Scaling the entries | There are 24 rows and 11 columns. Divide errors by square roots before squaring. | Same | Changed |
| 42 | An observation in the loss | A six-fish shortfall contributes 1/30000 to the total at three retained dates. | Same | Changed |
| 43 | Varying the rate at fixed weights | The starred growth factor g(1−g) differs from the hidden-unit bias. | Changed | Changed |
| 44 | The best rate for a fixed curve | For positive B the unrestricted minimum is C/B. The closest admissible rate minimises a bounded fit. | Same | Changed |
| 45 | Two slope tests by hand | Use B = 0.0881 and C = 0.0817. The two ratios have unequal weights. | Same | Changed |
| 46 | A flat objective | A curve at equilibrium has zero growth factors, so the slope cost is independent of the rate. | Same | Changed |
| 47 | Keeping the coefficient positive | Weekly optimisation fits a log rate. The annual run bounds the rate itself. | Changed | Changed |
| 48 | Five starts for the same record | Start all five annual inverse runs at 0.7 with separate network weights. Record the evaluation budget. | Same | Changed |
| 49 | Selecting by training loss | Seed 23 gives the lowest loss. Status zero means that the solver reached the limit. | Changed | Changed |
| 50 | The recovered annual rate | The projected rate agrees with the fitted rate to eight decimal places for the chosen curve. | Same | Changed |
| 51 | Error in the estimated rate | The generating coefficient is one. Compute the difference after choosing a run by training loss. | Changed | Changed |
| 52 | Differences from the generating curve | At year two the recorded stock exceeds the generating curve by 5.259243 fish. | Changed | Changed |
| 53 | Fitted heights and recorded heights | Subtract the observations from predictions. The three-count RMS is 3.1464 fish. | Same | Changed |
| 54 | The initial penalty in the joint fit | The initial penalty allows a prediction of 149.774755. The initial error contributes to the curve effect. | Changed | Changed |
| 55 | Four hundred reserved midpoints | Each training index is even and each reserved index odd in units of 0.005 years. | Changed | Changed |
| 56 | Largest error on the check grid | The largest sampled absolute stock discrepancy is 1.359280 fish at year 1.985. | Changed | Changed |
| 57 | The residual at the estimated rate | The absolute residual peaks on the grid at year 2.555. Report its units per year. | Changed | Changed |
| 58 | Two ways to use one fitted rate | Compare two exact trajectories and a network stock, keeping track of the initial discrepancy. | Same | Changed |
| 59 | Splitting the stock error | At year two the difference after rounding stocks is 1.358223 fish. Before rounding it is 1.358224 to six places. | Same | Changed |
| 60 | The weekly rate and the week-four error | Lecture 13 gives a weekly stock of 79.99737434. Its fitted rate alone predicts just over 80. | Changed | Changed |
| 61 | After the last census | Year 3.5 lies beyond the retained observations but within the interval of equation tests. | Changed | Changed |
| 62 | After the last equation test | Year six also extends past the equation interval. Check the network limit using the signs of its input weights. | Changed | Changed |
| 63 | Omitting year one | With year one omitted, prediction minus count is +5.446809 fish. Year zero remains in the loss. | Changed | Changed |
| 64 | Omitting year two | Compare four predictions at year two. Fitting the exact law in fish and using the network agree to two decimals. | Changed | Changed |
| 65 | Omitting year three | Only the omission of year three predicts beyond the last retained count. The error is +7.481758. | Changed | Changed |
| 66 | Starting weights and missing data | Compare rate spread from starting coefficients with the spread across omitted counts. Check all stopping codes. | Same | Changed |
| 67 | Variation across three omitted counts | The omitted-count RMS is 7.972883 fish for the network. All three omissions share data. | Changed | Changed |
| 68 | Capacity as an unknown | With capacity 80 the same two counts give a weekly rate of ln(5)/2. | Changed | Changed |
| 69 | A third reading separates two models | At week four the two compatible models give 500/7 and 80. | Same | Changed |
| 70 | A whole family through two counts | For every annual capacity above 432 solve for the compatible rate before imposing bounds. | Same | Changed |
| 71 | The inferred rate falls as capacity rises | As capacity grows the rate tends to ln(432/150)/2. The finite-capacity correction decreases. | Changed | Changed |
| 72 | Three habitats for one lake | The three annual curves all pass through 150 at zero and 432 at two. | Changed | Changed |
| 73 | Comparing three capacities at year three | The closest of the three predictions at year three is 526.31 at capacity 600. | Changed | Changed |
| 74 | The Essex registers | Read 21 annual register entries. Keep the published formula column for comparison. | Same | Changed |
| 75 | Equal intervals in reciprocal stock | The diagram plots 600/N. The horizontal limit of one corresponds to 1/600 in reciprocal fish. | Changed | Changed |
| 76 | Eliminating the unknown capacity | Use successive reciprocal differences to eliminate a. Check q and the sign of a before accepting the model. | Same | Changed |
| 77 | The first three five-year readings | The 1811, 1816 and 1821 triple gives negative capacity. The dashed continuation is formal. | Changed | Changed |
| 78 | A sign test using successive ratios | Cross-multiplication detects increasing five-year multipliers even if both round to 1.07. | Changed | Changed |
| 79 | The ten-year spacing | The 1811, 1821 and 1831 counts give capacity about 370384. The last is a calibration date. | Changed | Changed |
| 80 | An unused historical date | In 1816 the ten-year reconstruction exceeds the register by about 1783. In 1826 it falls short by about 12. | Same | Changed |
| 81 | Eighteen unused register entries | The 18 unused years are all interior to the fitting interval. Nine positive discrepancies precede five negative and four positive. | Changed | Changed |
| 82 | Choosing an additional measurement | A fresh date, a repeated count and a habitat survey constrain different quantities. | Changed | Changed |
| 83 | Encoding stock as a probability | Interpret the predicted fraction as a probability only if it lies in the unit interval. The two outcomes exhaust the mass. | Changed | Changed |
| 84 | The log-odds derivative | At p = 1/2 the derivative contributions are equal. Elsewhere their sum remains r. | Same | Changed |
| 85 | Two later readings | The two later odds are 1 and 4. Extrapolate backwards to 1/4. | Changed | Changed |
| 86 | A revised week-two count | Estimate the new rate before making the week-four comparison. The stated capacity is 100. | Changed | Changed |
| 87 | The effect of one individual | The derivatives at 5 and 95 agree by symmetry and both exceed the derivative at 50. | Same | Changed |
| 88 | Three slopes through one point | Compare the two outer rates with the largest combined rounding error of 0.000001. | Same | Changed |
| 89 | A missing middle count | The geometric mean of the two outer odds is about 2.36684. Its stock is 421.79. | Changed | Changed |
| 90 | Weighting by variance | Recover the common squared discrepancy of 0.0004 from each variance and cost. | Changed | Changed |
| 91 | A clock error | Convert a slope of 0.4 per scaled unit to 0.2 per year before dividing by 0.25. | Changed | Changed |
| 92 | One altered reading | The year-two vector entry is negative while the contribution to loss is positive. | Changed | Changed |
| 93 | Two slope readings | The projection is closer to one than to 0.75. Its arithmetic counterpart is 0.875. | Changed | Changed |
| 94 | Two differences at year two | Observation minus reference and prediction minus observation sum to the prediction error. | Changed | Changed |
| 95 | Units of a residual | Multiply 0.0030878655 by 600 to recover 1.85272 fish per year. | Changed | Changed |
| 96 | Two sources of error | Use the displayed six-decimal stocks to split the error into +1.124408 and +0.233815 fish. | Changed | Changed |
| 97 | A withheld observation | Subtracting the observation or the generating stock gives different signed errors for the same interpolation. | Changed | Changed |
| 98 | An unknown habitat | Recover 432 with either capacity and its own rate before comparing any later counts. | Same | Changed |
| 99 | A second sign test | The cross-product test uses all three exact integers and avoids a rounding tie. | Same | Changed |
| 100 | Index I | Check the weekly route and the time unit for the count perturbation. | Same | Changed |
| 101 | Index II | Verify the route to the free and constrained estimates and their separate denominators. | Same | Changed |
| 102 | Index III | Follow the index to the three loss blocks, conditional projection and five starts. | Changed | Changed |
| 103 | Index IV | Exercises 25 and 29 split the same error at different intermediate stocks. | Changed | Changed |
| 104 | Index V | Follow the Essex links to both spacings and distinguish the sign test from validation. | Changed | Changed |
| 105 | Index VI | Match 16 numbered problems to the board slides, note references and booklet pages. | Changed | Changed |
| 106 | Readings and source examples | Check the reading links, the two distinct weekly forecasts and the source of the register observations. | Same | Changed |

## Exercise and solution books

| Page | Pair | Check | Task | Key |
| ---: | --- | --- | --- | --- |
| 1 | Contents | Separate the instructions and class references from the worked material. | Same | Same |
| 2 | Reference | Check fractional loss, starred factors, time scaling and the two midpoint grids. | Changed | Changed |
| 3 | Exercises 1 and 2 | Recover 0.8 per year from 90 fish per year. Halving the weekly rate doubles the waiting time. | Changed | Changed |
| 4 | Exercises 3 and 4 | Derive a constant slope in log odds. Predict 200/3 and 80 at weeks three and four. | Same | Changed |
| 5 | Exercises 5 and 6 | Recover the initial stock from later dates. Test identifiability at capacity and inside the interval. | Changed | Changed |
| 6 | Exercises 7 and 8 | Perturb the count to 48. Compare derivatives at symmetric stocks and at half capacity. | Changed | Changed |
| 7 | Exercises 9 and 10 | The proposed initial odds imply 120 fish. A rate from the year-two count predicts 571.20 at year four. | Changed | Changed |
| 8 | Exercises 11 and 12 | Check the two closest slopes and predict the withheld middle count without using year zero. | Changed | Changed |
| 9 | Exercises 13 and 14 | Use the positive second derivative of the least-squares objective. Increasing the last slope by 0.014 raises the fit by 0.009. | Changed | Changed |
| 10 | Exercises 15 and 16 | Compare the derivative with the centred difference. Standardising a common discrepancy gives costs 4 and 0.25. | Changed | Changed |
| 11 | Exercises 17 and 18 | Compute a forward reference without training on it. Omitting the conversion of time doubles the inferred coefficient. | Changed | Changed |
| 12 | Exercises 19 and 20 | The fractional mean square for three errors of magnitude three is 0.000025. A single six-fish error has a different denominator. | Changed | Changed |
| 13 | Exercises 21 and 22 | The unconstrained rate 2.4 exceeds the bound of 2. Check the separate two-slope example with its own factors. | Changed | Changed |
| 14 | Exercises 23 and 24 | Express the annual search in log coordinates and compare the two losses at the stated precision. | Changed | Changed |
| 15 | Exercises 25 and 26 | Use the fitted stock, reference and count in the indicated order. Obtain RMS in fish from the data term. | Changed | Changed |
| 16 | Exercises 27 and 28 | Prove disjointness by parity. Distinguish residual units from stock error. | Changed | Changed |
| 17 | Exercises 29 and 30 | Add the printed curve and rate effects. Recover the asymptotic shortfall by summing the limiting contributions. | Changed | Changed |
| 18 | Exercises 31 and 32 | Score the withheld prediction against both targets. Compare ranges under two changes of input. | Same | Changed |
| 19 | Exercises 33 and 34 | Change weekly capacity to 80. Fit two annual capacities through identical counts. | Same | Changed |
| 20 | Exercises 35 and 36 | Select among three named capacities. Show exponential decay of the reciprocal gap. | Changed | Changed |
| 21 | Exercises 37 and 38 | Reject negative capacity and verify the same failure using the ordered integer products. | Same | Changed |
| 22 | Exercises 39 and 40 | Compute the two interior signed errors. Choose a measurement for a specified source of uncertainty. | Changed | Changed |
