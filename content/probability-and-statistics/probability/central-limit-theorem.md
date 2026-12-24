---
id: probability-and-statistics/probability/central-limit-theorem
title: Central limit theorem
summary: The sum or average of many independent random variables tends to a Gaussian distribution, whatever the underlying distribution.
prerequisites: [probability-and-statistics/probability/gaussian-distribution]
tags: [probability, gaussian, limit-theorems]
aliases: [teorema del limite centrale, teorema centrale del limite]
references:
  - title: "Central limit theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Central_limit_theorem"
    license: "CC-BY-SA-4.0"
    note: "Lindeberg-Levy statement, Lyapunov and Lindeberg (1920) conditions, history (de Moivre 1733, Laplace 1812, Lyapunov 1901, Polya's name of 1920)."
  - title: "Berry-Esseen theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Berry%E2%80%93Esseen_theorem"
    license: "CC-BY-SA-4.0"
    note: "Error bound C rho / (sigma^3 sqrt n) for i.i.d. variables, with C < 0.4748 (Shevtsova 2011)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The central limit theorem (CLT) explains why the [Gaussian distribution](gaussian-distribution.md) turns up everywhere. Add up many small, independent random contributions, and the total has a bell-shaped distribution, whatever the shape of the individual contributions: lopsided, flat, discrete or continuous. The details of each piece are washed out and only two numbers survive, the mean and the variance. The picture to keep in mind is a measurement error made of dozens of small disturbances (vibration, electronic noise, rounding), each with its own odd distribution, whose sum nonetheless traces a clean Gaussian.

## Statement

Let $X_1, X_2, \dots, X_n$ be independent random variables with the same distribution, finite mean $\mu$ and finite variance $\sigma^2 > 0$. Define the sum $S_n = X_1 + \dots + X_n$ and the sample mean $\bar X_n = S_n/n$. By linearity of expectation and additivity of variance for independent [random variables](random-variables.md),

$$
\mathbb{E}[S_n] = n\mu, \qquad \operatorname{Var}(S_n) = n\sigma^2, \qquad \operatorname{Var}(\bar X_n) = \frac{\sigma^2}{n} .
$$

These moments hold for every $n$. The CLT adds the shape: the standardised sum

$$
Z_n = \frac{S_n - n\mu}{\sigma\sqrt{n}} = \frac{\bar X_n - \mu}{\sigma/\sqrt n}
$$

converges in distribution to the standard normal $N(0,1)$. In words, for every fixed $z$,

$$
\lim_{n\to\infty} P(Z_n \le z) = \Phi(z),
$$

where $\Phi$ is the standard normal cumulative distribution function. In practice: for large $n$, $S_n$ is approximately $N(n\mu, n\sigma^2)$ and $\bar X_n$ is approximately $N(\mu, \sigma^2/n)$. This is the Lindeberg–Lévy form of the theorem. Nothing is assumed about the shape of the distribution of $X_i$, only that its variance is finite.

## Why it works

The cleanest proof uses the characteristic function $\phi(k) = \mathbb{E}[e^{ikX}]$, the Fourier transform of the distribution. Two of its properties do all the work: the characteristic function of a sum of independent variables is the product of their characteristic functions, and the characteristic function of $aX$ is $\phi(ak)$.

Shift to $Y_i = X_i - \mu$, which have mean $0$ and variance $\sigma^2$. Because the first two moments exist, Taylor's theorem gives, for small $k$,

$$
\phi_Y(k) = 1 + ik\,\mathbb{E}[Y] - \frac{k^2}{2}\mathbb{E}[Y^2] + o(k^2) = 1 - \frac{\sigma^2 k^2}{2} + o(k^2),
$$

where $o(k^2)$ stands for terms that vanish faster than $k^2$. Now $Z_n = \sum_i Y_i/(\sigma\sqrt n)$, so

$$
\phi_{Z_n}(k) = \left[\phi_Y\!\left(\frac{k}{\sigma\sqrt n}\right)\right]^n = \left[1 - \frac{k^2}{2n} + o\!\left(\frac1n\right)\right]^n \;\longrightarrow\; e^{-k^2/2},
$$

using $(1 + a/n)^n \to e^a$. The limit is the characteristic function of $N(0,1)$, and Lévy's continuity theorem turns convergence of characteristic functions into convergence in distribution. Every feature of the original distribution beyond its variance sits in the $o(k^2)$ term, and the scaling by $\sqrt n$ kills it.

The same bookkeeping shows how fast the shape is forgotten. The skewness of a sum of $n$ independent identical variables is the skewness $\gamma$ of one of them divided by $\sqrt n$, because third cumulants add (giving $n\kappa_3$) while the cube of the standard deviation grows as $n^{3/2}$. The Berry–Esseen theorem makes this quantitative: if $\rho = \mathbb{E}|X - \mu|^3$ is finite, then for all $z$ and $n$

$$
\left|P(Z_n \le z) - \Phi(z)\right| \le \frac{C\rho}{\sigma^3\sqrt n}, \qquad C < 0.4748 .
$$

So the error of the Gaussian approximation shrinks at least as fast as $1/\sqrt n$, and for skewed distributions no faster.

