---
id: epidemiology-and-public-health/measures-of-association/random-error-and-confidence-intervals
title: "Random error and confidence intervals in epidemiology"
summary: "How sampling variation affects estimated risk ratios and odds ratios, expressed through confidence intervals and p-values."
prerequisites: [epidemiology-and-public-health/measures-of-association/odds-ratio, probability-and-statistics/probability/central-limit-theorem]
tags: [epidemiology, confidence-interval, p-value, random-error, precision, standard-error]
aliases: [errore casuale e intervalli di confidenza, intervallo di confidenza in epidemiologia]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 6, Section 2"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson6/section2.html"
    license: "public-domain"
    note: "Counts of Tables 6.8 (beef) and 6.11 (grocery store A) with their published ratios and 95 % intervals; meaning of the p-value; exact test for small numbers."
  - title: "Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations"
    author: "S. Greenland, S. J. Senn, K. J. Rothman, J. B. Carlin, C. Poole, S. N. Goodman, D. G. Altman"
    url: "https://doi.org/10.1007/s10654-016-0149-3"
    license: "CC-BY-4.0"
    note: "Eur J Epidemiol 2016: definition of P values and confidence intervals and the common misreadings of both, including overlapping intervals."
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007: random error against bias; confidence intervals reflect statistical uncertainty only."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Toss a fair coin ten times and you will often get six heads, or four. Nobody would call the coin loaded. A study of disease is in the same position. Even if everything is measured perfectly and nobody is wrongly included, a second study of the same size would find somewhat different numbers of cases, and so a different ratio. This scatter is **random error**. It has no preferred direction, and it shrinks as the study grows.

**Bias** is the opposite in both respects: it pushes the result one way, and a larger study does not reduce it. Everything on this page deals with random error only. The question is how far from the truth an estimate may be by chance, and the answer takes the form of an interval.

## Why the logarithm

A ratio cannot fall below 0 but can rise without limit, and a ratio of $1/2$ is as strong as a ratio of 2. Its sampling distribution is therefore lopsided. On a logarithmic scale the asymmetry goes: $\ln 2 = 0.69$ and $\ln\tfrac12 = -0.69$ lie at equal distances from $\ln 1 = 0$. The estimates $\ln\text{RR}$ and $\ln\text{OR}$ are close to normally distributed in samples of moderate size. So we build the interval for the logarithm and then transform back.

## Deriving the standard errors

**One proportion.** Let $a$ cases occur among $n$ people with true risk $p$. The number of cases is [binomial](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), so the estimate $\hat p = a/n$ has mean $p$ and variance $p(1-p)/n$, and by the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) it is nearly normal when the counts are not small.

**Its logarithm.** For small deviations $\ln\hat p \approx \ln p + (\hat p - p)/p$. The first term is constant, and dividing a variable by $p$ divides its variance by $p^2$:

$$
\operatorname{Var}(\ln\hat p) \approx \frac{1}{p^2}\,\frac{p(1-p)}{n} = \frac{1-p}{np} = \frac{1}{np}-\frac1n \;\approx\; \frac1a - \frac1n .
$$

**The risk ratio.** Use the usual table, with $a$ cases and $b$ non-cases among the exposed, $c$ and $d$ among the unexposed. Then $\ln\text{RR} = \ln\hat R_1 - \ln\hat R_0$. The groups are independent, so the variances add:

$$
\text{SE}(\ln\text{RR}) = \sqrt{\frac1a-\frac1{a+b}+\frac1c-\frac1{c+d}} .
$$

**The odds ratio.** The log odds $\ln[\hat p/(1-\hat p)]$ has derivative $1/[p(1-p)]$, so its variance is

$$
\frac{1}{p^2(1-p)^2}\,\frac{p(1-p)}{n} = \frac{1}{np(1-p)} = \frac{1}{np}+\frac{1}{n(1-p)} \approx \frac1a+\frac1b .
$$

Adding the second group,

$$
\text{SE}(\ln\text{OR}) = \sqrt{\frac1a+\frac1b+\frac1c+\frac1d} .
$$

**The interval.** A normal variable lies within 1.96 standard errors of its mean with probability 0.95. The **95 % confidence interval** is therefore

$$
\text{from}\quad \text{RR}\times e^{-1.96\,\text{SE}} \quad\text{to}\quad \text{RR}\times e^{+1.96\,\text{SE}},
$$

and likewise for OR. Instead of "plus or minus" it is "times or divided by". The estimate is the geometric mean of the two limits, not their midpoint.

## Worked example: a food-borne outbreak

