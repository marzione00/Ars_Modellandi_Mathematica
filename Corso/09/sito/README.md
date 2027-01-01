# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 40 lecture topics and 16 board questions. Select a teaching unit or filter by topic. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Search for `Exercise 3` to select its lecture topic and board problem. Search covers titles, references and prompts. Board diagrams appear with the worked answer. Use the printed page number if a local PDF viewer ignores the page fragment.

Q9 identifies a lecture topic and E9 a worked problem. Follow the [three measurement protocols](../index.html#protocol), [build a circuit](../index.html#gates), then [vary the phase between two Hadamards](../index.html#phase).

In [experiment 6](../index.html#three-settings), each slider gives a count in a separate sample of 100. The estimated contrasts need not have unit length, even for a pure source. Changing a count leaves the exact source above it unchanged.

The browser evaluates ideal probabilities and generates repeatable simulated counts from a seed. All operations run locally. [The Python checks](../Laboratorio/README.md) give an independent way to reproduce the results. Both versions use degrees for the phase table and radians for the lake model.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.
