# Course website

[Course guide](../README.md) · [Study online](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/) · [Home page source](../index.html) · [Course checks](../strumenti/controlla.py)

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
| `#modulo/6` | Laplace transforms and differential equations |
| `#modulo/3/1` | Part II of Module 03, with chapter numbers starting at zero |
| `#lezione/M6.44` | Comparing two fish release schedules at different census dates |
| `#lezione/M6.46` | Computing expected adult-years |
| `#lezione/M5.48` | Testing the prediction for the connected lakes |
| `#lezione/M4.41` | Comparing two fishing rules |
| `#lezione/M3.47` | Comparing two population models for Essex |
| `#lezione/M2.32` | Reconstructing the Essex population curve |
| `#esercizi` | Laboratory and CSV data |
| `#libri` | Bibliography and historical readings |
| `#sorgenti` | Sources and compilation instructions |

Use **/** or **Ctrl + K** to search. **60** returns a result from each module. **2:60** isolates the second module. **3:101** opens the errors for the Essex comparison. **4:71** opens the two fishing rules. **5:97** opens the connected lakes after migration begins. **6:91** opens the crossing calculation. Select a page title to open its PDF, or choose **Study** to see a question and its solution.

## Interactive figures

The horizontal slider sets the angle or the time. The two markers give the values of the functions at that point. The axes and curves come from [TikZ](grafica/esperimenti.tex). The browser evaluates the same functions locally.

| Lesson | Investigation | Question |
| --- | --- | --- |
| [M1.08](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M1.08) | The unit circle | Set the angle to 90° and then to 180°. Which coordinate vanishes at each angle? Compare the signs after another quarter turn. |
| [M2.01](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M2.01) | Two cooling laws | Compare the predictions at two, three and four minutes. Why do the first two readings leave the time to reach 35 °C undetermined? |
| [M3.20](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M3.20) | Juveniles and adults | Find the time at which the two groups are the same size. Then find the peak of the adult population. Use the inflow and loss rates on slide 42 to explain why these times differ. |
| [M4.41](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M4.41) | Two fishing rules | Both rules start with a catch rate of 80 fish per year. Compare the stocks after five and ten years. Can both reach 350 fish? |
| [M5.03](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M5.03) | Two connected reserves | Move the slider until the counts are nearly equal. Calculate the two annual flows at that point. Repeat the calculation near the end of the interval. |
| [M6.44](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#lezione/M6.44) | Two census dates | Choose years three and four. Why does the advantage change hands? Find the crossing and compare both counts at that date. |

## Editing the course

- [catalogo.js](catalogo.js) contains the module paths, slide titles, parts, page ranges, diagrams and readings. Keep the assigned object in JSON syntax. Slide numbers start at 1.
- [verifiche.js](verifiche.js) pairs a question with a worked answer for each lesson ID. Preserve existing IDs so that saved bookmarks keep working.
- [corso.js](corso.js) handles navigation, search and bookmarks. [stile.css](stile.css) uses the bundled [fonts](../Sorgenti/comune/fonts/).
- [figure](figure/) contains SVG diagrams from the slides and the six interactive plots. Update the linked page numbers when moving a diagram.

Run `python3 strumenti/pacchetto.py` after changing any distributed source files. Run `python3 strumenti/controlla.py` to validate the catalogue, local files and numerical exercises. Add `--pdf` to include slide and note checks with PyMuPDF.

## Publication

The [GitHub Actions workflow](../.github/workflows/pubblica.yml) checks the files on `main` and runs [prepara_sito.py](../strumenti/prepara_sito.py). GitHub Pages serves the resulting directory. The [maintenance guide](../strumenti/README.md) explains how to reproduce the build and update the banner, preview and plots.
