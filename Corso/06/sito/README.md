# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 40 lecture topics and 16 board questions. Select a teaching unit or filter by topic. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

N6 refers to the numerical methods lecture. The [exponential example](../index.html#lezione/M2.13) retains M2.13 from the earlier AMM course. E6 identifies a board exercise. Open the [interactive trajectory comparison](../index.html#clocks) for the four time steps or [the final experiment](../index.html#trial) to compare the five census dates, twenty midpoints and four hundred test dates.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.

Search for `Exercise 1` to retrieve that exercise exactly. The sixteen board questions reveal their diagrams with the worked answers. Under [Logistic growth](../index.html#boundary), select an initial fraction and compare the two-step return for the linear and logistic laws. Keep track of the time unit in each row. The first experiment splits the second signed error into inherited error and a fresh defect. Both the signed and absolute errors in the next table use the same reporting date.
