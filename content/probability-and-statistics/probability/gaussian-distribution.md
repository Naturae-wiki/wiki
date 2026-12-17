---
id: probability-and-statistics/probability/gaussian-distribution
title: Gaussian distribution
summary: The normal distribution, its density, standard deviations as intervals, and why it appears so often in physics.
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [probability, normal-distribution, continuous-distributions]
aliases: [distribuzione gaussiana, distribuzione normale]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Gaussian (normal) distribution is the continuous distribution defined by a mean and a variance and by nothing else. It describes measurement noise, thermal velocity components and the ground-state wavefunction of the harmonic oscillator, and the [central limit theorem](central-limit-theorem.md) explains why it is so common.

## The density

A random variable $X$ is Gaussian with mean $\mu$ and standard deviation $\sigma > 0$, written $X \sim N(\mu, \sigma^2)$, when its density is

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left[-\frac{(x-\mu)^2}{2\sigma^2}\right]
$$

The factor in front makes $\int f\,\dd x = 1$, which follows from $\int_{-\infty}^{\infty} e^{-u^2/2}\,\dd u = \sqrt{2\pi}$. The curve is symmetric about $\mu$, peaks there with value $1/(\sigma\sqrt{2\pi})$, and has inflection points at $\mu \pm \sigma$. The mean is $\mu$ and the variance is $\sigma^2$, as defined for [random variables](random-variables.md).

**Dimensional check.** If $X$ is a length, $\mu$ and $\sigma$ are lengths, the exponent is dimensionless, and $f$ has dimension of inverse length, as a density must.

## Standardisation and intervals

Define $Z = (X - \mu)/\sigma$. Then $Z \sim N(0, 1)$, the standard normal, whose CDF is written $\Phi(z)$ and has no closed form (it is tabulated, or written with the error function as $\Phi(z) = \tfrac12\left[1 + \operatorname{erf}(z/\sqrt2)\right]$). The probability of landing within $k$ standard deviations of the mean is

| Interval | Probability |
|---|---|
| $\mu \pm 1\sigma$ | $0.6827$ |
| $\mu \pm 2\sigma$ | $0.9545$ |
| $\mu \pm 3\sigma$ | $0.9973$ |

A 95% central interval is $\mu \pm 1.96\sigma$.

**Example.** A length is measured with $X \sim N(10.0\unit{mm},\,(0.2\unit{mm})^2)$. The probability that a reading falls between $9.8\unit{mm}$ and $10.4\unit{mm}$ corresponds to $z$ from $-1$ to $+2$:

$$
P = \Phi(2) - \Phi(-1) = 0.97725 - 0.15866 \approx 0.819
$$

## Sums of Gaussians

If $X_1 \sim N(\mu_1, \sigma_1^2)$ and $X_2 \sim N(\mu_2, \sigma_2^2)$ are independent, then $X_1 + X_2 \sim N(\mu_1 + \mu_2,\ \sigma_1^2 + \sigma_2^2)$: variances add, standard deviations add in quadrature. Averaging $n$ independent readings with common $\sigma$ gives a mean with standard deviation $\sigma/\sqrt{n}$, so ninefold more data reduces the uncertainty to a third.

**Limiting case.** As $\sigma \to 0$ the density becomes a narrow spike of unit area, a Dirac delta function at $\mu$: the quantity is no longer random.

## Use in physics

The Maxwell distribution of each velocity component is Gaussian with $\sigma^2 = k_B T/m$. Free-particle wave packets with a Gaussian envelope remain Gaussian under time evolution, and the Fourier transform of a Gaussian is a Gaussian, which underlies the minimum uncertainty product $\sigma_x\sigma_p = \hbar/2$.
