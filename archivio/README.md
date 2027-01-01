# Course history and page guide

[Teaching edition](../README.md) · [Earlier English edition](../Slide/README.md) · [Evidence for each edition](../Revisione/Confronti/editions.md) · [Review of the earlier lectures](../Revisione/E15/README.md)

A page number belongs to one edition. For example, the first transformed initial value problem on p. 27 of the original Laplace lecture appears on p. 35 of the earlier English Module 06 and p. 43 of the present Module 05. The links below open the earlier English files unless the text specifies another edition.

The original references identify Marzio De Corato’s `Advanced_calculus_and_stochastic_processes` at revision `95229f0fe9baa113973dedf54c30c4118c67eb3b`. The historical URLs were inaccessible during the review. Six lectures and the separable equations collection match the recorded paths, sizes and counts in the [inventory](../Revisione/Confronti/inventory.csv). The inventory contains no original file hashes. The comparison therefore identifies the copies used here without establishing byte identity with that Git revision. All page numbers below count physical PDF pages unless marked as printed numbers.

## Numbers

`Numeri_complessi/fractal_slides_python_figures_v4_complex_functions/Presentation_extended_fixed_v10.pdf` · 9 February 2026 · 81 pages

The lecture covers complex arithmetic on pp. 2–17, trigonometry and Euler’s formula on pp. 18–34, roots on pp. 35–41, maps on pp. 42–50 and iteration on pp. 51–74. Pages 75–81 include Newton’s method and scaling. For a comparison of orbits, track the first iterate outside the escape radius. A point still inside the disc at the end of a finite run may yet escape.

The [earlier English edition](../Slide/Modulo_01/README.md) has 85 pages. The [current notes](../Corso/01/Slide/Modulo_01/Modulo_01_notes_en.pdf) preserve the references on pp. 1–85. The present lecture continues to p. 106. Lecture 01 of the collected volume has 101 printed pages and starts on physical p. 2.

## Rates

`Introduzione_eq_differenziali/ODE_presentation_final/Presentation.pdf` · 55 pages

Read pp. 8–12 for the history, pp. 13–22 for direction fields, pp. 23–35 for separation and pp. 36–43 for cooling. The population models on pp. 44–55 lead to the quota exercise in the [earlier English lecture](../Slide/Modulo_02/README.md).

## Withdrawal

`Introduzione_eq_differenziali/separable_odes_set_v2_out/SeparableODEs_60_Exercises.tex` · 60 exercises

Exercise 36 starts with $y'=y(1-y)-h$, $0<h<1/4$ and $y(0)=0.9$. Setting $P=10y$ gives $P'=P(1-P/10)-10h$ and $P(0)=9$. The critical withdrawal is now 2.5. For a withdrawal of 1.6 the equilibria are 2 and 8. The sign of the derivative between them gives the direction of motion. See [pp. 61–64](../Slide/Modulo_02/Modulo_02_en.pdf#page=61).

## Linear

`Equazioni_differenziali_lineari/Rev2/Presentation_updated_v9.pdf` · 19 February 2026 · 97 pages

Pages 17–27 cover first-order methods. For second-order equations compare free motion on pp. 39–52 with the forcing terms on pp. 53–78. The fields on pp. 61 and 69 show the homogeneous equations. For a time-dependent forcing term the field also depends on the observation time.

Among the applications on pp. 80–97, the balance on p. 91 gives $B'=(r-\varphi)B-s_0$. Setting the derivative to zero gives $B_*=s_0/(r-\varphi)$ for $r\ne\varphi$. With $r=0.03$, $\varphi=0.05$ and $s_0=0.02$, the equilibrium is $-1$. The positive value printed there gives a derivative of $-0.04$. See the [English calculation](../Slide/Modulo_03/Modulo_03_en.pdf#page=91).

## Substitutions

`Bernoulli_e_riccati/BernoulliandRiccatiV2/BernoulliandRiccati.pdf` · 1 March 2026 · 65 pages

Compare the Bernoulli problems on pp. 5–25, Riccati equations on pp. 27–46 and homogeneous first-order equations on pp. 48–65. Two substitutions deserve particular care.

- In B5 on pp. 23–24, differentiate $w=D^{1-\gamma}$ before collecting terms. The transformed equation is $w'+(\gamma-1)rw=(\gamma-1)a$.
- In R3 on pp. 34–35, $y'=2y/x+y^2+2/x^2$ admits $y_p=-1/x$. Substituting $y=y_p+1/u$ gives $u'=-1$. The printed expression $x+Cx^2$ fails this test. The solution through $(1,0)$ is $-1/x+1/(2-x)$ on $(0,2)$. See [pp. 34–36](../Slide/Modulo_04/Modulo_04_en.pdf#page=34).

## Systems

`Sistemi_Di_Equazioni/LinSys.pdf` · 3 March 2025 · 68 pages

On pp. 11–13 the middle row of the matrix sends the printed vector $(2,0,1)^T$ to a component of $-4$. For eigenvalue 3 use $(2,0,-1)^T$. The product is $(6,0,-3)^T$. See the [worked example](../Slide/Modulo_05/Modulo_05_en.pdf#page=27).

The open tanks on pp. 26–46 contain 20, 40 and 50 gallons with a flow of 10 gallons per minute and initial salt amounts $(15,0,0)$. The closed example uses 50, 25 and 50 gallons. Recalculate each transfer rate from its upstream volume before comparing the two matrices.

## Transforms

`LaplaceTransform/lapalce_mod.pdf` · 15 March 2026 · 56 physical pages

The printed denominator is 57. Use the physical page number for the ten partial-fraction examples on pp. 6–15, thirteen worked problems on pp. 27–43, five further problems on pp. 44–48 and applications on pp. 52–56. The [example table](../Corso/05/Sorgenti/README.md) follows all thirteen problems through [earlier Module 06](../Slide/Modulo_06/README.md), current Module 05, the problem book and its solutions. In the teaching edition Module 06 introduces Euler’s method.

## Chains

`PageRankMarkov/Markovpresentation.pdf` · 2 December 2025 · reported length 91 pages

The original *Graph theory and stochastic process* was unavailable. The [page concordance](../Slide/Modulo_07/Modulo_07_en.pdf#page=135) preserves the inherited numbering. The [English lecture](../Slide/Modulo_07/README.md), [Python examples](../Laboratorio/markov.py) and [R calculations](../Laboratorio/markov.R) can be checked directly. The [original R script](../Laboratorio/R/CodeGraphFIN.R) has its own [MIT licence](../Laboratorio/R/LICENSE). Reproducing a calculation cannot establish its original slide number.
