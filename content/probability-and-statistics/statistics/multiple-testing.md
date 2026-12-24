---
id: probability-and-statistics/statistics/multiple-testing
title: Multiple testing
summary: Why many tests produce false discoveries, and corrections by Bonferroni and by Benjamini and Hochberg.
prerequisites: [probability-and-statistics/statistics/statistical-power-and-sample-size]
tags: [statistics, hypothesis-testing, false-discovery-rate]
aliases: [test multipli, confronti multipli, correzione di Bonferroni]
references:
  - title: "OpenIntro Statistics, Comparing many means with ANOVA"
    author: Diez, Çetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_inference_for_means/TeX/ch_inference_for_means.tex
    license: CC-BY-SA-3.0
    note: Checked the problem of multiple comparisons and the Bonferroni level α/K; the Benjamini-Hochberg part is proved on the page, not taken from there.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A test at the 5% level raises a false alarm in one case out of twenty when nothing is going on. That is tolerable for a single question. But a laboratory that tests twenty useless substances should expect one of them to look effective, and a study that compares the activity of ten thousand genes should expect hundreds of false alarms. The surprise of a small p-value fades once one knows how many p-values were computed. Corrections for multiple testing put that number back into the calculation.

## What goes wrong

Test $m$ null hypotheses, each at level $\alpha$. If all of them are true and the tests are independent, the probability of no false rejection is $(1-\alpha)^m$, taking each test to have error probability exactly $\alpha$. Therefore

$$
P(\text{at least one false rejection}) = 1 - (1-\alpha)^m .
$$

For $\alpha = 0.05$ this is $0.40$ with $m = 10$, $0.64$ with $m = 20$ and $0.994$ with $m = 100$. The expected number of false rejections is $m\alpha$, whether or not the tests are independent, because expectations add.

Now suppose that some effects are real. Imagine $1000$ hypotheses, of which $100$ are real effects, tested with [power](statistical-power-and-sample-size.md) $0.80$ at level $0.05$. On average $100 \times 0.80 = 80$ real effects are found, along with $900 \times 0.05 = 45$ false ones. Of the $125$ expected rejections, $45/125 = 36\%$ are false, although every single test was run at 5%. The level $\alpha$ is the fraction of true nulls that are rejected. It is not the fraction of rejections that are wrong.

## Two error rates

Let $R$ be the number of rejected hypotheses and $V$ the number of true null hypotheses among them. Two quantities are commonly controlled.

The **family-wise error rate** is the probability of even one false rejection, $\text{FWER} = P(V \ge 1)$. It suits situations in which each false claim is costly, such as a trial with a few main outcomes.

The **false discovery rate** is the expected fraction of rejections that are false, $\text{FDR} = E[V/\max(R,1)]$, where the maximum makes the fraction zero when nothing is rejected. It suits screening, in which a list of candidates will be examined further and a few wrong entries are acceptable.

Since $V/\max(R,1)$ is at most $1$, and is $0$ unless $V \ge 1$, the FDR never exceeds the FWER. If all null hypotheses are true, every rejection is false, the fraction is either $0$ or $1$, and the two rates coincide.

## The Bonferroni correction

Reject hypothesis $i$ when its p-value satisfies $p_i \le \alpha/m$. Let $m_0 \le m$ be the number of true nulls. For a true null, a valid p-value satisfies $P(p_i \le t) \le t$ for every $t$ in $[0,1]$. The probability of a union is at most the sum of the probabilities, so

$$
\text{FWER} \le \sum_{\text{true nulls}} P\!\left(p_i \le \frac{\alpha}{m}\right) \le m_0\,\frac{\alpha}{m} \le \alpha .
$$

Nothing was assumed about dependence between the tests, which is the great strength of the method. With $m = 20$ independent true nulls the actual rate is $1 - 0.9975^{20} = 0.049$, barely below $0.05$. If the tests are strongly positively correlated, the actual rate can be much lower, and the correction is then stricter than necessary.

The **Holm** procedure improves on it at no cost. Sort the p-values, compare the smallest with $\alpha/m$, the next with $\alpha/(m-1)$, and so on, and stop at the first failure, rejecting those before it. To see that it controls the FWER, look at the first true null reached in the sorted order. At most $m - m_0$ false nulls come before it, so it is compared with at most $\alpha/m_0$. A false rejection therefore requires some true null to have a p-value at most $\alpha/m_0$, and the union bound over $m_0$ of them gives at most $\alpha$.

## The Benjamini-Hochberg procedure

To control the FDR at level $q$, sort the p-values as $p_{(1)} \le \dots \le p_{(m)}$ and find

$$
k = \max\left\{ i : p_{(i)} \le \frac{i}{m}\,q \right\} .
$$

