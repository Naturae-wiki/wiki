---
id: numerical-analysis/core-algorithms/monte-carlo-methods
title: Monte Carlo methods
summary: Estimating integrals and averages with random sampling, including importance sampling.
prerequisites: [probability-and-statistics/probability/central-limit-theorem]
tags: [numerical-methods, monte-carlo, sampling]
aliases: [metodi Monte Carlo, metodo Monte Carlo, integrazione Monte Carlo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Monte Carlo method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Monte_Carlo_method"
    license: "CC-BY-SA-4.0"
    note: "History: Ulam and von Neumann at Los Alamos (1946), neutron diffusion, the name suggested by Metropolis after the Monte Carlo Casino."
---

Monte Carlo methods estimate an average or an integral by drawing random samples and averaging a function of them. The picture is a poll: instead of asking every voter, ask a random thousand, and the laws of probability tell you how far the answer is likely to be from the truth. The striking property is that the rate at which this statistical error shrinks, as $1/\sqrt N$, does not depend on the dimension of the problem. A grid of ten points per axis in thirty dimensions has $10^{30}$ points, beyond any computer; a random sample of a million points gives an answer with a known error bar. That is why Monte Carlo is the method of choice for high-dimensional integrals, for averages over the configurations of many particles, and for simulating random processes such as particle transport. The modern method grew out of neutron-diffusion work at Los Alamos in 1946, where Stanisław Ulam proposed random experiments and John von Neumann helped plan the calculations; Nicholas Metropolis suggested the name, after the Monte Carlo Casino.

## The basic estimator and its error

To compute $I = \int_V f(\vec x)\,\dd^d x$ over a region of volume $V$, draw $N$ independent points $\vec x_i$ uniformly in $V$ and form

$$
\hat I_N = \frac{V}{N}\sum_{i=1}^{N} f(\vec x_i) .
$$

**Why it works.** A uniform point has density $1/V$ in the region, so the [random variable](../../probability-and-statistics/probability/random-variables.md) $f(\vec x_i)$ has mean $\int_V f\,\dd^d x/V = I/V$ and some variance $\sigma_f^2 = \langle f^2\rangle - \langle f\rangle^2$. The mean of $N$ independent copies has the same mean and variance $\sigma_f^2/N$. Multiplying by $V$,

$$
\langle \hat I_N\rangle = I, \qquad \operatorname{Var}\hat I_N = \frac{V^2\sigma_f^2}{N} .
$$

The estimator is unbiased, and by the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) it is approximately Gaussian for large $N$, with standard error

$$
\Delta I \approx \frac{V\sigma_f}{\sqrt N} .
$$

In practice $\sigma_f$ is replaced by the sample standard deviation of the $f(\vec x_i)$, so every run carries its own error bar; about $68\%$ of runs land within $\pm\Delta I$ of the truth and $95\%$ within $\pm2\Delta I$, as for any [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md). The $N^{-1/2}$ law holds in any dimension: ten times more accuracy costs a hundred times more samples. A grid rule of order $h^4$, such as Simpson's rule in *[Numerical quadrature](numerical-quadrature.md)*, uses spacing $h \sim N^{-1/d}$ in $d$ dimensions, so its error scales as $N^{-4/d}$. That beats $N^{-1/2}$ only while $4/d > 1/2$, that is for $d < 8$.

**Example (estimating $\pi$).** Throw points uniformly in the unit square and score $4$ when $x^2 + y^2 < 1$, $0$ otherwise. The probability of a hit is $p = \pi/4$, so the mean score is $\pi$, and its variance is $16\,p(1-p) = 2.697$, so $\sigma = 1.642$. With $N = 10^6$ the predicted error is $1.642/\sqrt{10^6} = 0.0016$. One run (numpy generator, seed 2024) gave $3.14194 \pm 0.00164$, off by $0.00034$, well inside the error bar: the third decimal is uncertain. With $10^8$ samples the error would be $0.00016$, and it is the fourth that would be uncertain.

![Running Monte Carlo estimate of pi from 10 to one million samples, with a shaded band pi plus or minus 1.64 over the square root of N](../../../figures/numerical-analysis/core-algorithms/monte-carlo-pi-convergence.svg)

The figure follows that run as $N$ grows. The band $\pi \pm 1.642/\sqrt N$ narrows by a factor $\sqrt{10} \approx 3.2$ per decade, and the estimate wanders in and out of it, as expected for a band of one standard error. Because each running value contains all the earlier samples, neighbouring points are strongly correlated, which is why the curve can stay on one side of $\pi$ for a while (here from about $2\times10^4$ to $1.5\times10^5$ samples).

**Example (ten dimensions).** Let $I = \int_{[0,1]^{10}} (x_1 + \dots + x_{10})^2\,\dd^{10}x$. The sum $S$ of ten independent uniform variables has mean $5$ and variance $10/12$, so $I = \langle S^2\rangle = 25 + 10/12 = 25.8333$. With $10^5$ random points the estimate was $25.814 \pm 0.029$, a $0.1\%$ error from a computation that takes a fraction of a second; a Simpson grid with only $3$ points per axis would already need $3^{10} = 59\,049$ points.

