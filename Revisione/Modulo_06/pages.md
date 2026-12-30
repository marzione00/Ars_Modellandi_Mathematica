# Module 06 · Paired reading record

Each row covers both pages of a pair. The last two columns compare rendered pages with the [pre-review edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/c2da8a7b6958130215340a20f98c86ae5510f1db/Corso/06). Link targets are checked separately.

## Lecture and teaching notes

| Page | Title | Reading and calculation | Slide | Note |
| --- | --- | --- | --- | --- |
| 1 | Euler’s method, error and stability | The year, minute and week are local time units. The cover leads to the contents. | Same | Same |
| 2 | Contents | The six parts, including the board problems, have separate indexes. | Same | Same |
| 3 | One lake, two predictions | The inflow is continuous. Naming the two methods on the plot would give away the opening prediction. | Changed | Same |
| 4 | The stock that balances the flows | An annual loss coefficient of 0.4 leaves a surviving fraction exp(−0.4). | Same | Same |
| 5 | Subtracting the equilibrium | Subtracting 300 gives a negative deviation with initial value −200. | Changed | Same |
| 6 | A reference value for year four | At year four the remaining gap is 200 exp(−1.6), about 40.38 fish. | Same | Same |
| 7 | The tangent at the initial census | The initial rate of 80 follows from the model. Extending it for one year gives 180. | Changed | Same |
| 8 | How far should the tangent extend? | The tangent crosses after 2.5 years. The actual trajectory stays below the equilibrium. | Same | Same |
| 9 | Change over a short interval | Integrate the decreasing net rate to distinguish the area from its left rectangle. | Changed | Same |
| 10 | A rectangle gives the Euler rule | The left-endpoint rule needs the starting value and the date of the current rate. | Changed | Same |
| 11 | The next slope is 48 | Re-evaluate the rate at 180 to obtain the second gain of 48. | Same | Same |
| 12 | Four steps on the board | Each rate must be multiplied by a one-year interval before the gains can be added. | Changed | Same |
| 13 | Euler’s construction for growth | Trace M2.13 to the earlier English edition. The exponential example starts at one. | Same | Same |
| 14 | An exponential from a product | The leading signed discrepancy is negative because the tangent lies below the exponential. | Changed | Same |
| 15 | When the rate depends on time | The second slope uses time one. The vertical scale must include the positive exact endpoint at time three. | Changed | Same |
| 16 | Checking an affine equation | Transform the numerical recurrence as well as the ODE. Both start at Z = 22. | Same | Changed |
| 17 | One long step or four short steps? | The superscript gives the step. Both stocks refer to year four. | Changed | Same |
| 18 | Reading both clocks | Two occurrences of 228 belong to different dates. Match the grids by calendar time. | Same | Same |
| 19 | A multiplier for the deviation | Compare 1 − bh with exp(−bh) and distinguish a signed deviation from an absolute distance. | Same | Changed |
| 20 | Choose the next census | Ask for the sign of the multiplier before disclosing the first stock. Four choices return to this page. | Changed | Changed |
| 21 | One year at a time | The four annual gains leave a positive gap of 25.92 below equilibrium. | Same | Changed |
| 22 | Four years at a time | A negative factor with magnitude 0.6 gives a crossing with a shrinking envelope. | Same | Changed |
| 23 | A two-cycle after five years per step | Two reflections recover the initial stock. A bounded two-cycle does not decay. | Same | Changed |
| 24 | A negative census at year twelve | A second six-year update produces −92. Clipping would change the recurrence. | Same | Changed |
| 25 | The decay interval | The strict boundary for decay is bh = 2. Monotone approach including arrival stops at bh = 1. | Same | Changed |
| 26 | Landing early | Point out the change of loss coefficient in E12 before comparing arrival and reflection. | Changed | Changed |
| 27 | The same separation per step | Equal magnitudes per update may describe different rates per year. | Same | Changed |
| 28 | Contraction per year | The envelope uses the absolute multiplier. A zero multiplier means immediate arrival. | Same | Changed |
| 29 | A second lake (source lecture 11) | The course plan specifies two polygons. At week three six short steps and two long steps have opposite signed errors. | Changed | Changed |
| 30 | Changing the unit of time | Return to the first balance before converting years to months. Twelve months from 100 give 180. | Same | Changed |
| 31 | How far does the state travel? | Nonnegative weights summing to one give a stock between the two endpoints. | Same | Changed |
| 32 | A test with a larger initial stock | The 900-fish start yields −60 despite a multiplier inside the stability interval. | Changed | Changed |
| 33 | Using the rate at the next state | Solving the implicit linear equation gives a positive denominator for positive step and loss rate. | Same | Changed |
| 34 | Two approximations to one decay | From below equilibrium the smaller deviation factor gives the higher stock. | Same | Changed |
| 35 | One step from an exact state | Starting at the true state isolates the new defect. Taylor expansion gives a minus sign. | Changed | Changed |
| 36 | The defect in fish and in fish per year | At half a year the defect is +3.74615 fish. Dividing by the step changes both units and order. | Changed | Changed |
| 37 | The error carried from yesterday | Subtract true from computed in both the error and the difference of the rates. | Changed | Changed |
| 38 | A budget for the second annual error | The transported +8.4384 and fresh +9.4274 agree with direct subtraction to four decimals. | Changed | Changed |
| 39 | Controlling the growth of errors | The plotted affine bound uses both hL and Ch² equal to 0.25. | Changed | Changed |
| 40 | Why the global order is one | Sum the geometric weights, then bound the power by an exponential. At L = 0 all weights are one. | Changed | Changed |
| 41 | Measuring the order at year four | Take the ratio of two nonzero absolute errors at the same endpoint. | Changed | Changed |
| 42 | The leading error for the lake | Exponentiating the logarithmic expansion gives a positive leading term and a limit of 64 exp(−1.6). | Changed | Changed |
| 43 | Two grids without an exact solution | The subscript on the endpoint now denotes step size. Extrapolation needs a common asymptotic expansion. | Changed | Changed |
| 44 | Cancelling the leading term | The correction reverses the sign of the discrepancy at year four. | Same | Changed |
| 45 | A second slope before accepting the step | Compute the first slope before using it in the prediction. Evaluate the second slope at that prediction. | Changed | Same |
| 46 | The correction for a linear balance | The annual correction gives 164 from the mean of slopes 80 and 48. | Same | Same |
| 47 | Eight rate evaluations | Equal work means eight rate calls. Absolute errors allow comparison on either side of the exact census. | Changed | Same |
| 48 | Does a correction allow a longer step? | The Heun factor attains its minimum at bh = 1. Both stability intervals end at bh = 2. | Same | Same |
| 49 | A release that ends mid-step | Define zero input at the switching instant. Annual rectangles overcount by 60 fish. | Changed | Changed |
| 50 | Putting the switch on the grid | Two half steps in the second year capture the switch at 1.5 exactly. | Changed | Changed |
| 51 | Two tanks in one step | Flow divided by tank volume yields 0.1 per minute. Both updates read the same initial pair. | Changed | Changed |
| 52 | An update that loses dye | Overwriting the first mass changes the second transfer and loses 1.5 grams. | Same | Changed |
| 53 | Two sensors, two multipliers | The two simultaneous masses sum to ten even when the transient disappears too early. | Same | Changed |
| 54 | Which steps preserve the masses? | At ten minutes a swap preserves both masses as a pair but leaves an undamped difference. | Same | Changed |
| 55 | Two volumes, one flow rate | Equal concentrations in unequal volumes imply masses in the ratio one to two. | Same | Changed |
| 56 | A stable update with a negative entry | A transient factor of −0.8 is compatible with a mass of −2. Check both diagonal weights. | Same | Changed |
| 57 | A complex mode | Use the open disc for decay. Its boundary preserves the amplitude. | Changed | Same |
| 58 | A rotating mode with damping | At h = 0.4 the multiplier 0.6 + 0.8i has modulus one. | Same | Same |
| 59 | The free spring gains energy | The plotted coordinates are x and v/2. With the stated release the exact circle has radius one. | Same | Changed |
| 60 | Energy after many steps | For positive initial energy the growth over fifty steps is a factor of about 7.1067. | Changed | Changed |
| 61 | Updating velocity first | Updating velocity first changes the matrix. Its determinant is one. | Changed | Changed |
| 62 | A nearby quadratic is constant | Completing the square establishes definiteness below h = 1. The horizontal line is Q divided by four. | Changed | Changed |
| 63 | A delay in the growth law | A constant history determines the delayed rate during the first delay interval. | Same | Same |
| 64 | The first imaginary crossing | Separating the real and imaginary parts selects the first crossing and gives period four times the delay. | Changed | Same |
| 65 | Holding the delay fixed | Keep the physical delay fixed under refinement. The finite plot illustrates early oscillations. | Changed | Same |
| 66 | A cycle in continuous time | The blue orbit samples the conserved level through (1.2, 1), independently of the Euler polygon. | Changed | Same |
| 67 | An outward drift on a real orbit | Strict convexity gives increasing H along each positive, nonstationary step. The amber line uses h = 0.1. | Changed | Same |
| 68 | A logistic population measured weekly | The weekly growth law starts at 20 with capacity 100. Its exact midpoint occurs at week two. | Changed | Same |
| 69 | The first half-week | The initial tangent underestimates the increase on the convex part of the curve. | Same | Same |
| 70 | An endpoint that hides the error | Halving from 0.5 to 0.25 suggests order 2.10 at week four only. | Changed | Same |
| 71 | Why the leading term disappears | The signed leading coefficient follows from differentiating c/f. It vanishes at week four and is negative at week two. | Changed | Changed |
| 72 | A new scale for the next experiment | Reset the scale to years, capacity 600 and initial fraction one quarter. | Same | Same |
| 73 | An error in fish | Convert the fractional discrepancy into fish before comparing against observations. | Same | Same |
| 74 | Preserving the capacity | With rate one, steps up to one year preserve the whole unit interval. | Changed | Same |
| 75 | The multiplier at capacity | The multiplier at capacity is local. At h = 2 the linear test is inconclusive. | Changed | Same |
| 76 | The error in a predicted rate | Fractions 0.4 and 0.6 have equal rates despite a stock difference of 120. | Same | Same |
| 77 | The slope of a polygon | The segment slope stays at the old rate. Evaluate the residual at the interpolated height. | Same | Same |
| 78 | Five correct observations | The annual data miss the 19.2-fish perturbation halfway between counts. | Same | Same |
| 79 | The slope at the first census | At zero the added sine has zero height and derivative 0.032π per year. | Same | Same |
| 80 | Testing between the observations | The quadratic term in the residual is positive. At year 0.5 the total is negative. | Same | Same |
| 81 | A grid that misses the perturbation | A squared sine evades height and slope checks at each integer year. | Same | Changed |
| 82 | From a residual to an error bound | The estimate needs a uniform residual bound. With matching starts it gives 0.0536 at four years. | Changed | Same |
| 83 | Two tests for a trial curve | Index the twenty midpoints from zero. Separate the initial loss from the equation loss before M07. | Changed | Same |
| 84 | The first crossing | E3 gives the law and initial stock. The tangent reaches 300 when the physical gap is still 200/e. | Changed | Same |
| 85 | Rebuild the ledger | E5 sums the four one-year gains and independently checks the remaining shortfall. | Same | Same |
| 86 | The clock column | E7 compares the correct slope with a frozen clock. The second states differ by one. | Changed | Same |
| 87 | The common grid | E8 subtracts the same exact stock at year eight on both grids. | Changed | Same |
| 88 | A negative second step | E11 keeps the negative iterate and distinguishes divergence from reflection. | Changed | Same |
| 89 | Choosing a time step | E12 uses the 0.3 coefficient. Arrival at 10/3 and reflection at 20/3 require different endpoint rules. | Changed | Same |
| 90 | An implicit census | E16 solves the backward equation and brackets the exact census. | Changed | Same |
| 91 | Tracing the second error | E18 starts the second tangent at the exact year-one stock. The signed total is positive. | Changed | Changed |
| 92 | Recover the order | E20 calculates orders from consecutive error ratios with a fixed final date. | Same | Same |
| 93 | Predict and correct | E22 distinguishes the predicted 180 from the accepted 164. | Changed | Same |
| 94 | Two writes to memory | E25 contrasts simultaneous and sequential writes with the same two initial masses. | Same | Same |
| 95 | A complex exponent | E28 compares the discrete modulus with continuous decay at the boundary. | Same | Same |
| 96 | Artificial spring energy | E29 distinguishes the energy factor from the amplitude factor. | Same | Same |
| 97 | A biological delay | E31 checks the phase condition using the ratio of period to delay. | Same | Same |
| 98 | A misleading convergence rate | E34 states the weekly parameters and checks the lower apparent order at week two. | Changed | Changed |
| 99 | Five correct measurements | E38 distinguishes the largest missed count from the initial derivative mismatch. | Same | Same |
| 100 | Index I | Index I leads to the eight tangent and timing topics including the historical code M2.13. | Same | Same |
| 101 | Index II | Index II separates arrival, alternation, nonnegativity and the implicit update. | Same | Same |
| 102 | Index III | Index III links each error calculation to the first page of its pair. | Same | Same |
| 103 | Index IV | Index IV covers both three-page delay and two-page predator–prey examples. | Same | Same |
| 104 | Index V | Index V leads from weekly growth to the two terms in the trial loss. | Same | Same |
| 105 | Index VI | Index VI maps the sixteen board problems to their worked pages. | Same | Same |
| 106 | Readings and source examples | The source directory separates the earlier lecture, readings and laboratory. See Q10 for the historical locator. | Same | Same |

