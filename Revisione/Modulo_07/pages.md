# Module 07 · Paired reading record

Each row covers both pages of a pair. The last two columns compare rendered pages with the [pre-review edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/f0528fc8188d2c3f5634fef898894c3ada69bff2/Corso/07). Link targets are checked separately.

## Lecture and teaching notes

| Page | Title | Reading and calculation | Slide | Note |
| --- | --- | --- | --- | --- |
| 1 | Physics-informed neural networks | Identify the two network architectures and keep the weekly source separate from the annual fits. | Same | Changed |
| 2 | Contents | Follow the six entry points and the detailed indexes on 100–105. | Same | Same |
| 3 | Five censuses of the same lake | Set K = 600 and N(0) = 150 before recovering a difference of 19.2 fish. | Changed | Same |
| 4 | The rate prescribed by the model | Read the required slope from the growth law. The slope is a model prediction. | Changed | Changed |
| 5 | Three observations in four weeks | Change units to weeks. A line through the endpoints gains 15 per week. | Changed | Changed |
| 6 | An alternative through all three points | Start the odds at 1/4 and double them every week to obtain 20, 50 and 80. | Same | Changed |
| 7 | What a regression score measures | Compute the average of squared model-minus-observation differences in fractions. | Changed | Changed |
| 8 | One more census | Only the week-one difference 1/60 contributes to the four-date mean square. | Same | Changed |
| 9 | A tangent through a measured point | Use a separate unit-rate clock for q. The law requires 1/4 at a height of 1/2. | Changed | Changed |
| 10 | The signed slope discrepancy | A positive slope 1/8 gives a negative residual of −1/8 at the crossing. | Changed | Changed |
| 11 | Return to the annual lake | Convert a 0.032 annual perturbation to 19.2 fish. | Same | Same |
| 12 | Five correct heights, five wrong slopes | The sine vanishes at all five annual counts. Its derivative alternates in sign. | Same | Same |
| 13 | A smooth building block | Separate the affine input from the tanh activation. | Changed | Same |
| 14 | The logistic sigmoid | Invert the sigmoid at 1/5 and 1/4 to distinguish the two lakes. | Same | Changed |
| 15 | Centring the time axis | The clock t/2−1 maps years 0, 2 and 4 to −1, 0 and 1. | Same | Same |
| 16 | Changing the width | Check the sign and magnitude of a when changing the input scale. | Same | Same |
| 17 | A weight and a vertical shift | Place the output bias outside the activation. | Changed | Same |
| 18 | When a fraction leaves its range | Evaluate both endpoints. A bounded activation alone leaves the linear output unconstrained. | Same | Changed |
| 19 | Three units in parallel | Count three triples and a free bias. Match their order to the CSV. | Same | Changed |
| 20 | A network to calculate by hand | Trace the four calculation links and the return to slide 20. | Changed | Changed |
| 21 | The height at year two | All three activations are zero at the centre, leaving the output bias. | Changed | Same |
| 22 | Moving the input back one year | Oddness of tanh makes the last channel negative at year one. | Changed | Same |
| 23 | One application of the chain rule | Retain the factor 1/2 when converting a scaled slope to a time slope. | Changed | Same |
| 24 | Adding the three slopes | The signed contributions 0.15, −0.10 and +0.10 sum to 0.15. | Same | Changed |
| 25 | A numerical derivative check | Read the centred difference over a width of two increments. | Changed | Same |
| 26 | Choosing the increment | Cancel the even powers for a sufficiently smooth curve. Check roundoff separately. | Changed | Same |
| 27 | Carrying a value and a derivative | Propagate the independent variable with derivative one. | Same | Same |
| 28 | Two directions of differentiation | Distinguish differentiation in time from sensitivity to a parameter. | Same | Changed |
| 29 | Moving one weight | At zero activation the output weight can still change the time slope. | Same | Same |
| 30 | Moving one bias | The hidden bias sensitivity decays away from the centre. The output bias sensitivity is one. | Changed | Changed |
| 31 | Two clocks inside the same equation | Check the direction of the chain rule between s and t. | Same | Same |
| 32 | What the wrong clock predicts | Omitting the factor of two in the scaled equation halves the physical growth rate. | Changed | Same |
| 33 | The weekly network (source lecture 12) | Use two units, the weekly parameter order and x=t/4. | Same | Changed |
| 34 | A second chain rule for the output | Include p(1−p) and compute the prescribed rate at the predicted height. | Changed | Changed |
| 35 | A slope test at the predicted height | Year two gives −0.10 per year, or −60 fish per year, in the hand network. | Same | Changed |
| 36 | A straight line under the same test | The two signed errors of the weekly line give a mean square of 0.001035404. | Changed | Changed |
| 37 | Where the equation is tested | List the midpoints 0.1 to 3.9. Year two is a separate calculation. | Changed | Changed |
| 38 | Which dates remain unseen? | Multiply the two time expressions by 200. Even and odd indices cannot coincide. | Changed | Changed |
| 39 | From slopes to a loss | Divide the sum by twenty. The 2.1-year contribution is roughly 0.000494. | Same | Changed |
| 40 | Including the first count | The two forward terms give 0.00738646. The three later counts have zero weight. | Changed | Changed |
| 41 | Two solutions with no growth | Test both constant equilibria in the differential equation. | Same | Same |
| 42 | Which curve belongs to this lake? | The initial mismatch excludes the empty and full lakes. | Same | Same |
| 43 | Imposing the first count exactly | Enforce the initial height by construction while keeping a slope condition. | Changed | Changed |
| 44 | Eliminating the output bias | Eliminate c and differentiate the anchored expression before forming the Jacobian. | Same | Changed |
| 45 | An error hidden at twenty dates | Both the perturbation and its derivative vanish at every training midpoint. | Changed | Changed |
| 46 | A check inside the first interval | Compare 11.706339 fish on the reserved grid with the peak of 12 at year 0.05. | Changed | Changed |
| 47 | Three quantities to report | Keep maximum and RMS state errors in fish and the RMS residual in inverse years. | Changed | Changed |
| 48 | How the two errors are related | Factor the difference of the two logistic right sides to get 1−g−u. | Changed | Changed |
| 49 | An interval estimate | Apply the integrating factor on the entire interval with the initial contribution included. | Same | Changed |
| 50 | What a uniform bound would buy | Use a uniform bound of 0.001 to infer 32.16 fish after four years. | Changed | Changed |
| 51 | Neural trial functions | Separate early neural trial functions from the later PINN formulation. | Changed | Same |
| 52 | What the optimiser receives | Scale the twenty residual rows by 1/√20 and append the initial mismatch only once. | Same | Changed |
| 53 | From time slopes to a gradient | Check 21 by 10 for the penalty Jacobian and 20 by 9 for the anchored one. | Same | Changed |
| 54 | A parameter derivative from Module 01 | The complex step applies to the analytic evaluation before squaring the norm. | Same | Same |
| 55 | Training one bias by hand | The one-bias trial solves the equation for every bias. Only the initial mismatch remains. | Changed | Changed |
| 56 | One step of gradient descent | The first gradient step takes b from 1 to 0.75. | Same | Same |
| 57 | Five initial networks | Distinguish nine random draws per start from a fixed or derived output bias. | Same | Changed |
| 58 | Stopping a numerical fit | Check free bounds, three tolerances, call accounting and the stop codes. | Changed | Same |
| 59 | Which start should we keep? | Rank the five stored training losses before evaluating the reserved grid. | Same | Changed |
| 60 | Reading the fitted coefficients | Combine the nearly constant first channel with the free bias. | Same | Changed |
| 61 | Why one unit suffices | Convert the linear log odds into one exact tanh channel. | Same | Changed |
| 62 | Different weights, identical curves | Reverse both signs or permute whole units. Changing the first count moves the centre. | Same | Changed |
| 63 | Opening the independent grid | Report the constant-rate result at numerical precision on 400 dates. | Same | Changed |
| 64 | A comparison with Euler | Compare linear Euler interpolation on the same grid with the endpoint check in M06. | Same | Changed |
| 65 | An independent derivative check | Vary the centred difference increment while holding the fitted curve fixed. | Same | Changed |
| 66 | The constrained run | Compare a fitted constrained network with a shift of the original hand curve. | Same | Changed |
| 67 | A prediction beyond week three | Keep the published forecast separate from substitution of rounded coefficients. | Changed | Changed |
| 68 | Growth with a seasonal rate | Restore the annual parameters and four-year period for seasonal growth. | Changed | Same |
| 69 | How much growth has accumulated? | Integrate the cosine with the correct factor of 2/π. | Same | Same |
| 70 | Solving by the odds | Use odds 1/3 at zero and the integrated rate to obtain the exact seasonal reference. | Changed | Changed |
| 71 | Two dates that hide the season | At years two and four cumulative growth agrees even when the rates differ. | Same | Same |
| 72 | Training with the seasonal coefficient | Evaluate the varying coefficient at every training midpoint. | Same | Same |
| 73 | When every start reaches the limit | All seasonal starts stop at 500 evaluations. Retain the precision needed to rank seeds 59 and 23. | Changed | Changed |
| 74 | Where the largest error occurs | The sampled stock maximum occurs at 1.175. The largest absolute residual occurs at 0.005. | Changed | Same |
| 75 | A second Euler comparison | Compare 0.04251 and 8.21748 fish with the same sampled maximum statistic. | Changed | Same |
| 76 | After the fitted interval | Years five and six are outside the fitting interval. Keep the weights fixed. | Changed | Same |
| 77 | A capacity check at long times | Sum the three signed limiting contributions and the bias to obtain 599.221 fish. | Changed | Same |
| 78 | Changing years to months | Divide the derivative and rate by twelve when switching to months. | Same | Changed |
| 79 | Keeping the same objective | Restore the objective by multiplying the monthly equation term by 144. | Same | Same |
| 80 | A record another class can check | Match fifteen parameter vectors, seeds and stopping records to the laboratory. | Same | Changed |
| 81 | If a census is noisy | A reading below the reference gives a positive model-minus-observation difference. | Changed | Changed |
| 82 | What the first count can identify | The initial odds alone cannot determine a growth coefficient. | Same | Same |
| 83 | Which quantity will we learn next? | Use all three data terms or reserve a count and recompute the mean on two dates. | Changed | Changed |
| 84 | One more observation | Convert a single fractional discrepancy to an RMS count over four dates. | Same | Same |
| 85 | The wrong tangent | Check the sign of the excess slope at years zero through four. | Changed | Same |
| 86 | Moving the centre | The shifted unit has centre 1.5 and slope one there. | Changed | Same |
| 87 | Respecting capacity | Check the finite interval bound before taking limits at infinity. | Same | Same |
| 88 | A changed weight | Use weight 0.32 and the new centre slope 0.16. | Changed | Same |
| 89 | Halving the increment | Halving a centred increment divides the leading error by four. | Same | Same |
| 90 | A sigmoid output | Use the separate single-unit sigmoid with derivative 0.15 per week. | Changed | Same |
| 91 | Disjoint dates | Show that 40j+20 and 2k+1 have opposite parity. | Changed | Same |
| 92 | An empty lake | Compare all three totals on a denominator of 256. | Changed | Same |
| 93 | Twelve hidden fish | Locate the continuous peak between the reserved dates. | Changed | Changed |
| 94 | Scaling a column | The squared norm is 0.0104 and the solver cost 0.0052. | Same | Same |
| 95 | A stopping decision | Read status 0 and status 1 before comparing losses. | Changed | Same |
| 96 | An effective bias | Combine the nearly constant term with c to obtain 0.5 to six places. | Same | Same |
| 97 | Comparing numerical grids | Compute log base two of the sampled error ratio. | Same | Same |
| 98 | A useful census | Year one separates the two laws by about 38.14 fish. Year two does not. | Changed | Same |
| 99 | A change of time unit | A monthly mean square of 0.0001 gives the weighted value 0.0144. | Same | Same |
| 100 | Index I | Follow the first eight topic links back to the census and neuron examples. | Same | Same |
| 101 | Index II | Check the derivative index against the four links on slide 20. | Same | Same |
| 102 | Index III | Check the loss and perturbation index against slides 35–50. | Same | Same |
| 103 | Index IV | Follow the fitting entries through the switch to week four on 67. | Same | Same |
| 104 | Index V | Check the seasonal index and the last transition to inverse learning. | Same | Same |
| 105 | Index VI | Follow all sixteen board entries to their corresponding exercises. | Same | Same |
| 106 | Readings and source examples | Keep the source lesson, the earlier Euler example and the method references distinct. | Same | Same |

