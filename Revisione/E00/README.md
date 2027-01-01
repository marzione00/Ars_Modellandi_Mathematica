# E00 · Second editorial reading

[Reference edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/1cd90fbd3c7d7733e95f3eaf7dc85f009690e19d) · [File inventory](files.csv) · [Passages to read](baseline.csv) · [Scanner](audit.py) · [Laplace pilot](../E05/README.md) · [Complex numbers](../E01/README.md) · [First-order methods](../E02/README.md) · [Riccati and oscillations](../E03/README.md) · [Systems](../E04/README.md) · [Euler’s method](../E06/README.md) · [Neural networks](../E07/README.md) · [Inverse problems](../E08/README.md) · [Single-qubit experiments](../E09/README.md) · [Logistic circuit](../E10/README.md)

The first reading covered Modules 01–07. It found errors in the mathematics and brought the printed and online editions closer together. This reading also examines what happens when the same topic is encountered several times. A student who moves from a slide to the notes, the exercise and the laboratory should meet a definition, a reason, a calculation and a test. Remove a repetition if it supplies none of these.

## Extent of the work

The inventory freezes 1,224 files at the commit above. It records SHA-256 digests, roles and lengths. The 4,355 teaching pages comprise 1,219 slides, 1,219 matching notes, 464 pages in exercise and solution books, 67 pages in eight guide documents and 1,386 pages in the earlier edition. The eleven emblem PDFs are assets. The two editions have separate numbering systems. The current course also contains 424 exercise pairs, 636 study topics, 15 meetings and their laboratory and revision material. The earlier edition contains 325 study questions.

The scan covers 254 source files. It gives a list of passages for a reader to inspect. The [final reading in teaching order](../E16/README.md) follows the fifteen meetings. The module reports cover [E05](../E05/README.md), [E01](../E01/README.md), [E02](../E02/README.md), [E03](../E03/README.md), [E04](../E04/README.md), [E06](../E06/README.md), [E07](../E07/README.md), [E08](../E08/README.md), [E09](../E09/README.md) and [E10](../E10/README.md). The question columns below count projected frame titles ending in a question mark, excluding the questions students answer online.

| Lot | Subject | Slides | Questions in titles at E00 | Current | Second reading |
| --- | --- | ---: | ---: | ---: | --- |
| E01 | Complex numbers and iteration | 106 | 4 | 0 | [Completed](../E01/README.md). Q06 checked on the recovered copy in [E15](../E15/README.md) |
| E02 | Initial values and first-order methods | 134 | 19 | 0 | [Completed](../E02/README.md). Q07 checked on the recovered copy in [E15](../E15/README.md) |
| E03 | Riccati equations and oscillations | 141 | 22 | 0 | [Completed](../E03/README.md). Q07 checked on the recovered copy in [E15](../E15/README.md) |
| E04 | Linear systems and the phase plane | 155 | 37 | 0 | [Completed](../E04/README.md). Q08 checked on the recovered copy in [E15](../E15/README.md) |
| E05 | Laplace transforms | 153 | 47 | 0 | [Pilot completed](../E05/README.md). Q09 checked on the recovered copy in [E15](../E15/README.md) |
| E06 | Euler’s method, error and stability | 106 | 5 | 0 | [Completed](../E06/README.md). Lecture 11 located under Q10 |
| E07 | Physics-informed neural networks | 106 | 5 | 0 | [Completed](../E07/README.md). [Weekly forward calculation reproduced with M10 coefficients](../Confronti/README.md) |
| E08 | Forward and inverse problems | 106 | 9 | 0 | [Combined readings](../E08/README.md). Original weekly inverse fit reproduced in [E15](../Confronti/README.md) |
| E09 | Quantum computing from first principles | 106 | 7 | 0 | [Combined readings](../E09/README.md). Lecture 14 and ACQ 02–03 checked |
| E10 | A circuit for the logistic curve | 106 | 5 | 0 | [Combined readings](../E10/README.md). Lecture 15 and the 22 AMM fits checked |
| **Current course** | | **1,219** | **160** | **0** | |
| E15 | Earlier English edition | 693 | 117 | 0 | [Source comparisons](../E15/README.md) |

