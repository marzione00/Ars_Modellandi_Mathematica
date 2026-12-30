# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 64 lecture topics and 16 board questions. Select a teaching unit or filter by topic. Enter `Exercise 1` to match that number exactly. Search omits the answers. In the problem class, open the answer to see the accompanying diagram. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

Codes M6.01–M6.48 identify the corresponding topics of the earlier Laplace lecture. M6.49–M6.64 extend it. The revised module opens with [M6.49](../index.html#lezione/M6.49) and returns to [M6.01](../index.html#lezione/M6.01) when the class compares the release schedules. E5 identifies a problem in this edition. See [E5.39](../index.html#lezione/E5.39) for the effect of mortality while a batch waits.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.
