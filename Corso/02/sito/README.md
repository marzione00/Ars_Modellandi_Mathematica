# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 54 lecture topics and 16 board questions. Select a teaching unit or filter by topic. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

The codes M2, M3 and M4 preserve the source lecture identifiers in this edition. E2 refers to a problem number in the current exercise booklet. For example, [M4.02](../index.html#lezione/M4.02) opens the Bernoulli substitution in Module 02 and [E2.37](../index.html#lezione/E2.37) opens exercise 37.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the Essex register column. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.
