# Offline study page

Open [index.html](../index.html) in the course tree. If starting with the source archive, [build the module](../Sorgenti/README.md) first. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 60 lecture topics and 16 board questions. Select a teaching unit or filter by topic. The search uses questions, titles, sections, codes and roles. Type `Exercise 1` or `E1` to select just that exercise. In the problem class, open the answer to reveal its diagram. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

The codes M3 and M4 preserve the source lecture identifiers in this edition. E3 refers to a problem number in the current exercise booklet. For example, [M4.15](../index.html#lezione/M4.15) opens the Riccati substitution and [E3.36](../index.html#lezione/E3.36) opens a problem on resonance.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.

The stock controls vary starting population and time. The five-year survey keeps the starting stock at 250. The oscillator presets specify both frequency and observation time. For the seedling balance a zero exit rate gives a limiting count and no finite peak. Only the displayed numbers are rounded.
