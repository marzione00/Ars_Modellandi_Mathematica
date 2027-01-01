# Course website

[Course guide](../README.md) · [Study online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/) · [Home page source](../index.html) · [Course checks](../strumenti/controlla.py)

Extract the repository and open `index.html`. The lectures, fonts, figures and search work offline. The historical sources open in a browser with an internet connection. Bookmarks use the browser’s local storage when available.

## Current course

| Fragment | Page |
| --- | --- |
| `#corso` | Course home |
| `#map` and `#map/modules` | Seven questions or a searchable index by module |
| `#path/harvest`, `#path/cohort`, `#path/spring`, `#path/transfer`, `#path/price`, `#path/census`, `#path/phase` | Four steps, a worked problem and links to the corresponding meetings |
| `#notebook` | Personal worksheets, experiment settings, revision links and progress files |
| `#workbook` | Student worksheets and printable set |
| `#workbook/1` through `#workbook/15` | Two calculations, a check with feedback and a local text export |
| `#lab` | Class experiments in calendar order |
| `#lab/1` through `#lab/15` | A guided comparison with live controls, a lecture example and a worksheet |
| `#calendar` | All 15 meetings in 38 hours |
| `#session/1` through `#session/15` | Meeting plans with direct page and exercise links |
| `#moduli`, `#problems`, `#further`, `#esercizi` | Lectures, problem classes, further developments and laboratories |
| `#lake`, `#network`, `#inverse`, `#starts` | Crossing times, residual tests, omitted observations and model starts |
| `#oscillator`, `#interference` | Resonance and relative phase |
| `#economics`, `#assessment` | Ten applications, written problems and marking criteria |
| `#libri`, `#sorgenti` | Readings and build instructions |
| `#assessment/A/1` through `#assessment/C/4` | Individual questions, worked solutions, self-checks and further practice |
| `#revision` | All topics, personal review list and printable calculations |
| `#revision/W01` to `#revision/W15` and `#revision/A1` to `#revision/C4` | Two numerical questions linked to each original worksheet or written problem |
| `#archive` | Previous edition and concordance |

The [meeting guide](../Corso/Guide/README.md) documents the shared web and print sources. Open [teaching.js](teaching.js) to edit the course pages and [teaching.css](teaching.css) to adjust the responsive layout. Module study pages use their own fragments inside `Corso/NN/index.html`. The current [catalogue](../Corso/catalogo.js) supplies titles and slide pointers to the search dialog. Try **10:66** for extrapolation.

The [class experiments](practicals.js) use one-based meeting numbers in the URL. Each entry supplies the controls, presets, calculation, interpretation and lecture page. [teaching.js](teaching.js) looks up the corresponding module and diagram in the catalogue. Test the numerical cases with `node strumenti/check_practicals.cjs` from the repository root. The guide checker runs them automatically when Node.js is installed.

## Search the course

Within any module, enter `E13`, `ex 13` or `Exercise 13` to open that exercise and its solution directly, including exercises without a separate study question. The module topic filters affect the list of related questions.

