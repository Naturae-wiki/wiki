---
id: epidemiology-and-public-health/measures-of-association/odds-ratio
title: "Odds ratio"
summary: "The ratio of the odds of disease, or of exposure, between two groups, and when it approximates the risk ratio."
prerequisites: [epidemiology-and-public-health/measures-of-association/risk-ratio-and-rate-ratio]
tags: [epidemiology, odds, association, case-control-study, two-by-two-table]
aliases: [odds ratio, rapporto degli odds, rapporto crociato]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd edition, Lesson 3, Section 5: Measures of Association"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section5.html"
    license: "public-domain"
    note: "Cross-product formula, use in case-control studies, comparison with the risk ratio (Table 3.15: 5.2 against 5.0), counts of the tuberculosis and varicella examples."
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007: what the odds ratio of a case-control study estimates depends on how controls are sampled; analysis of matched pairs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
To compare two risks we divide one by the other. But some studies cannot give a risk at all. If an investigator collects 100 people with a disease and 100 without it, half the participants are ill because the investigator decided so. The **odds ratio** is the measure of association that survives this. It replaces "ill out of all" by "ill against not ill", a small change with a large consequence: it no longer matters how many ill and how many well people were recruited. The price is that an odds ratio is easily mistaken for a risk ratio, and when the disease is common the two can differ a great deal.

## Odds and the odds ratio

If an event has probability $p$, its **odds** are the probability that it happens divided by the probability that it does not:

$$
\text{odds} = \frac{p}{1-p}, \qquad p = \frac{\text{odds}}{1+\text{odds}} .
$$

A risk of 0.20 is odds of $0.20/0.80 = 0.25$, or "1 to 4". A risk of 0.5 is odds of 1. Odds run from 0 to infinity and always exceed the probability, but for small $p$ hardly at all: a risk of 0.01 is odds of 0.0101.

With the table used for the [risk ratio](risk-ratio-and-rate-ratio.md),

| | cases | non-cases |
|---|---|---|
| exposed | $a$ | $b$ |
| unexposed | $c$ | $d$ |

the odds of disease are $a/b$ in the exposed, since $[a/(a+b)]/[b/(a+b)] = a/b$, and $c/d$ in the unexposed. The **odds ratio** is

$$
\text{OR} = \frac{a/b}{c/d} = \frac{ad}{bc} .
$$

It is a pure number. A value of 1 means no association, because $a/b = c/d$ holds exactly when the risks are equal. The form $ad/bc$ gives it the name **cross-product ratio**.

## Why it survives sampling by outcome

**Exposure odds give the same number.** In a case-control study one starts from the disease and asks about the past, so what can be compared is the odds of having been exposed: $a/c$ in the cases and $b/d$ in the controls. Their ratio is

$$
\frac{a/c}{b/d} = \frac{ad}{bc} = \text{OR} .
$$

The odds ratio is the same whether we ask how disease depends on exposure or how exposure depends on disease.

**The sampling fractions cancel.** Let $a, b, c, d$ now be the numbers in the whole population. Suppose the study includes a fraction $f$ of the cases and a fraction $g$ of the non-cases, chosen without regard to exposure. The study table contains $fa, gb, fc, gd$ people on average, and

$$
\text{OR}_\text{study} = \frac{(fa)(gd)}{(gb)(fc)} = \frac{ad}{bc} .
$$

The apparent risk in the exposed is instead $fa/(fa+gb)$, which depends on $f/g$, that is, on the investigator's decision. The condition is important: if exposed cases are more likely to be included than unexposed ones, the fractions no longer cancel. That is *selection bias*.

## How it differs from the risk ratio

Write $R_1$ and $R_0$ for the risks in the exposed and the unexposed. Then

$$
\text{OR} = \frac{R_1/(1-R_1)}{R_0/(1-R_0)} = \text{RR} \times \frac{1-R_0}{1-R_1} .
$$

**Direction.** If $R_1 > R_0$ the last factor exceeds 1, so $\text{OR} > \text{RR} > 1$. If $R_1 < R_0$ it is below 1, so $\text{OR} < \text{RR} < 1$. The odds ratio always lies further from 1 than the risk ratio.

**Rare outcome.** As both risks tend to 0 the factor tends to 1 and $\text{OR} \to \text{RR}$. What must be small is the risk in *both* groups, not just the average.

**Conversion.** Solving for $R_1$ in terms of OR and $R_0$ gives $R_1 = \text{OR}\,R_0/(1 - R_0 + \text{OR}\,R_0)$, and dividing by $R_0$

$$
\text{RR} = \frac{\text{OR}}{1 - R_0 + \text{OR}\,R_0} .
$$

An odds ratio alone does not determine the risk ratio: one also needs the risk in the unexposed. For $R_0 \to 0$ the formula returns OR. For $R_0 \to 1$ it returns 1, as it should, since no risk can then be higher.

