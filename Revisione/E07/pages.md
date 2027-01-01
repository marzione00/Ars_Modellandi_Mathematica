# E07 · Paired pages

The two status columns compare page images with the [edition before E07](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/8f1cd806c42dd8aaccbaa7f9e69f3ee58f0ac7f0). A changed source citation can alter an image. The test in the third column applies to the current pair. The [first reading](../Modulo_07/pages.md) preserves the previous titles and observations.

## Lecture and teaching notes

| Page | Title | Reading and calculation | Slide | Note |
| --- | --- | --- | --- | --- |
| 1 | Physics-informed neural networks | Start with the same five annual counts as M06. At half a year the two predictions are 212.80 and 232.00 fish. | Changed | Changed |
| 2 | Contents | Follow the four calculations on slide 20, including each return link. Check that the input vector stays fixed. | Changed | Changed |
| 3 | Five censuses of the same lake | Set K = 600 and N(0) = 150 before recovering a difference of 19.2 fish. | Changed | Changed |
| 4 | The rate prescribed by the model | After one year the initial tangent underestimates the gain by about 22.72 fish. The rate is increasing over that interval. | Same | Changed |
| 5 | Three observations in four weeks | Weekly fraction 1/5 gives odds 1/4. Annual fraction 1/4 gives odds 1/3. | Same | Changed |
| 6 | Logistic growth through the same counts | At weeks one and three the line has discrepancies +5/3 and −5/3 in individuals. | Changed | Changed |
| 7 | Mean squared error at observation times | Compute the average of squared model-minus-observation differences in fractions. | Changed | Changed |
| 8 | One more census | One discrepancy of 5/3 gives mean absolute error 5/12 and RMS error 5/6 in individuals. | Same | Changed |
| 9 | A tangent through a measured point | The three times at half capacity are 3 in the trial, 2 weeks and ln 3 years respectively. | Same | Changed |
| 10 | The signed slope discrepancy | A positive slope 1/8 gives a negative residual of −1/8 at the crossing. | Same | Changed |
| 11 | Return to the annual lake | Convert a 0.032 annual perturbation to 19.2 fish. | Changed | Changed |
| 12 | Five correct heights, five wrong slopes | The height error vanishes at every integer year. Averaging the first two signed residuals gives zero despite an RMS of 0.032π per year. | Changed | Changed |
| 13 | The hyperbolic tangent | At the origin the slope against the argument is one. The slope against x is a. | Changed | Changed |
| 14 | The logistic sigmoid | Invert the sigmoid at 1/5 and 1/4 to distinguish the two lakes. | Same | Changed |
| 15 | Centring the time axis | With bias 0.5 the scale change from one to two moves the crossing from year one to year 1.5. | Same | Changed |
| 16 | Changing the width | The input reaches one at year four for a=1 and at year 8/3 for a=3. | Same | Changed |
| 17 | A weight and a vertical shift | Place the output bias outside the activation. | Same | Changed |
| 18 | When a fraction leaves its range | At w=0.7 the output ranges from about −0.175 to 1.175 over the given interval. | Same | Changed |
| 19 | Three units in parallel | Count three triples and a free bias. Match their order to the CSV. | Same | Changed |
| 20 | A network to calculate by hand | Read the annual parameters in triples. The weekly example instead groups both input scales together. | Same | Changed |
| 21 | The height at year two | All three activations are zero at the centre, leaving the output bias. | Same | Changed |
| 22 | Moving the input back one year | The first and third contributions combine into 0.5 tanh s. The year-one and year-three fractions sum to one. | Same | Changed |
| 23 | One application of the chain rule | Retain the factor 1/2 when converting a scaled slope to a time slope. | Same | Changed |
| 24 | The slope at year two | The signed contributions 0.15, −0.10 and +0.10 sum to 0.15. | Changed | Changed |
| 25 | A numerical derivative check | The wide secant in the drawing gives 0.154899 per year. Use the smaller spacing for the reported derivative check. | Same | Changed |
| 26 | Choosing the increment | At year two the cubic coefficient in the hand curve is 1/80. Multiplication by the squared increment predicts the leading error. | Changed | Changed |
| 27 | Carrying a value and a derivative | Propagate the independent variable with derivative one. | Same | Changed |
| 28 | Two directions of differentiation | The reverse chain through the single-unit example gives 0.3 times one minus the squared activation. | Same | Changed |
| 29 | Moving one weight | At zero activation the output weight can still change the time slope. | Same | Changed |
| 30 | Moving one bias | The hidden bias sensitivity decays away from the centre. The output bias sensitivity is one. | Same | Changed |
| 31 | Growth in scaled time | Check the direction of the chain rule between s and t. | Changed | Changed |
| 32 | Omitting the time scale halves the rate | A unit annual coefficient corresponds to a scaled coefficient of two. Reading the latter per year doubles the estimate. | Changed | Changed |
| 33 | Two weekly units and a sigmoid | Use two units, the weekly parameter order and x=t/4. | Changed | Changed |
| 34 | A second chain rule for the output | Include p(1−p) and compute the prescribed rate at the predicted height. | Same | Changed |
| 35 | A slope test at the predicted height | The hand slope is short by 60 fish per year. Its stock falls short by 126.74 fish on that date. | Same | Changed |
| 36 | A straight line under the same test | The two signed errors of the weekly line give a mean square of 0.001035404. | Same | Changed |
| 37 | Twenty dates for the equation residual | The first and last training times are years 0.1 and 3.9. The green point at zero is the target of 150 fish. | Changed | Changed |
| 38 | Four hundred reserved dates | In units of 0.005 years the first two training indices are 20 and 60. All 400 reserved indices are odd. | Changed | Changed |
| 39 | From slopes to a loss | Divide the sum by twenty. The 2.1-year contribution is roughly 0.000494. | Same | Changed |
| 40 | Including the first count | Later observations have zero weight. The annual loss is 0.00738646 even if a different check count is reserved. | Changed | Changed |
| 41 | Two solutions with no growth | Test both constant equilibria in the differential equation. | Changed | Changed |
| 42 | The initial count determines the constant | Set 1/(1+C)=1/4. The blue curve has C=3. The other curves correspond to C=1 and C=9. | Changed | Changed |
| 43 | Imposing the first count exactly | Even the steepest of the three lines starts with slope below 3/16 per year. | Same | Changed |
| 44 | Eliminating the output bias | An output shift d at half capacity reduces the required rate by d squared. The predicted slope stays fixed. | Same | Changed |
| 45 | An error hidden at twenty dates | Check a double zero at each training time. This counterexample ranges over smooth trials without restricting the number of neurons. | Changed | Changed |
| 46 | A check inside the first interval | The maximum is 12 fish for forty midpoints, 6 for eighty and 11.706339 for four hundred. | Changed | Changed |
| 47 | Three quantities to report | Keep maximum and RMS state errors in fish and the RMS residual in inverse years. | Same | Changed |
| 48 | How the two errors are related | Factor the difference of the two logistic right sides to get 1−g−u. | Changed | Changed |
| 49 | An interval estimate | Apply the integrating factor on the entire interval with the initial contribution included. | Changed | Changed |
| 50 | A uniform residual bound over four years | At year 0.025 the added slope is 0.2π per year. The residual exceeds 0.61 despite all twenty zeros. | Changed | Changed |
| 51 | Neural trial functions | Separate early neural trial functions from the later PINN formulation. | Changed | Changed |
| 52 | The least-squares residual vector | Replacing √20 by 20 divides the equation contribution by a further factor of twenty. | Changed | Changed |
| 53 | From time slopes to a gradient | The TikZ product is DᵀF. The gradient of the full loss is twice that column. | Changed | Changed |
| 54 | The complex-step derivative | The imaginary part of the cubic gives slope estimates 11.99 and 11.9975 at increments 0.1 and 0.05. | Changed | Changed |
| 55 | Training one bias by hand | The one-bias trial solves the equation for every bias. Only the initial mismatch remains. | Changed | Changed |
| 56 | One step of gradient descent | One unit step lowers the initial stock from 300 to 226.52. A step of four overshoots the target of 150. | Same | Changed |
| 57 | Five initial networks | The same nine initial draws enter all three cases. The constrained fit computes c at the start and at every update. | Changed | Changed |
| 58 | Stopping a numerical fit | Check free bounds, three tolerances, call accounting and the stop codes. | Same | Changed |
| 59 | Selecting a run by training loss | Rank the five stored training losses before evaluating the reserved grid. | Changed | Changed |
| 60 | Reading the fitted coefficients | The variation of the first activation is bounded by twice the magnitude of its input scale. The last weight is below 10⁻¹⁴ in magnitude. | Same | Changed |
| 61 | An exact one-unit representation | Convert the linear log odds into one exact tanh channel. | Changed | Changed |
| 62 | Different weights, identical curves | Reverse a, b and w together, permute whole units or vary an inactive unit. The solution alone cannot determine these coefficients. | Same | Changed |
| 63 | Stock errors on the reserved grid | Rounding the exact bias to six decimals changes the stock near half capacity by about 0.000043 fish. | Changed | Changed |
| 64 | A comparison with Euler | Compare linear Euler interpolation on the same grid with the endpoint check in M06. | Changed | Changed |
| 65 | An independent derivative check | Vary the centred difference increment while holding the fitted curve fixed. | Changed | Changed |
| 66 | The constrained run | The exact constraint removes a Jacobian column and a residual row. Seed 47 reaches the limit despite satisfying the initial condition. | Changed | Changed |
| 67 | A prediction beyond week three | Changing the second bias within its last printed decimal gives 79.997541 and 79.997573. The reported 79.997560 lies between the two. The E15 check with the recovered weights gives 79.99756028. | Changed | Changed |
| 68 | Growth with a seasonal rate | Restore the annual parameters and four-year period for seasonal growth. | Changed | Changed |
| 69 | The integrated growth coefficient | At year one the rates agree while the accumulated rates differ. At year two these roles reverse. | Changed | Changed |
| 70 | Solving by the odds | Use odds 1/3 at zero and the integrated rate to obtain the exact seasonal reference. | Same | Changed |
| 71 | Census dates that distinguish two laws | At year three the seasonal and constant predictions are 503.07 and 522.03 fish. The signed difference has changed sign since year one. | Changed | Changed |
| 72 | Training with the seasonal coefficient | At year two testing the exact seasonal solution against the constant law gives a spurious residual of −0.4u(1−u). | Same | Changed |
| 73 | Five stops at the evaluation limit | All five starts reached 500 evaluations. The losses for seeds 59 and 23 differ by about 2.44 × 10⁻¹². | Changed | Changed |
| 74 | Peak stock error and peak residual | The sampled stock maximum occurs at 1.175. The largest absolute residual occurs at 0.005. | Changed | Changed |
| 75 | A second Euler comparison | The Euler maximum is 8.21748 fish at a quarter-year step. The reported network RMS stock error lies between 0.00213 and 0.04251 fish. | Changed | Changed |
| 76 | After the fitted interval | The signed errors at years four, five and six are approximately +0.00534, +1.03 and +1.88 fish. | Changed | Changed |
| 77 | A capacity check at long times | Sum the three signed limiting contributions and the bias to obtain 599.221 fish. | Same | Changed |
| 78 | Changing years to months | Divide the derivative and rate by twelve when switching to months. | Changed | Changed |
| 79 | Keeping the same objective | Applying 144 to the entire monthly loss gives 0.3024. Applying it just to the equation term gives 0.0164. | Same | Changed |
| 80 | Comparing the fifteen archived fits | Match fifteen parameter vectors, seeds and stopping records to the laboratory. | Changed | Changed |
| 81 | Observed and predicted stocks at year one | At year one reference minus observation is +3.22 fish. Hand network minus observation is −74.94 fish. | Changed | Changed |
| 82 | The initial count leaves the rate free | The exact positive-time formula divides the change in log odds by elapsed time. It cannot be used at zero. | Changed | Changed |
| 83 | Estimating a rate from later counts | With all three later counts the fixed network gives 0.03581487. Omitting year one raises the mean to 0.04592240. | Changed | Changed |
| 84 | One more observation | Convert a single fractional discrepancy to an RMS count over four dates. | Same | Changed |
| 85 | The wrong tangent | Check the sign of the excess slope at years zero through four. | Changed | Changed |
| 86 | Moving the centre | The shifted unit has centre 1.5 and slope one there. | Same | Changed |
| 87 | Respecting capacity | A weight of 0.51 respects the finite interval bound but gives a limiting fraction of 1.01. | Same | Changed |
| 88 | A changed weight | A change of 0.02 adds six fish per year to the predicted slope while leaving the central stock unchanged. | Same | Changed |
| 89 | Halving the increment | Halving a centred increment divides the leading error by four. | Changed | Changed |
| 90 | A sigmoid output | One factor 1/4 comes from scaling time and the other from the final activation at half capacity. | Same | Changed |
| 91 | Disjoint dates | The 20 and 60 grids share every training date. The parity proof requires the stipulated 400-date grid. | Same | Changed |
| 92 | An empty lake | With variable initial weight, empty and quarter-full have equal losses at 9/16. | Same | Changed |
| 93 | Twelve hidden fish | At year 0.05 the derivative of the added term vanishes. The change in the required rate gives a negative residual. | Changed | Changed |
| 94 | Scaling a column | A divisor of twenty on each equation row gives the wrong cost 0.00045 instead of 0.0052. | Same | Changed |
| 95 | A stopping decision | Read status 0 and status 1 before comparing losses. | Changed | Changed |
| 96 | An effective bias | Omitting the nearly constant first contribution changes the prediction by about 0.215 fish. | Same | Changed |
| 97 | Comparing numerical grids | Compute log base two of the sampled error ratio. | Changed | Changed |
| 98 | A useful census | Year one separates the two laws by about 38.14 fish. Year two does not. | Same | Changed |
| 99 | A change of time unit | A monthly mean square of 0.0001 gives the weighted value 0.0144. | Same | Changed |
| 100 | Index I | Compare the signed weekly line errors at weeks one and three. | Changed | Changed |
| 101 | Index II | Two output changes of the same size have different effects at the centre. Compare the first weight and the shared bias. | Changed | Changed |
| 102 | Index III | At a peak subtract the rate difference to get −w(1−2u−w). Evaluate its sign at 0.05 years. | Same | Changed |
| 103 | Index IV | Changing the initial count from 150 to 120 delays half capacity by ln(4/3) years. | Changed | Changed |
| 104 | Index V | A year-three measurement separates the two reference curves by about 19 fish. A year-four measurement cannot. | Changed | Changed |
| 105 | Index VI | The forty new midpoints all fall on peaks and omit the original twenty training dates. | Same | Changed |
| 106 | Readings and source examples | Distinguish source coefficients, the weekly forecast and the three annual cases in the archive. | Same | Changed |

