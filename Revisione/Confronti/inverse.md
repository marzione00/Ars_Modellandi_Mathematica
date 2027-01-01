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