## Practice and worked solutions

| Page | Content | Reading and calculation | Task | Key |
| --- | --- | --- | --- | --- |
| 1 | Contents | Check all exercise destinations in both books. Keep working space separate from worked answers. | Same | Same |
| 2 | Reference | Set the annual clock and both grids. Give the data discrepancy and the weekly reference separately. | Changed | Changed |
| 3 | E1 and E2 | Use 112.5 fish per year for the tangent. Switch to 100 for the week-three comparison. | Changed | Changed |
| 4 | E3 and E4 | Recover 5/6 individual RMS. Separate a zero height error from a negative residual. | Changed | Changed |
| 5 | E5 and E6 | Compute the alternating derivative in fish per year. Recover 3/4 at log odds ln 3. | Changed | Changed |
| 6 | E7 and E8 | Check the shifted zero at 1.5 and the distinction between bounds 0.51866 and 0.5. | Changed | Changed |
| 7 | E9 and E10 | Four hidden units require thirteen scalars. At year one the hand network gives 207.06 fish. | Changed | Changed |
| 8 | E11 and E12 | Change a weight at a zero activation and halve a centred difference increment. | Changed | Changed |
| 9 | E13 and E14 | Track scale −3 and output weight −0.2. Compare the hidden and output bias sensitivities. | Changed | Changed |
| 10 | E15 and E16 | A clock error gives 426.74 fish at year four. A weekly sigmoid contributes the factor 1/4. | Changed | Changed |
| 11 | E17 and E18 | Convert −0.10 to −60 fish per year. Prove disjointness by parity. | Changed | Changed |
| 12 | E19 and E20 | A sum changes the relative weight of the initial row. Compare three constant predictions. | Changed | Changed |
| 13 | E21 and E22 | A bias shift preserves the slope. A squared sine can escape all twenty checks. | Changed | Changed |
| 14 | E23 and E24 | Exact curves can have different initial conditions. Derive a sufficient uniform bound for one fish. | Changed | Changed |
| 15 | E25 and E26 | Halve the squared norm for solver cost. Keep the cubic complex-step correction. | Changed | Same |
| 16 | E27 and E28 | Recalculate the gradient at 0.75. Distinguish the gradient stop from the evaluation limit. | Changed | Changed |
| 17 | E29 and E30 | Combine the constant terms. Use ln 4 for the centre when the initial population is 120. | Same | Changed |
| 18 | E31 and E32 | Compute an observed order on a common date grid and the signed weekly extrapolation error. | Changed | Changed |
| 19 | E33 and E34 | Find the minimum instantaneous rate. Compare integrated growth at the two proposed census dates. | Changed | Changed |
| 20 | E35 and E36 | Use the seasonal coefficient at zero. Bound RMS using the largest absolute error on 400 dates. | Changed | Changed |
| 21 | E37 and E38 | Check the signs in the limiting stock. Restore the equation weight for a change of clock. | Changed | Changed |
| 22 | E39 and E40 | Reverse the observed discrepancy for the model residual. Show why a single initial count cannot identify r. | Changed | Changed |
