---
id: epidemiology-and-public-health/study-designs/systematic-reviews-and-meta-analysis
title: "Systematic reviews and meta-analysis"
summary: "Methods to find and appraise all studies on a question and to pool their results, including heterogeneity and publication bias."
prerequisites: [epidemiology-and-public-health/study-designs/randomised-controlled-trials, epidemiology-and-public-health/measures-of-association/random-error-and-confidence-intervals]
tags: [epidemiology, systematic-review, meta-analysis, heterogeneity, publication-bias, forest-plot, funnel-plot]
aliases: [revisione sistematica, metanalisi, revisioni sistematiche e metanalisi]
references:
  - title: "PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews"
    author: "M. J. Page, D. Moher, P. M. Bossuyt, I. Boutron, T. C. Hoffmann, C. D. Mulrow, and others"
    url: "https://doi.org/10.1136/bmj.n160"
    license: "CC-BY-4.0"
    note: "BMJ 2021: definition of a systematic review, steps to report, fixed-effect and random-effects models (Box 5), not choosing the model from I², funnel plots, certainty of evidence."
  - title: "Effectiveness of Colorectal Cancer (CRC) Screening on All-Cause and CRC-Specific Mortality Reduction: A Systematic Review and Meta-Analysis"
    author: "S. Zheng, J. J. A. Schrijvers, M. J. W. Greuter, G. Kats-Ugurlu, W. Lu, G. H. de Bock"
    url: "https://doi.org/10.3390/cancers15071948"
    license: "CC-BY-4.0"
    note: "Cancers 2023, Tables 1 and 2: deaths, person-years and adherence of the five stool-test trials; pooled 0.88 (0.80 to 0.96), I² 59 %; numbers of records and trials; subgroups by adherence."
  - title: "Systematic Review of the Empirical Evidence of Study Publication Bias and Outcome Reporting Bias: An Updated Review"
    author: "K. Dwan, C. Gamble, P. R. Williamson, J. J. Kirkham"
    url: "https://doi.org/10.1371/journal.pone.0066844"
    license: "CC-BY-4.0"
    note: "PLoS One 2013: trials followed from approval to publication; significant outcomes more often fully reported (odds ratios 2.2 to 4.7), changed primary outcomes 40 to 62 %, non-submission."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Ask whether a treatment works and you may find twenty studies, some saying yes, some no, most saying "perhaps". Picking the ones you like is easy, and it is what an ordinary review can do without anyone noticing, its author included. A **systematic review** treats the literature itself as something to be studied by a method fixed in advance: every study that meets stated criteria is sought, appraised and reported. A **meta-analysis** is the calculation that may follow, a weighted average of the results. The two are not the same. A review can be systematic without pooling anything, and a pooled number from a careless search is worth little.

## The steps

1. **Question.** State the people, the intervention or exposure, the comparison and the outcome.
2. **Protocol.** Decide the criteria and the analysis beforehand, and register them publicly.
3. **Search.** Look in several databases, in trial registers and in reference lists, with the search terms published.
4. **Selection.** Two people judge each record independently. In the review used below, 8051 records about trials shrank to 10 trials.
5. **Appraisal.** Judge each study's *risk of bias*: for [trials](randomised-controlled-trials.md), the randomisation, missing outcomes, measurement and selective reporting.
6. **Synthesis.** Combine the results, by calculation if the studies are similar enough, otherwise in a structured description.
7. **Certainty.** Say how far the whole body of evidence can be trusted, considering bias, consistency, precision, how directly it answers the question, and missing studies.

## Why weight by the inverse of the variance

Let study $i$ give an estimate $y_i$ of the *logarithm* of a ratio, with standard error $\text{SE}_i$ and variance $v_i = \text{SE}_i^2$, as on the page about [confidence intervals](../measures-of-association/random-error-and-confidence-intervals.md). Suppose first that all studies estimate the same true value $\theta$. This is the **fixed-effect model**. Any average $\sum \omega_i y_i$ whose weights add up to 1 has mean $\theta$. Which one scatters least? The studies are independent, so its variance is $\sum\omega_i^2 v_i$. Minimise this with the constraint $\sum\omega_i = 1$, using a Lagrange multiplier $\lambda$:

