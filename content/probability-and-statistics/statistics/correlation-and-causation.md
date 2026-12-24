---
id: probability-and-statistics/statistics/correlation-and-causation
title: Correlation and causation
summary: What a correlation coefficient measures, how confounding and Simpson's paradox mislead, and what randomised experiments add.
prerequisites: [probability-and-statistics/probability/joint-distributions-and-covariance, probability-and-statistics/statistics/descriptive-statistics]
tags: [statistics, correlation, causality]
aliases: [correlazione e causalità, paradosso di Simpson]
references:
  - title: "OpenIntro Statistics: Introduction to data"
    author: David Diez, Mine Cetinkaya-Rundel, Christopher Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_intro_to_data/TeX/ch_intro_to_data.tex
    license: CC-BY-SA-3.0
    note: Checked the definition of a confounding variable, observational studies and the role of randomisation.
  - title: "OpenIntro Statistics: Introduction to linear regression"
    author: David Diez, Mine Cetinkaya-Rundel, Christopher Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_regr_simple_linear/TeX/ch_regr_simple_linear.tex
    license: CC-BY-SA-3.0
    note: Checked the formula of the sample correlation, its range and when it equals 1 or -1.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two quantities are correlated when they tend to move together: knowing one helps to predict the other along a straight line. One causes the other when changing the first, with everything else left to run its course, would change the second. The first statement is about data as they were collected, the second about what would happen if someone intervened. Data on their own support the first. Getting to the second takes an assumption about how the data arose, or an experiment that makes the assumption true by design.

## The correlation coefficient

For $n$ pairs $(x_i, y_i)$ with sample means $\bar x, \bar y$ and sample standard deviations $s_x, s_y$, both non-zero, the sample correlation is

$$
r = \frac{1}{n-1}\sum_{i=1}^{n} \frac{x_i - \bar x}{s_x}\cdot\frac{y_i - \bar y}{s_y}
$$

It is the [covariance](../probability/joint-distributions-and-covariance.md) of the standardised data, so it has no units and does not change when either variable is shifted or multiplied by a positive constant.

It lies between $-1$ and $1$. To see why, write $u_i$ and $v_i$ for the standardised values. Since each has sample variance one, $\sum u_i^2 = \sum v_i^2 = n-1$, and a sum of squares cannot be negative:

$$
0 \le \frac{1}{n-1}\sum_i (u_i \pm v_i)^2 = 1 + 1 \pm 2r
$$

The plus sign gives $r \ge -1$ and the minus sign gives $r \le 1$. Equality $r = 1$ forces $u_i = v_i$ for every $i$, so the points lie exactly on a rising line; $r=-1$ forces a falling line.

As an example take $x = 1,2,3,4,5$ and $y = 2,4,5,4,5$. The means are $3$ and $4$. The products of deviations add up to $(-2)(-2) + (-1)(0) + (0)(1) + (1)(0) + (2)(1) = 6$, the squared deviations of $x$ to $10$ and those of $y$ to $6$. The factors $n-1$ cancel, leaving $r = 6/\sqrt{10 \cdot 6} \approx 0.775$.

The coefficient measures how tightly points follow a line. It does not give the slope of that line, and it can miss a strong relation that is not linear: for $x = -2,-1,0,1,2$ and $y = x^2$ the products of deviations cancel in pairs and $r = 0$, although $y$ is determined by $x$.

## How a correlation arises without causation

Suppose $X$ and $Y$ are correlated in a population. Apart from chance in a small sample, there are several explanations. $X$ may cause $Y$. $Y$ may cause $X$. A third variable $Z$ may influence both. Or the way the cases were selected may have created the link, as when a study looks only at people in hospital, where two unrelated causes of admission can become negatively associated. More than one can act at once.

The third case is confounding. A small model shows how large the effect can be. Let $Z$, $E_1$ and $E_2$ be independent with variance one, and let

$$
X = Z + E_1, \qquad Y = Z + E_2
$$

Neither $X$ nor $Y$ appears in the equation of the other. Yet $\operatorname{Cov}(X, Y) = \operatorname{Var}(Z) = 1$ and each variance is $2$, so their correlation is $1/2$. Among cases with the same value of $Z$ the correlation is zero, since only the independent terms $E_1$ and $E_2$ still vary. If someone sets $X$ by hand, the equation of $Y$ is untouched and $Y$ does not respond.

