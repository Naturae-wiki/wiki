---
id: machine-learning/classical-models/gaussian-mixtures-and-the-em-algorithm
title: Gaussian mixtures and the EM algorithm
summary: Soft clusters found by alternating guesses of membership and of parameters.
prerequisites: [machine-learning/classical-models/k-means-clustering, probability-and-statistics/probability/multivariate-gaussian-distribution]
tags: [machine-learning, clustering, probability]
aliases: [modelli di mistura gaussiana, algoritmo EM, expectation-maximisation]
references:
  - title: "Dive into Deep Learning, Information Theory"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked only the definition and non-negativity of the Kullback-Leibler divergence, used in the proof that EM does not lower the likelihood.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[K-means](k-means-clustering.md) assigns each point entirely to one centre, even a point halfway between two. A mixture model replaces the assignment by a probability. It supposes that every point was produced by one of several Gaussian sources, that we were not told which, and that we want to recover both the sources and the likely origin of each point. If we knew the origins, estimating each source would be a matter of means and variances. If we knew the sources, the origins would follow from Bayes' rule. The EM algorithm starts with a guess and alternates between these two easy problems.

## The model

There are $K$ components. A hidden label $z$ takes the value $k$ with probability $\pi_k$, where $\pi_k\ge0$ and $\sum_k\pi_k=1$. Given $z=k$, the point $x\in\mathbb R^d$ has a [Gaussian distribution](../../probability-and-statistics/probability/multivariate-gaussian-distribution.md) with mean $\mu_k$ and covariance $\Sigma_k$. Summing over the unknown label gives the density

$$
p(x\mid\theta)=\sum_{k=1}^K \pi_k\,\mathcal N(x\mid\mu_k,\Sigma_k),
$$

where $\theta$ collects all the parameters. For independent points $x_1,\dots,x_n$ the log-likelihood is

$$
\ell(\theta)=\sum_{i=1}^n\ln\sum_{k=1}^K\pi_k\,\mathcal N(x_i\mid\mu_k,\Sigma_k).
$$

The sum inside the logarithm couples all the parameters, and setting the derivatives to zero gives equations with no closed solution. That is the reason for an iterative method.

## The two steps

**E step.** With the current parameters, compute the **responsibility** of component $k$ for point $i$, which is the posterior probability of the label:

$$
r_{ik}=\frac{\pi_k\,\mathcal N(x_i\mid\mu_k,\Sigma_k)}{\sum_j\pi_j\,\mathcal N(x_i\mid\mu_j,\Sigma_j)} .
$$

**M step.** Treat $r_{ik}$ as a fraction of point $i$ owned by component $k$. With $N_k=\sum_i r_{ik}$, set

$$
\pi_k=\frac{N_k}{n},\qquad
\mu_k=\frac1{N_k}\sum_i r_{ik}x_i,\qquad
\Sigma_k=\frac1{N_k}\sum_i r_{ik}(x_i-\mu_k)(x_i-\mu_k)^{\mathsf T}.
$$

The covariance uses the new mean. If all responsibilities were $0$ or $1$, these would be the ordinary proportions, means and covariances of the clusters.

## One iteration by hand

Take five numbers, $0,1,3,6,7$, and two components with starting values $\pi_1=\pi_2=\tfrac12$, $\mu_1=1$, $\mu_2=5$ and both variances $4$. With equal weights and variances the constants cancel, and

$$
r_{i2}=\frac{1}{1+\exp\!\big(\tfrac{(x_i-5)^2-(x_i-1)^2}{8}\big)}=\frac1{1+e^{-(x_i-3)}},
$$

because $(x-5)^2-(x-1)^2=24-8x$. The responsibilities of component 2 are therefore

| $x_i$ | 0 | 1 | 3 | 6 | 7 |
|---|---|---|---|---|---|
| $r_{i2}$ | 0.047 | 0.119 | 0.500 | 0.953 | 0.982 |

Their sum is $N_2=2.601$, so $\pi_2=0.520$. The weighted sum of the data is $0+0.119+1.5+5.716+6.874=14.209$, and $\mu_2=14.209/2.601=5.46$. For component 1, $N_1=2.399$ and the weighted sum is $17-14.209=2.791$, so $\mu_1=1.16$. The new variances are $1.97$ and $3.62$. The point $3$, which was shared equally, counts as half a point in each component: it holds $\mu_1$ above the average $0.5$ of $0$ and $1$, and $\mu_2$ below the average $6.5$ of $6$ and $7$.

A useful check applies to every M step. Since the responsibilities of a point sum to $1$, the weighted average $\sum_k\pi_k\mu_k$ must equal the plain mean of the data. Here $0.480\cdot1.164+0.520\cdot5.462=3.40$, and the data have mean $17/5=3.4$. A program that fails this test has an error in one of the two steps.

![Weighted component densities at the start, after one step and after 40 steps, with the first component dashed. The bar under each data point shows by its filled part the responsibility of the second component: the shared point 3 ends up in the first component, and the log-likelihood rises from −11.84 to −9.74.](../../../figures/machine-learning/classical-models/em-iterations.svg)

The following program continues.

