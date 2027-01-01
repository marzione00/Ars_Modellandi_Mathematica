# Locating a page in the right edition

[Checks between modules](README.md) · [Earlier English edition](../../Slide/README.md) · [Teaching edition](../../README.md)

An example on p. 3 of the separate Lecture 02 is on physical p. 105 of the collected lectures. The combined volume starts that lecture on p. 103, so add 102 to the local page. This rule only works within that particular collection. Look up an English module by edition, module and topic before using its slide number.

## Original teaching files

The [inventory comparison](inventory.csv) identifies six PDFs and one TeX file by relative path. The earlier course inventory dated 27 December 2026 records revision `95229f0fe9baa113973dedf54c30c4118c67eb3b`. Its line numbers, file sizes and lengths let another reader compare the local copies with the recorded measurements.

- All seven paths and byte counts match. The six PDFs contain 422 physical pages. Each page count and each text count matches the corresponding entry. For the latter, strip leading and trailing whitespace on each page, count the remaining Unicode characters and sum without separators.
- The TeX file contains 1,705 lines and the numbered headings run from Exercise 1 to Exercise 60. The zero in the PDF character column means that this measurement does not apply.
- The last column records SHA-256 values **calculated during E15**. They let a future reader test whether another copy is identical to the one examined here. The earlier inventory contains no hashes. Agreement on the other measurements supports identification but cannot establish byte equality with the historical Git revision.

### How closely do the six folders match?

The six folders contain all 528 paths recorded for them. The file sizes agree directly in 410 cases, including all 198 PDFs. In the other 118 cases they agree after converting Windows line endings to single line feeds in memory. The 198 PDFs have the recorded page and character counts, covering 1,631 pages in all. All 62 raster images decode at their recorded dimensions. The 17 TeX files and five Python scripts have the recorded numbers of lines when read as Unicode.

These are checks of file properties. They do not authenticate the entire earlier repository. In particular, the six folders do not include the separate graph theory lecture.

## Separate lectures and collected volume

The first page of the volume contains a new index. The [comparison](check_compilation.py) checks all 15 destinations and the following 501 pages against the individual PDF files.

| Lecture | Volume pages | Lecture | Volume pages | Lecture | Volume pages |
| --- | ---: | --- | ---: | --- | ---: |
| 01 | 2–102 | 06 | 252–283 | 11 | 391–410 |
| 02 | 103–165 | 07 | 284–306 | 12 | 411–433 |
| 03 | 166–192 | 08 | 307–338 | 13 | 434–455 |
| 04 | 193–228 | 09 | 339–359 | 14 | 456–477 |
| 05 | 229–251 | 10 | 360–390 | 15 | 478–502 |

Every paired page has the same dimensions, extracted text and rendered pixels at 96 dpi. The volume uses explicit page targets where the individual PDFs used named destinations. All 297 internal links reach the same local pages after applying the offsets. All 545 external addresses in the lectures agree. The check compares link rectangles to within 0.001 PDF point and does not request the external sites.

## Repeat with local copies

Use Python 3.10 or later and PyMuPDF 1.26.6 for the recorded text counts. From the repository root, supply the original paths to the [archive check](check_source_archive.py) and the [volume check](check_compilation.py). Neither command writes, extracts or executes the source material.

```sh
python3 -B Revisione/Confronti/check_source_archive.py "$ORIGINAL_ARCHIVE"
python3 -B Revisione/Confronti/check_compilation.py "$LECTURES_ARCHIVE" "$COLLECTED_PDF"
```

For the broader comparison, install Pillow and add `--report "$INVENTORY_MARKDOWN"` to the first command. This requires a local copy of the earlier report. The repository contains only the measurements needed to identify the seven selected sources.

## Two orbits and two different stopping rules

