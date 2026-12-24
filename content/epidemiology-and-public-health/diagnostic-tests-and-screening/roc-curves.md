---
id: epidemiology-and-public-health/diagnostic-tests-and-screening/roc-curves
title: "ROC curves"
summary: "Receiver operating characteristic curves, which show the trade-off between sensitivity and specificity across cut-off values."
prerequisites: [epidemiology-and-public-health/diagnostic-tests-and-screening/sensitivity-and-specificity]
tags: [epidemiology, public-health, diagnostic-tests, roc-curve, auc, cut-off, youden-index]
aliases: [curva ROC, curve ROC, area sotto la curva ROC]
references:
  - title: "Receiver operating characteristic"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Receiver_operating_characteristic"
    license: "CC-BY-SA-4.0"
    note: "Axes, diagonal, radar origin from 1941, AUC as probability of correct ranking, link with Mann-Whitney U, Youden's J, partial AUC, criticisms of the AUC."
  - title: "Comparison of Semiparametric, Parametric, and Nonparametric ROC Analysis for Continuous Diagnostic Tests Using a Simulation Study and Acute Coronary Syndrome Data"
    author: "E. Colak, F. Mutlu, C. Bal, S. Oner, K. Ozdamar, B. Gok, Y. Cavusoglu"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3395260/"
    license: "CC-BY-3.0"
    note: "Comput Math Methods Med 2012, Section 2: definition of the curve, binormal model (equations 3 to 6), empirical curve and pairwise AUC estimate with ties (equations 8 to 10)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Many tests return a number, not a verdict, and someone has to decide above which value the result counts as positive. A low cut-off catches nearly everyone with the condition but raises many false alarms; a high one does the opposite. Quoting [sensitivity and specificity](sensitivity-and-specificity.md) at a single cut-off therefore describes the test *and* somebody's choice, mixed together. A **receiver operating characteristic (ROC) curve** separates them by showing the result of every possible choice at once. The picture to keep in mind is a menu: the curve lists all the pairs of sensitivity and specificity the test can offer, and choosing a cut-off means picking one item. A better test is one with a better menu.

The odd name comes from radar. During the Second World War, engineers studied how well the operators of radar receivers told real aircraft from noise. The method later passed into psychology and medicine.

## Definition

Let the marker $X$ be a continuous quantity that tends to be higher in people with the condition. The test is positive when $X > c$, where $c$ is the cut-off. Each value of $c$ gives a true positive rate and a false positive rate:

$$
\text{Se}(c) = P(X > c \mid D^+), \qquad \text{FPR}(c) = 1 - \text{Sp}(c) = P(X > c \mid D^-) .
$$

The ROC curve is the set of points $(\text{FPR}(c), \text{Se}(c))$ as $c$ runs over all values, with the false positive rate on the horizontal axis and sensitivity on the vertical. Both axes are proportions from 0 to 1.

**End points.** With $c$ above every possible value nobody is positive, giving $(0, 0)$. With $c$ below every value everybody is, giving $(1, 1)$. Lowering the cut-off can only add positives in both groups, so between these corners the curve never goes down.

**Landmarks.** The top left corner $(0, 1)$ is a perfect test. The diagonal $\text{Se} = \text{FPR}$ is a useless one, whose positives are equally frequent in people with and without the condition. A curve below the diagonal belongs to a marker that points the wrong way; calling *low* values positive turns it over.

Only the order of the values matters. Measuring the marker in other units, or taking its logarithm, moves the cut-offs but leaves the curve unchanged.

![Left: ROC curves for a normally distributed marker; with means two standard deviations apart the curve (solid) passes through the cut-offs 1.5, 1.0 and 0.5 at false positive rates 0.07, 0.16 and 0.31 and has area 0.92; with means one standard deviation apart (dashed) the area is 0.76; the diagonal (dotted) has area 0.50. Right: the empirical curve from ten invented results is a staircase with one sloping step where two results tie; the shaded area under it is 0.78, equal to 19.5 of the 25 pairs.](../../../figures/epidemiology-and-public-health/diagnostic-tests-and-screening/roc-curve-and-staircase.svg)

## The area under the curve

The **area under the curve** (AUC) sums up the menu in one number: 0.5 for a useless marker, 1 for a perfect one. It has a direct meaning. Let $f_1, f_0$ be the probability densities of the marker in people with and without the condition. The area is the integral of sensitivity over the false positive rate,

$$
\text{AUC} = \int_0^1 \text{Se}\;\dd(\text{FPR}) .
$$

Change the variable to the cut-off. Since $\text{FPR}(c) = \int_c^\infty f_0(x)\,\dd x$, its derivative is $-f_0(c)$, and as FPR goes from 0 to 1 the cut-off goes from $+\infty$ to $-\infty$. The minus sign reverses the limits:

$$
\text{AUC} = \int_{-\infty}^{\infty} \text{Se}(c)\,f_0(c)\,\dd c = \int_{-\infty}^{\infty} P(X_1 > c)\,f_0(c)\,\dd c = P(X_1 > X_0),
$$

where $X_1$ and $X_0$ are the values of two people drawn independently, one with the condition and one without. The last step averages over all values $c$ that $X_0$ can take. So **the AUC is the probability that a randomly chosen person with the condition has a higher value than a randomly chosen person without it**.

