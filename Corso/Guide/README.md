# Fifteen meetings

[Calendar](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#calendar) · [Teaching guide](Teaching_guide.pdf) · [Student problems](Problems.pdf) · [Worked solutions and marking criteria](Marking_guide.pdf)

The schedule follows the 38-hour course calendar. Meetings 01–10 alternate lectures with problem classes. Meetings 11–15 are instructor demonstrations. Students can use all ten practice books independently. Page selections are independent of topic tags. The two optional ten-point cases extend the ten-point price exercise. The solutions are public, so use fresh data for a closed assessment.

## Editing the route

- [meetings.js](meetings.js) supplies both the website and the printable guide. Each block contains minutes, the board instruction, slide pages and exercise numbers. Keep the assigned array in JSON syntax.
- [problems.js](problems.js) contains the marks, prompt, answer and scoring criteria for each part. The student PDF omits the last two fields.
- [compare.py](compare.py) reads the module 08 and 10 experiments and saved coefficients. It writes [results.js](results.js). Run `python3 Corso/Guide/compare.py --check` from the repository root to verify the saved results. No optimisation of neural or circuit weights is needed.
- The [course portal](../../sito/teaching.js) uses the current module numbers. The previous edition retains its separate catalogue and fragments.

## Rebuilding the handouts

Run `python3 Corso/Guide/print.py` with ReportLab and PyMuPDF installed. The script reads the bundled IBM Plex and Chakra Petch fonts. Set `AMM_FALLBACK` to the path of DejaVuSans.ttf if the system font is outside its standard Debian location. The guide contains one calendar page followed by one page per meeting. The two assessment handouts contain one page per case.

To rebuild the home plot from [TikZ](lake.tex), change directory to `Corso/Guide` and run the following commands. The SVG contains only vector paths.

```sh
xelatex -no-shell-escape -halt-on-error lake.tex
python3 -c "import fitz, pathlib; f=fitz.open('lake.pdf'); pathlib.Path('lake.svg').write_text(f[0].get_svg_image(text_as_path=True))"
```

## Numerical conventions

The annual lake uses K = 600 and N(0) = 150. The separate weekly example uses K = 100 and N(0) = 20. Stock equals capacity times fraction. Signed errors in the new comparisons use prediction minus reference. Module 06 derives its error recurrence with the opposite sign. Crossing dates use piecewise linear interpolation for Euler and 365 days per year.

The inverse comparison fixes the initial count for the two analytic fits. The network penalises initial, observation and equation errors. Held-out RMSE uses each excluded observation once. The log fit here fixes the intercept, whereas slide 26 in module 08 interpolates two log odds. The circuit comparison reports all starts in order of training loss. The 400 checks cover the training interval. Year six is outside it.
