# Module 01 study page

Open [the local page](../index.html) after extracting the archive. No server, external font service or JavaScript framework is required. The four PDF links remain available with JavaScript disabled.

The module opens with the quadratic on slides 2–3. Search by topic code, group, title or question. Enter E13 or Exercise 13 for an exact match on the linked exercise number. Worked answers are excluded. Codes #lezione/M1.01 to #lezione/M1.39 preserve the original topic identifiers. Codes M1.40–M1.49 cover the problem class. The core filter includes prerequisites and selected lecture examples. The problem class filter includes the preview of Module 09. That preview is also available under extensions.

Open the worked answer to see the solution. In the problem class, the diagram appears with the answer so that students can draw their own figure first. The previous and next links follow the filtered list when the current topic is part of a selection with more than one result. In PDF viewers that ignore page fragments, use the displayed page numbers.

Edit [topics.json](topics.json) to change a question or its figure. Run `python3 sito/export.py` from the root to rebuild the local data file, matching notes bookmarks and SVG previews from the TikZ artwork. The source of the mark is in Sorgenti/comune. The [test script](test.cjs) uses a small in-memory DOM under Node.js to exercise the routing, lesson filters and orbit calculator.