## Editorial decisions

1. Give the subject or the result in a heading. Retain a question when the reader has enough data to calculate, predict, select a counterexample or explain a discrepancy. Keep the answer out of the question.
2. Replace openings such as “what changes?” with the quantity held fixed and the quantity varied. An experiment starts with its data.
3. Replace “the point is” and “what this leaves us with” by the inference. If the preceding equation already makes the inference explicit, stop there.
4. Explain a contrast through a calculation. State which assumption fails, which term cancels, or how the estimates differ. Keep a necessary mathematical negation.
5. Give a reason in place of “clearly”, “simply” or “of course”. A claim of uniqueness needs an argument. Name the theorem and check its hypotheses where it is used.
6. Prefer a named variable to “this”, “it” or “the same thing” when two objects could be meant. Keep the time origin, units and sign of a difference in view.
7. Use British English in new prose. Preserve titles, author names, software identifiers and literal quotations. Distinguish rate from amount, angular frequency from frequency in cycles, prediction from observation and exact value from approximation.
8. Read all notes in sequence. A useful note supplies a derivation, a likely error, a limiting case or a specific teaching decision. Keep source credits and model assumptions with material that may be read independently.
9. Read every figure against the equation. Check intercepts, limits, signs, labels, units and what is fixed. Revise the TikZ source or its generator. Rebuild the slide and its web crop together.
10. Read a problem without its solution. Solve it from the stated data. Preserve repeated checks that tie a board exercise to the same printed problem. Use a different question online when it tests a genuinely different step.

## Order of reading and evidence

Use the [severity definitions](../00_Editorial_standards.md), [notation](../01_Notation.md), [prerequisites](../02_Prerequisites.md), [model parameters](../03_Model_parameters.md) and [source list](../04_Bibliography.md). Record the location, old claim, observed problem, change, independent test and any outstanding uncertainty. There is no quota for rewriting a module.

| Pass | Material and action | Evidence |
| --- | --- | --- |
| 1 | Read the lecture in order without opening the notes. Record the missing inference before editing. | Page pair and prerequisite |
| 2 | Derive the result again. Check bounds, limiting cases, constants and exceptional data. | Calculation or counterexample |
| 3 | Read the prose aloud in context. Compare introductions, conclusions, headings and neighbouring notes. | Old and revised wording or reason to retain |
| 4 | Compare the first definition and each reuse across modules, exercises, portal, lab and assessment. | Parameter and terminology differences explained |
| 5 | Rebuild and compare PDFs. Open all study links and diagrams, try wrong answers and run numerical checks. | Page differences, working anchors and test output |
| 6 | Read the corrected sequence again. Compare the distributed files with their sources. | Module report, page and topic registers and open items |

## Cross-module decisions

| Lot | Location | Test |
| --- | --- | --- |
| [E11 checked](../E11/README.md) | M02 pp. 20 and 59, M03, M05 pp. 59–64, M06, M07 and W09 | Separate the free response, the exact forced response, numerical error and equation residual. Compare the conventions in [Q01](../questions.md). |
| [E11 checked](../E11/README.md) | M04 and M05 pp. 75–82 | Require a known volume before converting a transfer coefficient into a flow. Check the equilibrium in concentration units. |
| [E12 checked](../E12/README.md) | M08 pp. 21–34 and the guide | E08 removed a repeated instruction from 14 notes. Recheck the [four predictions](../Confronti/inverse.md) in exports under [Q02](../questions.md). |
| [E12 checked](../E12/README.md) | M08 pp. 59–60, Exercise 29 and laboratory output | Identify the sampling interval and distinguish sums of errors from errors at one observation. |
| [E13 checked](../E13/README.md) | Meetings 1–15 and the eight handouts | Solve each sheet from its printed data. Check variants and marking instructions against the matching web task. |
| [E14 checked](../E14/README.md) | Navigation, search, study paths and exported material | Review the 24 original instances of “Select a title to revisit the calculation.” in M07–M10. E07–E10 replaced all 24. Check their public destinations again. Put navigation where it is needed and supply a mathematical check where a note is empty. |
| [E15 checked](../E15/README.md) | Earlier lectures, historical page mappings and source links | Resolve the outstanding source questions separately. Keep the evidence for different editions distinct. |
| [E16 checked](../E16/README.md) | Course in teaching order | Recheck every open issue against a named edition, compare the released archive, and verify the deployed links. |