$$
\frac{\partial}{\partial\omega_i}\Big[\sum_j\omega_j^2 v_j - \lambda\Big(\sum_j\omega_j - 1\Big)\Big] = 2\omega_i v_i - \lambda = 0
\quad\Longrightarrow\quad \omega_i \propto \frac{1}{v_i} .
$$

With $w_i = 1/v_i$ the pooled estimate and its standard error are therefore

$$
\hat\theta = \frac{\sum w_i y_i}{\sum w_i}, \qquad \text{SE}(\hat\theta) = \frac{1}{\sqrt{\sum w_i}} ,
$$

because the variance is $\sum w_i^2 v_i/(\sum w_i)^2 = \sum w_i/(\sum w_i)^2$. **Checks.** With one study, $\hat\theta = y_1$ and the standard error is its own. With $k$ equally precise studies it is $\text{SE}/\sqrt k$: four studies halve the uncertainty.

## Worked example: five trials

Five trials invited people to a stool test (guaiac faecal occult blood) for bowel cancer and compared deaths from that cancer with an uninvited group. For a rate ratio with $d_1$ and $d_0$ deaths, $\text{SE} = \sqrt{1/d_1 + 1/d_0}$, since the person-years are practically free of random error.

| trial | deaths, invited | deaths, not invited | rate ratio | $y_i$ | $\text{SE}_i$ | $w_i$ |
|---|---|---|---|---|---|---|
| Minnesota | 437 | 295 | 0.73 | −0.312 | 0.075 | 176 |
| Funen | 786 | 851 | 0.92 | −0.081 | 0.049 | 409 |
| Gothenburg | 252 | 300 | 0.84 | −0.172 | 0.085 | 137 |
| Nottingham | 1176 | 1300 | 0.90 | −0.100 | 0.040 | 617 |
| Finland | 170 | 164 | 1.04 | 0.036 | 0.109 | 83 |

In Minnesota the invited group was twice as large as the other, which is why 437 deaths make a *lower* rate than 295. Pooling, $\hat\theta = -170.7/1423 = -0.120$ with standard error $1/\sqrt{1423} = 0.0265$. The rate ratio is $e^{-0.120} = 0.89$, with 95 % interval 0.84 to 0.93.

![Forest plot of five trials. Each trial is a square, larger for more weight, with a horizontal line for its 95 percent interval: Minnesota 0.73, Funen 0.92, Gothenburg 0.84, Nottingham 0.90, Finland 1.04. The fixed-effect diamond lies at 0.89, from 0.84 to 0.93; the random-effects diamond is wider, at 0.88, from 0.80 to 0.96. Weights change from 12, 29, 10, 43 and 6 percent to 18, 25, 16, 28 and 12 percent. A vertical line marks a ratio of 1.](../../../figures/epidemiology-and-public-health/study-designs/forest-plot-stool-test-trials.svg)

The figure is a **forest plot**, the standard display. Minnesota lies apart from the rest. Can that be chance?

## Heterogeneity

Measure the scatter about the pooled value in units of each study's own error:

$$
Q = \sum w_i\,(y_i - \hat\theta)^2 .
$$

If chance alone is at work, $Q$ is on average $k-1$, one less than the number of studies. Here $Q = 9.8$ against an expected 4. The share of the scatter in excess of chance is

$$
I^2 = \frac{Q - (k-1)}{Q} = \frac{9.76 - 4}{9.76} = 59\,\% ,
$$

set to zero if negative. Such real variation between studies is **heterogeneity**.

The **random-effects model** makes room for it. The true effects are no longer one number, but scatter around a mean with variance $\tau^2$. Each $y_i$ then varies with variance $v_i + \tau^2$. To estimate $\tau^2$, find the mean of $Q$ under this model. Write $W = \sum w_i$ and let $\theta$ be the mean effect. Since $Q = \sum w_i(y_i-\theta)^2 - W(\hat\theta-\theta)^2$,

$$
\text{mean of } Q = \sum w_i(v_i+\tau^2) - W\,\frac{\sum w_i^2(v_i+\tau^2)}{W^2} = (k-1) + \tau^2\Big(W - \frac{\sum w_i^2}{W}\Big) .
$$