When $X$ does have an effect, confounding distorts its size. Let $Y = bX + cZ + E$ with $E$ independent of $X$ and $Z$. The slope of the best line of $Y$ on $X$ is

$$
\frac{\operatorname{Cov}(X,Y)}{\operatorname{Var}(X)} = b + c\,\frac{\operatorname{Cov}(X,Z)}{\operatorname{Var}(X)}
$$

The second term is the bias. It vanishes if $Z$ does not affect $Y$ ($c = 0$) or if $Z$ is uncorrelated with $X$. Otherwise it may enlarge the apparent effect, hide it or reverse its sign.

## Simpson's paradox, worked out

A reversal can be seen with plain counts. The following numbers are invented. Two hundred patients are followed, half of them treated, and doctors tend to give the treatment to severe cases.

| | Treated, recovered | Untreated, recovered |
|---|---|---|
| Mild cases | 19 of 20 (95%) | 72 of 80 (90%) |
| Severe cases | 48 of 80 (60%) | 10 of 20 (50%) |
| Together | 67 of 100 (67%) | 82 of 100 (82%) |

The treated do better among mild cases and better among severe cases, and worse in the total. No arithmetic is wrong. Each total is a weighted mean of the two rows, and the weights differ: $0.2 \cdot 95 + 0.8 \cdot 60 = 67$ for the treated, $0.8 \cdot 90 + 0.2 \cdot 50 = 82$ for the untreated. The treated group is mostly made of patients who recover less often anyway.

![Recovery rate against the share of mild cases in a group. Each line joins the severe rate on the left to the mild rate on the right, and the treated line lies above the untreated line throughout. The two observed groups sit at different places, 20% and 80% mild, so their totals of 67% and 82% are in the opposite order.](../../../figures/probability-and-statistics/statistics/simpson-paradox-lines.svg)

To compare like with like, give both groups the same mix. Half of all 200 patients are mild, so the standardised rates are $0.5 \cdot 95 + 0.5 \cdot 60 = 77.5\%$ with treatment and $0.5 \cdot 90 + 0.5 \cdot 50 = 70\%$ without. If severity is the sole confounder, the treatment raises the recovery rate by $7.5$ percentage points in this population.

Should one always split the data? No. Severity was fixed before treatment, so it is a confounder and splitting is right. If the splitting variable were instead a consequence of the treatment, such as blood pressure measured a week later, splitting on it could remove part of the very effect being studied. The table looks the same in both situations. The choice comes from knowledge of what precedes what.

## What an experiment adds

Imagine for each patient two outcomes: $Y_1$ if treated and $Y_0$ if not. We observe one of them. Let $T$ be $1$ for treated patients and $0$ for the others. The difference between the observed group means estimates

$$
E[Y_1 \mid T=1] - E[Y_0 \mid T=0] = \underbrace{E[Y_1 - Y_0 \mid T=1]}_{\text{effect on the treated}} + \underbrace{E[Y_0 \mid T=1] - E[Y_0 \mid T=0]}_{\text{selection bias}}
$$

as one checks by cancelling the term $E[Y_0 \mid T=1]$. The bias compares how the two groups would have fared with no treatment at all.

If a coin decides $T$, then $T$ is independent of the pair $(Y_0, Y_1)$. Conditioning on $T$ changes nothing, the bias is zero, and the difference estimates $E[Y_1] - E[Y_0]$, the average effect. This covers confounders nobody measured or thought of, which adjustment cannot promise. Randomisation balances the groups on average, not exactly in each experiment; the remaining imbalance is chance, and the usual standard errors account for it.

Experiments have limits too. Patients may not follow their assignment or may drop out, participants may differ from the people the result is applied to, and some questions cannot be tested ethically. Observational studies are then the available evidence, and their conclusions depend on having measured and adjusted for the relevant confounders.

## Common mistakes

A tiny p-value for a correlation says that chance alone is a poor explanation. It does not choose between the remaining explanations. A large $r$ is not evidence of causation either, since the size of a confounding bias has no small upper limit. In the other direction, $r$ near zero does not prove the absence of an effect: the relation may be curved, or a confounder may cancel it. Finally, correlation does not rank effects. A variable can have a large effect and a small $r$ because much else varies as well.

This page builds on [descriptive statistics](descriptive-statistics.md). Regression with several variables carries out the adjustment for many confounders at once, and hypothesis tests judge whether the difference seen in an experiment exceeds what the random assignment would produce.
