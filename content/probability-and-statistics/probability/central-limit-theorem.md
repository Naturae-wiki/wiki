---
id: probability-and-statistics/probability/central-limit-theorem
title: Central limit theorem
summary: The sum or average of many independent random variables tends to a Gaussian distribution, whatever the underlying distribution.
prerequisites: [probability-and-statistics/probability/gaussian-distribution]
tags: [probability, gaussian, limit-theorems]
aliases: [teorema del limite centrale, teorema centrale del limite]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The central limit theorem (CLT) explains why the [Gaussian distribution](gaussian-distribution.md) appears so often: adding up many small independent random contributions washes out the details of each one and leaves only a mean and a variance.

## Statement

Let $X_1, X_2, \dots, X_n$ be independent random variables with the same distribution, finite mean $\mu$ and finite variance $\sigma^2$. Define the sum $S_n = X_1 + \dots + X_n$ and the sample mean $\bar X_n = S_n/n$. By linearity of expectation and additivity of variance for independent variables,

$$
\mathbb{E}[S_n] = n\mu, \qquad \operatorname{Var}(S_n) = n\sigma^2, \qquad \operatorname{Var}(\bar X_n) = \frac{\sigma^2}{n}
$$

The CLT says that the standardised sum converges in distribution to a standard normal:

$$
\frac{S_n - n\mu}{\sigma\sqrt{n}} \;\longrightarrow\; N(0, 1) \quad (n \to \infty)
$$

Equivalently, $\bar X_n$ is approximately $N(\mu, \sigma^2/n)$ for large $n$. The theorem does not require the $X_i$ to be Gaussian, only to have finite variance.

## Why it works

The characteristic function $\phi(k) = \mathbb{E}[e^{ikX}]$ of a variable with mean $0$ and variance $\sigma^2$ expands as $\phi(k) \approx 1 - \sigma^2 k^2/2$ for small $k$. The sum of $n$ independent variables, scaled by $1/(\sigma\sqrt{n})$, has characteristic function

$$
\left[\phi\!\left(\frac{k}{\sigma\sqrt n}\right)\right]^n \approx \left(1 - \frac{k^2}{2n}\right)^n \;\to\; e^{-k^2/2}
$$

which is the characteristic function of $N(0,1)$. All higher moments of the original distribution drop out as $n \to \infty$.

## Worked example: dice

Roll $n = 100$ fair dice. Each has $\mu = 3.5$ and $\sigma^2 = 35/12$, so the total has mean $350$ and variance $100 \cdot 35/12 \approx 291.7$, giving a standard deviation of $17.08$. What is the probability that the total exceeds $370$? The total is an integer, so use the continuity correction and ask for $S \ge 371$, i.e. $S > 370.5$:

$$
z = \frac{370.5 - 350}{17.08} \approx 1.20, \qquad P \approx 1 - \Phi(1.20) \approx 0.115
$$

A classic shortcut: the sum of $12$ independent uniform variables on $[0,1]$ has mean $6$ and variance $12 \cdot \tfrac1{12} = 1$, so subtracting $6$ gives an approximately standard normal number.

## Limits and failures

The relative width of the sum, $\sigma\sqrt n/(n\mu) \propto 1/\sqrt n$, shrinks as $n$ grows: this is why macroscopic thermodynamic quantities, sums over $\sim 10^{23}$ particles, are sharply defined. The theorem fails when the variance is infinite, as for the Cauchy (Lorentzian) distribution, where the mean of $n$ samples has the same spread as a single sample. It also fails for strongly dependent variables, and convergence is slow in the far tails.

## Use in physics

The CLT underlies the Gaussian form of measurement errors, the diffusion of a [random walk](../stochastic-processes/stochastic-processes.md) and the Gaussian fluctuations of energy in statistical mechanics. It also fixes the error scaling $1/\sqrt{N}$ of Monte Carlo estimates.
