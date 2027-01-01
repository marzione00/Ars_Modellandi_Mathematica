# Paper marks and the twelve online variations

[Student cases](../../Corso/Guide/Problems.pdf) · [Marking guide](../../Corso/Guide/Marking_guide.pdf) · [Online prompts](../../Corso/Guide/review.js) · [Practice by topic](../../Corso/Guide/Revision.pdf)

The written cases carry ten marks each. Each question also has a short follow-up under **Try a variation**. Those follow-ups use the data below. The separate practice sheets change the data again. For instance, B3 below asks about 400 fish. B3 on the practice sheet asks about 250.

## A · A price that oscillates

| Variation | Calculation to check |
| --- | --- |
| [A1](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#assessment/A/1) | Starting at 12 puts the gap above zero. After six months the price is $10+2/e$, about 10.736. |
| A2 | With a nine-month step the multiplier is $1-2(3/4)=-1/2$. Apply it to the gap from 10. The prices 6, 12 and 9 alternate about 10 and converge. |
| A3 | The fall in the gap from 4 to 2 takes half a year. Dividing $\ln 2$ by 0.5 gives 1.3863 per year. Treating the elapsed time as a year halves the inferred rate. |
| A4 | At price 8, demand 6 gives $b=6/(10-8)=3$ and $c=2/3$. At price 10 the same calculation would require division by zero. |

## B · A census before the deadline

| Variation | Calculation to check |
| --- | --- |
| [B1](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#assessment/B/1) | For 450 fish the required accumulated rate is $\ln 9$. By year 2.5 even the smaller value $2.5-0.4\sqrt{2}/\pi$ exceeds it. The two stocks are 481.44 and 463.38. |
| B2 | The gaps at years one and three are 38.14 and 18.96 fish. With errors bounded by 20, the intervals overlap by about 1.86 and 21.04 fish. Neither date guarantees separation. |
| B3 | The odds multiply by six. Thus $365(1.8-\ln 6)=+3.01$ days to two places. The numerical crossing is late. |
| B4 | The prediction is 552 and the later observation is 560. The error is −8 fish. This date falls beyond the training interval, whereas the withheld year in the paper lies inside it. |

## C · From a residual to a readout

| Variation | Calculation to check |
| --- | --- |
| [C1](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#assessment/C/1) | At year 0.15 the excess is $600(0.02)=12$ fish and its derivative is zero. Matching the slope at this date would still miss the error in the count. |
| C2 | Starting in state one reverses the results of the identity and the bit flip. The probabilities are 1, 0 and 1/2. Measurement followed by the last Hadamard gives a fair bit in either branch. |
| C3 | At $\pi/2$ the angular derivative is $1/2$. The angular speed is signed, so the probability changes at −1.5 per year. |
| C4 | Freeze the choice made using year six. Record the forecast and scoring rule for year seven before observing it. Report year six as a selection date. |

## The self-check

In the printed order the marks are 3, 3, 2, 2 in A and B and 3, 2, 3, 2 in C. A mark can be unchecked, marked for revision or marked as shown. A student who marks every step for revision has reviewed all ten steps and claimed zero points. A blank form also has zero claimed points but no completed review.

Run `node Revisione/Confronti/check_marks.cjs`. The [test](check_marks.cjs) enumerates all $3^{10}$ combinations **within each case separately**. It compares points, reviewed steps, drafts and questions to revisit at both case and paper level, then clears the case before starting the next one. It also samples the personal revision list. These are checks of how the form records a student's judgement. The written reasoning requires human assessment.
