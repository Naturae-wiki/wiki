---
id: machine-learning/learning-foundations/statistical-learning-theory
title: Statistical learning theory
summary: How many examples are enough to trust what was learned, with uniform convergence and the VC dimension.
prerequisites: [machine-learning/learning-foundations/overfitting-and-regularisation, probability-and-statistics/probability/concentration-inequalities]
tags: [machine-learning, learning-theory, generalisation]
aliases: [teoria statistica dell'apprendimento, dimensione di Vapnik-Chervonenkis, VC dimension]
references:
  - title: "Dive into Deep Learning, Generalization in Classification"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-classification/generalization-classification.md
    license: CC-BY-SA-4.0
    note: Checked Hoeffding's bound for one classifier, uniform convergence, the VC dimension of linear models and the form of the VC bound.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A classifier that makes few mistakes on its training examples may have found a pattern or may have memorised accidents. A held-out test set tells the two apart afterwards. Statistical learning theory asks a question that comes before: for which families of classifiers, and with how many examples, does a low training error guarantee a low error on new examples? The answer depends on how many different things the family is able to say about a finite set of points. A family that can produce every possible labelling will also fit pure noise, so its success on the training set is no evidence.

## Two errors and the gap between them

Examples $(x_1,y_1),\dots,(x_n,y_n)$ are drawn independently from one unknown distribution $P$, with labels in $\{0,1\}$. A classifier $h$ has a **true error** and a **training error**:

$$
R(h) = P\big(h(x)\ne y\big), \qquad \hat R(h) = \frac1n\sum_{i=1}^n \mathbf 1[h(x_i)\ne y_i].
$$

For one classifier fixed before seeing the data, $n\hat R(h)$ counts independent events of probability $R(h)$, and Hoeffding's inequality gives

$$
P\big(|\hat R(h)-R(h)| > \varepsilon\big) \le 2e^{-2n\varepsilon^2}.
$$

This does not cover the classifier that learning returns. That one was selected because its training error is low, so its errors on the training examples are no longer independent trials. The remedy is to control all candidates at once.

## Uniform convergence for a finite class

Let $H$ be a finite set of classifiers chosen before the data. The event that some $h\in H$ has a gap above $\varepsilon$ is a union of $|H|$ events, so its probability is at most the sum of theirs:

$$
P\Big(\max_{h\in H}|\hat R(h)-R(h)| > \varepsilon\Big) \le 2|H|e^{-2n\varepsilon^2}.
$$

Requiring the right side to be at most $\delta$ and solving for $n$ gives a sufficient sample size:

$$
n \ge \frac{1}{2\varepsilon^2}\ln\frac{2|H|}{\delta}.
$$

On the event that all gaps are at most $\varepsilon$, minimising the training error is nearly optimal. Let $\hat h$ minimise $\hat R$ and $h^*$ minimise $R$ over $H$. Then

$$
R(\hat h) \le \hat R(\hat h)+\varepsilon \le \hat R(h^*)+\varepsilon \le R(h^*)+2\varepsilon.
$$

The outer steps use the uniform bound, and the middle one uses the choice of $\hat h$.

**Example.** Take $\varepsilon=\delta=0.05$. For one fixed classifier, $n \ge 200\ln 40 = 737.8$, so 738 examples suffice. For $|H|=1000$, $n\ge 200\ln 40000 = 2119.3$, so 2,120 suffice. A thousand times more candidates cost about three times more data, because the size enters through a logarithm. With a million candidates the number is 3,501.

## Counting behaviours instead of classifiers

A threshold on the real line can sit at infinitely many places, so $|H|$ is useless. On $n$ given points, though, infinitely many classifiers produce only finitely many label patterns. The **growth function** $\Pi_H(n)$ is the largest number of patterns that $H$ realises on any $n$ points. It is at most $2^n$. The class **shatters** a set of points if it realises every pattern on it, and the **VC dimension** is the size of the largest shattered set, or infinity if there is no largest.

Consider intervals on the line, which label points inside as $1$ and outside as $0$. Two distinct points can be labelled in all four ways. Three points cannot: the pattern $1,0,1$ would need an interval that contains the outer points but not the middle one. The VC dimension is therefore $2$. On $n$ distinct points the nonempty patterns are blocks of consecutive points, one for each choice of first and last, which makes $n(n+1)/2$; the empty pattern adds one. For $n=4$ this gives $11$ of the $16$ patterns.

![Number of label patterns that intervals realise on n distinct points, compared with all patterns, on a logarithmic scale. The curves agree up to n = 2, the VC dimension, and then separate: at n = 12 the intervals produce 79 patterns out of 4096.](../../../figures/machine-learning/learning-foundations/interval-growth.svg)

## Why the growth becomes polynomial

The figure shows a general fact, the Sauer–Shelah lemma. If the VC dimension is $d$, then

$$
\Pi_H(n) \le \sum_{i=0}^{d}\binom ni \le \Big(\frac{en}{d}\Big)^d \quad\text{for } n\ge d\ge 1 .
$$

For the first inequality, let $N(n,d)$ be the largest possible number of patterns on $n$ points when no set of more than $d$ points is shattered. Remove the last point $x$. Let $A$ be the set of patterns that remain on the first $n-1$ points, and $B\subseteq A$ those that could be extended at $x$ both by $0$ and by $1$. The original number of patterns is $|A|+|B|$. The set $A$ shatters at most $d$ points. If $B$ shatters a set, the original family shatters that set together with $x$, so $B$ shatters at most $d-1$ points. Hence $N(n,d)\le N(n-1,d)+N(n-1,d-1)$. The binomial sums satisfy this recurrence with equality, by Pascal's rule, and agree at the boundary cases $d=0$, where only one pattern is possible, and $n=0$. Induction on $n$ finishes the proof. For intervals the sum is $1+n+n(n-1)/2$, exactly the count above. The second inequality holds because $(n/d)^{d-i}\ge 1$ for $i\le d\le n$, so the sum is at most $(n/d)^d\sum_i\binom ni (d/n)^i \le (n/d)^d(1+d/n)^n \le (n/d)^d e^d$.

## The VC bound

Under the usual measurability conditions, Vapnik and Chervonenkis's result can be stated in this form: with probability at least $1-\delta$, simultaneously for every $h\in H$,

$$
|\hat R(h)-R(h)| \le \sqrt{\frac8n\ln\frac{4\,\Pi_H(2n)}{\delta}} .
$$

We state it without proof; here is the mechanism, without the constants. Imagine a second, independent sample of $n$ examples. If the training error of some $h$ is far from the truth, it is probably also far from the error on the second sample. That comparison involves only the $2n$ drawn points, on which $H$ has at most $\Pi_H(2n)$ behaviours. Swapping examples between the two samples at random does not change their distribution, and for one behaviour such swaps rarely produce a large difference. A union bound over the behaviours then works as in the finite case.

With VC dimension $d$, the logarithm grows like $d\ln(n/d)$, so the bound tends to zero as $n$ grows. The following lines evaluate it with the Sauer–Shelah estimate and $\delta=0.05$.

```python
from math import e, log, sqrt

def vc_gap(d, n, delta=0.05):
    return sqrt(8 / n * (log(4 / delta) + d * log(2 * e * n / d)))

for d in (1, 3, 11):
    print(d, [round(vc_gap(d, n), 3) for n in (1000, 10000, 100000)])
```

```output
1 [0.322, 0.111, 0.038]
3 [0.464, 0.164, 0.057]
11 [0.762, 0.28, 0.099]
```

The value $d=3$ belongs to linear classifiers in the plane. In general, half-spaces in $\mathbb R^m$ have VC dimension $m+1$, so $d=11$ corresponds to ten features.

## Reading the bound correctly

The guarantee is a worst case over all distributions, and the numbers show it: a thousand examples and ten features allow a gap of $0.76$, which says little. Real gaps are often much smaller. The theory is more useful for the form of the dependence than for the constants.

If the VC dimension is infinite, no bound of this kind holds uniformly over all distributions. The rule that memorises the training set and answers $0$ elsewhere illustrates the danger: with distinct inputs from a continuous distribution its training error is $0$, whatever its true error.

Frequent misreadings are these.

- The VC dimension is not the number of parameters. The one-parameter family that labels $x$ by the sign of $\sin(ax)$ has infinite VC dimension.
- VC dimension $d$ means that some set of $d$ points is shattered, not that every such set is. Three collinear points are not shattered by lines in the plane.
- The guarantee concerns independent examples from the distribution used later. It says nothing if that distribution changes.
- The class must be fixed before looking at the data. Trying one class after another enlarges the effective class.

## Connections

The trade-off in [overfitting and regularisation](overfitting-and-regularisation.md) appears here as an inequality: a richer class can lower $R(h^*)$ but widens the gap. The theory also justifies the [minimisation of empirical risk](supervised-learning.md) for classes of finite VC dimension. Large neural networks often generalise well although they can fit random labels, which bounds based only on the size of the class do not explain; [held-out evaluation](model-evaluation-and-cross-validation.md) remains the practical check.
