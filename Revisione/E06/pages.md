# E06 · Paired pages

The two status columns compare page images with the [edition before E06](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/66da274c6da6dc74e7878b51f069288658d3832c). A changed source citation can alter an image. The test in the third column applies to the current pair. The [first reading](../Modulo_06/pages.md) preserves the previous titles and observations.

## Lecture and teaching notes

| Page | Title | Reading and calculation | Slide | Note |
| --- | --- | --- | --- | --- |
| 1 | Euler’s method, error and stability | The year, minute and week are local time units. The cover leads to the contents. | Changed | Changed |
| 2 | Contents | The calculations compare predicted stocks with an exact model. With five- or six-year steps only two complete updates occur in twelve years. | Changed | Changed |
| 3 | One lake, two predictions | At the two successive amber endpoints the net rates are −48 and +28.8 fish per year. The exact stock stays below 300. | Changed | Changed |
| 4 | The stock that balances the flows | The original cohort leaves about 67.03 survivors after one year. The expected total also includes surviving arrivals. | Same | Changed |
| 5 | Subtracting the equilibrium | Subtracting 300 gives a negative deviation with initial value −200. | Same | Changed |
| 6 | A reference value for year four | Integrate survival of the arrivals, then add survivors from the first census. The two terms sum to about 259.62 fish at year four. | Same | Changed |
| 7 | The tangent at the initial census | The initial rate of 80 follows from the model. Extending it for one year gives 180. | Same | Changed |
| 8 | The tangent reaches 300 fish | The tangent reaches 300 when the stock is about 226.42. Net growth still exceeds 29 fish per year at this date. | Changed | Changed |
| 9 | Change over a short interval | Integrate the decreasing net rate to distinguish the area from its left rectangle. | Same | Changed |
| 10 | A rectangle gives the Euler rule | The left-endpoint rule needs the starting value and the date of the current rate. | Same | Changed |
| 11 | The second annual update | The two possible slopes at year one differ by 5.6256 fish per year. Over a year this removes two fifths of the initial error. | Changed | Changed |
| 12 | Four annual changes in stock | Rounding each stock gives fixed points at 299 and 301. The real-valued recurrence has only one. | Changed | Changed |
| 13 | Euler’s construction for growth | Trace M2.13 to the earlier English edition. The exponential example starts at one. | Same | Changed |
| 14 | An exponential from a product | Two quarter-steps multiply by 1.5625 while one half-step multiplies by 1.5. Both predictions remain below the exponential. | Same | Changed |
| 15 | When the rate depends on time | The second slope uses time one. The vertical scale must include the positive exact endpoint at time three. | Changed | Same |
| 16 | Checking an affine equation | Transform the numerical recurrence as well as the ODE. Both start at Z = 22. | Changed | Changed |
| 17 | One four-year step and four annual steps | The superscript gives the step. Both stocks refer to year four. | Changed | Changed |
| 18 | Two estimates of 228 fish | Read the two-step row against the year. At year two 228 is too high by 17.8658 fish. At year eight it is too low by 63.8476. | Changed | Changed |
| 19 | A multiplier for the deviation | Compare 1 − bh with exp(−bh) and distinguish a signed deviation from an absolute distance. | Same | Changed |
| 20 | Choose the next census | The five-year plot ends at year ten even though all four axes extend to twelve. Two six-year updates reach year twelve. | Changed | Changed |
| 21 | One year at a time | After four annual steps the shortfall is 25.92. The signed deviation is −25.92 and the signed error is positive. | Changed | Changed |
| 22 | Four years at a time | A negative factor with magnitude 0.6 gives a crossing with a shrinking envelope. | Same | Changed |
| 23 | A cycle of two five-year steps | Two reflections recover the initial stock. A bounded two-cycle does not decay. | Changed | Changed |
| 24 | A negative estimate at year twelve | A further step from −92 gives 848.8. Starting again at zero would give 720. | Changed | Changed |
| 25 | The decay interval | Strict increase from below excludes direct arrival at bh = 1. Asymptotic decay also excludes bh = 2. | Changed | Changed |
| 26 | Zero multiplier after 2.5 years | Point out the change of loss coefficient in E12 before comparing arrival and reflection. | Changed | Changed |
| 27 | Separation between two initial stocks | Equal magnitudes per update may describe different rates per year. | Changed | Changed |
| 28 | Contraction per year | The envelope uses the absolute multiplier. A zero multiplier means immediate arrival. | Same | Changed |
| 29 | Two grids for the second lake | Week one on the fine grid and week three on the coarse grid both give 42.5. The finer result at week three is 49.53125. | Changed | Changed |
| 30 | Changing the unit of time | Use exactly 1/30 per month. Rounding to 0.033 before taking a 12-month step adds 0.4 fish. | Changed | Changed |
| 31 | The update as a weighted average | Nonnegative weights summing to one give a stock between the two endpoints. | Changed | Changed |
| 32 | A test with a larger initial stock | The 900-fish start yields −60 despite a multiplier inside the stability interval. | Changed | Changed |
| 33 | Backward Euler for the lake | Solving the implicit linear equation gives a positive denominator for positive step and loss rate. | Changed | Changed |
| 34 | Two approximations to one decay | Reverse the sign of the starting gap. From 500 the forward and backward estimates bracket the exact stock in the reverse order. | Same | Changed |
| 35 | One step from an exact state | Lecture 11, p. 13, uses the opposite subtraction order. Its state defect is the negative of the one defined here. | Same | Changed |
| 36 | The defect in fish and in fish per year | At half a year the state defect is +3.74615 fish. Lecture 11 has rate defect −7.49230 fish per year. | Same | Changed |
| 37 | Propagation of a state error | The exact-start tangent ends at 219.5616. The distances to the other two endpoints give the error split on p. 38. | Changed | Changed |
| 38 | Two contributions to the error at year two | Interchanging one exact and one Euler update preserves their product on the deviation. Their common result gives an independent intermediate value. | Changed | Changed |
| 39 | Controlling the growth of errors | The plotted affine bound uses both hL and Ch² equal to 0.25. | Same | Changed |
| 40 | A first-order bound at fixed time | Sum the geometric weights, then bound the power by an exponential. At L = 0 all weights are one. | Changed | Changed |
| 41 | Measuring the order at year four | Take the ratio of two nonzero absolute errors at the same endpoint. | Same | Changed |
| 42 | The leading error for the lake | Exponentiating the logarithmic expansion gives a positive leading term and a limit of 64 exp(−1.6). | Same | Changed |
| 43 | Two grids without an exact solution | The subscript on the endpoint now denotes step size. Extrapolation needs a common asymptotic expansion. | Same | Changed |
| 44 | Cancelling the leading term | The correction reverses the sign of the discrepancy at year four. | Same | Changed |
| 45 | A second slope before accepting the step | Compute the first slope before using it in the prediction. Evaluate the second slope at that prediction. | Changed | Changed |
| 46 | The correction for a linear balance | Subtract the exact step factor. The coefficient of the cubic term is positive. Multiplying by the negative deviation reverses the sign of the stock error. | Same | Changed |
| 47 | Eight rate evaluations | Equal work means eight rate calls. Absolute errors allow comparison on either side of the exact census. | Changed | Changed |
| 48 | Heun’s interval of decay | The Heun factor attains its minimum at bh = 1. Both stability intervals end at bh = 2. | Changed | Changed |
| 49 | A release that ends mid-step | Define zero input at the switching instant. Annual rectangles overcount by 60 fish. | Same | Changed |
| 50 | Putting the switch on the grid | Two half steps in the second year capture the switch at 1.5 exactly. | Changed | Changed |
| 51 | Two tanks in one step | Flow divided by tank volume yields 0.1 per minute. Both updates read the same initial pair. | Same | Changed |
| 52 | An update that loses dye | Update B before A with the same faulty overwrite. This creates 1.5 g instead of losing it. | Changed | Changed |
| 53 | Two sensors, two multipliers | Compare the five-minute result with M06 p. 88 and M05 p. 77. The two mass errors sum to zero. | Same | Changed |
| 54 | Nonnegative masses and decay of the gap | The ten-minute update exchanges the two masses. The gap alternates indefinitely while the total stays at 10 g. | Changed | Changed |
| 55 | Two volumes, one flow rate | Equal concentrations in unequal volumes imply masses in the ratio one to two. | Same | Changed |
| 56 | A stable update with a negative entry | A twelve-minute step sends (10,0) to (−2,12) and (0,10) to (6,4). One admissible starting pair cannot validate all starts. | Same | Changed |
| 57 | Euler’s stability disc | Use the open disc for decay. Its boundary preserves the amplitude. | Changed | Changed |
| 58 | A rotating mode with damping | At h = 0.4 the multiplier 0.6 + 0.8i has modulus one. | Changed | Changed |
| 59 | Energy gain in a forward Euler step | The plotted coordinates are x and v/2. With the stated release the exact circle has radius one. | Changed | Changed |
| 60 | Energy after many steps | Check 1.01 to the power 100 after halving the step, keeping T = 5. | Same | Changed |
| 61 | Updating velocity first | Updating velocity first changes the matrix. Its determinant is one. | Same | Changed |
| 62 | The quadratic preserved by symplectic Euler | At h = 0.2 the energy ratio remains between 1/1.2 and 1/0.8. The first value is 0.8656. The invariant Q/4 is one. | Changed | Changed |
| 63 | A delay in the growth law | A constant history determines the delayed rate during the first delay interval. | Same | Changed |
| 64 | The first imaginary roots | Implicit differentiation gives a strictly positive real crossing speed. Check which zeros of cosine have positive sine. | Changed | Changed |
| 65 | Holding the delay fixed | Keep the physical delay fixed under refinement. The finite plot illustrates early oscillations. | Same | Changed |
| 66 | A cycle in continuous time | The blue orbit samples the conserved level through (1.2, 1), independently of the Euler polygon. | Same | Changed |
| 67 | Outward drift of the Euler polygon | Strict convexity gives increasing H along each positive, nonstationary step. The amber line uses h = 0.1. | Changed | Changed |
| 68 | A logistic population measured weekly | The weekly growth law starts at 20 with capacity 100. Its exact midpoint occurs at week two. | Changed | Changed |
| 69 | The first half-week | The initial tangent underestimates the increase on the convex part of the curve. | Same | Changed |
| 70 | Errors at weeks two and four | Read both columns of the error table. The same two step lengths give observed orders about 1.02 and 2.10. | Changed | Changed |
| 71 | Cancellation in the weekly model | Insert the corrected solution into the recurrence, bound its defect, divide the correction by f and integrate. The coefficient at week two is about −3.867. | Changed | Changed |
| 72 | An annual model with capacity 600 | Reset the scale to years, capacity 600 and initial fraction one quarter. | Changed | Changed |
| 73 | An error in fish | At a quarter-year step, compare the error at the endpoint with the largest absolute discrepancy on the 400 midpoints. The two figures use different dates. | Same | Changed |
| 74 | Preserving the capacity | With rate one, steps up to one year preserve the whole unit interval. | Same | Same |
| 75 | The multiplier at capacity | The two-step deviation multiplier of the logistic map at h = 2 is 1 − 8d²(1 + d). For nonzero deviations up to 0.2 in magnitude the distance decreases after a pair of updates. | Changed | Changed |
| 76 | The error in a predicted rate | Fractions 0.4 and 0.6 have equal rates despite a stock difference of 120. | Same | Changed |
| 77 | The slope of a polygon | The segment slope stays at the old rate. Evaluate the residual at the interpolated height. | Same | Changed |
| 78 | Five correct observations | The ordinary sine is retained on M07 pp. 11–12. The squared sine on p. 81 changes frequency in a later M07 experiment. | Same | Changed |
| 79 | The slope at the first census | At zero the added sine has zero height and derivative 0.032π per year. | Changed | Changed |
| 80 | Testing between the observations | The quadratic term in the residual is positive. At year 0.5 the total is negative. | Changed | Changed |
| 81 | A grid that misses the perturbation | A squared sine evades height and slope checks at each integer year. | Changed | Changed |
| 82 | From a residual to an error bound | Use the exact error equation with coefficient 1 − u − g. A bound on the residual at finitely many times cannot justify the continuous estimate. | Same | Changed |
| 83 | Two tests for a trial curve | Index the twenty midpoints from zero. Separate the initial loss from the equation loss before M07. | Changed | Changed |
| 84 | A tangent through equilibrium | E3 gives the law and initial stock. The tangent reaches 300 when the physical gap is still 200/e. | Changed | Changed |
| 85 | Four annual increments | E5 sums the four one-year gains and independently checks the remaining shortfall. | Changed | Changed |
| 86 | Time in the rate evaluation | E7 compares the correct slope with a frozen clock. The second states differ by one. | Changed | Changed |
| 87 | The common grid | E8 subtracts the same exact stock at year eight on both grids. | Changed | Changed |
| 88 | A cycle and a negative estimate | E11 keeps the negative iterate and distinguishes divergence from reflection. | Changed | Changed |
| 89 | Choosing a time step | E12 and revision W11 use 90 and 0.3. The four-year estimates from 100 are 340 and 292. | Changed | Changed |
| 90 | A four-year backward step | E16 solves the backward equation and brackets the exact census. | Changed | Changed |
| 91 | The second annual error | E18 checks the sum independently from the first defect and the factor exp(−0.4). | Changed | Changed |
| 92 | Order estimated from three grids | E20 calculates orders from consecutive error ratios with a fixed final date. | Changed | Changed |
| 93 | The two slopes in Heun’s method | E22 distinguishes the predicted 180 from the accepted 164. | Changed | Changed |
| 94 | Order of the tank updates | E25 reverses the faulty assignments to check both possible signs of the mass error. | Changed | Changed |
| 95 | A complex exponent | E28 compares the discrete modulus with continuous decay at the boundary. | Same | Changed |
| 96 | Artificial spring energy | E29 distinguishes the energy factor from the amplitude factor. | Changed | Changed |
| 97 | A biological delay | E31 checks the phase condition using the ratio of period to delay. | Changed | Changed |
| 98 | Order at the fourth week | E34 adds a third grid. At week four the next error ratio is about 4.12. | Changed | Changed |
| 99 | Five correct measurements | E38 checks the sign of the slope discrepancy at the next count. Averaging the first four signed residuals gives zero. | Changed | Changed |
| 100 | Index I | Compare the two occurrences of 228 and the second slopes in the two initial value problems. | Changed | Changed |
| 101 | Index II | Check the sign after an update from 900 and repeat the two-date comparison in the weekly model. | Changed | Changed |
| 102 | Index III | Separate the error inherited by a smooth step from the mismatch at an input switch. | Changed | Changed |
| 103 | Index IV | Identify which quadratic or mass is conserved and what to hold fixed on two finer grids. | Changed | Changed |
| 104 | Index V | Use two dates to detect cancellation, then add a midpoint to distinguish equal values from equal slopes. | Changed | Changed |
| 105 | Index VI | Group the class exercises by the quantity tested. The sixteen links point to the respective board examples. | Changed | Changed |
| 106 | Readings and source examples | The source directory separates the earlier lecture, readings and laboratory. See Q10 for the historical locator. | Same | Changed |

