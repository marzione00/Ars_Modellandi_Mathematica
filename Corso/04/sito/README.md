# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 65 lecture topics and 16 board questions. Select a teaching unit or filter by topic. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

Codes M5.01 to M5.48 refer to the earlier systems lecture. M5.49 to M5.65 extend that sequence. Use [M5.49](../index.html#lezione/M5.49) for the opening tank experiment and [M5.61](../index.html#lezione/M5.61) for the period averages. Codes beginning with E4 refer to this exercise booklet. For example, [E4.37](../index.html#lezione/E4.37) asks when a maximum occurs.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.

Search checks questions and titles without revealing answer text. Enter `E1` or `Exercise 1` to find the exact number. On the sixteen E4 pages the diagram opens with the answer. Use the three flow settings to reproduce slide 88. The four-minute test recovers a flow from a measured half-life. In the lakes experiment the two forecasts use the same observation time, truncated at the first depletion in the full model.