## Importance sampling

Uniform sampling wastes effort where $f$ is small. Instead sample from a density $q(\vec x)$ that is large where $|f|$ is large, and reweight:

$$
I = \int \frac{f(\vec x)}{q(\vec x)}\,q(\vec x)\,\dd^d x \approx \frac1N\sum_{i=1}^{N}\frac{f(\vec x_i)}{q(\vec x_i)}, \qquad \vec x_i \sim q .
$$

The estimator is still unbiased, and its variance is that of the weight $f/q$. In the ideal limit $q = f/I$ (for $f > 0$) the weight equals $I$ for every sample and the variance vanishes, though building that $q$ requires already knowing $I$. In practice $q$ is a cheap approximation to $f$. It must not vanish where $f$ is non-zero, or that region is never sampled and the estimate is biased; and it must not fall off much faster than $|f|$, or rare huge weights can make the variance infinite.

**Example (a rare event).** The probability that a standard Gaussian variable exceeds $4$ is $P = 3.167\times10^{-5}$. Plain sampling scores $1$ for $z > 4$: with $10^6$ samples one run had only $28$ hits, giving $(2.8 \pm 0.5)\times10^{-5}$, a $19\%$ error. Sampling instead from a Gaussian centred at $4$ with unit width, the weight of a sample $y > 4$ is the ratio of the two densities, $e^{-y^2/2}/e^{-(y-4)^2/2} = e^{8 - 4y}$. The same $10^6$ samples gave $(3.174 \pm 0.007)\times10^{-5}$: the error is about $80$ times smaller, which plain sampling could match only with some $6000$ times more samples.

## Averages in statistical physics

In statistical mechanics one needs $\langle A\rangle = \sum_s A(s)\,e^{-E(s)/k_BT}/Z$ over an astronomically large space of configurations $s$, with partition function $Z = \sum_s e^{-E(s)/k_BT}$. Uniform sampling would almost never hit the low-energy configurations that dominate, and $Z$ itself is unknown. The Metropolis algorithm builds a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md) whose stationary distribution is the Boltzmann weight $\pi(s) \propto e^{-E(s)/k_BT}$: propose a symmetric change $s \to s'$ and accept it with probability $\min\!\left(1, e^{-(E' - E)/k_BT}\right)$. If $E' > E$, the flow from $s$ to $s'$ is $\pi(s)\,e^{-(E'-E)/k_BT}$ and the flow back is $\pi(s')\cdot 1$; both equal $e^{-E'/k_BT}/Z$, so detailed balance holds and $\pi$ is stationary, with $Z$ cancelling from every ratio. Averaging $A$ over the visited states estimates $\langle A\rangle$. Successive samples are correlated, so the effective number of independent samples is $N/(2\tau)$, where $\tau$ is the integrated autocorrelation time in steps.

**Checks.** If $f$ is constant, $\sigma_f = 0$ and a single sample gives the exact $I$. In the estimator, $V/N$ times $f$ has the dimension of $f$ times volume, as the integral does, and $\Delta I$ has the same dimension. In $e^{-\Delta E/k_BT}$ the exponent is dimensionless.

## Random numbers

Computers supply pseudo-random numbers: deterministic sequences that pass statistical tests of independence and uniformity. Their quality limits the results, and fixing the seed makes a run reproducible. Samples from other distributions follow from uniform ones $u$ in $(0, 1)$. Inverting the cumulative distribution function turns $u$ into $x = -\ln(1 - u)/\lambda$, an exponential variable with rate $\lambda$, which gives, for instance, the free path of a particle in a medium. Gaussian variables come from transformations such as Box-Muller, and arbitrary densities from rejection sampling.

## Common mistakes

- **Expecting $1/N$ convergence.** The error falls only as $N^{-1/2}$; quoting more digits than the error bar supports is a frequent fault.
- **Ignoring correlations.** Error bars from Markov-chain samples computed as if they were independent are too small by about $\sqrt{2\tau}$.
- **A sampling density with thin tails.** In importance sampling, a $q$ lighter-tailed than $f$ can give infinite variance while the running estimate looks deceptively stable.
- **Forgetting the volume factor** $V$, or the Jacobian when sampling in other coordinates.
- **Reusing one seed** in parallel streams, which makes "independent" runs identical.

## Use in physics

Monte Carlo is used for lattice gauge theory, Ising and other spin models, radiation transport through shielding and tissue, detector simulation in particle physics, and many-body quantum systems, where path-integral and diffusion Monte Carlo sample configurations of many particles. It complements the deterministic rules of *[Numerical quadrature](numerical-quadrature.md)*, which win in low dimension for smooth integrands, and its rare-event and tail estimates rest on the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) and the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md).