Reject the hypotheses belonging to $p_{(1)}, \dots, p_{(k)}$, and none if no such $i$ exists. The threshold adapts to the data: when many p-values are small, $k$ is large and the cut-off $kq/m$ is more generous than Bonferroni's $q/m$.

**Example.** Ten tests give the p-values below (invented for illustration), with $q = 0.05$.

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $p_{(i)}$ | 0.001 | 0.008 | 0.012 | 0.021 | 0.024 | 0.041 | 0.09 | 0.27 | 0.48 | 0.76 |
| $0.05\,i/10$ | 0.005 | 0.010 | 0.015 | 0.020 | 0.025 | 0.030 | 0.035 | 0.040 | 0.045 | 0.050 |

The last rank at which the p-value is below the line is $k = 5$, so five hypotheses are rejected. The fourth is among them although $0.021 > 0.020$: what counts is the last crossing, not the first failure. Bonferroni compares everything with $0.005$ and rejects one. Holm also rejects one, since $0.008 > 0.05/9 = 0.0056$. Without any correction, six p-values are below $0.05$.

![The ten sorted p-values of the example with the rising Benjamini-Hochberg line and the constant Bonferroni level: the fifth point is the last one under the line, so the first five (filled) are rejected, including the fourth, which lies slightly above it. Arrows mark three p-values beyond the top of the scale.](../../../figures/probability-and-statistics/statistics/benjamini-hochberg-line.svg)

## Why it controls the false discovery rate

Assume that the p-values are independent and that those of the $m_0$ true nulls are uniform on $[0,1]$. Take a true null $i$, and let $R_i$ be the number of rejections that the procedure would make if $p_i$ were replaced by $0$. This number depends only on the other p-values, and it is at least $1$.

If hypothesis $i$ is rejected, then $p_i$ is already at or below the cut-off $qR/m$. Lowering it to $0$ does not change how many p-values lie at or below $t$, for any $t \ge qR/m$, so no higher rank newly passes and $R = R_i$. Hence $i$ is rejected exactly when $p_i \le qR_i/m$. (Conversely, if this inequality holds, there are $R_i$ p-values at or below $qR_i/m$ in the original data too, and so $i$ is rejected.) Conditionally on the other p-values, $R_i$ is a fixed number and $p_i$ is still uniform, so

$$
E\!\left[\frac{\mathbf 1\{i \text{ rejected}\}}{R_i}\,\Big|\,\text{others}\right] = \frac{1}{R_i}\cdot\frac{qR_i}{m} = \frac qm .
$$

Summing over the true nulls gives $\text{FDR} = \frac{m_0}{m}\,q \le q$.

The proof uses independence. Two further facts are stated here without proof. The bound also holds under certain forms of positive dependence. For arbitrary dependence, a safe version replaces $q$ by $q/(1 + \frac12 + \dots + \frac1m)$, which for $m = 10$ divides $q$ by $2.93$.

## The procedure in code

```python
def benjamini_hochberg(p, q=0.05):
    m = len(p)
    order = sorted(range(m), key=lambda i: p[i])
    k = 0
    for rank, i in enumerate(order, 1):
        if p[i] <= q * rank / m:
            k = rank              # keep going: the last success counts
    return sorted(order[:k])

p = [0.27, 0.001, 0.021, 0.76, 0.012, 0.09, 0.024, 0.008, 0.48, 0.041]
print(benjamini_hochberg(p))
print([i for i, x in enumerate(p) if x <= 0.05 / len(p)])
```

```output
[1, 2, 4, 6, 7]
[1]
```

With $m = 1$ both methods reduce to the ordinary test $p \le \alpha$, as they should.

## Common mistakes

**Correcting only for the tests one reports.** The number $m$ must include every test that would have been reported had it come out significant. Trying several outcomes, subgroups or models and showing the best one hides a multiple testing problem.

**Reading the FDR as a statement about each discovery.** A rate of 5% is an average over the whole list and over repetitions of the study. The hypotheses near the cut-off are more doubtful than those at the top.

**Forgetting the loss of power.** A stricter threshold misses more real effects. For a two-sided normal test at $\alpha = 0.05/20 = 0.0025$ the critical value rises from $1.96$ to $3.02$ standard errors, so the sample size should be planned with the corrected level.

**Correcting twice, or choosing the method after seeing the results.** The error rate and the family of tests it covers are part of the design.

## Where this leads

The [preceding page](statistical-power-and-sample-size.md) shows how to choose a sample size for one test; replacing $\alpha$ by $\alpha/m$ in its formula covers a family of them. The analysis of variance takes a different approach to comparing many groups: it begins with one overall test of whether any means differ, and leaves pairwise comparisons, with a correction, to a second step.
