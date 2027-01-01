# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 40 lecture topics and 16 board questions. Select a teaching unit or filter by topic. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

C10 identifies a lecture topic and E10 a worked problem. Enter “Exercise 2” to find just the entries for that exercise. A search uses the question and its labels. Open the worked answer to see the diagram for a board problem. [Predict week four](../index.html#weekly) and [test the middle phase](../index.html#interference). For the annual model, change the growth law or the circuit start under [Shift one angle](../index.html#gates). The four-curve table, the forecast and the [sampling comparison](../index.html#fittedSampling) use the same choice. To see the effect of taking four times as many shots, set the seasonal law, circuit start 37, year 0.935 and 90,000 shots. The stock standard deviation halves, while the error in the fitted probability stays fixed.

The browser evaluates the coefficients in [runs.csv](../Laboratorio/runs.csv). The export embeds them in [study.js](study.js) for offline use. The [laboratory guide](../Laboratorio/README.md) explains how to rerun the fits. The browser test checks representative rows from both growth laws against [comparison.csv](../Laboratorio/comparison.csv).

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.
