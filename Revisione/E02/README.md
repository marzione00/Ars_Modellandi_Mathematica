# E02 · Initial values and first-order methods

**Source follow-up.** [E15](../E15/README.md) compares the subsequently recovered teaching files. Statements about access below describe the material available during this review.

[Study module](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/02/index.html) · [Paired pages](pages.md) · [Study questions and answers](topics.md) · [Exercise changes](exercises.csv) · [Retained passages](retained.csv) · [First reading](../Modulo_02/README.md)

The lecture follows one lake from an initial count to a second survey. Students first calculate a crossing time under each law. They then test both predictions against an observation made before either crossing. The laboratory lets them vary the accuracy of that observation without refitting the models.

## Scope

Comparisons use the [edition immediately before E02](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/8fb8520f2108db8356754af22252c2cbc8aae843). Page numbers, exercise numbers, study addresses and the time allocated to each meeting are unchanged.

| Material | Read | Changes |
| --- | ---: | --- |
| Lecture and teaching notes | 134 pairs | 72 slide images and 109 note images differ, including source credits. 39 slide titles changed. |
| Practice and solutions | 22 pairs | 20 student pages and 22 solution pages differ. The two practice pages with unchanged images have edits in the key. |
| Exercises | 40 | 9 titles, 16 tasks, 1 method, 38 comments on errors and 6 checks changed. Each of the 16 board notes now supplies a second calculation or test. |
| Study page | 70 topics | 65 records changed, including 4 titles, 61 questions and 60 answers. Exact exercise search accepts E6 and Exercise 6. |
| Meetings 3 and 4 | 120 and 180 minutes | 12 printed pages changed across the teaching guide, workbook, key, revision sheets, revision key and course map. |
| Source review | 79 prompts in the E00 list | The 12 retained entries record two credits, two directory descriptions, one address and seven references to Solow and Richards. |

## Reading decisions

