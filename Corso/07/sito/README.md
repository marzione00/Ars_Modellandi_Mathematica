# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 40 lecture topics and 16 board questions. Select a teaching unit or filter by topic. The diagram of a board problem appears when you open the worked answer. Search for `Exercise 3` to select only the cards linked to that problem. The filter leaves the hidden answers out. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

In the [hidden error experiment](../index.html#alias), compare the two rate differences at years 0.025 and 0.05. The residual subtracts the change in the required rate from the added slope.

N7 identifies a lecture topic. E7 identifies a worked exercise. Begin with the [hand calculation](../index.html#network), change one weight, inspect the [three loss terms](../index.html#observations), then [train a bias](../index.html#descent) and [compare the five starts](../index.html#fits).

The stored coefficients are embedded in [study.js](study.js) to allow local viewing without a server. The values come from [runs.csv](../Laboratorio/runs.csv). The browser evaluates the network at new dates and carries out the one-bias iterations. The full nonlinear least-squares fit runs in Python. If the archive changes, update the `runs` constant and the numerical tests to match.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.