## Practice and worked solutions

| Page | Content | Reading and calculation | Task | Key |
| --- | --- | --- | --- | --- |
| 1 | Contents | Check all five groups of eight and the separate roles of the two booklets. | Changed | Changed |
| 2 | Reference | Define the signed error, exact-start defect and nonzero initial energy for the ratio. | Changed | Changed |
| 3 | E1 and E2 | Use uniqueness for the equilibrium barrier and the initial shortfall for the half-life. | Changed | Changed |
| 4 | E3 and E4 | Distinguish tangent arrival from actual arrival and integrate a rate in fish per year. | Changed | Changed |
| 5 | E5 and E6 | Recover the four gains. Check exponential growth against the exact endpoint. | Changed | Changed |
| 6 | E7 and E8 | Leave room below zero for negative states and errors. Compare both grids at year eight. | Changed | Changed |
| 7 | E9 and E10 | Use a completed table for the four predictions and identify the two dates giving 228. | Changed | Changed |
| 8 | E11 and E12 | The first case uses 0.4, the second 0.3. Recompute the table for the second law. | Changed | Changed |
| 9 | E13 and E14 | Divide the log magnitude by elapsed time. Draw both week-three polygons from the plan. | Changed | Changed |
| 10 | E15 and E16 | At 800 the forward update gives zero. The implicit formula uses the new state. | Changed | Changed |
| 11 | E17 and E18 | Check both the defect per year and the signed split at year two. | Changed | Changed |
| 12 | E19 and E20 | For L = 0 all weights equal one. The new table gives 6h. Use ratios at a common date. | Changed | Changed |
| 13 | E21 and E22 | Separate cancellation across grids from slope averaging within a step. | Changed | Changed |
| 14 | E23 and E24 | Test the stability endpoints and stop a rectangle at the closing date. | Same | Changed |
| 15 | E25 and E26 | Reverse the order of the faulty assignments to produce excess dye. Compare this error with the simultaneous exchange of masses at ten minutes. | Changed | Changed |
| 16 | E27 and E28 | Compare admissible masses with decay of a mode, including the complex boundary. | Same | Changed |
| 17 | E29 and E30 | Check both the physical energy factor and invariance of the modified quadratic. | Changed | Changed |
| 18 | E31 and E32 | Recover the period from the critical delay and evaluate H after one Euler step. | Changed | Changed |
| 19 | E33 and E34 | The half-week error is negative. At week four the first-order term cancels. | Changed | Changed |
| 20 | E35 and E36 | Recover the annual estimate from the squared gap. Test one step of length 1.5 and a pair of steps at the boundary h = 2. | Changed | Changed |
| 21 | E37 and E38 | Evaluate the residual at the segment height and the sine derivative at time zero. | Changed | Changed |
| 22 | E39 and E40 | Check the perturbation between observations. Both constant equilibria fail the initial condition. | Same | Changed |
