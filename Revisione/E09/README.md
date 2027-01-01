# E09 · Quantum computing from first principles

[Course review](../README.md) · [Paired pages](pages.md) · [Questions and answers](topics.md) · [Exercise changes](exercises.csv) · [Retained passages](retained.csv) · [Module](../../Corso/09/README.md)

The two readings cover the 106 lecture pages with their teaching notes, 40 exercises on 22 pages with their separate solutions, 56 study questions, the seven experiments and the material used in meeting 14. The [comparison edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/a3e37f945abfee6ff101303b1b98477531ce658c) includes the correction at the south pole and the distinction between the two editions in the course search.

## Reading in teaching order

| Location | Difficulty | Revision and independent check |
| --- | --- | --- |
| 3–18 | Page 4 left the state of source A unspecified until page 57. The diagram of a common phase used a column with squared norm 0.9284. | Give A two equal positive amplitudes. B draws a basis state at random. In the new drawing the squared moduli are 0.68 and 0.32 before and after the common quarter turn. |
| 19–32 and E9–15 | The phrase “100 measurements” leaves the preparation procedure open. Increasing the sample size in the lab reuses a prefix. | A direct repeat copies one bit. With p = 1/4 both counts have mean 25, but the variances for repeated and independent readings are 1,875 and 18.75. Subtract the first 29 ones from the cumulative 108 before dividing by 300. |
| 33–50 and E16–24 | A direct measurement on plus and minus has the same distribution. A pair of unit columns can still fail the gate test. | A fixed string of length M has probability 2 to the power −M for either sign. Identical columns send minus to zero. A time word XH represents the product HX acting on a column. |
| 51–62 and E25–30 | The arithmetic for a discarded intermediate result had to be distinguished from the two unmeasured paths. | Add amplitudes in the coherent run. After an intermediate reading, add conditional probabilities weighted by their branch probabilities. HH, HZH and HMH give 0, 1 and 1/2 on zero, then 1, 0 and 1/2 on one. M here denotes a measurement. |
| 63–75 and E31–36 | One phase setting loses the sign of the sine. A set of observed frequencies may be inconsistent with every exact state. | Follow the inverse quarter turn by H. The two candidates 60° and 300° give 0.067 and 0.933 to three decimals. The new [count controls](../../Corso/09/index.html#three-settings) show how 0, 47 and 48 ones in separate samples of 100 give squared length 1.0052. |
| 76–83 and E37–40 | Encoding an observed stock at one time gives no growth rate. A local precision target may fail elsewhere. | At 150 fish out of 600 the principal angle is π/3. With annual logistic rate one, the initial angular speed is √3/4 radians per year and the stock grows at 112.5 fish per year. The five-fish target needs 2,700 trials there and 3,600 at half capacity. |
| 84–106 | A previously used drawing sometimes answered a different question. Generic directions occupied the six index notes. | E26 now starts its diagram at ket one. The index notes give worked checks. The board prompts, methods, errors and checks agree with the corresponding exercise key. |

The exercise register records 40 revised explanations of errors, 13 prompts, five titles, one worked method and 32 drawing assignments. Eight questions still use the corresponding lecture drawing. Each additional drawing is generated in TikZ. The browser hides board diagrams until the worked answer opens. A search for `Exercise 3` selects that exercise alone. The six revised topic labels, 28 questions and 25 answers are recorded in the [topic register](topics.md).

## Meeting 14 and assessment

Use [meeting 14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#session/14) to distinguish the two sources. [Worksheet 14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#workbook/14) asks for branch weights. In [experiment 14](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lab/14), a meter acts in a fraction q of runs. The difference between the probabilities at 180° and 0° is 1 − q. Written question C2 starts at zero. Its follow-up changes the input to one. The numerical variant retains Z and inserts the meter on some runs. A phase flip after a measurement leaves the conditional probabilities unchanged.

For Q04 compare the outputs explicitly. At π/3 the sum in Module 01 gives 3/4 at output zero. The difference in Module 09 gives 1/4 at output one. The final rotation in Module 10 takes the sum at output one. With an intervening measurement each of these tests gives 1/2.

## Sources and limits

Marzio De Corato, *From a Bit to a Qubit*, Lecture 14, pp. 1–22, corresponds to pp. 456–477 of the supplied 502-page course PDF. The reading covers the full lecture, including the contents and sources. The [source map](../../Corso/09/Sorgenti/README.md#finding-an-earlier-example) separates that material from the additional sampling, reconstruction and population calculations. The separate course-plan page citation could not be substantiated for the circuit derivation and has been removed.

The 65 note references point to 36 distinct pages in De Corato and Bruschi, *Ars Computandi Quantica*, [02](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/blob/84cb73c4a2787d61fad389d5b9d7a6a071821694/Slide/Modulo_02/Modulo_02_en.pdf) and [03](https://github.com/marzione00/Ars_Computandi_Quantica_Lectiones/blob/84cb73c4a2787d61fad389d5b9d7a6a071821694/Slide/Modulo_03/Modulo_03_en.pdf). The English source frames and compiled links were checked against this edition. The printed page check included 55 distinct pages with the additional readings. Live links can change as the reference course evolves. The [reading list](../../Corso/09/README.md) identifies the gate convention and count model. All experimental records here are simulations. The course PDF and external books are not redistributed.

## Reproduction

Run from the repository root with XeLaTeX, Python, PyMuPDF and Playwright. Set `CHROMIUM` to a local Chromium executable when necessary.

```sh
python3 -B Corso/09/Sorgenti/qubit_figures.py
bash Corso/09/build.sh
python3 -B strumenti/course_index.py
python3 -B Corso/Guide/print.py
python3 -B strumenti/pacchetto.py
python3 -B Revisione/E00/audit.py --check
python3 -BO Revisione/E09/check_math.py
python3 -B Revisione/E09/check_review.py
python3 -B Corso/09/sito/check_site.py
python3 -B Revisione/Confronti/check_transitions.py
python3 -B strumenti/prepara_sito.py ../staging
python3 -B Revisione/E09/check_browser.py ../staging
python3 -B strumenti/controlla.py --pdf
```

The build checked 256 vector pages and 793 internal links. The page comparison found visual changes on 61 slides, 105 notes, 14 practice pages and 21 solution pages. The guide comparison identified teaching page 15, worksheet page 14, key page 5 and page 3 of both assessment files. The other three guide PDFs were unchanged. The editorial scan retains 22 passages for credits, navigation and shared checks.

The lab enumerates 7,775 input and gate combinations. The independent checks cover 6,560 nonzero integer columns, 361 angles, all 601 stock values, invalid inputs with assertions disabled and the seed-19 records. Browser tests open all 56 diagrams and exercise searches, check the exact pole case, vary the three counts and verify minimum sample sizes. The archive comparison uses the distributed source files. A separate deployment check is required after integration.
