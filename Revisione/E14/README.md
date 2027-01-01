# E14 · Finding a question, its calculation and its sources

[Search guide](../../sito/README.md) · [Course map](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#map) · [Earlier edition](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#archive)

## Findings

| Location | What happened | Change and test |
| --- | --- | --- |
| Q05, portal search | A code in both editions could return two different modules. Selecting a module could hide the other address. | A shared code now shows both ranges above the results. `M4.41` leads to Module 03 pp. 28–29 and earlier Module 04 pp. 71–72. **Show both editions** preserves the query. |
| Module topic indexes | The short query `E13` worked only in some modules. Filtering by a study topic also missed 44 of 424 exercises. | Each module now recognises `E13`, `ex 13` and `Exercise 13`. The exercise and solution links remain available independently of topic filters. Invalid numbers show the range in the booklet. |
| Search by page | Finding a note required searching for the projected slide and then changing document. | `notes 2:60` opens the notes, with a link back to the same slide. The original `2:60` and `slide 2:60` open the lecture. The [catalogue checks](../../strumenti/check_map.cjs) cover all 1,219 current and 693 earlier slide and note pairs. |
| Worksheet and assessment search | A phrase from a printed question could be absent from results if it occurred only in the setup. | Search includes worksheet data, meeting dates and written prompts. The search index excludes drafts and solutions. `nearest cent` finds question A3. |
| Keyboard navigation | The up arrow at **Show more** did not return to the last result. A lower-case topic link could open the first question. | Up returns to the preceding result. Topic codes accept lower case. Opening a topic moves focus to the study area, including after a jump within the same page. |

## Printed indexes and teaching notes

The original E00 register contained the same navigation instruction on pp. 100–105 in each of Modules 07–10. All 24 now contain a mathematical task, an answer and the relevant part and page interval. The [index check](../Confronti/check_indexes.py) reads the visible number, label and page under each hyperlink. It checks the destination and the return to the index. It also checks the return from every page in each of those 24 cited ranges.

| Modules | Index pages | Entries | Visible link labels |
| --- | ---: | ---: | ---: |
| 01 | 3 | 38 | 114 |
| 02–05 | 24 | 307 | 921 |
| 06 | 6 | 56 | 168 |
| 07–10 | 24 | 224 | 672 |
| Total | 57 | 625 | 1,875 |

Module 01 has a separate opening problem and a class section. Its 38 index entries therefore differ from its 49 study topics. The portal covers all 636 current topics and 325 earlier lessons. Older topic codes follow the edition selected in the results.

## Reproduction

Run each check from the repository root. Pass the prepared Pages directory to inspect a release. The browser checks use Playwright and Chromium with networking disabled. PDF checks use PyMuPDF.

- [Search controls](check_search.py) checked all 235 paired notices, 636 local codes and 1,272 local exercise searches. [Finder](../Confronti/check_finder.py) read the visible results for all 726 distinct full codes, including queries filtered by edition. The same 235 codes appear in both editions.
- [Routes](check_routes.py) rendered 473 portal views and opened the 636 current questions. The 6,278 distinct local targets include all 62 distributed PDFs. The check inspected the page numbers, missing files, duplicate IDs and mobile width. It excluded 89 external addresses.
- [Course map](../../strumenti/check_map.py) tested six widths from 320 to 1,280 pixels. [Seven paths](../E11/check_route.py) checked all 28 steps, seven final calculations and 140 spring settings.
- [Laboratory reports](../../strumenti/check_comparisons.py) covered 15 pairs, swaps, CSV and text downloads. [Notebook](../../strumenti/check_notebook.py) tested transfer between sessions, conflicting entries and blocked storage. The [worksheet checks](../E13/check_choices.py) preserve earlier option identifiers. An [additional transfer](../Confronti/check_notebook_transfer.py) preserved all 69 synthetic drafts in JSON and text, including single replacements. Each module with its own `check_site.py` also passed its local checks.

These checks concern the two English editions and their public files. Historical comparisons have separate evidence in E15.
