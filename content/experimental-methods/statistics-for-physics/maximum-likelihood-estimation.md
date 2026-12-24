---
id: experimental-methods/statistics-for-physics/maximum-likelihood-estimation
title: Maximum likelihood estimation
summary: Estimating parameters by maximizing the probability of the observed data under a model.
prerequisites: []
tags: [statistics, data-analysis, estimation, likelihood, uncertainty]
aliases: [stima di massima verosimiglianza, metodo della massima verosimiglianza]
references:
  - title: Maximum likelihood estimation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Maximum_likelihood_estimation
    license: CC-BY-SA-4.0
    note: Checked the history (Fisher 1912-1922), the likelihood equations, invariance, consistency, efficiency and asymptotic normality, the biased variance estimate, least squares and Wilks's theorem.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

An experiment produces data; a theory produces a model with unknown parameters, such as a lifetime, a mass or a decay rate. Maximum likelihood estimation is the most widely used recipe for turning the one into the other. It asks a simple question: of all the values the parameter could have, which one makes the data we actually observed most probable? The answer is the *maximum likelihood estimate*, and the shape of the probability around it also tells us how precisely the parameter is determined. The method was developed by Ronald Fisher between 1912 and 1922, although Gauss and Laplace had used special cases of it a century earlier.

## The idea in words

Suppose a coin is tossed 80 times and comes up heads 49 times. If the probability of heads were $p = 0.1$, getting 49 heads would be astronomically unlikely; if $p = 0.9$, also very unlikely. Somewhere in between there is a value of $p$ for which 49 heads is as probable as it can be. That value, $49/80 = 0.6125$, is the maximum likelihood estimate.

The key shift is in what is held fixed. Normally a probability distribution takes the parameter as given and asks how probable different data are. The **likelihood** reverses this: it takes the data as given, since they have already been measured, and treats the same formula as a function of the parameter. It is *not* a probability distribution for the parameter, and it need not integrate to one. It is a score of how well each parameter value explains what was seen. A sharp peak means the data pin the parameter down well; a broad peak means they do not.

## Precise statement

Let $x_1, \dots, x_N$ be independent measurements, each drawn from a probability density (or probability) $f(x;\theta)$ that depends on a parameter $\theta$. The **likelihood** is

$$
L(\theta) = \prod_{i=1}^{N} f(x_i;\theta)
$$

and it is almost always easier to work with the **log-likelihood** $\ln L(\theta) = \sum_i \ln f(x_i;\theta)$, which has its maximum in the same place because the logarithm is increasing. The **maximum likelihood estimate** $\hat\theta$ is the value that maximizes $L$, usually found from the likelihood equation

$$
\left.\frac{\partial\ln L}{\partial\theta}\right|_{\theta = \hat\theta} = 0
$$

checking that it is a maximum. When the number of measurements is large, $\hat\theta$ is approximately Gaussian-distributed about the true value, with variance

$$
\sigma_{\hat\theta}^2 \approx \left(-\left.\frac{\partial^2\ln L}{\partial\theta^2}\right|_{\hat\theta}\right)^{-1}
$$

equivalently, the interval where $\ln L$ is within $\tfrac12$ of its maximum is a one-standard-deviation interval. The estimate and its error have the units of $\theta$.

## Where it comes from

**Why the curvature gives the error.** Expand the log-likelihood about its maximum, where the first derivative vanishes:

$$
\ln L(\theta) \approx \ln L(\hat\theta) - \frac{(\theta - \hat\theta)^2}{2\sigma^2},\qquad \frac{1}{\sigma^2} = -\frac{\partial^2\ln L}{\partial\theta^2}
$$

Then $L$ itself is approximately a Gaussian in $\theta$ with width $\sigma$, and at $\theta = \hat\theta \pm \sigma$ the log-likelihood has dropped by exactly $\tfrac12$. The second derivative grows in proportion to $N$, since $\ln L$ is a sum of $N$ terms, so $\sigma$ shrinks as $1/\sqrt N$, the familiar behaviour of averages. Its expected value, $I(\theta) = -\langle\partial^2\ln L/\partial\theta^2\rangle$, is the **Fisher information**, and no unbiased estimator can have a variance smaller than $1/I(\theta)$ (the Cramér–Rao bound). For large $N$ the maximum likelihood estimate reaches this bound, which is the sense in which it is *efficient*.

**Connection with least squares.** If each measurement $y_i$ is Gaussian about a model value $\mu_i(\theta)$ with known standard deviation $\sigma_i$, then

$$
\ln L = -\frac12\sum_i\frac{(y_i - \mu_i(\theta))^2}{\sigma_i^2} + \text{constant} = -\frac{\chi^2}{2} + \text{constant}
$$

Maximizing $L$ is the same as minimizing $\chi^2$, so least squares fitting is maximum likelihood for Gaussian errors, and the rule "$\Delta\chi^2 = 1$" for a one-sigma error is the rule "$\Delta\ln L = \tfrac12$" in disguise.

