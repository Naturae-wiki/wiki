---
id: epidemiology-and-public-health/diagnostic-tests-and-screening/sensitivity-and-specificity
title: "Sensitivity and specificity"
summary: "The proportions of people with and without a condition whom a test correctly classifies, read from a two-by-two table."
prerequisites: [probability-and-statistics/probability/probability-axioms, epidemiology-and-public-health/disease-frequency/case-definition]
tags: [epidemiology, public-health, diagnostic-tests, screening, sensitivity, specificity]
references:
  - title: "Sensitivity and specificity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sensitivity_and_specificity"
    license: "CC-BY-SA-4.0"
    note: "Definitions TP/(TP+FN), TN/(TN+FP); false positive and negative rates as complements; threshold trade-off; Yerushalmy 1947; SnNout/SpPin caveats; interval estimates."
  - title: "Spectrum bias"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spectrum_bias"
    license: "CC-BY-SA-4.0"
    note: "Case mix of people with and without the condition changes sensitivity and specificity; case-control designs can overestimate performance."
aliases: [sensibilità e specificità]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A diagnostic or screening test sorts people into two groups, positive and negative. Before anyone can ask what a positive result means for a particular person, there is a simpler question about the test itself: how well does it sort people whose true status is already known? **Sensitivity** answers it for people who have the condition: what fraction of them does the test pick up? **Specificity** answers it for people who do not: what fraction of them does the test correctly clear? The picture to keep in mind is a two-by-two table whose columns are the truth and whose rows are the test, with sensitivity and specificity each read down one column. The two terms were introduced into medical statistics by Jacob Yerushalmy in 1947.

## The two-by-two table

To evaluate a test, each person in a study group is classified twice: once by the test and once by a **reference standard** (often called a gold standard), the best available way of deciding who really has the condition. The reference standard plays the same role as a strict [case definition](../disease-frequency/case-definition.md): it is the agreed rule that says who counts as a case. Every person then lands in one of four cells:

- **true positive (TP)**: has the condition, test positive;
- **false negative (FN)**: has the condition, test negative;
- **false positive (FP)**: does not have the condition, test positive;
- **true negative (TN)**: does not have the condition, test negative.

The columns add up to the number of people with the condition, $\text{TP} + \text{FN}$, and without it, $\text{FP} + \text{TN}$. The rows add up to the numbers testing positive and negative. "Positive" and "negative" refer to the test result, "true" and "false" to whether that result agrees with the reference standard.

![Left: a two-by-two table from a hypothetical evaluation of a test in 200 people with the condition and 800 without; sensitivity is read down the first (solid) column, 180/200 = 0.90, and specificity down the second (dashed) column, 760/800 = 0.95. Right: a hypothetical continuous marker in people without the condition (dashed curve) and with it (solid curve), with results above the cut-off counted as positive; the shaded tail of the solid curve below the cut-off is the false negatives, the hatched tail of the dashed curve above it the false positives.](../../../figures/epidemiology-and-public-health/diagnostic-tests-and-screening/sensitivity-specificity-table.svg)

## Definitions

Let $D^+$ be the event that a person has the condition and $D^-$ that they do not, and let $T^+$ and $T^-$ be a positive and a negative test result. Sensitivity and specificity are [conditional probabilities](../../probability-and-statistics/probability/probability-axioms.md):

$$
\text{Se} = P(T^+ \mid D^+), \qquad \text{Sp} = P(T^- \mid D^-) .
$$

From a study table they are estimated by the corresponding relative frequencies within each column:

$$
\text{Se} = \frac{\text{TP}}{\text{TP} + \text{FN}}, \qquad \text{Sp} = \frac{\text{TN}}{\text{TN} + \text{FP}} .
$$

Both are dimensionless numbers between 0 and 1, often quoted as percentages. Sensitivity is also called the **true positive rate** (and, in machine learning, recall); specificity is the **true negative rate**.

Each has a complement. Given $D^+$, the events $T^+$ and $T^-$ are disjoint and together certain, so by the axioms $P(T^+ \mid D^+) + P(T^- \mid D^+) = 1$. Hence the **false negative rate** is

$$
P(T^- \mid D^+) = \frac{\text{FN}}{\text{TP} + \text{FN}} = 1 - \text{Se},
$$

and, by the same argument in the second column, the **false positive rate** is $P(T^+ \mid D^-) = \text{FP}/(\text{FP} + \text{TN}) = 1 - \text{Sp}$. A test with high sensitivity therefore rarely misses the condition, and a test with high specificity rarely raises a false alarm.

## Why the columns matter

Because each quantity is computed within one column, it uses only people of one true status. Sensitivity says nothing about people without the condition, and specificity nothing about people with it. For the same reason neither depends, in principle, on how many people in the study have the condition: doubling the number of people without the condition doubles FP and TN together and leaves their ratio unchanged. Sensitivity and specificity are therefore usually described as properties of the test rather than of the population, unlike the proportion of positive results that are true, which does depend on the [prevalence](../disease-frequency/incidence-and-prevalence.md).

