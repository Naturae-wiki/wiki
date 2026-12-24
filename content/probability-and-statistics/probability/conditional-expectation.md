---
id: probability-and-statistics/probability/conditional-expectation
title: Conditional expectation
summary: The best prediction of one variable from another, and the laws of total expectation and total variance.
prerequisites: [probability-and-statistics/probability/joint-distributions-and-covariance]
tags: [probability, expectation, prediction]
aliases: [valore atteso condizionato, speranza condizionata, conditional mean]
references:
  - title: "Dive into Deep Learning: Linear Regression"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-regression/linear-regression.md
    license: CC-BY-SA-4.0
    note: Checked that regression models the conditional mean of the target given the features.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Before you know anything, the best guess for an uncertain number is its mean, if errors are judged by their square. Once you learn something related, the guess should change: knowing that a person is tall raises the weight you would predict. The conditional expectation is the mean recomputed with the new information. Since the information is itself random before you see it, the updated mean is a random variable too, a function of whatever will be observed.

That double role, a number for each observed value and a random variable overall, is the source both of its usefulness and of most confusion about it.

## Definition

Let $X$ and $Y$ be discrete with joint probabilities $p(x, y)$, and let $x$ be a value with $P(X = x) > 0$. The conditional expectation of $Y$ given $X = x$ is the mean of the conditional distribution:

$$
E[Y \mid X = x] = \sum_y y\,P(Y = y \mid X = x) = \frac{\sum_y y\,p(x, y)}{P(X = x)}.
$$

With a joint density $f(x, y)$, sums become integrals and the denominator is the marginal density $f_X(x)$, where it is positive. We assume throughout that $E|Y|$ is finite.

The result depends on $x$, so it defines a function $g(x) = E[Y \mid X = x]$. Applying this function to the random variable $X$ gives the random variable

$$
E[Y \mid X] = g(X).
$$

So $E[Y \mid X = 3]$ is a number, and $E[Y \mid X]$ is a variable whose value becomes known when $X$ does. If $X$ and $Y$ are independent, the conditional distribution equals the marginal one, and $E[Y \mid X]$ is the constant $E[Y]$. At the other extreme $E[Y \mid Y] = Y$.

## A two-stage example

Roll a fair die to get $N$, then toss $N$ fair coins and count the heads $H$. Given $N = n$, the number of heads is binomial with mean $n/2$ and variance $n/4$. Hence $E[H \mid N = n] = n/2$, and as a random variable

$$
E[H \mid N] = \frac N2,
$$

which takes the values $0.5, 1, \dots, 3$, each with probability $1/6$.

The reverse prediction is not found by inverting this line. Suppose no head appeared. Then $P(N = n, H = 0) = \tfrac16 2^{-n}$, and

$$
E[N \mid H = 0] = \frac{\sum_{n=1}^6 n\,2^{-n}}{\sum_{n=1}^6 2^{-n}} = \frac{120/64}{63/64} = \frac{40}{21} \approx 1.90,
$$

while solving $n/2 = 0$ would give the impossible value 0. The two conditional expectations answer different questions, each averaging over its own slice of the joint distribution.

![Joint distribution of the die roll N and the number of heads H: the area of each disc is proportional to the probability. Squares mark the mean of H in each column, which lie on the line n/2; diamonds mark the mean of N in each row, which lie on a different curve.](../../../figures/probability-and-statistics/probability/die-coins-conditional-means.svg)

## The law of total expectation

Averaging the conditional means, weighted by how likely each condition is, gives back the plain mean:

$$
E\big[E[Y \mid X]\big] = E[Y].
$$

In the discrete case the proof is one line of regrouping, allowed because $E|Y|$ is finite:

$$
\sum_x P(X = x)\,\frac{\sum_y y\,p(x, y)}{P(X = x)} = \sum_y y\sum_x p(x, y) = \sum_y y\,P(Y = y) = E[Y].
$$

For the dice and coins, $E[H] = E[N/2] = 3.5/2 = 1.75$, without ever finding the distribution of $H$. This is the usual way to handle quantities produced in stages: condition on the first stage, compute the easy mean, then average.

The same regrouping proves a more general statement. Once $X$ is known, any function $h(X)$ behaves like a constant, so $E[h(X)Y \mid X] = h(X)\,E[Y \mid X]$. Taking expectations, whenever the products have finite means,

$$
E[h(X)\,Y] = E\big[h(X)\,E[Y \mid X]\big].
$$

Equivalently, the prediction error $Y - E[Y \mid X]$ has mean zero when multiplied by any function of $X$. Nothing in $X$ can explain the average of what is left over.

## Why it is the best prediction

