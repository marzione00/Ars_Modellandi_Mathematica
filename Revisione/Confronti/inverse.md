# One omitted count, four predictions

[Meeting 13](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#session/13) · [Worksheet](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#workbook/13) · [Change the starting count](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lab/13) · [Q02](../questions.md) · [Independent check](check_inverse.py)

The capacity is 600 fish. Years one and three supply 282 and 518 fish. Keep the 432 fish at year two covered until all four predictions are on the board. The starting count of 150 plays a different role in each row.

| Method | Treatment of year zero | Annual rate | Year two, fish | Prediction minus 432, fish |
| --- | --- | ---: | ---: | ---: |
| Interpolate two log odds | Line extrapolates to 149.64 fish | 0.981700 | 421.791367 | −10.208633 |
| Least squares in log odds | 150 fixed | 0.980407 | 421.872341 | −10.127659 |
| Least squares in fish | 150 fixed | 0.979910 | 421.747780 | −10.252220 |
| Inverse network | Penalise deviation from 150 | 0.980364 | 421.750310 | −10.249690 |

The last two forecasts round to 421.75. Subtract them before rounding to see the difference of about 0.00253 fish. The third row is the logistic solution. The fourth row reads the network itself. Its run used the full allowance of 1,500 evaluations.

## A quick classroom test

Let $O_i=N_i/(600-N_i)$. A straight line through the two outer log odds gives $O_2^*=\sqrt{O_1 O_3}$. Now force the line to pass through the initial log odds. The fitted slope is $(\ln O_1+3\ln O_3-4\ln O_0)/10$. Exponentiating the fitted midpoint gives

$$
\widehat O_2=(O_0 O_1 O_3^3)^{1/5}.
$$

Increase the assumed starting count from 130 to 170. The free prediction stays at 421.79. The fixed prediction rises from 417.16 to 426.12. The two procedures coincide when $O_0^2=O_1^3/O_3$, precisely the intercept obtained by extrapolating the outer line. The separate revision problem W13 changes capacity to 500 and the two counts to 100 and 250. Its answer is $500/3$ fish.

## Checking the count fit independently

Write $F_i=600/(1+3e^{-ri})$. Half the derivative of the sum of squared count errors is

$$
S(r)=\sum_{i\ \mathrm{retained}} (F_i-N_i)\,i F_i(1-F_i/600).
$$

Each individual rate makes one residual zero. Below the smallest individual rate every term is negative. Above the largest each is positive. Within this bracket the derivative of each term has the sign of

$$
F_i(1-F_i/600)+(F_i-N_i)(1-2F_i/600).
$$

On these four data sets the minimum of the first term at the bracket endpoints exceeds the largest endpoint value of $|F_i-N_i|$. Concavity of $F(1-F/600)$ in $F$ and monotonicity of $F_i$ in $r$ extend the bound through the bracket. Thus the score increases there and has exactly one zero. This argument depends on the retained counts. The check bisects the score independently of the direct loss search in the [guide](../../Corso/Guide/compare.py).

## Checking the ranking

| Error in fish | Fixed log odds | Direct counts | Inverse network |
| --- | ---: | ---: | ---: |
| RMS on the three fitting counts | 4.5408 | 4.2529 | 3.1464 |
| RMS on three omitted counts | 7.1011 | 7.2216 | 7.9729 |

Each entry in the second row combines three distinct fits. Only the omitted prediction from each fit counts towards that row. The three experiments share observations. Their ordering alone cannot establish how the methods would rank on another lake.

Run `python3 Revisione/Confronti/check_inverse.py` at the repository root with Node.js available. This reads the archived coefficients directly, recomputes 36 predictions and both rows of errors, then checks both predictions and both signed errors at all 61 starting counts in the classroom control. Pass the staged site directory as an optional argument to check a distribution.

## Which error is 1.358223 fish?

[Exercise 29](../../Corso/08/Slide/Modulo_08/AMM_08_Practice.pdf#page=17) uses all three counts to fit the network. The reference here is the **generating law**. In the table at the top of this page, year two was withheld and the reference was **432 fish**. Switching the reference or the fitted run changes the question.

Put $C=N_{\rm net}-F_{\widehat r}$ and $R=F_{\widehat r}-F_1$ with both laws starting at 150. The signed error $E=C+R$ at one date can be checked by direct subtraction. At year two the printed stocks are 428.098980, 426.974572 and 426.740757 fish. Subtract them as printed to get $1.124408+0.233815=1.358223$. The [laboratory](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/08/index.html#audit) subtracts before rounding, giving 1.358224 fish.

To see cancellation, leave the joint fit on seed 23 and change the year to 3.5. The curve contributes −1.023043 fish and the rate contributes +0.151597 fish. The resulting error is −0.871446 fish.

| Joint fit, seed 23 | Curve, fish | Rate, fish | Total, fish |
| --- | ---: | ---: | ---: |
| Signed mean on the 400 reserved dates | −0.415014 | +0.159985 | −0.255029 |
| Root mean square on those dates | 0.841850 | 0.172926 | 0.806396 |

The reserved dates start at year 0.005 with spacing 0.01 through year 3.995. Year two lies between two such dates. The twenty equation tests start at 0.1 and are 0.2 years apart. Neither set includes year two.

The signed means add. To combine the mean squares, keep the cross term $2\operatorname{mean}(CR)$, here −0.088341 square fish. The effects have opposite signs at 299 of the 400 dates. Adding their two RMS values would miss this cancellation.

Run `python3 -B Revisione/Confronti/check_error_grid.py` with Playwright and Chromium. The [check](check_error_grid.py) reads all 25 sets of coefficients, compares the three stocks and three signed differences at all 1,601 slider positions from year zero to year eight, and independently tests the 25 displayed RMS stock errors. An optional argument selects a staged site.

## Reading the exported figures

[Experiment 13](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lab/13) exports the two log-odds fits. In each CSV or text report, `Year 2 (fish)` is the prediction and `Prediction − 432 (fish)` is the signed error. With 150 at the start, the free and fixed intercepts give errors of −10.21 and −10.13 fish. The count fit and the inverse network belong to the [separate comparison](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#inverse). The [laboratory output](../../Corso/08/Laboratorio/results.txt) gives all four predictions to six places.

Run `python3 -B Revisione/Confronti/check_exports13.py` with Playwright and Chromium. The [check](check_exports13.py) compares both formats to independent odds calculations for 61 starting counts and all 3,721 ordered pairs. At a width of 320 pixels it downloads both files before and after pairing, swapping and removing the baseline. The reserved count appears only after revealing the results.

For the full numbers open [predictions.csv](../../Corso/08/Laboratorio/predictions.csv). The first row extrapolates to 149.636674 fish at year zero. The fourth row gives a network estimate of 149.960679 at year zero. The joint fit in [errors.csv](../../Corso/08/Laboratorio/errors.csv) uses all three observations. Filter on `sample=grid` before computing its RMS. The single `exercise_29` row is present for the printed subtraction.

Run `Rscript --vanilla Revisione/Confronti/check_inverse_exports.R` at the repository root, optionally passing a prepared site. The [R check](check_inverse_exports.R) uses linear regression for the two log-odds fits, solves the count score and reads the raw network coefficients. It checks the 401 slopes by evaluating the network at $t+10^{-16}i$ and dividing the imaginary part by $10^{-16}$. This avoids subtracting two almost equal predictions.