| Pages | Difficulty in the previous edition | Revision and independent check |
| --- | --- | --- |
| 3–4, 17–18 | The initial count and tangent could be read as a single measurement. Matching slopes might also suggest a failure of uniqueness. | State the rate estimate separately. Compare the fields at 300 fish. The two slopes differ there. Contrast this with a single field admitting delayed solutions through one datum. |
| 20, 59 | The residual and the error were compared at one point without deriving the relation between them. | Subtract the equations to get d′ − d = R. Multiply by exp(−t) and integrate. Midpoint quadrature gives d(1) = 8/3 − e to within 2 × 10⁻⁹. An initial error contributes a separate term, as in Module 07. |
| 32, 73 | Differentiating a constraint, dividing by a factor and extending a solution through zero impose different checks. | Test the extra line against the original field. At a vanishing leading coefficient, check the equation at zero and the derivative of the proposed extension. |
| 34–38 | Two cooling predictions could be compared at different times. | Use the same reading of 36 °C after four minutes. Prediction minus reading gives −16 °C for the straight line and −1 °C for Newton’s law. |
| 44–54 | The opening comparison depended on an exponential calculation in the notes. | Plot both crossings on [slide 54](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/02/Slide/Modulo_02/Modulo_02_en.pdf#page=54). The two times are (ln 3)/0.75 and ln 9 years. With annual observations the first counts at or above 450 occur in years 2 and 3. |
| 60, 69, 76 | The units of a pulse, the nature of a stationary point and the temperature difference needed separate treatment. | Pass from the contribution of a short input to the integral. Inspect the signs on both sides of the stationary point. Reserve U for the temperature excess in the moving-room example. |
| 85–88 | The half-life of a transformed gap could be assigned to the original variable. | At 6.93 years capital reaches 4. Half of the original gap remains at capital 5, after about 9.62 years. |
| 92–99 | The quadratic estimate and the two survey readings had different purposes. | At two years the quadratic gap is 56.25 fish and the exact gap is about 245.51. At one year test the full solutions against either reading below. Keep the low-density rate and starting stock explicit when changing the crowding law. |
| 100–105 | A largest absolute deviation obscured the pattern in the remaining years. | The ten-year fit is above nine unused counts, below five, then above four. In 1826 its signed error is −12.16 people. Verhulst’s formula column gives +88. The five-year fit fails the positive-capacity test. |
| 110–111 | The reciprocal of stock leaves a quadratic term in the harvest equation. | Shift by the lower equilibrium. For w = 1/(N − 200), verify w′ + 0.2w = 0.001 and restore N = 200. The next example changes the rate and quota. Stopping at zero changes the derivative from −96 to 0. |
| 112–133 | The key, board and teaching notes repeated the same check. Six index notes repeated a navigation instruction. | Keep the five shared exercise fields identical on the board and in the booklets. Use the notes for a second check. Each index now connects two calculations in its section. |

The 19 interrogative slide titles now name a calculation, assumption or result. For example, “Does the clock change the slope?” became “Autonomous and time-dependent slopes”. The test is to hold the state fixed and vary time. Questions that ask students to make a prediction or check a calculation remain in the text and study cards.

## Two readings at one year

In the [laboratory](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/Corso/02/index.html#laboratory) the survey always uses the original rates. The forecasts are about 285.22 and 317.55 fish. Calculations use the unrounded values.

| Reading | Allowed interval | Compatible forecasts | Could an interval of this width contain both forecasts? |
| --- | --- | --- | --- |
| Slide 96, 288 ± 5 | 283–293 | Logistic | No |
| W03, 300 ± 16 | 284–316 | Logistic | No |
| 300 ± 17 | 283–317 | Logistic | Yes |
| 301 ± 17 | 284–318 | Both | Yes |
| 318 ± 1 | 317–319 | Exponential | No |
| 300 ± 0 | 300–300 | Neither | No |

W04 uses the fraction N/600 for the same lake. The revision exercises use separate data, including a lake with capacity 400 and a reciprocal starting at 5. The guide preserves these variants and labels the change of data.

## Source editions and outstanding question

The notes retain 90 direct links to the earlier English decks. A separate comparison with Marzio De Corato’s *Differential Equations* compilation supplies 35 references to Lecture 03 (printed pp. 1–27, PDF pp. 166–192) and 11 to Lecture 04 (printed pp. 1–36, PDF pp. 193–228). The latter contains thirteen worked examples. The current booklets have their own numbering. The compilation stays outside the public distribution.

All 21 register entries and all 21 formula values agree with pp. 6–7 of the [English translation of Verhulst’s 1838 paper](https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/verhulst_-_law_of_population.pdf). Only register counts enter the two modern fits. The notes also distinguish the date of Newton’s manuscript from publication and point to the normalised Newton Project transcription.

**Q07 remains open.** The three [historical paths](../Modulo_02/README.md#sources-and-limits) still returned HTTP 404 at the recorded revision. The source compilation and the earlier English decks each establish their own page references. The page numbers of the missing originals remain unverified.

## Reproduction

Follow the [module build instructions](../../Corso/02/Sorgenti/README.md) to regenerate the PDFs, diagrams and laboratory output. For a full rebuild regenerate the course index and guide, then the source archive. Run the following checks from the repository root with PyMuPDF and Playwright installed. Use a fresh staging directory.

```sh
python3 strumenti/course_index.py
python3 Corso/Guide/print.py
python3 strumenti/pacchetto.py
python3 strumenti/prepara_sito.py ../staging-e02
python3 -B Revisione/Modulo_02/check_math.py
python3 -B Revisione/Modulo_02/check_review.py
python3 -B Revisione/Modulo_02/check_browser.py ../staging-e02
python3 -B strumenti/controlla.py --pdf
```

The module checks cover 312 vector pages, 947 internal links, 109 drawing definitions, the two meetings and the distributed archive. The browser test opens every study entry at 320, 360, 768 and 1,280 pixels. It checks all 16 concealed board diagrams, 635,986 forecast pairs, 1,586 threshold settings per law, 4,141 survey settings and 42 Essex comparisons. The two estimates of the error on slide 20 use the closed form and independent numerical integration.
