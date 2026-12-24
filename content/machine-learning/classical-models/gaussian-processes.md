---
id: machine-learning/classical-models/gaussian-processes
title: Gaussian processes
summary: Predicting functions with uncertainty from the assumption that nearby points have similar values.
prerequisites: [probability-and-statistics/probability/multivariate-gaussian-distribution, probability-and-statistics/statistics/bayesian-inference]
tags: [machine-learning, regression, bayesian-methods]
aliases: [processi gaussiani, regressione con processi gaussiani, kriging]
references:
  - title: "Dive into Deep Learning: Gaussian Processes"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_gaussian-processes/gp-inference.md
    license: CC-BY-SA-4.0
    note: Checked the RBF kernel, the joint distribution with noise, the predictive mean and variance, and the log marginal likelihood.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most regression methods choose a formula with a few parameters and fit the parameters. A Gaussian process starts from a weaker belief: the unknown function takes similar values at nearby points. That belief is written as a probability distribution over functions. Measuring the function at a few points rules out the functions that disagree, and what is left gives both a prediction at every other point and a statement of how uncertain it is. Close to the data the remaining functions agree and the uncertainty is small; far away they spread out again.

## A distribution over functions

A Gaussian process is a collection of random variables $f(x)$, one for each input $x$, such that any finite number of them, $f(x_1), \dots, f(x_n)$, have a joint [multivariate Gaussian distribution](../../probability-and-statistics/probability/multivariate-gaussian-distribution.md). It is specified by a mean function $m(x)$ and a covariance function, or kernel, $k(x, x') = \operatorname{Cov}(f(x), f(x'))$. We take $m = 0$, which costs little: a known mean can be subtracted from the data and added back at the end.

The kernel holds the assumption about similarity. A common choice is the squared exponential, also called the RBF kernel:

$$
k(x, x') = a^2 \exp\left(-\frac{(x - x')^2}{2\ell^2}\right)
$$

Here $a^2$ is the variance of $f$ at any one point and $\ell$ is the length scale, the distance over which values stay strongly related. At distance $\ell$ the correlation is $e^{-1/2} \approx 0.61$; at $3\ell$ it is $e^{-9/2} \approx 0.01$.

Not every function of two points can serve. For any points $x_i$ and any numbers $c_i$, the variance of $\sum_i c_i f(x_i)$ is $\sum_{i,j} c_i c_j k(x_i, x_j)$, and a variance cannot be negative. A kernel must therefore be symmetric and give positive semidefinite matrices for every choice of points.

