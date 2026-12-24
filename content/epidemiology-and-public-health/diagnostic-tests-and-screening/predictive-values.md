---
id: epidemiology-and-public-health/diagnostic-tests-and-screening/predictive-values
title: "Predictive values"
summary: "The probability that a positive or negative result is correct, and why it depends on prevalence through Bayes' theorem."
prerequisites: [epidemiology-and-public-health/diagnostic-tests-and-screening/sensitivity-and-specificity, epidemiology-and-public-health/disease-frequency/incidence-and-prevalence]
tags: [epidemiology, public-health, diagnostic-tests, screening, predictive-value, bayes-theorem, likelihood-ratio]
aliases: [valori predittivi, valore predittivo positivo, valore predittivo negativo]
references:
  - title: "Positive and negative predictive values"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Positive_and_negative_predictive_values"
    license: "CC-BY-SA-4.0"
    note: "Definitions, complements (false discovery and false omission rates), dependence on prevalence, invalidity in case-control samples, the bowel cancer example (2030 people)."
  - title: "Predictive values, uncertainty, and interpretation of serology tests for the novel coronavirus"
    author: "N. C. Brownstein, Y. A. Chen"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7943825/"
    license: "CC-BY-4.0"
    note: "Sci Rep 2021: PPV 66.7% and 88.5% for Se 0.90, Sp 0.95 at prevalence 10% and 30%; PPV gains more from specificity than sensitivity; effect of a second, independent test."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A test that is right 90 % of the time in people who have a condition, and 95 % of the time in people who do not, sounds like a test whose results can be believed. Yet if the condition is rare, most of its positive results are wrong. The reason is a matter of counting: when almost everyone tested is free of the condition, even a small fraction of them wrongly flagged can outnumber all the people correctly found. **Predictive values** measure how far a result can be believed. They start from the result, which is what the person tested knows, and ask about the condition, which is what they want to know. [Sensitivity and specificity](sensitivity-and-specificity.md) go the other way.

## Definitions

As on the page on sensitivity and specificity, $D^+$ and $D^-$ mean that a person has or does not have the condition, and $T^+$ and $T^-$ that the test is positive or negative. The **positive predictive value** and **negative predictive value** are

$$
\text{PPV} = P(D^+ \mid T^+), \qquad \text{NPV} = P(D^- \mid T^-) .
$$

In the two-by-two table, sensitivity and specificity are read down the columns; predictive values are read *along the rows*:

$$
\text{PPV} = \frac{\text{TP}}{\text{TP} + \text{FP}}, \qquad \text{NPV} = \frac{\text{TN}}{\text{TN} + \text{FN}} .
$$

Both are pure numbers between 0 and 1. The complement $1 - \text{PPV}$ is the share of positive results that are false, sometimes called the false discovery rate. It is *not* the false positive rate $1 - \text{Sp}$, which is the share of people without the condition who test positive.

## Counting people first

Take an invented test with $\text{Se} = 0.90$ and $\text{Sp} = 0.95$, the values used on the previous page, and apply it to 10 000 people of whom 1 % have the condition.

- 100 people have it. The test finds $0.90 \times 100 = 90$ and misses 10.
- 9900 do not. The test clears $0.95 \times 9900 = 9405$ and wrongly flags 495.

There are $90 + 495 = 585$ positive results, of which 90 are true: $\text{PPV} = 90/585 = 0.154$. About 85 % of positives are false, though the test is no worse than before. There are $9405 + 10 = 9415$ negative results and $\text{NPV} = 9405/9415 = 0.999$. That sounds superb, but 99 % of these people were free of the condition before the test, so there was little left to improve.

![Left: 10 000 people at a prevalence of 1 percent; of 100 with the condition 90 test positive and 10 negative, of 9900 without it 495 test positive and 9405 negative, so the positive predictive value is 90/585 = 0.154 and the negative predictive value 9405/9415 = 0.999. Right: for the same test, the positive predictive value (solid) climbs with prevalence on a logarithmic axis, 0.15 at 1 percent, 0.67 at 10 percent and 0.82 at 20 percent, while the negative predictive value (dashed) stays near 1 and drops only when prevalence is high.](../../../figures/epidemiology-and-public-health/diagnostic-tests-and-screening/predictive-values-prevalence.svg)

## The formula from Bayes' theorem

Let $p = P(D^+)$ be the [prevalence](../disease-frequency/incidence-and-prevalence.md) in the group tested. By the definition of [conditional probability](../../probability-and-statistics/probability/probability-axioms.md), the probability of having the condition *and* testing positive can be written in two ways:

$$
P(D^+ \cap T^+) = P(D^+ \mid T^+)\,P(T^+) = P(T^+ \mid D^+)\,P(D^+) .
$$

Dividing by $P(T^+)$ gives Bayes' theorem,

$$
P(D^+ \mid T^+) = \frac{P(T^+ \mid D^+)\,P(D^+)}{P(T^+)} .
$$

A positive result comes either from a person with the condition or from one without it, and these cases exclude each other, so

$$
P(T^+) = P(T^+ \mid D^+)P(D^+) + P(T^+ \mid D^-)P(D^-) = \text{Se}\,p + (1 - \text{Sp})(1 - p) .
$$

