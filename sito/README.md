# Course website

[Course guide](../README.md) · [Home page](../index.html) · [Course checks](../strumenti/controlla.py)

Extract the repository and open `index.html`. The lectures, fonts, figures and search work offline. The historical sources open in a browser with an internet connection. Bookmarks use the browser’s local storage when available.

## Routes

| Fragment | Page |
| --- | --- |
| `#corso` | Course home |
| `#moduli` | Module directory |
| `#modulo/1` | Complex numbers |
| `#modulo/2` | Ordinary differential equations |
| `#modulo/3` | Linear differential equations |
| `#modulo/4` | Bernoulli, Riccati and homogeneous equations |
| `#modulo/5` | Linear systems and population dynamics |
| `#lezione/M5.48` | Testing the prediction for the connected lakes |
| `#lezione/M4.41` | Comparing two fishing rules |
| `#lezione/M3.47` | Comparing two population models for Essex |
| `#lezione/M2.32` | Reconstructing the Essex population curve |
| `#esercizi` | Laboratory and CSV data |
| `#libri` | Bibliography and historical readings |
| `#sorgenti` | Sources and compilation instructions |

Use **/** or **Ctrl + K** to search. **60** returns a result from each module. **2:60** isolates the second module. **3:101** opens the errors for the Essex comparison. **4:71** opens the two fishing rules. **5:97** opens the connected lakes after migration begins. Select a page title to open its PDF, or choose **Study** to see a question and its solution.

## Editing the course

- [catalogo.js](catalogo.js) contains the module paths, slide titles, parts, page ranges, diagrams and readings. Keep the assigned object in JSON syntax. Slide numbers start at 1.
- [verifiche.js](verifiche.js) pairs a question with a worked answer for each lesson ID. Preserve existing IDs so that saved bookmarks keep working.
- [corso.js](corso.js) handles navigation, search and bookmarks. [stile.css](stile.css) uses the bundled [fonts](../Sorgenti/comune/fonts/).
- [figure](figure/) contains SVG excerpts from the TikZ drawings in the slides. Update the linked page numbers when moving a diagram.

Run `python3 strumenti/pacchetto.py` after changing any distributed source files. Run `python3 strumenti/controlla.py` to validate the catalogue, local files and numerical exercises. Add `--pdf` to include slide and note checks with PyMuPDF.

A static host can serve the repository root directly. GitHub’s file viewer displays the source of the HTML file.
