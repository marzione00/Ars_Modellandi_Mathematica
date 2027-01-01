# Rebuilding the teaching edition

The PDFs are ready to use. To edit or rebuild them, use a full TeX Live installation with XeLaTeX, Beamer, TikZ, fontspec, unicode-math, Latin Modern Math, adjustbox and ragged2e. Python 3 and PyMuPDF are needed for the post-processing step. Node.js is optional for the study page tests.

Run the following command at the root of the extracted course repository.

```bash
bash Corso/01/build.sh 01
```

The script compiles in a temporary directory, copies the four PDFs into Slide/Modulo_01, mirrors the slide bookmarks in the notes, exports the new vector previews, runs the lab and validates both pairs of documents. It replaces the output files in this module.

| File | Edit here |
| --- | --- |
| [Modulo_01_en.tex](Modulo_01_en.tex) | Lecture, teaching notes, problem class and four linked indexes |
| [comune/grafici.tex](comune/grafici.tex) | Original lecture figures |
| [comune/complex_practice.tex](comune/complex_practice.tex) | Additional diagrams in the problem class and solution manual |
| [comune/problems.tex](comune/problems.tex) | Each problem, method, pitfall, check, slide and teaching role |
| [comune/book.tex](comune/book.tex) | Shared A4 template and formula sheet |
| [AMM_01_Practice.tex](AMM_01_Practice.tex) and [AMM_01_Solutions.tex](AMM_01_Solutions.tex) | Student and teacher switches |
| [comune/marchio.tex](comune/marchio.tex) | Logo source. Compile in the comune directory to regenerate marchio.pdf |
| [../sito/topics.json](../sito/topics.json) | Website questions, answers, topic identifiers and page mapping |

Lecture layout uses Chakra Petch for headings, IBM Plex Sans for prose, IBM Plex Mono for labels and Latin Modern Math for mathematics. Exercise sheets use dark ink on white for printing. Relative paths assume that XeLaTeX starts in Sorgenti.

The build uses the root portal to validate cross-module links. After editing topics, regenerate the shared index and source archive from the repository root with `python3 strumenti/course_index.py` and `python3 strumenti/pacchetto.py`.

To repeat only the document checks, run `python3 Slide/Modulo_01/verify.py` from the package root. The test verifies page counts, outlines, on-page text, image types, navigation destinations and the exercise pair. It does not evaluate mathematical proofs.

## Editions and page numbers

| Edition | Pagination and use |
| --- | --- |
| M. De Corato, *Differential Equations*, complete course | Lecture 01, *Complex Numbers*, occupies PDF pages 2–102. Its printed page 1 is PDF page 2. The references in the notes use the printed numbers. Lecture 02, PDF pages 103–165, contains 18 worked exercises with its own numbering. |
| Earlier English AMM edition | 85 pages. Each corresponding teaching note links directly to the earlier slide. The problem class starts on page 86 in the present edition. |
| *Complex numbers, Trigonometry and Fractals* | The [81-page lecture of 9 February 2026](https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/blob/main/archivio/README.md#numbers) supplies the references in notes 1–85. E15 checked them against a recovered copy. The earlier inventory records file size, pages and text length but no file hash. |
| Current problem books | Exercises 1–60 retain their booklet numbers. Exercises 61–64 are extensions. Both books place exercise n on page 3 + floor((n − 1)/2). |

The printed references to Lecture 01 cover arithmetic and the plane (7–24), the unit circle, angles and exponentials (26–49), powers and roots (51–59), iteration (81–91) and oscillations (95–98). For the proof of convergence in slide 62 use the independent interval calculation in [the laboratory](../Laboratorio/README.md).