![Graph of the odds ratio against the risk in the unexposed, from 0 to 0.5, on a logarithmic vertical scale, for four fixed risk ratios. Each solid curve starts at its dashed risk ratio line where the outcome is rare and moves away from 1 as the outcome becomes common. For a risk ratio of 2 the odds ratio is 2.02 at a baseline risk of 0.01, 2.25 at 0.1 and 6 at 0.4. For a risk ratio of 0.5 it falls below 0.5.](../../../figures/epidemiology-and-public-health/measures-of-association/odds-ratio-against-risk-ratio.svg)

For a true risk ratio of 2, the odds ratio is 2.02 when $R_0 = 0.01$, 2.25 when $R_0 = 0.1$, 3.5 when $R_0 = 0.3$ and 6 when $R_0 = 0.4$.

## Worked examples

**A case-control study (invented data).** In a population of 10,000, 2000 people are exposed and 60 of them fall ill; of the 8000 unexposed, 80 do. The risks are 0.030 and 0.010, $\text{RR} = 3.0$ and

$$
\text{OR} = \frac{60 \times 7920}{1940 \times 80} = 3.06 .
$$

Now suppose an investigator takes all 140 cases and a random sample of 280 of the 9860 non-cases. Of these, $280 \times 1940/9860 \approx 55$ are expected to be exposed and 225 not. The study gives

$$
\text{OR} = \frac{60 \times 225}{55 \times 80} = 3.07 ,
$$

the population value but for the rounding to 55. Treating the table as if it gave risks would yield $(60/115)/(80/305) = 1.99$, and with twice as many controls (110 exposed, 450 not) 2.34, while the odds ratio stays 3.07. Only the odds ratio does not depend on the design.

**A cohort with a rather common outcome.** In the prison outbreak of the risk ratio page, 28 of 157 and 4 of 137 residents developed tuberculosis. Here $\text{RR} = 6.1$ but

$$
\text{OR} = \frac{28 \times 133}{129 \times 4} = 7.2 .
$$

**Check** with the conversion formula: $R_0 = 4/137 = 0.0292$, so $\text{RR} = 7.217/(1 - 0.0292 + 7.217 \times 0.0292) = 6.11$. In the varicella outbreak (18 of 152 vaccinated children, 3 of 7 unvaccinated) the risk ratio was 0.28 and the odds ratio is $18 \times 4/(134 \times 3) = 0.18$. Read as a risk ratio, it would exaggerate the protection.

## A useful symmetry

Exchange "ill" and "well" in the table: the odds ratio becomes $bc/ad$, exactly the inverse. The risk ratio has no such property. In the prison, the ratio of the risks of *staying free* of tuberculosis is 0.85, not $1/6.1$, whereas the odds ratio for staying free is $1/7.2 = 0.139$. An odds ratio carries the same information whichever outcome is called the event. It also has no ceiling, while a risk ratio cannot exceed $1/R_0$. These properties are why the logarithm of the odds is the natural quantity in *logistic regression*, whose results are odds ratios even in cohort studies.

## Common mistakes and limits

**"An odds ratio of 3 means three times as likely."** Only if the outcome is rare. If 30 % of the unexposed fall ill, an odds ratio of 3 corresponds to a risk ratio of 1.88.

**"The odds ratio is a poor approximation."** It is an exact measure of a different quantity. The error lies in reading it as a risk ratio.

**"A case-control study always needs a rare disease."** It depends on how controls are chosen. If they are sampled from the people still at risk at the time each case occurs, the odds ratio estimates the rate ratio, whether or not the disease is rare; if they are a sample of the whole cohort at its start, it estimates the risk ratio. The rare-disease condition matters when the controls are drawn from those still well at the end and the result is to be read as a risk ratio.

**Averaging behaves oddly.** Suppose two equally large strata, the exposure being equally common in both. In one the risks are 0.5 and 0.1, in the other 0.9 and 0.5 (invented). The odds ratio is 9 in each. In the strata taken together the risks are 0.7 and 0.3 and the odds ratio is $(0.7/0.3)/(0.3/0.7) = 5.4$, although nothing is confounded. This is **non-collapsibility**: a change in the odds ratio after stratifying is not by itself proof of *confounding*.

**Matched studies need their own analysis.** If each case is paired with a control, the pairs must be kept, and the odds ratio is the ratio between the numbers of the two kinds of pair that differ in exposure.

## Place in the wiki

This page completes the ratio measures begun with the [risk ratio and rate ratio](risk-ratio-and-rate-ratio.md). The design that depends on it is treated in *case-control studies*, its uncertainty in *random error and confidence intervals in epidemiology*, and the impact of an exposure, which no ratio shows, in *attributable risk*.