## Reproducing the scan

From the repository root, run the following commands. Use a clean checkout of the reference commit for the first two comparisons. The inventory requires PyMuPDF. The editorial scan uses the Python standard library.

```sh
python3 Revisione/inventory.py ../reference > /tmp/amm-files.csv
python3 Revisione/E00/audit.py --root ../reference --write /tmp/amm-baseline.csv
cmp Revisione/E00/files.csv /tmp/amm-files.csv
cmp Revisione/E00/baseline.csv /tmp/amm-baseline.csv
python3 Revisione/E00/audit.py --check --write /tmp/amm-current.csv
```

The scanner reads TeX frames, notes, exercise and figure sources, topic JSON, guide records, Markdown, HTML and selected strings in scripts. It skips generated search and topic mirrors. It locates question headings, stock openings, empty summaries, emphasis, rhetorical contrasts, usage variants and repeated wording. Exact repetitions in teaching records are reported from nine words at three addresses or seven words at five addresses. A passage can have more than one flag. Source fields, citations and technical terms need a reader’s judgement. Code strings and LaTeX fragments are only approximations of the rendered text. The scan cannot establish authorship, correctness or complete coverage.

The reference file contains 1,282 flags. The count fell to 1,193 after E05, 1,178 after E01, 1,106 after E02, 1,057 after E03, 977 after E04, 900 after E06, 818 after E07, 707 after E08, 651 after E09 and 593 after E10 across both editions and the guide. E01 retains the two [cover credits](../E01/retained.csv). The 100 retained pilot flags are all repetitions with [recorded reasons](../E05/retained.csv). The standard course check reports new passages as warnings. It checks the pilot’s topic titles, printed index and class exercises. In E01 it compares the 106 PDF bookmark declarations with the catalogue, all 49 study ranges with the indexed pages and 17 shared exercise drawings with their slide links. E02 keeps [twelve entries](../E02/retained.csv). The check covers all 134 bookmarks, 70 topic ranges and the five shared fields of each of the 16 board exercises. E03 keeps [three entries](../E03/retained.csv). It checks 141 bookmarks, 76 topic ranges and the same five fields for 16 board exercises. E04 keeps [five entries](../E04/retained.csv). It checks 155 bookmarks, 81 study ranges and the corresponding fields of 16 board exercises. E06 retains [15 entries](../E06/retained.csv). It checks 106 bookmarks, 56 study ranges and five shared fields in each of 16 board problems. E07 keeps [34 entries](../E07/retained.csv) for credits, sources and shared checks. The index and board checks now also cover the 106 pages and 56 topics in E07. E08 retains [40 entries](../E08/retained.csv). The check covers 106 bookmarks, 56 topic ranges and the five shared fields of all 16 board problems. E09 retains [22 entries](../E09/retained.csv). The check covers the same numbers of bookmarks, topics and board problems as E08. E10 retains [33 entries](../E10/retained.csv). Its 106 bookmarks, 56 study topics and 16 board problems follow the same checks. The reference file remains unchanged.

E15 leaves 400 flags, comprising 393 repeats and seven usage checks. The [134 decisions](../E15/retained.csv) for the earlier course and portal now replace their initial scan as the comparison set. The earlier editions and current course together had 277 question headings. Questions remain in exercises and in prompts that ask for a prediction or explanation.