## Worked example: a mean lifetime

Ten decays of an unstable particle are recorded, with decay times, in microseconds, of 1.2, 0.4, 3.1, 2.2, 0.9, 4.5, 1.7, 0.3, 2.6 and 1.1 (an illustrative data set). Decay times follow the exponential density $f(t;\tau) = e^{-t/\tau}/\tau$, where $\tau$ is the mean lifetime. The log-likelihood is

$$
\ln L(\tau) = \sum_{i=1}^{N}\left(-\ln\tau - \frac{t_i}{\tau}\right) = -N\ln\tau - \frac{S}{\tau},\qquad S = \sum_i t_i = 18.0\unit{\mu s}
$$

**Estimate.** Setting $\partial\ln L/\partial\tau = -N/\tau + S/\tau^2 = 0$ gives $\hat\tau = S/N = 1.80\unit{\mu s}$: the estimate of the mean lifetime is the mean of the measured times.

**Error from the curvature.** The second derivative is $N/\tau^2 - 2S/\tau^3$, which at $\hat\tau$ equals $N/\hat\tau^2 - 2N/\hat\tau^2 = -N/\hat\tau^2$. So $\sigma = \hat\tau/\sqrt N = 1.80/\sqrt{10} = 0.57\unit{\mu s}$.

**Error from the $\tfrac12$ drop.** Solving $\ln L(\tau) = \ln L(\hat\tau) - \tfrac12$ numerically gives $\tau = 1.33\unit{\mu s}$ and $\tau = 2.51\unit{\mu s}$, so $\hat\tau = 1.80^{+0.71}_{-0.47}\unit{\mu s}$. With only ten events the log-likelihood is visibly lopsided, as the figure shows: long lifetimes are harder to exclude than short ones.

![Log-likelihood of the mean lifetime for the ten decay times of the example, relative to its maximum at 1.80 μs (solid). The dashed parabola is the Gaussian approximation with σ = 0.57 μs. The shaded band, where the curve is within 1/2 of its maximum, runs from 1.33 to 2.51 μs](../../../figures/experimental-methods/statistics-for-physics/lifetime-log-likelihood.svg)

**Invariance.** The decay rate is $\lambda = 1/\tau$. The likelihood is the same function whichever parameter we use to label it, so its maximum is at $\hat\lambda = 1/\hat\tau = 0.56\unit{\mu s^{-1}}$ without any new calculation.

## Checks

- **Dimensions.** $\hat\tau = S/N$ has units of time, and so does $\sigma = \hat\tau/\sqrt N$; the log-likelihood is dimensionless once $\ln\tau$ is understood as $\ln(\tau/\text{unit})$, which shifts it by a constant that does not move the maximum.
- **Unbiasedness here.** Each $t_i$ has expected value $\tau$, so $\langle\hat\tau\rangle = \tau$: this particular estimate is unbiased for any $N$.
- **Large-$N$ limit.** As $N$ grows the second derivative grows as $N$, the interval shrinks as $1/\sqrt N$, and the two error estimates (curvature and $\tfrac12$ drop) converge.
- **Coin.** For $k$ heads in $n$ tosses, $\ln L = k\ln p + (n-k)\ln(1-p)$, maximized at $\hat p = k/n$ with $\sigma = \sqrt{\hat p(1-\hat p)/n}$. For 49 heads in 80 tosses, $\hat p = 0.61 \pm 0.05$, consistent with the [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md).

## Common mistakes

- **Reading the likelihood as the probability of the parameter.** $L(\theta)$ is the probability of the data given $\theta$. Turning it into a probability for $\theta$ needs a prior, which is the subject of *Bayesian methods*.
- **Assuming maximum likelihood estimates are unbiased.** Many are biased for small samples. For a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) sample the maximum likelihood estimate of the variance divides by $N$, not $N - 1$, and is too small on average; the rate $\hat\lambda = 1/\hat\tau$ above is biased too. The bias vanishes as $N \to \infty$.
- **Quoting a symmetric error for a lopsided likelihood.** With few events, report the asymmetric interval from the $\tfrac12$ drop, or better, a proper *confidence interval*.
- **Forgetting that the model must be right.** The method finds the best parameters of the model given; if the model is wrong, for instance a background is ignored, the estimate is precise and wrong.
- **Stopping at the first root.** The likelihood equation can have several roots, some of them minima or local maxima; check the global maximum, often numerically.

## Connections

The method combines the likelihood of [random variables](../../probability-and-statistics/probability/random-variables.md) with the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), which explains why estimates become Gaussian for large samples. *Least squares fitting* is the special case of Gaussian errors derived above, and its goodness of fit is judged with the [chi-squared distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md). *Confidence intervals* make the $\tfrac12$ rule precise through Wilks's theorem, which says that twice the drop in log-likelihood follows a chi-squared distribution for large samples. *Bayesian methods* multiply the likelihood by a prior to obtain a probability distribution for the parameter itself.