The original complex numbers lecture introduces $c_1=-0.2+0.6i$ and $c_2=0.3+0.6i$ on p. 64. Follow the [earlier English slides 61–63](../../Slide/Modulo_01/Modulo_01_en.pdf#page=61) from $z_0=0$ under $f(z)=z^2+c$. Fourteen iterates inside the circle of radius 2 decide neither case.

- For $c_1$, take the disc of radius $0.04$ about $q=-0.2746+0.3873i$. At step 38 the orbit is inside this disc. Since $|f(q)-q|<0.00001$ and $2|q|<0.95$, the next distance from $q$ is less than $0.00001+0.95(0.04)+0.04^2=0.03961$. The same bound applies at every later step.
- For $c_2$, step 15 has modulus greater than 3. Once $|z|>2$, the inequality $|f(z)|\ge |z|^2-|c_2|$ gives growth by a factor greater than $3/2$ at every subsequent step.

The [calculation](check_historical_examples.py) rounds each coordinate down on a grid of spacing $10^{-40}$. While both points have modulus below 2, the identity $z^2-w^2=(z-w)(z+w)$ bounds the next error by four times the previous error plus two grid units. The program carries this bound through each comparison.

## A stationary solution hidden by separation

Exercise 36 in the original separable equations file starts at $y(0)=0.9$. Call the withdrawal there $q$. On [earlier English slides 61–64](../../Slide/Modulo_02/Modulo_02_en.pdf#page=61), the stock is $P=10y$, so the classroom withdrawal is $h=10q$. At the initial stock of 9, the rate of change is $0.9-h$. **At $h=0.9$ the stock stays at 9.** Dividing by the growth rate without first testing equilibrium would lose this case.

For $0<q<1/4$ let $d=\sqrt{1-4q}$ and $y_\pm=(1\pm d)/2$. Set $r=(y_+-0.9)/(0.9-y_-)$. Then

$$
y(t)=\frac{y_+ + y_-r e^{-dt}}{1+r e^{-dt}}.
$$

At $q=0.09$ the ratio is zero and the expression is constant. Slide 62 uses $h=1.6$, so $q=0.16$. The stock falls from 9 at an initial rate of 0.7 stock units per unit time and tends to 8. The cases $h=2.5$ and $h=3$ extend the exercise beyond its original interval.

## A sign that changes a trajectory

In the systems lecture (`LinSys.pdf`, pp. 11–13), write the solution as the sum of a particular solution and three modes. For the mode with exponent 3, the [earlier English slide 27](../../Slide/Modulo_05/Modulo_05_en.pdf#page=27) and [teaching slide 27](../../Corso/04/Slide/Modulo_04/Modulo_04_en.pdf#page=27) use $(2,0,-1)^T$. The historical formula on pp. 12–13 gives a positive third component instead.

Use the second row of the matrix, $(-1,3,-2)$. Its product with $(2,0,1)^T$ is $-4$, although three times the second component is zero. In the full forced solution, the residual $x'-Ax-f$ is therefore $(0,4b e^{3t},0)^T$ when the coefficient of this mode is $b$. Setting $b=0$ would hide the error. Changing the sign of that single entry makes the residual vanish for every choice of coefficients. The particular solution $(3t,5,2t)^T$ already satisfies the equation.

## Checking the Laplace examples in both directions

The printed page number matches the physical position on all 422 pages in the six PDFs. The Laplace file prints a total of 57 on every page, including its last page, labelled 56 / 57. The file actually ends there. The discrepancy does not shift any of the example numbers.

The thirteen examples occupy pp. 27–43 of `lapalce_mod.pdf`. Example 3 has two dependent variables, so there are fourteen equations. [The transform check](check_historical_examples.py) substitutes the candidate partial fractions in each transformed equation and recovers the initial values from the large-$s$ limits. [The time-domain check](../Modulo_05/check_math.py) differentiates the proposed solutions.

For Example 1 the initial terms in the transformed equation give $(s^2-s-6)X=2s-3$. The expansion starts with $2/s-1/s^2$, which recovers both $x(0)=2$ and $x'(0)=-1$. For Examples 8 and 13 the same calculation with angular frequency $\omega$ gives $s/(s^2+\omega^2)^2$. Differentiating the transform of $\sin(\omega t)$ with respect to $s$ gives the inverse $t\sin(\omega t)/(2\omega)$. Doubling the frequency halves the coefficient of the growing oscillation.

Run `python3 -B Revisione/Confronti/check_historical_examples.py` and `python3 -B Revisione/Modulo_05/check_math.py` with SymPy. The first command also checks the three-state residuals above.

## From the earlier English study guide to the printed page

The [earlier index check](check_earlier_indexes.py) matches the titles of 693 lecture pages to their notes and checks all 325 study guide entries against the catalogue and worked questions. On the 24 topic indexes, each row has three clickable labels. For 323 rows all 969 labels lead to the indicated page and the opening page of each topic links back. Modules 01 and 02 give the first problem its own link on the contents page. Their printed row numbers restart at each part.

Run `python3 -B Revisione/Confronti/check_earlier_indexes.py` with PyMuPDF. An optional directory argument checks a Pages distribution against the study guides at the same revision.
