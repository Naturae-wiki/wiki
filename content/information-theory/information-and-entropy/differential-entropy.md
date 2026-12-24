---
id: information-theory/information-and-entropy/differential-entropy
title: Differential entropy
summary: Entropy for continuous variables, how it differs from the discrete case, and why the Gaussian maximises it.
prerequisites: [information-theory/information-and-entropy/relative-entropy, probability-and-statistics/probability/gaussian-distribution]
tags: [information-theory, entropy, continuous-distributions]
aliases: [entropia differenziale, entropia continua]
references:
  - title: "Information Theory (Dive into Deep Learning, appendix)"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/information-theory.md
    license: CC-BY-SA-4.0
    note: Checked the definition for a density, that it can be negative, and the cross-entropy inequality. The Gaussian maximum is proved here.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A voltage or a height is a real number, and writing a real number exactly takes infinitely many digits. Its entropy in the discrete sense is therefore infinite, whatever its probability density. Yet a voltage known to lie between $0$ and $1$ mV is clearly less uncertain than one between $0$ and $1$ V. Differential entropy captures that comparison. It replaces the sum in the definition of entropy by an integral, and gives a finite number that says how spread out a density is. The number behaves like entropy in many formulas, but it is not a count of bits: it can be negative, and it changes with the unit of measurement.

## Definition

Let $X$ be a random variable with probability density $p$. Its **differential entropy** is

$$
h(X) = -\int p(x)\log_2 p(x)\,\dd x
$$

taken over the values where $p(x)>0$, whenever the integral exists. The result is in bits; using the natural logarithm gives nats. A small $h$ is written to distinguish it from the discrete entropy $H$.

For a uniform density on an interval of length $a$ we have $p=1/a$, and

$$
h(X) = \int_0^a \frac1a\log_2 a\,\dd x = \log_2 a
$$

With $a=8$ this is $3$ bits, with $a=1$ it is $0$, and with $a=\tfrac14$ it is $-2$. A negative value is possible because a density, unlike a probability, may exceed $1$. As the interval shrinks to a point, $h$ tends to $-\infty$.

## What the number means

Round $X$ to a grid of cells of width $\Delta$, and let $X_\Delta$ be the index of the cell. This is a discrete variable with an ordinary entropy. How are the two related?

**Theorem.** If $p$ is continuous on a bounded interval and zero outside it, then $H(X_\Delta)-\log_2\frac1\Delta\to h(X)$ as $\Delta\to0$.

*Proof.* By the mean value theorem for integrals, cell $i$ contains a point $x_i$ where the density equals its average over the cell, so the probability of the cell is exactly $p(x_i)\Delta$. Then

$$
H(X_\Delta) = -\sum_i p(x_i)\Delta\log_2\big(p(x_i)\Delta\big) = -\sum_i p(x_i)\log_2 p(x_i)\,\Delta \;-\; \log_2\Delta\sum_i p(x_i)\Delta
$$

The last sum is the total probability, $1$. The first is a Riemann sum of the function $-p\log_2p$, which is continuous if we give it the value $0$ where $p=0$, so it converges to $h(X)$. (Cells cut by the ends of the interval contribute a vanishing amount.) $\blacksquare$

The same limit holds for well-behaved densities on the whole line, such as the Gaussian. So a value recorded with $k$ binary places, $\Delta=2^{-k}$, has entropy of about $h(X)+k$ bits. Differential entropy is the part that depends on the distribution, after the part that depends on the precision has been removed. The term $k$ grows without limit, and this is the infinity mentioned at the start.

![Left: three densities with variance 1. Right: the entropy after rounding to cells of width one over two to the k. Every extra binary place adds about one bit, so the three curves become parallel lines, and the vertical distance between them is the difference of their differential entropies. The circles mark the limiting line of the Gaussian.](../../../figures/information-theory/information-and-entropy/quantised-densities.svg)

## Shifts, scales and units

If $Y=X+c$, the density is only displaced and $h(Y)=h(X)$. If $Y=aX$ with $a\ne0$, the density of $Y$ is $p(y/a)/|a|$, and substituting it gives

$$
h(aX) = -\int \frac{p(y/a)}{|a|}\log_2\frac{p(y/a)}{|a|}\,\dd y = h(X)+\log_2|a|
$$

A length measured in millimetres rather than metres has $\log_2 1000\approx9.97$ bits more differential entropy, though nothing physical has changed. The discrete entropy does not react to such a change, since it depends only on the probabilities and not on the labels of the values.

