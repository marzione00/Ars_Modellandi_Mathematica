# Offline study page

Open [index.html](../index.html) after extracting the archive. Keep the four folders beside that file. No web server or remote font is required. The optional reading links in the footer open external sites.

There are 40 lecture topics and 16 board questions. Search the title, question, topic code or exercise number. For example, enter `Exercise 3` for the lecture and board entries. On a board question the worked answer and diagram appear together when you open the answer. The previous and next links follow a filtered list when the current topic belongs to a selection with at least two entries. Use the printed page number if a local PDF viewer ignores the page fragment.

I8 identifies a lecture topic. E8 identifies a worked exercise. Begin with the [weekly population](../index.html#weeks), compare the [annual estimates](../index.html#line), then [withhold a count](../index.html#joint) and [check the prediction](../index.html#audit).

The [JavaScript](study.js) includes copies of the [stored fits](../Laboratorio/runs.csv) and [Essex records](../Laboratorio/essex.csv). The controls for the three counts change the arithmetic in experiment 2 only. Move the middle count to see the two interpolation errors change while both predictions stay fixed. Experiments 4 and 5 evaluate saved fits at dates of your choice. To estimate new network parameters, use [Python](../Laboratorio/README.md). If you change the data files, update the embedded copies and browser tests too.

Edit [topics.json](topics.json) and run `python3 sito/export.py` from the package root to regenerate the local script and SVG files. The export reads the compiled lecture and the AMM mark. The graphic viewport ends above the teaching prompt at the bottom of each slide. The optional browser test uses Python Playwright with Chromium. Run `python3 sito/check_site.py` after installing the browser. The environment variable `CHROMIUM` may point to a local Chromium executable.