A familiar model fits the definition. If $f(x) = w_0 + w_1 x$ with independent standard Gaussian weights, every set of values is jointly Gaussian with $k(x, x') = 1 + x x'$. Bayesian linear regression is thus a Gaussian process whose sample functions are straight lines.

## Conditioning on data

Suppose we record $y_i = f(x_i) + \varepsilon_i$ with independent Gaussian noise of variance $\sigma^2$. Let $K$ be the matrix of entries $k(x_i, x_j)$, and let $k_*$ be the vector of entries $k(x_i, x_*)$ for a new input $x_*$. Noise is independent of $f$, so it adds to the diagonal alone:

$$
\operatorname{Cov}(y) = K + \sigma^2 I = C, \qquad \operatorname{Cov}(y, f(x_*)) = k_*
$$

Assume $C$ is invertible, which $\sigma^2 > 0$ guarantees. Look for weights $w$ that make the leftover $r = f(x_*) - w^\top y$ uncorrelated with the data. Its covariance with $y$ is $k_* - C w$, which vanishes for $w = C^{-1} k_*$. All these variables are jointly Gaussian, so uncorrelated means independent: once $y$ is known, $r$ keeps its own mean, zero, and its own variance, $k(x_*, x_*) - 2 w^\top k_* + w^\top C w$. Therefore $f(x_*)$ given $y$ is Gaussian with

$$
\text{mean} = k_*^\top C^{-1} y, \qquad \text{variance} = k(x_*, x_*) - k_*^\top C^{-1} k_*
$$

The mean is a weighted sum of the observed values. The variance is the prior variance minus what the data explain, so observations never increase it. It depends on where the measurements were made but not on the values found, provided the kernel and noise are held fixed. This is [Bayesian inference](../../probability-and-statistics/statistics/bayesian-inference.md) with a function as the unknown.

A new noisy measurement at $x_*$, as opposed to the function itself, has variance larger by $\sigma^2$.

## A worked example with two points

Take $a = \ell = 1$, no noise, and data $f(0) = 1$, $f(2) = 2$. Predict at $x_* = 1$. The covariances needed are $k(0, 2) = e^{-2} = 0.1353$ and $k(0, 1) = k(2, 1) = e^{-1/2} = 0.6065$, so

$$
C = \begin{pmatrix} 1 & 0.1353 \\ 0.1353 & 1 \end{pmatrix}, \qquad
k_* = \begin{pmatrix} 0.6065 \\ 0.6065 \end{pmatrix}
$$

By symmetry the two weights are equal, and $C w = k_*$ becomes $1.1353\, w = 0.6065$, so $w = 0.5342$. The mean is $0.5342 \times (1 + 2) = 1.603$. The variance is $1 - 2 \times 0.5342 \times 0.6065 = 0.352$, a standard deviation of $0.593$. A central interval with 95% probability is about $1.60 \pm 1.16$.

The mean is a little above $1.5$, the average of the two values. The method is not drawing a straight line between the points. It uses covariances with a prior mean of zero, and here the two weights add to $1.068$. Two high neighbours on either side make it plausible that the function rises between them, because with this length scale it tends to fall back to zero on the outer sides.

```python
import numpy as np

def kernel(a, b, length=1.0):
    return np.exp(-(a[:, None] - b[None, :]) ** 2 / (2 * length ** 2))

def predict(x, y, new, noise=0.0, length=1.0):
    C = kernel(x, x, length) + noise * np.eye(len(x))
    cross = kernel(new, x, length)
    mean = cross @ np.linalg.solve(C, y)
    var = 1 - np.sum(cross * np.linalg.solve(C, cross.T).T, axis=1)
    return mean, var

x, y = np.array([0.0, 2.0]), np.array([1.0, 2.0])
for noise in (0.0, 0.25):
    for new in (1.0, 2.5, 6.0):
        mean, var = predict(x, y, np.array([new]), noise)
        print(noise, new, f"{mean[0]:.3f} {var[0] ** 0.5:.3f}")
```

```output
0.0 1.0 1.603 0.593
0.0 2.5 1.709 0.464
0.0 6.0 0.001 1.000
0.25 1.0 1.313 0.685
0.25 2.5 1.379 0.612
0.25 6.0 0.001 1.000
```

Two limiting cases can be read off. Without noise, setting $x_*$ to a data point makes $k_*$ a column of $C$, so $w$ picks out that observation: the mean equals the measured value and the variance is zero. Far from all data $k_*$ tends to zero, and the prediction returns to the prior, mean $0$ and variance $a^2$.

![Prediction from the two noise-free points of the example for three length scales: the line is the predictive mean and the shaded band is two standard deviations either side. A short length scale forgets the data almost at once, a long one ties the points together with a narrow band.](../../../figures/machine-learning/classical-models/gaussian-process-length-scales.svg)

## Choosing the kernel

The kernel parameters matter as much as the data. One way to set them is to maximise the marginal likelihood, the probability density of the observations with $f$ averaged out:

$$
\log p(y) = -\tfrac12\, y^\top C^{-1} y - \tfrac12 \log \det C - \tfrac{n}{2} \log 2\pi
$$

The first term rewards agreement with the data. The second penalises kernels that could have produced a wide variety of data sets, since those have a large determinant. For the two noise-free points above, with $a = 1$, the value is $-4.34$ at $\ell = 0.2$, $-4.10$ at $\ell = 1$, $-3.64$ at $\ell = 2$ and $-5.30$ at $\ell = 5$: of these four, $\ell = 2$ is preferred. Two points are far too few for a serious choice, and the function being maximised can have several local maxima.

Other kernels express other beliefs: periodic functions, rougher functions, or sums of a slow trend and a fast variation. Sums and products of valid kernels are again valid.

## Cost and common mistakes

Solving with $C$ takes $O(n^3)$ time and $O(n^2)$ memory by direct methods, which is comfortable for thousands of points and not for millions; larger problems use approximations. The matrix also becomes nearly singular when points lie close together compared with $\ell$. Practical code uses a Cholesky factorisation, not an explicit inverse, and adds a small constant to the diagonal.

The band is only as honest as its assumptions. It is conditional on the kernel, so a length scale that is too long gives narrow bands in the wrong place. It also describes $f$, unless the noise variance has been added.

A last misconception is that the data must look Gaussian or the function bell-shaped. The assumption concerns the joint distribution of function values over the possible functions, not the histogram of the values in one data set.

Classification needs a different observation model, for which the posterior is no longer Gaussian and must be approximated. Gaussian processes are also used to choose the next expensive experiment, by looking for points where the predicted value is good or the uncertainty is large.
