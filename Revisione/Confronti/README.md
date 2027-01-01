# Checks between modules

Run the scripts below from the repository root. They read the current files without changing any fit. An optional directory argument selects a staged Pages tree. The [open questions](../questions.md) include the corresponding historical sources and the remaining work for the whole course.

## Q01 · Which number is subtracted?

The portal told students to negate the error from Module 06 before comparing it with the CSV. Slides 35–37 and the final column in [lake.csv](../../Corso/06/Laboratorio/lake.csv) already use computed minus exact. The instruction reversed the sign twice. The original Lecture 11 uses a different local convention on its own page 13.

Take the linear model $N'=120-0.4N$ from 100. The Euler value at step $j$ is $300-200(1-0.4h)^j$. The exact value at the same date is $300-200e^{-0.4jh}$. Two steps of one year give 228 against 210.13420718, an error of **+17.86579282 fish**. Two steps of four years also give 228. The exact stock at year eight is 291.84755920, so the error is **−63.84755920 fish**.

[Check the four pages and the 23 records](check_transitions.py) with `python3 Revisione/Confronti/check_transitions.py`. Install Playwright and its Chromium browser first or point `CHROMIUM` to a local executable. The same test checks Q04.

Run `python3 -B Revisione/Confronti/check_euler_languages.py` with R on the command path for the [cross-language check](check_euler_languages.py). It compares all 23 census rows, the 19 steps after the initial states, both two-step returns at 41 starting values and 840 slope residuals. For the delay experiment the two implementations must agree at **each** sample over 36 years. Delays of two and three years with 16 to 512 steps per year give 72,588 states across twelve grids, including their initial values.

## Conservation and numerical error

[Two balances across Modules 03–06](balances.md) follows the dye concentration gap through the tank experiments and the transfer of energy in a resonant spring. Compare a true change in the system with a change caused by the update order or the time step.

## From printed handouts to the online course

Run `python3 -B Revisione/Confronti/check_handouts.py` with PyMuPDF. The [text check](check_handouts.py) reads all 67 pages of the eight PDFs. It compares 800 entries with the course data, preserving decimal points, minus signs, primes, powers and subscripts. These include the fifteen calendar rows, workbook options, written marking criteria and the 54 revision results. It also checks for text outside the page and worked answers copied into student prompts. Matching text alone cannot establish that an answer is correct.

[Check the guide links](check_guide_links.py) with `python3 -B Revisione/Confronti/check_guide_links.py`. In the E11 test the eight PDFs contained 1,086 links to 621 distinct addresses. Of those links, 661 identified specific PDF pages. The remaining links led to 123 distinct web destinations. The test checks each clickable area against the page boundary and looks for overlaps with other destinations. It checks the PDF page numbers and opens each web destination directly in a fresh document at a width of 390 pixels. The files are read locally. A separate comparison with the deployed edition is needed after publication.

The [twelve online variations](marking.md) and the [revision sheets](../../Corso/Guide/Revision.pdf) share question numbers. Read the data in the selected version before comparing answers. The [self-assessment check](check_marks.cjs) tests all 59,049 combinations of the ten marks within each of the three written cases.

## Q02 · Predict before opening the count

[Four estimates at year two](inverse.md) separates interpolation, two choices of least-squares objective and a network prediction. Run `python3 Revisione/Confronti/check_inverse.py` with Python and Node.js. The test compares the guide and the actual classroom control with independent calculations.

## Q03 · The same date on two clocks