With $\tau^2 = 0$ this is $k-1$, as stated above. Replacing the mean by the observed $Q$ gives the estimate of DerSimonian and Laird, one of several in use:

$$
\tau^2 = \frac{Q-(k-1)}{W - \sum w_i^2/W} = \frac{5.76}{997} = 0.0058, \qquad \tau = 0.076 .
$$

New weights $1/(v_i+\tau^2)$ give a rate ratio of 0.88 (0.80 to 0.96), the published result. The interval is wider, and the weights are more equal: when studies truly differ, even an enormous one is only one draw from the distribution.

**What the pooled value now means.** It is the *average* of effects that differ. Where the true effect of a new, similar trial would lie is another question. The **prediction interval** combines both uncertainties, $\sqrt{\tau^2 + \text{SE}^2} = \sqrt{0.0058+0.0021} = 0.089$. Multiplied by 3.18 (the $t$ value for $k-2 = 3$ degrees of freedom, a common choice) it gives a range from 0.66 to 1.17. The mean effect is a benefit with fair confidence. That *every* programme would show one is not established.

**Look for the reason.** Without Minnesota, $Q$ is 2.3 for an expected 3, and the ratio is 0.91. That trial was also the only one of the five to test some people every year, and 90 % of those invited took part, against 57 to 70 % elsewhere. This is a plausible explanation, but one found after seeing the data and resting on a single trial.

## What is missing: publication bias

A review can only pool what it finds. Studies followed from their approval onwards show that those with statistically significant results are more likely to be published, mainly because authors do not submit the others. Within trials, significant outcomes were more likely to be fully reported than the rest, with odds ratios from 2.2 to 4.7.

The damage is worst in small studies. Suppose a treatment does nothing and only significant favourable results, $z < -1.96$, appear in print. The average of a normal variable beyond that limit is $-2.34$, so the published log ratios average $-2.34\,\text{SE}$. For a small trial with $\text{SE} = 0.4$ this is a risk ratio of 0.39; for a large one with $\text{SE} = 0.05$, 0.89.

![Two funnel plots of simulated trials of a treatment without effect, risk ratio across, standard error increasing downwards. Left, all 50 trials scatter evenly on both sides of 1 inside a triangle and the pooled ratio is 0.99, from 0.92 to 1.06. Right, only the 23 published trials remain: the lower right part of the triangle is empty and the pooled ratio is 0.88, from 0.81 to 0.97.](../../../figures/epidemiology-and-public-health/study-designs/funnel-plot-publication-bias.svg)

Plotting effect against standard error gives a **funnel plot**. Without bias the points form a symmetrical funnel. In the simulation, dropping the unfavourable small trials empties one corner and turns a useless treatment into one that is "significantly" beneficial. An asymmetrical funnel does not prove publication bias, however: small studies may also differ in quality or in their patients. With fewer than about ten studies the plot is hard to read. The better remedy is to register trials before they start, so that one can see which never reported.

## Misconceptions and limits

**"Pooling corrects bad studies."** It averages their errors with the good results. A bias shared by all studies passes unchanged into the pooled value, with a narrower interval around it.

**"Add up all the patients as if they were one trial."** Adding the raw columns can mix treated people of one trial with untreated people of another, and lets differences between trials act as *confounding*. A meta-analysis compares within each study first.

**"If $I^2$ is high, switch to random effects."** The model should follow from the question and not from the test. No model turns different questions into one.

**"$I^2$ measures how much the effects differ."** It is a share, and it rises with the precision of the studies. The size of the differences is $\tau$.

**A review ages.** New studies can alter it, and conclusions reach no further than the people and conditions studied.

## Place in the wiki

This page combines the standard errors of [random error and confidence intervals](../measures-of-association/random-error-and-confidence-intervals.md) with the designs of the previous pages, above all [randomised trials](randomised-controlled-trials.md). Pooling observational studies is done in the same way but inherits their *confounding*. Consistency between studies is also one of the *Bradford Hill criteria*, and the bowel cancer trials return under *screening programmes*.