This dependence cancels in differences. If $p$ and $q$ are two densities, the relative entropy $D(p\,\|\,q)=\int p\log_2(p/q)\,\dd x$ contains a ratio, and the factor $|a|$ disappears. The mutual information $I(X;Y)=h(X)-h(X\mid Y)$ is unchanged for the same reason. These two quantities keep in the continuous case the meaning they have in the discrete one, and both are still non-negative.

## The Gaussian has the largest entropy

Take a Gaussian density $g$ with mean $\mu$ and variance $\sigma^2$. Then $-\ln g(x)=\tfrac12\ln(2\pi\sigma^2)+(x-\mu)^2/(2\sigma^2)$. The average of $(x-\mu)^2$ is $\sigma^2$, so the last term averages to $\tfrac12=\tfrac12\ln e$, and in bits

$$
h(g)=\tfrac12\log_2(2\pi e\sigma^2)
$$

**Theorem.** Among all densities with variance $\sigma^2$, the Gaussian has the largest differential entropy.

*Proof.* Let $p$ have mean $\mu$ and variance $\sigma^2$, and let $g$ be the Gaussian with the same mean and variance. Relative entropy is not negative; for densities this follows from $\ln t\le t-1$ exactly as for sums. Hence

$$
0 \le D(p\,\|\,g) = -h(p) - \int p(x)\log_2 g(x)\,\dd x
$$

Now $\log_2g$ is a polynomial of degree two in $x$. Its average depends only on the mean and the variance, and these are the same for $p$ and for $g$. So the integral equals $\int g\log_2g\,\dd x=-h(g)$, and the inequality becomes $h(p)\le h(g)$. Equality requires $D(p\,\|\,g)=0$, that is $p=g$ apart from a set of zero length. $\blacksquare$

The proof also measures the shortfall: $h(g)-h(p)=D(p\,\|\,g)$. The constraint matters. If instead the variable is confined to an interval of length $a$, comparing with the uniform density in the same way shows that the maximum is $\log_2a$, reached by the uniform. With no constraint at all there is no maximum, since stretching a density increases $h$ without limit.

## Worked example: three densities of variance 1

A uniform density of width $a$ has variance $a^2/12$, so variance $1$ needs $a=\sqrt{12}$. A Laplace density $e^{-|x|/s}/(2s)$ has variance $2s^2$, so $s=1/\sqrt2$; its entropy is $\log_2(2s)+\log_2e$, because $|x|/s$ has average $1$.

| density | differential entropy | bits |
|---|---|---|
| uniform | $\tfrac12\log_2 12$ | 1.792 |
| Laplace | $\log_2(e\sqrt2)$ | 1.943 |
| Gaussian | $\tfrac12\log_2(2\pi e)$ | 2.047 |

The Gaussian wins, as it must. Now compare with rounding: summing the exact probabilities of cells of width $\tfrac18$ gives an entropy of $5.048$ bits for the Gaussian, against the prediction $2.047+3=5.047$. For the Laplace density the sum gives $4.945$, against $4.943$.

Changing the standard deviation from $1$ to $2$ adds $\log_22=1$ bit to each entry. With $\sigma=0.1$ the Gaussian falls to $2.047-3.322=-1.275$ bits. At $\sigma^2=1/(2\pi e)\approx0.0585$ its entropy is exactly $0$, although the variable is far from certain.

## Common mistakes

- **Reading zero as certainty.** For a discrete variable $H=0$ means a known value. For a continuous one $h=0$ means as spread out as a uniform density of width $1$ in the chosen unit.
- **Comparing values in different units.** Convert first, or use relative entropy or mutual information.
- **Assuming that a function of $X$ cannot have more entropy.** That holds for discrete variables, but $h(2X)=h(X)+1$.
- **Using $h(X,X)=h(X)$.** The pair $(X,X)$ lies on a line in the plane, where no joint density exists, and its differential entropy is taken as $-\infty$.
- **Forgetting the constraint.** The Gaussian is the maximum for a given variance, and the uniform for a given interval.

## Connections

The page extends [Shannon entropy](shannon-entropy.md) to densities, and its main proof is one application of [relative entropy](relative-entropy.md). The maximum property explains why the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) is a cautious model when only a mean and a variance are known: it adds the least information beyond them, in the sense of entropy. In the Gaussian channel the same theorem has two uses, identifying the best signal for a given power and showing that Gaussian noise is the hardest kind of a given power.