At time two the [weekly population](../../Corso/06/index.html#weekly) reaches 50 out of 100. The [annual lake](../../Corso/02/index.html#laboratory) reaches 426.740757 out of 600. Changing the time unit of either problem leaves its initial fraction unchanged. The two initial fractions here are 0.20 and 0.25.

| Calculation | Initial fraction | Rate | Euler stock at time two with step 0.25 |
| --- | ---: | --- | ---: |
| Weekly | 0.20 | ln 2 per week | 49.011027 |
| Annual, constant | 0.25 | 1 per year | 424.738929 |
| Annual, seasonal | 0.25 | 1 + 0.4 cos(πt/2) per year | 434.968774 |

The two annual **exact** stocks coincide at year two because both accumulated rates equal two. Their Euler approximations use different rates at intermediate dates. A direct call to the [M10 Euler routine](../../Corso/10/Laboratorio/circuit.py) with the weekly label formerly gave the annual constant-rate trajectory. The corrected routine agrees with M06 at weeks two and four for six step sizes. The annual export is unchanged.

A genuine change of units is available in [M07](../../Corso/07/index.html#penalty). Give the same dates in months and divide the rate and derivative by 12. The squared equation residual falls by a factor of 144. The initial penalty is unchanged. Restoring the original objective requires multiplying only the equation term by 144.

Run [the browser comparison](check_lakes.py) with `python3 -B Revisione/Confronti/check_lakes.py`. It checks M02 and M07 against the annual reference, all 3,200 M07 and M10 Euler interpolations, the 79 [M08 inverse forecasts](../../Corso/08/index.html#weeks) and the 161 [M10 weekly dates](../../Corso/10/index.html#weekly). The last comparison uses the M07 neural network and the M09 gate matrices. It checks stock, gain per week and signed stock error separately.

## Q04 · The sign in the last gate

The [source comparison](quantum-sources.md) gives the English ACQ pages for gate order, the two phase outputs, measurements and mixtures. It also checks the links in the Module 09 notes.

[Try the phase comparison](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#interference). Starting from the equal pair and inserting a relative phase gives $(1,e^{i\phi})/\sqrt{2}$. The lower rows of the two final gates take a difference or a sum. Multiplying both entries by a common phase leaves every probability in this table unchanged.

| Probability of one | 0° | 90° | 180° | 270° |
| --- | ---: | ---: | ---: | ---: |
| M09 p. 65, final Hadamard | 0 | 1/2 | 1 | 1/2 |
| M10 p. 19, final rotation about y through 90° | 1 | 1/2 | 0 | 1/2 |
| Intermediate computational measurement, result ignored, either gate | 1/2 | 1/2 | 1/2 | 1/2 |

M01 p. 105 starts with **output zero**. Its sum of amplitudes gives the same probability as output one of the second circuit here. On M09 p. 78 a single rotation through 60° gives a lower amplitude of 1/2. Squaring before multiplying by 600 gives 150 fish. The sign of a real amplitude and the sign of a stock error describe different quantities.

The browser test checks the portal with and without the intermediate measurement, the 25 rows in the phase table, 525 partial measurement settings in meeting 14, and all 361 integer angles in each of M09 and M10. The last comparison also checks the derivative with respect to phase in radians.

## A measured stock and a measured slope

[From the M09 measurement to the M10 slope](readout.md) follows all eight shifted settings and the unshifted readout. At year 0.935 a standard deviation below one fish can coexist with a root mean squared error above one fish. [The independent check](check_readout.py) uses the M09 matrices to reproduce 250 pairs of budgets from the M10 fits.

## Weeks and years in M07, M08 and M10

Run `python3 Revisione/Confronti/check_clocks.py` to evaluate the [M10 coefficients](../../Corso/10/Laboratorio/runs.csv) using the [M07 network](../../Corso/07/Laboratorio/pinn.py). All seven weekly coefficients round to their printed values on Lecture 12 p. 19. The loss is $3.22535\times10^{-12}$ to the printed precision. The first-week fraction, week-four slope residual and peak error at 121 dates also agree at the quoted precision.

| Calculation | Supplied information | Predicted stock at week four |
| --- | --- | ---: |
| Analytic solution | 20 initially, capacity 100, weekly rate ln 2 | 80 |
| Forward network with printed coefficients | Seven rounded numbers from Lecture 12 p. 19 | 79.99757256 |
| Forward network with the M10 archive | Thirteen slope checks through week three and an initial penalty | 79.99756028 |
| Inverse network reported in Lecture 13 pp. 17–18 | Also fit the week-two count of 50 and estimate the rate | 79.99737434 |
| Independent inverse run | Same objective with the numerical choices below | 79.99737706 |

The E15 comparison used the numerical record `Sources/Authoring/bench.json` in the supplied lecture archive. Its forward coefficients and evaluation counts agree with the weekly rows in M10 for the network and the circuit. The circuit gives 79.96166354 individuals at week four. The [comparison](check_clocks.py) checks all six sampled values in each of the three runs, both forward derivatives and losses, and the values of the loss before training. It reads only the stored JSON. It never runs code from the ZIP.

### Why the inverse results differ

The authoring procedure in `Sources/Authoring/numeric.py` evaluates the week-two observation in a separate call. The E08 repeat took the result at index 8 of the thirteen-point grid. The two expressions give the same mathematical objective. Floating-point operations on one observation can round differently from operations on a batch. To test the effect, change just this choice and repeat the optimisation.

Run `python3 -B Revisione/Confronti/check_clocks.py --inverse`. If the original lecture archive is available, append `--lecture-archive "$LECTURES_ARCHIVE"`. Both fits start at a rate of 0.45 per week. They estimate its logarithm with the seven coefficients, use bounds of ±6 and stopping tolerances of $10^{-12}$. With NumPy 2.3.5 and SciPy 1.17.0, the separate observation reproduces all eight stored parameters exactly. Reusing the grid entry gives the independent result in the table. Both estimates round to 0.6931471816 per week.

Both replays reached 5,000 reported evaluations with status 0. The stored inverse result records the vector, rate, predictions and loss. It does not record the original termination status or iteration history. A reproduction of the final vector cannot establish the missing history.

The annual comparison checks the five M08 forward controls against M07. It also checks all ten M10 annual neural weight vectors and their stopping records against M07, and all twenty annual entries in the guide against M10. Sharing the same forward runs makes the comparison reproducible. It gives no extra independent evidence for a particular model.

## M09 · Reconstructing a column at the pole

[Slide 71](../../Corso/09/Slide/Modulo_09/Modulo_09_en.pdf#page=71) prescribes the basis state $|1\rangle$ when $z=-1$. In [the sixth experiment](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/09/index.html#reconstruct) enter $(0,1+i)$ as the unnormalised column in experiment 1. Its lower probability is exactly one. Rounding that probability to just below one used to produce two displayed zero amplitudes.

For a pure state with $z<0$, use $x^2+y^2=1-z^2$ to write the non-negative upper amplitude as

$$\alpha=\frac{\sqrt{x^2+y^2}}{\sqrt{2(1-z)}}.$$

This avoids cancellation near the pole. Return $|1\rangle$ when the upper amplitude vanishes to machine precision. For $z\ge0$ use the formula on the slide. The mixture has a separate branch. The identity assumes a pure state and does not apply to a general set of empirical frequencies.

Run `python3 Corso/09/sito/check_site.py`. The [browser check](../../Corso/09/sito/check_site.py) compares the recovered amplitudes with direct removal of the upper phase for 6,480 columns, checks all 80 nonzero columns with zero upper entry and rejects the zero column.

## Q05 · One topic code in two editions

The two catalogues share 235 codes. The module number changes for 143 and the starting page for 171. At least one of the two changes for 192. For instance, search for `M4.41`. The [current study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/03/index.html#lezione/M4.41) compares fishing rules in Module 03 on pp. 28–29. The [earlier study page](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M4.41) uses Module 04 pp. 71–72. A search for the full code used to include slide 41 of both modules as well.

Run `node strumenti/check_map.cjs` to compare each of the 726 distinct full codes with the ordered addresses in both catalogues. Run `python3 strumenti/check_map.py` to check search, notes and the earlier lesson in Chromium. The numeric shortcuts for slides and exercises remain separate.

### What the printed link actually says

Run `python3 -B Revisione/Confronti/check_indexes.py` with PyMuPDF. The [index check](check_indexes.py) reads the three linked fields of each row in the rendered slides. The sequence number, title and printed page must all lead to the same topic. The linked page must offer a way back. This covers 625 headings in 57 indexes. Module 01 lists its opening problem and ten further class topics separately, accounting for the difference from 636 online topics.

In Modules 07–10, notes 100–105 give mathematical prompts. The clickable titles are in the lecture slides. The check reads the two prompts and the range cited in each of the 24 notes. It then verifies the return link from every slide in that range. The four modules each have 97 such pages. For the public check, the ten pairs of PDFs and the ten browser topic files matched the repository byte for byte.

### What the search dialog returns

Run `python3 -B Revisione/Confronti/check_finder.py` with Playwright and Chromium. The [browser check](check_finder.py) enters the 726 full codes in lower case. It compares all 2,404 result rows with the two catalogues. For the 235 codes common to both editions it also checks the three separate views of earlier slides, current slides and current topics. Each row must identify the edition and offer the correct study, slide and note addresses. Both tests accept a prepared site as an optional argument.

The same script uses PyMuPDF to check the 424 printed exercises. Search the portal for `ex 3:13` or open Module 03 and enter `E13` locally. The exercise and solution links must reach the same printed number and title in their respective booklets. The check compares all 848 printed headings. For 44 exercises the module has no study question linked to the exercise. Direct access to the two booklets is especially useful in those cases.

### Moving a complete set of drafts

Run `python3 -B Revisione/Confronti/check_notebook_transfer.py`. The [offline transfer](check_notebook_transfer.py) fills a test notebook with 15 worksheets, 15 experiments, 12 written responses and 27 revision entries. It opens the downloaded JSON in fresh profiles at 320 pixels. The two profiles allow and block tab storage respectively. Both must reproduce the JSON records and the plain-text notes. When all 69 proposed entries conflict with existing work, none should be selected automatically. Choosing one replacement must leave the other 68 drafts untouched. The first optional argument selects the receiving edition and the second the edition that created the drafts. The E14 test also used E13 as the source. In the E14 to E15 test the JSON records remain identical. Only the two supplied questions in Experiments 05 and 14 change in the text export. The check obtains each question from the relevant edition and requires every other character to agree.

## Q06–Q09 · Page numbers in the source files

[Locating a page in the right edition](editions.md) gives the inventory measurements for the historical teaching files and the page offsets for all fifteen separate lectures in the collected volume. The seven earlier English modules and the ten teaching modules have independent catalogues.

## E16 · Can readers reproduce the distributed books?

Run the [distribution comparison](check_distribution.py) with Python 3.10 or later, PyMuPDF and Poppler’s `pdftoppm` on the command path. Prepare the public files in a clean directory, unpack the source archive into a different empty directory and follow the [build guide](../../Sorgenti/README.md). Build the earlier lectures first. The Module 01 verifier follows a link to the earlier English lecture. The E16 archive also contains the two reference PDFs needed to start with Module 01 or 09 on its own. Run the following from the repository root with `PAGES` and `REBUILD` set to absolute paths for the two directories.

```sh
set -e
python3 -B strumenti/prepara_sito.py "$PAGES"
python3 -m zipfile -e "$PAGES/Sorgenti.zip" "$REBUILD"
(
    cd "$REBUILD"
    bash build.sh
    python3 -B Corso/Guide/print.py
    bash build.sh corso all
)
python3 -B Revisione/Confronti/check_distribution.py "$PAGES" "$REBUILD"
```

The comparison expects 14 earlier books, 40 teaching books and eight course guides. It checks the dimensions, rotation, extracted text and drawing instructions on each page. It compares all rendered pixels at 96 dpi by hashing the complete RGB output of Poppler. It also checks the bookmark tree and the rectangles and destinations of internal and external links. PDF creation dates and object numbers can differ after a fresh build. The [online comparison](../E16/public.py) separately checks the actual bytes of every file served by Pages.

E16 matched 4,355 pages, 18,615 link annotations and 4,355 bookmarks. A separate PyMuPDF rendering initially showed a difference in the Module 04 teaching notes. The page drawing instructions and embedded font data agreed. Changing only the six-letter font subset prefix in memory made all 155 page images agree in that renderer as well. The Poppler check uses each unmodified PDF.

### Return to the student workbook after a reload

Run `python3 -B Revisione/Confronti/check_reload.py` with the prepared directory as the optional argument. Chromium loads the course at its usual URL with every request answered from local files. The [reload check](check_reload.py) follows the calendar in order, opens each of the 15 meeting plans and completes two written fields and a choice on each worksheet. It checks feedback, returns to the calendar and reloads the same tab. On a second pass all 30 responses and 15 choices must still be present. This exercises the 320-pixel layout and ordinary tab storage. The separate notebook transfer check covers blocked storage and deliberate replacement.