```python
from math import exp, log, pi, sqrt

X = [0, 1, 3, 6, 7]
p, mu, var = [0.5, 0.5], [1, 5], [4, 4]

def joint(x, k):
    return p[k] * exp(-(x - mu[k]) ** 2 / (2 * var[k])) / sqrt(2 * pi * var[k])

for step in range(41):
    total = [joint(x, 0) + joint(x, 1) for x in X]
    r = [[joint(x, k) / s for x, s in zip(X, total)] for k in (0, 1)]
    if step in (0, 1, 2, 5, 40):
        print(step, round(sum(map(log, total)), 3), [round(m, 2) for m in mu],
              [round(v, 2) for v in var], round(r[1][2], 3))
    N = [sum(row) for row in r]
    p = [c / len(X) for c in N]
    mu = [sum(a * x for a, x in zip(r[k], X)) / N[k] for k in (0, 1)]
    var = [sum(a * (x - mu[k]) ** 2 for a, x in zip(r[k], X)) / N[k] for k in (0, 1)]
```

```output
0 -11.841 [1, 5] [4, 4] 0.5
1 -11.313 [1.16, 5.46] [1.97, 3.62] 0.449
2 -11.071 [1.06, 5.72] [1.32, 2.67] 0.427
5 -10.497 [1.24, 6.24] [1.48, 1.08] 0.02
40 -9.735 [1.33, 6.5] [1.56, 0.25] 0.0
```

The columns are the step, the log-likelihood, the means, the variances and the responsibility of component 2 for the point $3$. The limit is easy to interpret: the groups are nearly $\{0,1,3\}$, with mean $4/3$, and $\{6,7\}$, with mean $6.5$ and variance $0.25$.

## Why the likelihood never decreases

Let $q_i$ be any probability distribution over the labels of point $i$, positive for all $k$, and define

$$
\mathcal L(q,\theta)=\sum_i\sum_k q_i(k)\ln\frac{p(x_i,k\mid\theta)}{q_i(k)} .
$$

Since $p(x_i,k\mid\theta)=p(k\mid x_i,\theta)\,p(x_i\mid\theta)$, the logarithm splits into two parts, and

$$
\ell(\theta)=\mathcal L(q,\theta)+\sum_i D_\text{KL}\big(q_i\,\|\,p(\cdot\mid x_i,\theta)\big).
$$

The Kullback–Leibler divergence $D_\text{KL}(q\|p)=\sum_k q(k)\ln\frac{q(k)}{p(k)}$ is non-negative and is zero when $q=p$. So $\mathcal L$ is a lower bound on $\ell$. The E step chooses $q_i(k)=r_{ik}$, the posterior at the current $\theta$, which makes the bound touch: $\mathcal L(r,\theta)=\ell(\theta)$. The M step chooses $\theta'$ to maximise $\mathcal L(r,\cdot)$. Together,

$$
\ell(\theta')\ge\mathcal L(r,\theta')\ge\mathcal L(r,\theta)=\ell(\theta).
$$

It remains to see that the formulas above do maximise $\mathcal L$. The part that depends on $\theta$ is $\sum_{i,k}r_{ik}\big(\ln\pi_k+\ln\mathcal N(x_i\mid\mu_k,\Sigma_k)\big)$. The logarithm now acts on each Gaussian alone, and the problem separates into weighted versions of the usual Gaussian fit. In one dimension, the derivative in $\mu_k$ is $\sum_i r_{ik}(x_i-\mu_k)/\sigma_k^2$, which vanishes at the weighted mean; the derivative in $\sigma_k^2$ gives the weighted variance. Maximising $\sum_kN_k\ln\pi_k$ subject to $\sum_k\pi_k=1$ gives $N_k/\lambda=\pi_k$ with a Lagrange multiplier $\lambda=n$.

The argument needs only $\mathcal L(r,\theta')\ge\mathcal L(r,\theta)$, so an M step that merely improves the bound, without maximising it, is also safe. It does not say how fast the likelihood climbs. Progress can be slow when components overlap heavily, because the responsibilities then change little from step to step. In practice one stops when the gain in log-likelihood falls below a tolerance.

## K-means as a limiting case

Fix every covariance at $\sigma^2I$, with the same $\sigma$. The ratio of two responsibilities then contains $\exp\big((\|x-\mu_j\|^2-\|x-\mu_k\|^2)/2\sigma^2\big)$. As $\sigma\to0$ this tends to zero or infinity unless the distances are equal, so each point belongs wholly to the nearest mean, and the mean update becomes that of k-means. Free covariances also allow elongated and unequal clusters.

## Limits and common mistakes

- **A rising likelihood does not mean the best solution.** EM can stop at a local maximum or another stationary point, and the result depends on the start. Several starts are compared by their log-likelihood, and k-means often supplies the first one.
- **The likelihood is unbounded.** Put one mean exactly on a data point and let its variance shrink to zero: the density there grows without limit, while another component keeps the density at the other points positive. A minimum variance, or a small constant added to the diagonal of each covariance, prevents this collapse.
- **More components are not better evidence.** With good optimisation, extra components do not lower the training likelihood. $K$ should be chosen on [held-out data](../learning-foundations/model-evaluation-and-cross-validation.md) or with a penalty for the number of parameters.
- **Labels are arbitrary.** Exchanging components 1 and 2 gives the same density, so two runs must be matched before their components are compared.
- **Exponentials can underflow.** For distant points or many dimensions, compute logarithms of the terms and subtract the largest before exponentiating.

## Connections

The scheme is not special to Gaussians. It applies when a model would be easy to fit if some hidden variable were observed, and the bound $\mathcal L$ returns in the training of some [generative models](../neural-networks/generative-models.md). With observed labels and independent features, the same density is a form of the [naive Bayes classifier](naive-bayes-classifier.md). [Hierarchical and density-based methods](hierarchical-and-density-based-clustering.md) define clusters without a probability model.
