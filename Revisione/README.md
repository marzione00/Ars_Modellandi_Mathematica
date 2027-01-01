# Course review

[Final reading in teaching order](E16/README.md) · [Publication inventory](E16/release.csv) · [Earlier lectures](E15/README.md) · [Limits of the historical comparison](questions.md)

The [second editorial reading](E00/README.md) starts from the edition after Module 07. The [Laplace pilot](E05/README.md), [complex numbers](E01/README.md), [first-order methods](E02/README.md), [Riccati equations and oscillations](E03/README.md), [linear systems](E04/README.md), [Euler’s method](E06/README.md), [physics-informed neural networks](E07/README.md), [inverse problems](E08/README.md), [single-qubit experiments](E09/README.md) and [the logistic circuit](E10/README.md) give the current page pairs, answers and changes to the exercises. The registers below preserve the first reading.

The [pre-review edition](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/7b505d50b97478c49a4127d2df0a8ea6dcb0ea69) is the reference for page numbers and findings. Keep the published course usable during the review. Each module has its own change set. Issues that affect more than one module stay visible here until the relevant material has been compared.

| Working document | Purpose |
| --- | --- |
| [Editorial standards](00_Editorial_standards.md) | How to read, record, correct and retest a page |
| [Notation](01_Notation.md) | Meaning, domain, units and conventions |
| [Prerequisites](02_Prerequisites.md) | Knowledge assumed at the start of each class |
| [Model parameters](03_Model_parameters.md) | Cases to compare and distinctions to preserve |
| [Bibliography](04_Bibliography.md) | Claims and supporting sources to verify |
| [Coverage](05_Coverage.md) | What has been read and what remains |
| [Baseline](baseline.csv) | Paths, roles, lengths and SHA-256 digests of the 1,224 files at the start of the review |
| [Open questions](questions.md) | Cross-module issues and their acceptance tests |

## Completed lots

- **00** · Baseline inventory, editorial standards, prerequisites, notation, model parameters and initial source register.
- **01** · [Complex numbers and iteration](Modulo_01/README.md), with [page evidence](Modulo_01/pages.md), [study questions](Modulo_01/topics.md) and the source comparison subsequently completed in E15.
- **02** · [Initial values and first-order methods](Modulo_02/README.md), with [paired pages](Modulo_02/pages.md), [study questions](Modulo_02/topics.md) and the three original files compared in E15.
- **03** · [Riccati equations and oscillations](Modulo_03/README.md), with [paired pages](Modulo_03/pages.md), [76 questions](Modulo_03/topics.md) and meetings 5–6. The original linear equations file remains under Q07.
- **04** · [Linear systems and the phase plane](Modulo_04/README.md), with [paired pages](Modulo_04/pages.md), [81 questions](Modulo_04/topics.md) and meetings 7–8. The original systems lecture remains under Q08.
- **05** · [Laplace transforms](Modulo_05/README.md), with [paired pages](Modulo_05/pages.md), [80 questions](Modulo_05/topics.md) and meetings 9–10. E15 verifies the example pagination under Q09.
- **06** · [Euler’s method, error and stability](Modulo_06/README.md), with [128 paired pages](Modulo_06/pages.md), [56 questions](Modulo_06/topics.md) and meeting 11. The original Lecture 11 pages were recovered in lot 07.
- **07** · [Physics-informed neural networks](Modulo_07/README.md), with [128 page pairs](Modulo_07/pages.md), [56 study questions](Modulo_07/topics.md), meeting 12 and a repeat of all fifteen annual fits.

- **08** · [Forward and inverse problems](E08/README.md), with [128 page pairs](E08/pages.md), [56 study questions](E08/topics.md), meeting 13, [four predictions](Confronti/inverse.md) and [checks between modules](Confronti/README.md).
- **09** · [Quantum computing from first principles](E09/README.md), with [128 page pairs](E09/pages.md), [56 study questions](E09/topics.md), meeting 14, the three measurement protocols and the initial slope in the lake model.
- **10** · [A circuit for the logistic curve](E10/README.md), with [128 page pairs](E10/pages.md), [56 study questions](E10/topics.md), meeting 15, the weekly forecast and the annual census.
- **11** · [Models and notation across modules](E11/README.md), covering the [spring and the tanks](Confronti/balances.md), nine transitions, all 28 steps on the seven paths and the signed differences in Q01.
- **12** · [Laboratory calculations and exports](E12/README.md), covering the ten programs, the Python and R comparison, 62 fresh fits, the four predictions and the signed error tables.
- **13** · [Timetable, exercises and assessment](E13/README.md), covering all 67 pages of the eight guides, 15 worksheets, 12 written questions and the separate variations.
- **14** · [Portal, search, study paths and exports](E14/README.md), covering the two catalogues, 57 printed indexes and the 44 exercises without a separate study topic.

- **15** · [Earlier lectures and historical references](E15/README.md), covering 693 slide and note pairs, 325 topics, the [historical page guide](../archivio/README.md) and the original weekly fits.

- **16** · [Final reading and distribution](E16/README.md), covering the fifteen meetings in order, builds from the source ZIP, the 62 printed documents and the public inventory.

## Reproducing the baseline

The baseline includes the exported figures, support files and source archive. It excludes this review directory. To reproduce it, run `python3 Revisione/inventory.py /path/to/clean/baseline --verify` with PyMuPDF installed and the linked commit extracted in the specified directory. Never replace the baseline with the corrected files.

Use a separate row for each PDF page or paired pages with the same number. Record the question that was checked even when it led to no change. Record the results of reading and testing separately. A list of file names alone establishes the scope of the work.