For real data the same statement becomes a count: compare every person with the condition to every person without, score 1 if the first is higher, $\tfrac12$ for a tie and 0 otherwise, and take the average. This is the Mann–Whitney statistic divided by the number of pairs.

## Worked example: ten people

Invented marker values: 3, 5, 6, 8, 9 in five people with the condition; 1, 2, 4, 5, 7 in five without. Start with a very high cut-off and lower it past each value.

- Past 9 and 8, two people with the condition become positive: up to $(0, 0.4)$.
- Past 7, one person without it: right to $(0.2, 0.4)$. Past 6, up to $(0.2, 0.6)$.
- At 5 there is one person in each group, so the curve moves up and right together, to $(0.4, 0.8)$.
- Past 4, $(0.6, 0.8)$; past 3, $(0.6, 1)$; past 2 and 1, $(1, 1)$.

Now count pairs. The value 9 beats all 5, 8 beats 5, and 6 beats 4. The value 5 beats three and ties once, scoring 3.5, and 3 beats 2. The sum is $5 + 5 + 4 + 3.5 + 2 = 19.5$ out of $5 \times 5 = 25$, and $\text{AUC} = 0.78$. Adding the areas of the strips under the staircase gives $0.2(0.4) + 0.2(0.7) + 0.2(0.8) + 0.4(1) = 0.78$, the same number.

## The normal model

Take the marker of the previous page: [normal](../../probability-and-statistics/probability/gaussian-distribution.md) with standard deviation 1 in both groups, mean 0 without the condition and mean $d$ with it. If $\Phi$ is the standard normal distribution function, $\text{FPR} = 1 - \Phi(c) = \Phi(-c)$, so $c = -\Phi^{-1}(\text{FPR})$, and

$$
\text{Se} = 1 - \Phi(c - d) = \Phi(d - c) = \Phi\!\left(d + \Phi^{-1}(\text{FPR})\right) .
$$

For the area, $X_1 - X_0$ is normal with mean $d$ and variance $1 + 1 = 2$, hence

$$
\text{AUC} = P(X_1 - X_0 > 0) = \Phi\!\left(\frac{d}{\sqrt 2}\right) .
$$

With $d = 2$ this is $\Phi(1.414) = 0.921$, and with $d = 1$ it is 0.760. **Limiting cases:** $d = 0$ gives $\text{Se} = \text{FPR}$ and an area of $0.5$; $d \to \infty$ gives an area of 1.

## Choosing a cut-off

The slope of the curve at the point for cut-off $c$ is

$$
\frac{\dd\,\text{Se}}{\dd\,\text{FPR}} = \frac{-f_1(c)}{-f_0(c)} = \frac{f_1(c)}{f_0(c)},
$$

the ratio of how likely the exact value $c$ is in the two groups. For the normal model it equals $e^{dc - d^2/2}$.

**Youden's index** $J = \text{Se} + \text{Sp} - 1 = \text{Se} - \text{FPR}$ is the height of the curve above the diagonal. It is largest where the slope is 1; for $d = 2$ that is $c = 1$, with $J = 0.841 - 0.159 = 0.683$. This choice treats one point of sensitivity as worth exactly one point of specificity, which is seldom what anyone believes.

More generally, let $p$ be the prevalence, and let a missed case cost $C_\text{FN}$ and a false alarm $C_\text{FP}$ in any common unit. The expected cost per person is

$$
K = p\,C_\text{FN}(1 - \text{Se}) + (1 - p)\,C_\text{FP}\,\text{FPR} .
$$

At the minimum a small step along the curve changes nothing, so $p\,C_\text{FN}\,\dd\text{Se} = (1-p)\,C_\text{FP}\,\dd\text{FPR}$, and

$$
\text{slope} = \frac{1 - p}{p}\cdot\frac{C_\text{FP}}{C_\text{FN}} .
$$

For $d = 2$ and $p = 0.1$ with equal costs, the slope must be 9, so $2c - 2 = \ln 9$ and $c = 2.10$: sensitivity falls to 0.46 and the false positive rate to 0.018. If a missed case is nine times as costly, the slope is 1 and the best cut-off returns to 1. The curve belongs to the test; the point chosen on it belongs to the situation.

## Common mistakes and limits

**Reading the AUC as accuracy.** An AUC of 0.92 does not mean that 92 % of results are correct. It is about ranking pairs of people, and no single result comes with it.

**Forgetting prevalence.** The curve does not contain it. At $c = 1$ and a prevalence of 1 %, only 5 % of positives from this excellent marker would be true, as the *predictive values* show.

**Comparing only areas.** Two curves can cross and still have equal areas, one better at low false positive rates, the other at high sensitivity. If only one region is usable, a partial area over that region is more informative.

**Choosing and judging a cut-off on the same data.** The best-looking cut-off in a small sample owes something to chance and will usually do worse in new people.

**Ignoring who was tested.** A curve from advanced cases and healthy volunteers flatters the test, by the same spectrum bias that affects sensitivity and specificity.

## Place in the wiki

This page extends [sensitivity and specificity](sensitivity-and-specificity.md) from one cut-off to all of them. *Predictive values* add prevalence to a chosen point, and *screening programmes* must choose such a point for a whole population.