That independence holds only if the kinds of people in each column stay the same. A test evaluated on people with advanced disease and on healthy volunteers will usually look better than it does in the mixed group seen in practice, where the people with the condition include early, mild cases and the people without it include others with similar symptoms. This dependence on case mix is called **spectrum bias**, and it is why reported values must be read alongside a description of who was tested.

## Thresholds and the trade-off

Many tests measure a continuous quantity, such as the concentration of a substance in blood, and call the result positive when it exceeds a **cut-off**. The right panel of the figure shows a hypothetical marker that is normally distributed with mean 0 and standard deviation 1 (arbitrary units) in people without the condition and with mean 2 and standard deviation 1 in people with it. The two distributions overlap, so no cut-off separates them perfectly.

Moving the cut-off shifts errors from one column to the other. With the marker above, computed from the normal distribution:

| cut-off | sensitivity | specificity |
|---|---|---|
| 0.5 | 0.933 | 0.691 |
| 1.0 | 0.841 | 0.841 |
| 1.5 | 0.691 | 0.933 |

Lowering the cut-off catches more people with the condition but also flags more people without it; raising it does the reverse. Sensitivity and specificity are therefore not two independent virtues of a test but a pair tied together through the choice of cut-off. Plotting the true positive rate against the false positive rate for every possible cut-off gives the ROC curve, the subject of a later page. Where to set the cut-off depends on the relative costs of missing a case and of a false alarm, which is a judgement outside the table.

## Worked example

The numbers are **hypothetical**. A new test is evaluated in 1000 people, all of whom also receive the reference standard. It finds 200 with the condition and 800 without. The test is positive in 180 of the 200 and in 40 of the 800, which fills the table in the figure: $\text{TP} = 180$, $\text{FN} = 20$, $\text{FP} = 40$, $\text{TN} = 760$.

- Sensitivity: $180/200 = 0.90$. The false negative rate is $20/200 = 0.10$.
- Specificity: $760/800 = 0.95$. The false positive rate is $40/800 = 0.05$.

These are estimates from a finite sample, so they carry uncertainty. A 95 % Wilson score interval, a standard interval for a binomial proportion, runs from about 0.85 to 0.93 for the sensitivity and from about 0.93 to 0.96 for the specificity. The interval is wider for sensitivity because it rests on 200 people rather than 800. With only 10 people with the condition and 9 positives, the same point estimate of 0.90 would have an interval from about 0.60 to 0.98, which is why a single impressive percentage from a small study says little.

## Checks

**Limiting cases.** A "test" that calls everyone positive has $\text{FN} = \text{TN} = 0$, so $\text{Se} = 1$ and $\text{Sp} = 0$; one that calls everyone negative has $\text{Se} = 0$ and $\text{Sp} = 1$. Perfect sensitivity alone is therefore trivial to achieve, and a test has to be judged on both numbers together.

**A useless test.** If the result is independent of the condition, as with a coin toss that comes up positive with probability $q$, then $P(T^+ \mid D^+) = P(T^+ \mid D^-) = q$, so $\text{Se} = q$ and $\text{Sp} = 1 - q$, giving $\text{Se} + \text{Sp} = 1$. A positive result points towards the condition only when $\text{Se} + \text{Sp} > 1$, that is, when the true positive rate exceeds the false positive rate; a sum below 1 means that the labels "positive" and "negative" are the wrong way round.

**Totals.** In the example, $180 + 20 + 40 + 760 = 1000$, and the two columns, 200 and 800, are the denominators of the two proportions.

## Common mistakes

**Reading the table across instead of down.** Sensitivity is $P(T^+ \mid D^+)$, not $P(D^+ \mid T^+)$. The probability that a person with a positive result has the condition is a different quantity, the positive predictive value, read along the top row; it depends strongly on prevalence and can be low even for a test with high sensitivity and specificity. Confusing the two is one of the most common errors in interpreting tests, and it is the subject of the page on predictive values.

**Using overall accuracy.** The fraction of all results that are correct, $(\text{TP} + \text{TN})/N$, mixes the two columns in proportion to prevalence. In the example it is $940/1000 = 0.94$, but a test that calls everyone negative would score $0.99$ in a population where only 1 % have the condition, while detecting no one.

**Over-trusting rules of thumb.** The mnemonics "SnNout" (a negative result on a highly sensitive test rules the condition out) and "SpPin" (a positive result on a highly specific test rules it in) are widely taught, but they ignore prevalence and can mislead; whether a result really rules anything in or out depends on the predictive values.

**Forgetting the reference standard.** All four cells are defined relative to the reference standard. If it is itself imperfect, some "false positives" may be real cases it missed, and the estimated sensitivity and specificity are distorted.

## Connections

Sensitivity and specificity rest on the conditional probabilities of the [probability axioms](../../probability-and-statistics/probability/probability-axioms.md) and on the idea of an agreed [case definition](../disease-frequency/case-definition.md); the trade-off between broad and narrow case definitions described there is the same trade-off seen here with a cut-off. Combined with prevalence through Bayes' theorem, they give the *predictive values* that answer what a result means for the person tested, and traced across all cut-offs they give *ROC curves*, which summarise how well a test separates the two groups.