## Practice and worked solutions

| Page | Content | Reading and calculation | Task | Key |
| --- | --- | --- | --- | --- |
| 1 | Contents | Check all exercise destinations in both books. Keep working space separate from worked answers. | Changed | Changed |
| 2 | Reference | Set the annual clock and both grids. Give the data discrepancy and the weekly reference separately. | Changed | Changed |
| 3 | E1 and E2 | Use 112.5 fish per year for the tangent. Switch to 100 for the week-three comparison. | Changed | Changed |
| 4 | E3 and E4 | Recover 5/6 individual RMS. Separate a zero height error from a negative residual. | Changed | Changed |
| 5 | E5 and E6 | Compute the alternating derivative in fish per year. Recover 3/4 at log odds ln 3. | Changed | Changed |
| 6 | E7 and E8 | Check the shifted zero at 1.5 and the distinction between bounds 0.51866 and 0.5. | Same | Changed |
| 7 | E9 and E10 | Four hidden units require thirteen scalars. At year one the hand network gives 207.06 fish. | Same | Changed |
| 8 | E11 and E12 | Change a weight at a zero activation and halve a centred difference increment. | Same | Changed |
| 9 | E13 and E14 | Track scale −3 and output weight −0.2. Compare the hidden and output bias sensitivities. | Same | Changed |
| 10 | E15 and E16 | A clock error gives 426.74 fish at year four. A weekly sigmoid contributes the factor 1/4. | Same | Changed |
| 11 | E17 and E18 | Convert −0.10 to −60 fish per year. Prove disjointness by parity. | Same | Changed |
| 12 | E19 and E20 | Summing the twenty squared slope errors gives 0.12525277 after the initial penalty. Compare three constant curves. | Changed | Changed |
| 13 | E21 and E22 | A bias shift preserves the slope. A squared sine can escape all twenty checks. | Changed | Changed |
| 14 | E23 and E24 | Exact curves can have different initial conditions. Derive a sufficient uniform bound for one fish. | Changed | Changed |
| 15 | E25 and E26 | Halve the squared norm for solver cost. Keep the cubic complex-step correction. | Changed | Changed |
| 16 | E27 and E28 | Recalculate the gradient at 0.75. Distinguish the gradient stop from the evaluation limit. | Changed | Changed |
| 17 | E29 and E30 | Combine the constant terms. Use ln 4 for the centre when the initial population is 120. | Same | Changed |
| 18 | E31 and E32 | Compare both Euler maxima on the same grid. Compute the weekly error using the stated forecast, retaining the precision caveat. | Changed | Changed |
| 19 | E33 and E34 | Find the minimum instantaneous rate. Compare integrated growth at the two proposed census dates. | Same | Changed |
| 20 | E35 and E36 | Use the seasonal coefficient at zero. Bound RMS using the largest absolute error on 400 dates. | Same | Changed |
| 21 | E37 and E38 | Check the signs in the limiting stock. Restore the equation weight for a change of clock. | Same | Changed |
| 22 | E39 and E40 | Reverse the subtraction for the data term. Distinguish the model error against the reference from the discrepancy against a count. | Same | Changed |
