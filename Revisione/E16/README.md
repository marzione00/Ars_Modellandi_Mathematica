# E16 · Final reading in teaching order

[Course](../../README.md) · [Calendar](https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/#calendar) · [Teaching guide](../../Corso/Guide/Teaching_guide.pdf) · [Coverage](../05_Coverage.md) · [Source comparisons](../E15/README.md) · [Questions and decisions](../questions.md)

## Reading the fifteen meetings

The [calendar test](check_sequence.py) follows the actual links from the calendar to each meeting, worksheet, experiment and back to the plan. It loads both experimental settings, then follows the next meeting link through to the final problems. The route has 56 teaching blocks, 330 references to projected slides, 50 to exercises with solutions and 81 further reading references. These totals count visits. The 2,280 minutes include six lectures, five problem classes and four demonstrations.

| Meeting | Question checked against the work that follows | Calculation or distinction |
| --- | --- | --- |
| [01](../../Corso/Guide/Teaching_guide.pdf#page=2) | The image of the square | The sides $(3,4)$ and $(-4,3)$ have zero dot product and determinant 25. The inverse multiplier is $(3-4i)/25$. |
| [02](../../Corso/Guide/Teaching_guide.pdf#page=3) | Equality at the escape radius | The first iterates for $c=-2$ and $c=2$ have equal modulus. The second iterates are 2 and 6. Only the latter certifies escape. |
| [03](../../Corso/Guide/Teaching_guide.pdf#page=4) | Which year-one count separates the models | The predictions are 317.55 and 285.22 fish. Only the second lies in both of the separate intervals $288\pm5$ and $300\pm16$. |
| [04](../../Corso/Guide/Teaching_guide.pdf#page=5) | Constant solutions lost by division | Taking the reciprocal excludes zero. Separation also excludes one. Starting at a quarter of capacity, reaching three quarters takes $\ln 9$ years. |
| [05](../../Corso/Guide/Teaching_guide.pdf#page=6) | The quota in the lake and on W05 | Dividing 80 by $0.6\times600$ gives $2/9$. The equilibria are 200 and 400 fish. W05 sets $h=3/16$ and gives fractions $1/4$ and $3/4$. The new opening asks for the threshold before the outcome. |
| [06](../../Corso/Guide/Teaching_guide.pdf#page=7) | The velocity hidden by the position samples | At $10\pi$ both displacements vanish. For $\omega=1.8$ the velocity is zero. Resonance gives $5\pi$. |
| [07](../../Corso/Guide/Teaching_guide.pdf#page=8) | Whether transfer can reverse both rates | The annual rates $-12.5$ and $7.5$ become $7.5$ and $-12.5$ under a net transfer of 20 fish per year. Both pairs sum to $-5$. |
| [08](../../Corso/Guide/Teaching_guide.pdf#page=9) | Departure from the stable line | The perturbation is $0.001(2,1)$, a growing mode. Thus $y=-3e^{-2t}+0.001e^{5t}$ first vanishes at $\ln(3000)/7$. For W08 compare $s_0$ with $\gamma/\beta$ before seeking an interior peak. |
| [09](../../Corso/Guide/Teaching_guide.pdf#page=10) | Where the initial data enter | The unforced contribution is $(sx_0+v_0)/(s^2+4)$. W09 keeps unit initial displacement and changes the velocity. The double poles belong to the resonant response. |
| [10](../../Corso/Guide/Teaching_guide.pdf#page=11) | Identifying a transfer rate from a measurement | Equal tanks give $d(t)=d_0 e^{-2kt}$. A known nonzero difference identifies $k$ from a later difference. The flow also needs the volume. On W10 the difference halves in two years. |
| [11](../../Corso/Guide/Teaching_guide.pdf#page=12) | One four-year Euler step and four annual steps | The estimates are 420 and 274.08 fish against 259.62. The sign convention is computed minus exact. In the separate price exercise A2 the half-year multiplier is zero, so all subsequent prices equal 10. |
| [12](../../Corso/Guide/Teaching_guide.pdf#page=13) | What a zero residual at twenty dates establishes | The opening now specifies both the perturbation and capacity. The added count reaches $600(0.02)=12$ at year 0.05, where its derivative vanishes. The required logistic rate increases, making the residual negative. |
| [13](../../Corso/Guide/Teaching_guide.pdf#page=14) | How the observations enter the fit | The opening asks students to identify the counts used. Interpolating log odds from years 1 and 3 gives 421.791367. Fixing the year-zero count gives 421.872341. The withheld count is 432. See the [four predictions](../Confronti/inverse.md). |
| [14](../../Corso/Guide/Teaching_guide.pdf#page=15) | An equal mixture and a coherent plus state | The revised opening specifies the computational basis. After a Hadamard gate the mixture stays fair and the plus state gives zero with certainty. An intervening measurement with the result discarded gives $P(1)=1/2$ in HMH. |
| [15](../../Corso/Guide/Teaching_guide.pdf#page=16) | The deadline and the next census | At year 2.25 the stocks are 455.86 and 444.92. For an error bound of 15 fish the year-one separation of 38.14 exceeds 30. The year-three separation of 18.96 does not. A reading of 305 at year one excludes both predictions. |

## Publication checks

- **Content.** [E01–E10](../05_Coverage.md) cover 1,219 slides, 1,219 notes, 424 exercises with separate solutions and 636 study questions. [E11](../E11/README.md) and [E12](../E12/README.md) compare conventions and numerical records. The comparisons include the spring, tanks, lake errors and readout. [E15](../E15/README.md) adds 693 earlier slide and note pairs and 325 study questions.
- **Language.** The [E00 scan](../E00/README.md) fell from 1,282 flags to 400. A comparison of every row with the eleven decision files finds exactly 393 repetitions and seven usage checks. Each has a reason for retention. Questions remain in worked problems and genuine requests for a prediction. A text scan alone cannot certify the quality of the prose.
- **Print and browser.** [E13](../E13/README.md) and [E14](../E14/README.md) cover the eight handouts, 15 worksheets, 15 experiments and both indexes. The final tests covered 800 text correspondences, 1,118 guide annotations, 45 imported option choices, 473 portal views and 6,278 distinct local targets. Letters written on an earlier paper worksheet still require that printing’s answer key.
- **Sources.** A clean build exposed two links to complex numbers lectures that were missing from the source ZIP. Both PDFs are now present. The offline Module 01 test also lacked a model of keyboard focus. It now checks the destination, scrolling and both exercise links. Both Modules 01 and 09 completed their builds from a fresh extraction. The regular course check tests the archive dependencies and runs the Module 01 test when Node.js is available.
- **Reproduction.** The [distribution check](../Confronti/check_distribution.py) matched the 62 PDFs, 4,355 teaching pages, 18,615 link annotations and 4,355 bookmarks. It compared the text, drawing instructions, page geometry and Poppler images at 96 dpi. A separate PyMuPDF rendering varied with the font subset names in two note files. The Poppler renderings agree throughout. The three fresh build runs reused identical TeX inputs for unaffected modules. The guides and both affected builds were repeated after their respective changes.
- **Release.** [The file list](release.csv) records the relative path, byte count and SHA-256 of every staged public file. The [live comparison](public.py) requests each published file and compares the complete response with the staged copy. Its revision parameter distinguishes requests to the live site. The deployment run identifies the revision being served.

## Limits

The [historical guide](../../archivio/README.md) identifies the six recovered lectures and the exercise collection by inventory measurements. The original Git inventory supplies no file hashes. The 91-page graph lecture remains unavailable. Q11 preserves the pending comparison of inherited page numbers. The old R listing was parsed only. Example 5 requires an external matrix. Some third-party reading sites declined automated requests during E15. The original inverse solver trace and termination status remain unknown, although the eight coefficients and six predictions were reproduced.

## Repeating the checks

Use a fresh destination for the staged site. Run from the repository root with the dependencies in the [build guide](../../Sorgenti/README.md), Playwright and Chromium. The [distribution procedure](../Confronti/README.md) describes the separate clean PDF build. For the live comparison, set `PUBLISHED_SHA` to the full commit hash after the Pages deployment completes.

```sh
python3 -B strumenti/controlla.py --pdf
python3 -B strumenti/prepara_sito.py ../pages
python3 -B Revisione/E16/check_sequence.py ../pages
python3 -B Revisione/E16/check_release.py ../pages
python3 -B Revisione/E16/public.py ../pages "$PUBLISHED_SHA"
```