Suppose $E[Y^2]$ is finite and we want a function $h$ such that $h(X)$ is close to $Y$ in mean square. We may assume that $E[h(X)^2]$ is finite, since otherwise the mean squared error is infinite. Write $g(X) = E[Y \mid X]$ and split the error:

$$
Y - h(X) = \big(Y - g(X)\big) + \big(g(X) - h(X)\big).
$$

Square and take expectations. The cross term is $2E\big[(Y - g(X))(g(X) - h(X))\big]$. Its second factor is a function of $X$, so by the property just proved it vanishes. What remains is

$$
E\big[(Y - h(X))^2\big] = E\big[(Y - g(X))^2\big] + E\big[(g(X) - h(X))^2\big].
$$

The first term does not depend on $h$ and the second is non-negative, equal to zero when $h(X) = g(X)$ with probability 1. So among all functions of $X$, linear or not, $E[Y \mid X]$ has the smallest mean squared error. The formula is Pythagoras' theorem: $Y - g(X)$ is perpendicular to every function of $X$ with finite second moment, with $E[UV]$ in the role of the scalar product, and $g(X)$ is the projection of $Y$.

"Best" refers to squared error. If the loss is the absolute error, a conditional median is optimal instead.

## The law of total variance

Define $\operatorname{Var}(Y \mid X)$ as the variance of the conditional distribution, again a function of $X$. Take $h$ to be the constant $E[Y]$ in the identity above. The left side becomes $\operatorname{Var}(Y)$. The first term on the right is the average of the conditional variance. The second is the variance of $g(X)$, since $g(X)$ has mean $E[Y]$. Thus

$$
\operatorname{Var}(Y) = E\big[\operatorname{Var}(Y \mid X)\big] + \operatorname{Var}\big(E[Y \mid X]\big).
$$

The total variance is the average spread within the groups defined by $X$ plus the spread between the group means. In the example,

$$
\operatorname{Var}(H) = E\!\left[\frac N4\right] + \operatorname{Var}\!\left(\frac N2\right) = \frac{7}{8} + \frac14\cdot\frac{35}{12} = \frac{77}{48} \approx 1.604 .
$$

The first part, 0.875, is due to the coins and the second, about 0.729, to the die. Knowing the die removes on average 45% of the variance. The full enumeration confirms the numbers:

```python
from fractions import Fraction as F
from math import comb
p = {(n, h): F(comb(n, h), 6 * 2**n) for n in range(1, 7) for h in range(n + 1)}
mean = sum(h * q for (n, h), q in p.items())
var = sum(h * h * q for (n, h), q in p.items()) - mean**2
print(mean, var)
for h in range(7):
    row = sum(q for (n, k), q in p.items() if k == h)
    print(h, round(float(sum(n * q for (n, k), q in p.items() if k == h) / row), 3))
```

```output
7/4 77/48
0 1.905
1 2.65
2 3.939
3 4.812
4 5.379
5 5.75
6 6.0
```

The rows after the first list $E[N \mid H = h]$. As a check at the end of the range, six heads are possible only with $N = 6$, and the program returns exactly 6.

Two limiting cases test the formula. If $X$ and $Y$ are independent, the group means are all equal and the second term is zero. If $Y$ is a function of $X$, there is no spread within groups and the first term is zero.

## Common mistakes

Dropping the between-group term is the most frequent error: $E[\operatorname{Var}(Y \mid X)]$ alone underestimates the variance unless the group means coincide.

Averaging group means without weights is another. Suppose a class of 10 students has mean mark 8 and a class of 30 has mean mark 6. The overall mean is $(10 \cdot 8 + 30 \cdot 6)/40 = 6.5$, not 7. The weights are the probabilities $P(X = x)$.

A constant conditional mean does not imply independence. If $Y$ is $\pm X$ with a fair random sign, independent of $X$, and $|X|$ is not constant, then $E[Y \mid X] = 0$ whatever $X$ is, yet $|Y| = |X|$. A constant conditional mean does imply zero covariance, provided the second moments are finite, but zero covariance does not imply a constant conditional mean.

Finally, a conditional expectation describes association. That $E[Y \mid X = x]$ grows with $x$ does not say that raising $X$ by intervention would raise $Y$.

## Where it leads

Regression, in statistics and in machine learning, is the task of estimating the function $E[Y \mid X = x]$ from data; linear regression assumes that it is a linear function of the features. For jointly Gaussian variables that assumption holds exactly, as shown for the [multivariate Gaussian distribution](multivariate-gaussian-distribution.md). In [Markov chains](../stochastic-processes/markov-chains.md), conditioning on the first step turns expected waiting times into linear equations, and the same idea underlies the Bellman equation for decision problems.