## Seeing it happen

The figure takes exponential variables, with density $e^{-x}$ for $x > 0$ (mean $1$, variance $1$, skewness $2$), and plots the exact density of $Z_n$ for $n = 1$, $4$ and $16$. A single variable is nothing like a bell. By $n = 4$ the hump is visible but leans left with a long right tail; by $n = 16$ it is close to the standard normal, with a skewness of $0.5$ still showing.

![Exact densities of the standardised sum of n exponential random variables for n = 1, 4 and 16, drawn with dotted, dashed and solid lines, approaching the standard normal density drawn as a heavy dotted line](../../../figures/probability-and-statistics/probability/clt-exponential-sums.svg)

The tails converge more slowly than the centre. The exact probability that $Z_n > 1.645$ is $0.071$ for $n = 1$, $0.068$ for $n = 4$ and $0.061$ for $n = 16$, against $0.050$ for the Gaussian.

## Worked examples

**Dice.** Roll $n = 100$ fair dice. Each has $\mu = 3.5$ and $\sigma^2 = 35/12$, so the total has mean $350$ and variance $100 \cdot 35/12 \approx 291.7$, a standard deviation of $17.08$. What is the probability that the total exceeds $370$? The total is an integer, so use the continuity correction and ask for $S \ge 371$, that is $S > 370.5$:

$$
z = \frac{370.5 - 350}{17.08} \approx 1.20, \qquad P \approx 1 - \Phi(1.20) \approx 0.115 .
$$

The exact answer, from convolving the distribution of one die with itself $100$ times, is $0.1152$: the approximation is good to three decimal places.

**Coins.** Toss $100$ fair coins and count heads; this is a [binomial](binomial-and-poisson-distributions.md) count with mean $50$ and standard deviation $5$. The exact probability of $60$ or more heads is $0.0284$. The CLT with continuity correction, $1 - \Phi(1.9)$, gives $0.0287$; without the correction, $1 - \Phi(2)$ gives $0.0228$, off by a fifth. For discrete counts the half-unit correction matters more than any refinement of the theorem.

**A shortcut.** The sum of $12$ independent uniform variables on $[0,1]$ has mean $6$ and variance $12 \cdot \tfrac1{12} = 1$, so subtracting $6$ gives an approximately standard normal number: a quick way to make Gaussian-looking noise from uniform random numbers, though its tails stop abruptly at $\pm 6$.

## Checks and limiting cases

- **Gaussian summands.** If the $X_i$ are already Gaussian, $Z_n$ is exactly $N(0,1)$ for every $n$: the theorem is exact, consistent with the rule that sums of Gaussians are Gaussian.
- **$n = 1$.** Then $Z_1$ is just the standardised original variable; nothing has been gained, as the figure shows.
- **Dimensions.** $S_n - n\mu$ and $\sigma\sqrt n$ carry the unit of $X$, so $Z_n$ is dimensionless, as the argument of $\Phi$ must be.
- **Infinite variance.** For the Cauchy (Lorentzian) distribution, $\phi(k) = e^{-|k|}$ has no quadratic term. The mean of $n$ samples has characteristic function $[e^{-|k|/n}]^n = e^{-|k|}$: exactly the same distribution as one sample. Averaging does not help at all, and the theorem fails because its one assumption fails.

## Common mistakes

- **Thinking the data become Gaussian.** The CLT is about sums and averages. A sample of $10\,000$ exponential lifetimes still has an exponential histogram; it is their mean that is nearly Gaussian.
- **"$n = 30$ is always enough."** How large $n$ must be depends on the skewness and on how far into the tails one looks, as the exponential example shows.
- **Ignoring dependence.** Strongly correlated contributions do not average out in the same way; versions of the theorem for dependent variables exist but need their own conditions.
- **Confusing it with the law of large numbers.** The law of large numbers says $\bar X_n \to \mu$; the CLT describes the size ($\sigma/\sqrt n$) and shape of the remaining fluctuations around $\mu$.

## Generalisations and history

The variables need not be identically distributed. Aleksandr Lyapunov proved the theorem in general terms in 1901 under a condition on slightly higher moments, and Jarl Lindeberg gave a weaker sufficient condition in 1920; both ensure that no single term dominates the sum. The first special case was de Moivre's 1733 Gaussian approximation to coin-toss counts, which Pierre-Simon Laplace extended in his *Théorie analytique des probabilités* of 1812. George Pólya introduced the name "central limit theorem" in 1920.

## Use in physics

The CLT underlies the Gaussian form of measurement errors and the spreading of a *[random walk](../stochastic-processes/stochastic-processes.md)* into diffusion, where the displacement after $N$ steps grows as $\sqrt N$. In statistical mechanics, energies and magnetisations are sums over some $10^{23}$ particles; their relative fluctuations scale as $1/\sqrt N \approx 3 \times 10^{-12}$, which is why thermodynamic quantities are sharp. The same $1/\sqrt N$ fixes the error of *[Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md)*. In data analysis, the CLT justifies treating averages as Gaussian, which in turn leads to the *[chi-squared and Student t distributions](../statistics/chi-squared-and-student-t-distributions.md)* for testing fits and building confidence intervals.