## Practice and worked solutions

| Page | Content | Reading and calculation | Task | Key |
| --- | --- | --- | --- | --- |
| 1 | Contents | Check all five groups of eight and the separate roles of the two booklets. | Same | Same |
| 2 | Reference | Define the signed error, exact-start defect and nonzero initial energy for the ratio. | Changed | Changed |
| 3 | E1 and E2 | Use uniqueness for the equilibrium barrier and the initial shortfall for the half-life. | Changed | Changed |
| 4 | E3 and E4 | Distinguish tangent arrival from actual arrival and integrate a rate in fish per year. | Changed | Changed |
| 5 | E5 and E6 | Recover the four gains. Check exponential growth against the exact endpoint. | Same | Same |
| 6 | E7 and E8 | Leave room below zero for negative states and errors. Compare both grids at year eight. | Changed | Changed |
| 7 | E9 and E10 | Use a completed table for the four predictions and identify the two dates giving 228. | Changed | Changed |
| 8 | E11 and E12 | The first case uses 0.4, the second 0.3. Recompute the table for the second law. | Changed | Changed |
| 9 | E13 and E14 | Divide the log magnitude by elapsed time. Draw both week-three polygons from the plan. | Changed | Changed |
| 10 | E15 and E16 | At 800 the forward update gives zero. The implicit formula uses the new state. | Changed | Changed |
| 11 | E17 and E18 | Check both the defect per year and the signed split at year two. | Changed | Changed |
| 12 | E19 and E20 | For L = 0 all weights equal one. The new table gives 6h. Use ratios at a common date. | Changed | Changed |
| 13 | E21 and E22 | Separate cancellation across grids from slope averaging within a step. | Changed | Changed |
| 14 | E23 and E24 | Test the stability endpoints and stop a rectangle at the closing date. | Changed | Changed |
| 15 | E25 and E26 | Compare the overwritten mass with the exact swap at ten minutes. | Changed | Changed |
| 16 | E27 and E28 | Compare admissible masses with decay of a mode, including the complex boundary. | Changed | Same |
| 17 | E29 and E30 | Check both the physical energy factor and invariance of the modified quadratic. | Changed | Changed |
| 18 | E31 and E32 | Recover the period from the critical delay and evaluate H after one Euler step. | Same | Changed |
| 19 | E33 and E34 | The half-week error is negative. At week four the first-order term cancels. | Changed | Changed |
| 20 | E35 and E36 | Use the annual capacity to recover fish. Local decay allows an overshoot at step 1.5. | Same | Same |
| 21 | E37 and E38 | Evaluate the residual at the segment height and the sine derivative at time zero. | Changed | Same |
| 22 | E39 and E40 | Check the perturbation between observations. Both constant equilibria fail the initial condition. | Changed | Changed |