In a real outbreak described by the CDC, 81 people had eaten beef and 53 of them fell ill; of 35 who had not, 4 fell ill. The risks are $0.654$ and $0.114$, and $\text{RR} = 5.73$, with $\ln\text{RR} = 1.745$. Then

$$
\text{SE} = \sqrt{\tfrac1{53}-\tfrac1{81}+\tfrac14-\tfrac1{35}} = \sqrt{0.0189-0.0123+0.2500-0.0286} = 0.477 .
$$

The factor is $e^{1.96\times0.477} = 2.55$, and the interval runs from $5.73/2.55 = 2.2$ to $5.73\times2.55 = 14.6$, the values the CDC gives.

**The smallest cell rules.** The term $1/4$ is larger than all the others together. Precision depends on the number of *events* in the scarcest cell, not on the 116 people. Doubling the number of ill beef-eaters would change little. Four times as many people in every cell would halve SE, and the interval would become 3.6 to 9.1.

**A case-control study.** In an investigation of legionellosis, 25 of 27 cases and 28 of 54 controls had visited a certain grocery store. Here $\text{OR} = (25\times26)/(28\times2) = 11.6$ and $\text{SE} = \sqrt{1/25+1/28+1/2+1/26} = 0.78$, giving 2.5 to 54. The CDC, using another method, prints 2.3 to 78.7. With only 2 unexposed cases the upper limit is hardly determined by the data, and approximate formulas disagree about it. The lower limits agree well.

## What the 95 % means

The true ratio is a fixed number, and the interval is what varies. If the study were repeated many times and an interval calculated each time, about 95 % of the intervals would contain the true value.

![Twenty simulated studies of 100 exposed and 100 unexposed people drawn from a population in which the risk ratio is 2. Each study is shown as an estimate with its 95 per cent confidence interval on a logarithmic scale. Eighteen intervals contain 2; two, marked with squares and thicker lines, miss it, one on each side. Eleven of the twenty also contain 1.](../../../figures/epidemiology-and-public-health/measures-of-association/repeated-confidence-intervals.svg)

The figure does this by simulation. On average one interval in twenty misses; in this run two did. For this population the coverage of the formula, summed over all possible results, is 95.5 %. In real life we hold one interval and cannot see whether it is one of the red ones.

## The p-value

Suppose there were no association, so that $\ln\text{RR} = 0$. How surprising would the data be? Measure the distance in standard errors, $z = \ln\text{RR}/\text{SE}$. For the beef, $z = 1.745/0.477 = 3.65$. A normal variable is that far from zero, in either direction, with probability $p = 0.0003$. This is the **p-value**: the probability of a result at least as extreme as the one observed, *if* there were no association and every other assumption held.

Interval and p-value come from the same two numbers. The 95 % interval excludes 1 exactly when $|z| > 1.96$, that is when $p < 0.05$. The interval says more, because it shows the size of the effect and the precision. The CDC's exact and chi-squared tests differ slightly from this $z$ test but lead to the same reading here.

**Checks.** As all cells grow, SE tends to 0 and the interval closes on the estimate. If $\text{RR} = 1$ then $z=0$ and $p=1$. Exchanging exposed and unexposed turns $\text{RR}$ into $1/\text{RR}$ and the limits into their reciprocals, as it should. If a cell is zero the formula breaks down, since $1/0$ is infinite, and exact methods are needed.

## Common mistakes and limits

- **"There is a 95 % probability that the truth lies in this interval."** The 95 % describes the method over many studies, not this one result.
- **"$p = 0.03$ means a 3 % probability that chance produced the result."** The p-value is calculated *assuming* that there is no association. It cannot also be the probability of that assumption.
- **"Not significant means no effect."** Eleven of the twenty simulated studies have intervals that include 1, although the true ratio is 2. The studies were too small. An interval from 0.8 to 3.0 is compatible with no association and with a tripled risk.
- **"Significant means important."** In a very large study a risk ratio of 1.02 can have a tiny p-value.
- **"Overlapping intervals mean no difference."** Two intervals can overlap although the difference between the estimates is statistically clear. The difference needs its own interval.
- **"The interval covers all the uncertainty."** It assumes no *confounding*, no *selection bias* and correct measurement. With those present, a narrow interval may be confidently wrong.
- **Testing many exposures.** With twenty independent tests and no real association, the chance of at least one $p<0.05$ is $1-0.95^{20} = 64\,\%$.

## Place in the wiki

This page adds uncertainty to the [risk ratio](risk-ratio-and-rate-ratio.md) and the [odds ratio](odds-ratio.md). *Confidence intervals* and *hypothesis testing* in statistics give the general theory, and *systematic reviews and meta-analysis* use these same standard errors to weight studies.