Substituting,

$$
\text{PPV} = \frac{\text{Se}\,p}{\text{Se}\,p + (1 - \text{Sp})(1 - p)} .
$$

The same steps for a negative result, with $P(T^- \mid D^-) = \text{Sp}$ and $P(T^- \mid D^+) = 1 - \text{Se}$, give

$$
\text{NPV} = \frac{\text{Sp}\,(1 - p)}{\text{Sp}\,(1 - p) + (1 - \text{Se})\,p} .
$$

With the example's values, $\text{PPV} = 0.009/(0.009 + 0.0495) = 0.154$, as counted. The same test at other prevalences:

| prevalence | PPV | NPV |
|---|---|---|
| 0.1 % | 0.018 | 0.9999 |
| 1 % | 0.154 | 0.999 |
| 10 % | 0.667 | 0.988 |
| 20 % | 0.818 | 0.974 |
| 50 % | 0.947 | 0.905 |

The row for 20 % matches the evaluation study on the previous page, where 200 of 1000 people had the condition: its table gives $180/220 = 0.818$ and $760/780 = 0.974$. The 10 % value agrees with a published calculation for a serological test with the same sensitivity and specificity.

**A second table to check.** A widely used teaching example, with illustrative figures, imagines a stool test for bowel cancer in 2030 people, 30 of whom have the disease. It finds 20 of the 30 and wrongly flags 180 of the other 2000. Here $\text{Se} = 20/30 = 0.67$ and $\text{Sp} = 1820/2000 = 0.91$, at a prevalence of 1.5 %. Reading along the rows, $\text{PPV} = 20/200 = 0.10$ and $\text{NPV} = 1820/1830 = 0.995$. A positive result is a reason to investigate further, not a diagnosis: nine in ten of those flagged do not have the cancer. Even so, the test has raised the probability nearly sevenfold, from 1.5 % to 10 %.

## The odds form

Dividing $P(D^+ \mid T^+)$ by $P(D^- \mid T^+)$ makes $P(T^+)$ cancel:

$$
\frac{\text{PPV}}{1 - \text{PPV}} = \frac{\text{Se}}{1 - \text{Sp}} \times \frac{p}{1 - p} .
$$

In words, odds after the test = **likelihood ratio** × odds before it. The positive likelihood ratio $\text{LR}^+ = \text{Se}/(1 - \text{Sp})$ contains everything the test contributes, and prevalence contributes the rest. Here $\text{LR}^+ = 0.90/0.05 = 18$: a positive result multiplies the odds by 18, from $1/99$ to $18/99 = 0.182$, which is a probability of $0.182/1.182 = 0.154$ again. For a negative result the factor is $\text{LR}^- = (1 - \text{Se})/\text{Sp} = 0.105$.

A positive result is more likely true than false when the odds exceed 1, that is when $p/(1-p) > 1/\text{LR}^+$. For this test the turning point is odds of $1/18$, a prevalence of $1/19 = 5.3\,\%$.

**A second test.** The probability after one test becomes the starting point for the next. If a second test of the same quality gave an *independent* result within each group, a second positive would raise the odds to $18 \times 0.182 = 3.27$ and the probability to 0.77. Repeating the same test on the same person often is not independent, because whatever caused the first false positive may cause another, so the real gain is smaller.

## Checks

- **Very rare condition**, $p \to 0$: $\text{PPV} \approx \text{LR}^+ p \to 0$ and $\text{NPV} \to 1$. **Universal condition**, $p \to 1$: the roles reverse.
- **Perfect specificity**: $\text{PPV} = 1$ at any prevalence above zero, since false positives are impossible. **Perfect sensitivity**: $\text{NPV} = 1$.
- **Useless test**, $\text{Se} = 1 - \text{Sp}$: $\text{LR}^+ = 1$ and $\text{PPV} = p$. The result has taught us nothing.

For rare conditions specificity matters most to the PPV. At $p = 1\,\%$, raising sensitivity from 0.90 to 0.99 moves the PPV only from 0.154 to 0.167; raising specificity from 0.95 to 0.99 moves it to 0.476.

## Common mistakes

**Swapping the conditional.** "The test detects 90 % of people with the condition" does not mean "90 % of people with a positive test have the condition". In the example the second figure is 15 %.

**Carrying predictive values from one setting to another.** Values found in a specialist clinic, where the condition is common, overstate the PPV in the general population.

**Computing them from a case-control sample.** If investigators choose 100 people with the condition and 100 without, the "prevalence" of 50 % is their own invention and so are the predictive values. Only sensitivity and specificity can be read from such a table.

**Confusing group and individual.** Prevalence is the right starting probability for a person about whom nothing else is known. Symptoms, age or exposure change that starting point, and the probability after the test with it.

**Assuming Se and Sp never change.** They too can shift with the mix of mild and severe cases, so the curve in the figure is an idealisation.

## Place in the wiki

This page joins [sensitivity and specificity](sensitivity-and-specificity.md) to [prevalence](../disease-frequency/incidence-and-prevalence.md). It explains why *screening programmes*, which test people at low prevalence, must plan for many false positives and a confirmatory test. *ROC curves* show how the choice of cut-off trades sensitivity against specificity, and through them PPV against NPV.
