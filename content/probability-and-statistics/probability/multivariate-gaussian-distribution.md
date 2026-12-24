---
id: probability-and-statistics/probability/multivariate-gaussian-distribution
title: Multivariate Gaussian distribution
summary: The bell curve in several dimensions, its covariance ellipses, marginals and conditionals.
prerequisites: [probability-and-statistics/probability/joint-distributions-and-covariance, probability-and-statistics/probability/gaussian-distribution, algebra/linear-algebra/spectral-theorem]
tags: [probability, normal-distribution, covariance, linear-algebra]
aliases: [distribuzione normale multivariata, gaussiana multivariata, multivariate normal distribution]
references:
  - title: "Dive into Deep Learning: Gaussian Process Inference"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_gaussian-processes/gp-inference.md
    license: CC-BY-SA-4.0
    note: Checked the conditional mean and covariance formulas for a jointly Gaussian vector in block form.
  - title: "Dive into Deep Learning: Probability and Statistics"
    author: Zhang, Lipton, Li, Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_preliminaries/probability.md
    license: CC-BY-SA-4.0
    note: Checked the definition of the covariance matrix and the variance of a linear combination.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many quantities come in groups that vary together: the height and weight of a person, the two coordinates of a measured position, the temperatures at a hundred weather stations. The multivariate Gaussian is the standard model for such vectors. In one dimension the [Gaussian](gaussian-distribution.md) is a bell described by a centre and a width. In several dimensions it is a cloud of points described by a centre and an ellipsoid, whose tilt says which components rise and fall together.

It is popular for a practical reason too. Take a subset of the components, form linear combinations, or learn the value of some components: the result is Gaussian again each time, and its parameters come from matrix algebra instead of integrals.

## Building it from independent pieces

Let $Z = (Z_1, \dots, Z_k)$ have independent standard normal components. A random vector $X$ in $\mathbb R^n$ is **multivariate Gaussian** if it can be written as

$$
X = \mu + AZ
$$

for some fixed vector $\mu \in \mathbb R^n$ and some fixed $n \times k$ matrix $A$. The construction stretches, rotates and shifts a round cloud.

The mean of $X$ is $\mu$. Its covariance matrix, whose entry $(i, j)$ is $\operatorname{Cov}(X_i, X_j)$, is

$$
\Sigma = E\big[(X - \mu)(X - \mu)^\top\big] = A\,E[ZZ^\top]\,A^\top = AA^\top,
$$

because $E[ZZ^\top]$ is the identity. The matrix $\Sigma$ is symmetric, and $v^\top\Sigma v = |A^\top v|^2 \ge 0$ for every $v$. This number is the variance of $v \cdot X$. Different matrices $A$ with the same $AA^\top$ give the same distribution. The reason is a fact of linear algebra, used here without proof: once the narrower matrix is padded with zero columns, which changes nothing in $AZ$, the two differ by an orthogonal factor, $A' = AQ$. The density of $Z$ depends only on $|z|$, so $QZ$ is distributed like $Z$, and $A'Z = A(QZ)$ like $AZ$. We therefore write $X \sim \mathcal N(\mu, \Sigma)$.

## The density

Suppose $\Sigma$ is invertible. We may then take $A$ square and invertible, for instance the symmetric square root of $\Sigma$. The density of $Z$ is the product of $n$ one-dimensional densities, $(2\pi)^{-n/2} e^{-|z|^2/2}$. Substitute $z = A^{-1}(x - \mu)$. The change of variables divides the density by $|\det A| = \sqrt{\det\Sigma}$, and

$$
|z|^2 = (x - \mu)^\top (A^{-1})^\top A^{-1}(x - \mu) = (x - \mu)^\top \Sigma^{-1}(x - \mu).
$$

Hence

$$
f(x) = \frac{1}{(2\pi)^{n/2}\sqrt{\det\Sigma}}\,\exp\!\left(-\tfrac12 (x - \mu)^\top\Sigma^{-1}(x - \mu)\right).
$$

For $n = 1$ and $\Sigma = \sigma^2$ this is the familiar bell curve. If $\Sigma$ is singular there is no density: the whole distribution lies in a line, plane or other subspace of lower dimension, shifted by $\mu$.

## Covariance ellipses

The density is constant where the quadratic form $(x - \mu)^\top\Sigma^{-1}(x - \mu)$ is constant, say $c^2$. By the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md), $\Sigma$ has orthonormal eigenvectors $u_1, \dots, u_n$ with eigenvalues $\lambda_i > 0$. In the coordinates $y_i = u_i \cdot (x - \mu)$ the condition is

$$
\sum_i \frac{y_i^2}{\lambda_i} = c^2,
$$

an ellipsoid with axes along the eigenvectors and semi-axes $c\sqrt{\lambda_i}$. The eigenvectors are the directions in which the cloud decomposes into uncorrelated parts, and $\lambda_i$ is the variance along $u_i$.

How much probability is inside? In the plane, the region corresponds to $|z| \le c$, and integrating the round density in polar coordinates gives

$$
\int_0^c r\,e^{-r^2/2}\,\dd r = 1 - e^{-c^2/2}.
$$

So the ellipse with $c = 1$ holds 39.3% of the probability and the one with $c = 2$ holds 86.5%. These are smaller than the 68% and 95% of the one-dimensional intervals.