Open search with **/**, **Ctrl + K** or **⌘ + K**. Use **↓** and **↑** to move through results and **Enter** to open one. **Reset** clears the query and both filters. With an empty search, choose a module and material to browse a list. A numerical address can return a current slide and an earlier one. The current slide comes first.

| Search | Destination |
| --- | --- |
| `M4.41` | Comparing two fishing rules, current Module 03 pp. 28–29 and earlier Module 04 pp. 71–72 |
| `ex 3:12` | Module 03, exercise 12, with a separate link to the solution |
| `2:60` or `slide 2:60` | Module 02, slide 60, with its notes |
| `notes 2:60` | Open the notes first, with a link back to slide 60 |
| `E13` or `ex 3:13` | Exercise 13 across modules or just in Module 03 |
| `path 6` | A choice between two census dates |
| `meeting 5`, `W05` or `lab 5` | Meeting plan, student worksheet or experiment |
| `A2` or `revision A2` | Written question or the corresponding follow-up calculations |

Enter the full topic code, including the dot and both final digits. For shared codes, the search panel gives the module and page range in each edition. Choose **Show both editions** to remove a filter without losing the code. Choose **Study topics** for the current study page or **Earlier slides** for the previous edition. The module filter uses the number in the selected edition. Each **Notes** link opens the matching page.

[course-map.js](course-map.js) resolves each slide in its own module. [finder.js](finder.js) builds the search list in the browser from the course data. It does not read student progress files or index worked solutions. Run `node strumenti/check_map.cjs` from the repository root to check the addresses. With Playwright and Chromium, `python3 strumenti/check_map.py` also tests the page offline.

## Student progress files

[notebook.js](notebook.js) reads the existing per-tab worksheet and experiment drafts. The **Started** filter counts meetings with at least one entry. **Try again** uses only checked multiple-choice answers. Open calculations receive no automatic mark.

The JSON format is `amm-coursework`. Meeting-only files use version `1`, with entries indexed by meeting and kind. Version `2` adds written answers indexed by question ID. Files that contain revision attempts use version `3`. All three versions open in the current notebook. A written response and a revision attempt may share the same question ID. Their entry kinds keep them separate during preview and import. Each answer holds the working, a revision and a list of self-checks. Each check is unset, shown or marked for review. The reader validates the complete file before offering a preview. It ignores identical entries and leaves replacements unchecked. An import never clears meetings absent from the file. The text export includes prompts and personal notes. Neither export adds the solutions or computed results.

Use `node strumenti/check_notebook.cjs` to test the format. Run `python3 strumenti/check_notebook.py` with Playwright and Chromium for the offline browser tests. The script accepts the prepared site directory as an optional argument and honours the `CHROMIUM` environment variable.

## Revision

[revision.js](revision.js) uses the [same questions](../Corso/Guide/revision.js) as the two revision PDFs. It compares each number with the full result using an absolute tolerance of 0.005. Decimal commas, decimal points, negative numbers and simple ratios are accepted. Editing an entry clears only that check.

The review list collects missed worksheet checks, written questions with at least one step marked **Revisit**, and missed numerical checks. After both numerical checks pass, any original flag remains until the student changes the original response. Revision scores are separate from the written totals. Run `node strumenti/check_revision.cjs` for the numerical and storage checks and `python3 strumenti/check_revision.py` with Playwright for the browser checks.

## Written practice

[assessment.js](assessment.js) joins the [paper](../Corso/Guide/problems.js) and the [review exercises](../Corso/Guide/review.js) by question ID. Keep each ID and the order of its criteria stable because students may bring back older drafts. The same links appear in the meeting plans and in both PDFs. The browser displays the point total only after the student has checked every step of a question, case or paper. There is no submission endpoint.

Run `node strumenti/check_assessment.cjs` to test scoring and import rules. With Playwright and Chromium, `python3 strumenti/check_assessment.py` opens all twelve questions, tests the six screen widths and transfers a mixed file to a fresh session.

## Comparing experiments

[comparisons.js](comparisons.js) defines one controlled pair per meeting and joins the two results by quantity and measurement. Each guided pair changes a single input. If one orbit escapes sooner or a parameter cannot be estimated, the missing cell shows a dash on screen and stays empty in the CSV. Values use the precision shown in the experiment. The calculations use unrounded inputs.

The CSV contains only model inputs and calculated values. The text report also includes the two written notes. Tab storage retains the most recent settings and notes for each meeting. Results stay hidden when the page reopens. If the browser blocks storage, the page keeps the drafts in memory until a reload.

Run `node strumenti/check_practicals.cjs` for the numerical checks. The optional [browser checks](../strumenti/check_comparisons.py) use Playwright with Chromium. From the repository root, run `python3 strumenti/check_comparisons.py` or supply the prepared site directory as an argument. Set `CHROMIUM` to a local Chromium executable if needed.

## Previous edition

The following fragments remain valid on the root page. Search marks these results as **Earlier**.

| Fragment | Page |
| --- | --- |
| `#modulo/1` | Complex numbers |
| `#modulo/2` | Ordinary differential equations |
| `#modulo/3` | Linear differential equations |
| `#modulo/4` | Bernoulli, Riccati and homogeneous equations |
| `#modulo/5` | Linear systems and population dynamics |
| `#modulo/6` | Laplace transforms and differential equations |
| `#modulo/7` | Graphs, random walks and Markov chains |
| `#modulo/3/1` | Part II of Module 03, with chapter numbers starting at zero |
| `#lezione/M6.44` | Comparing two fish release schedules at different census dates |
| `#lezione/M6.46` | Computing expected adult-years |
| `#lezione/M5.48` | Testing the prediction for the connected lakes |
| `#lezione/M4.41` | Comparing two fishing rules |
| `#lezione/M3.47` | Comparing two population models for Essex |
| `#lezione/M2.32` | Reconstructing the Essex population curve |
| `#archive-labs` | Laboratory and CSV data |
| `#archive-readings` | Bibliography and historical readings |
| `#archive-sources` | Sources and compilation instructions |

Select **Earlier slides** in search for these examples. **60** returns a result from each earlier module. **2:60** isolates the second module. **3:101** opens the errors for the Essex comparison. **4:71** opens the two fishing rules. **5:97** opens the connected lakes after migration begins. **6:91** opens the crossing calculation. **7:83** opens the arrival law. Select a page title to open its PDF, or choose **Study** to see a question and its solution.

## Interactive figures in the archive

The horizontal slider sets the angle or the time. The two markers give the values of the functions at that point. The axes and curves come from [TikZ](grafica/esperimenti.tex). The browser evaluates the same functions locally.

| Lesson | Investigation | Question |
| --- | --- | --- |
| [M1.08](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M1.08) | The unit circle | Set the angle to 90° and then to 180°. Which coordinate vanishes at each angle? Compare the signs after another quarter turn. |
| [M2.01](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M2.01) | Two cooling laws | Compare the predictions at two, three and four minutes. Why do the first two readings leave the time to reach 35 °C undetermined? |
| [M3.20](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.20) | Juveniles and adults | Find the time at which the two groups are the same size. Then find the peak of the adult population. Use the inflow and loss rates on slide 42 to explain why these times differ. |
| [M4.41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M4.41) | Two fishing rules | Both rules start with a catch rate of 80 fish per year. Compare the stocks after five and ten years. Can both reach 350 fish? |
| [M5.03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.03) | Two connected reserves | Move the slider until the counts are nearly equal. Calculate the two annual flows at that point. Repeat the calculation near the end of the interval. |
| [M6.44](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.44) | Two census dates | Choose years three and four. Why does the advantage change hands? Find the crossing and compare both counts at that date. |
| [M7.41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.41) | Closing a channel | Keep the deadline at twelve hours. Compare two closures under both rate assumptions. |
| [M7.32](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.32) | Capital at risk | Predict the duration of a fair game from four. Increase the probability of a gain. |
| [M7.45](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.45) | Growth and extinction | Increase the number of founders. What happens to the chance of losing every lineage? |
| [M7.53](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M7.53) | PageRank | Link C to D. Compare the score of D after one step with its limiting score. |

## Editing the archive

- [catalogo.js](catalogo.js) contains the module paths, slide titles, parts, page ranges, diagrams and readings. Keep the assigned object in JSON syntax. Slide numbers start at 1.
- [verifiche.js](verifiche.js) pairs a question with a worked answer for each lesson ID. Preserve existing IDs so that saved bookmarks keep working.
- [corso.js](corso.js) handles navigation and bookmarks. [stile.css](stile.css) uses the bundled [fonts](../Sorgenti/comune/fonts/).
- [markov.js](markov.js) contains the four Module 07 experiments. The paths use a reproducible seed. The network maps come from the TikZ figures on pages 2, 81, 82, 105 and 114. The interactive plots use the axes on pages 7–9 of [esperimenti.tex](grafica/esperimenti.tex).
- [figure](figure/) contains SVG diagrams from the slides and the nine sets of plot axes. Update the linked page numbers when moving a diagram.

Run `python3 strumenti/pacchetto.py` after changing any distributed source files. Run `python3 strumenti/controlla.py` to validate the catalogue, local files and numerical exercises. Add `--pdf` to include slide and note checks with PyMuPDF.

## Publication

The [GitHub Actions workflow](../.github/workflows/pubblica.yml) checks the files on `main` and runs [prepara_sito.py](../strumenti/prepara_sito.py). GitHub Pages serves the resulting directory. The [maintenance guide](../strumenti/README.md) explains how to reproduce the build and update the banner, preview and plots.