## A worked example

Take

$$
\mu = \begin{pmatrix}1\\2\end{pmatrix}, \qquad \Sigma = \begin{pmatrix}5 & 2\\ 2 & 2\end{pmatrix}.
$$

The trace is 7 and the determinant is $10 - 4 = 6$, so the eigenvalues solve $\lambda^2 - 7\lambda + 6 = 0$: they are 6 and 1. The eigenvectors are $(2, 1)/\sqrt5$ and $(-1, 2)/\sqrt5$; indeed $\Sigma(2, 1)^\top = (12, 6)^\top$. The ellipse with $c = 1$ has semi-axes $\sqrt6 \approx 2.45$ along the first direction and 1 along the second. The correlation is $2/\sqrt{5 \cdot 2} \approx 0.63$.

![Three hundred simulated points of the example with the ellipses for c = 1 and c = 2. The arrows are the semi-axes of the inner ellipse, along the eigenvectors of the covariance matrix. The dashed line is the conditional mean of the second component given the first, and it is less steep than the long axis.](../../../figures/probability-and-statistics/probability/gaussian-covariance-ellipses.svg)

## Marginals and linear combinations

If $X = \mu + AZ$ and $B$ is a matrix with $n$ columns, then $BX = B\mu + (BA)Z$ has the form required by the definition. So

$$
BX \sim \mathcal N(B\mu,\; B\Sigma B^\top).
$$

Choosing for $B$ rows of the identity matrix picks out components. The marginal distribution of some components is therefore Gaussian, with the corresponding entries of $\mu$ and the corresponding block of $\Sigma$. In the example $X_1 \sim \mathcal N(1, 5)$ and $X_2 \sim \mathcal N(2, 2)$. With $B = (1, -1)$, the difference $X_1 - X_2$ has mean $-1$ and variance $5 - 2 \cdot 2 + 2 = 3$.

## Uncorrelated parts are independent

Split $X$ into two blocks $X_a$ and $X_b$ whose covariance block $\Sigma_{ab}$ is zero. If $\Sigma$ is invertible, $\Sigma^{-1}$ is block diagonal as well, the quadratic form is a sum of one term in $x_a$ and one in $x_b$, and the density factorises. The blocks are independent. The result also holds for singular $\Sigma$: independent $\mathcal N(\mu_a, \Sigma_{aa})$ and $\mathcal N(\mu_b, \Sigma_{bb})$ vectors together form a Gaussian vector with this same mean and covariance, and those two determine the distribution. For general random variables, zero covariance does not imply independence.

## Conditionals

Now suppose $X_a$ is observed and $\Sigma_{aa}$ is invertible. What is the distribution of $X_b$? Subtract from $X_b$ the multiple of $X_a$ that removes the correlation. Let $K = \Sigma_{ba}\Sigma_{aa}^{-1}$ and $R = X_b - KX_a$. Then

$$
\operatorname{Cov}(R, X_a) = \Sigma_{ba} - K\Sigma_{aa} = 0 .
$$

The pair $(X_a, R)$ is a linear function of $X$, so it is Gaussian, and by the previous section $R$ is independent of $X_a$. Learning $X_a = x_a$ leaves the distribution of $R$ unchanged, and $X_b = R + Kx_a$ is $R$ shifted by a constant. Therefore $X_b$ given $X_a = x_a$ is Gaussian with

$$
\mu_{b|a} = \mu_b + \Sigma_{ba}\Sigma_{aa}^{-1}(x_a - \mu_a), \qquad
\Sigma_{b|a} = \Sigma_{bb} - \Sigma_{ba}\Sigma_{aa}^{-1}\Sigma_{ab}.
$$

The mean moves linearly with the observation. The covariance does not depend on the observed value at all.

In the example, observing $X_1 = 6$ gives $X_2$ the mean $2 + \tfrac25(6 - 1) = 4$ and the variance $2 - \tfrac{4}{5} = 1.2$, down from 2. The other way round, $X_1$ given $X_2 = x_2$ has mean $1 + (x_2 - 2)$ and variance $5 - 2 = 3$. As a check, with $\Sigma_{ab} = 0$ the formulas return the marginal, since the observation carries no information.

## Common mistakes

Gaussian marginals do not make a joint Gaussian. Let $X$ be standard normal and $S = \pm1$ an independent fair sign. Then $SX$ is standard normal and uncorrelated with $X$, but $X + SX$ equals 0 with probability $1/2$, which is impossible for a Gaussian variable unless it is constant. The two are also clearly dependent, since $|SX| = |X|$.

The conditional mean line is not the long axis of the ellipse. In the example the line has slope $0.4$ and the axis slope $0.5$. The line minimises vertical squared distances, the axis perpendicular ones.

Finally, the entries of $\Sigma^{-1}$ are not reciprocals of the entries of $\Sigma$. The diagonal entry $(\Sigma^{-1})_{22} = 5/6$ in the example is the reciprocal of the conditional variance $1.2$, not of the marginal variance 2.

## Where it leads

The linear conditional mean is the population version of linear regression, and finding the axes of the ellipsoid from data is principal component analysis. A Gaussian process applies the conditional formulas to the values of an unknown function, and the Kalman filter applies them again at each time step.
