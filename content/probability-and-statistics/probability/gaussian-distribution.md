---
id: probability-and-statistics/probability/gaussian-distribution
title: Gaussian distribution
summary: The normal distribution, its density, standard deviations as intervals, and why it appears so often in physics.
prerequisites: [probability-and-statistics/probability/random-variables]
tags: [probability, normal-distribution, continuous-distributions]
aliases: [distribuzione gaussiana, distribuzione normale, curva a campana]
references:
  - title: "Normal distribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Normal_distribution"
    license: "CC-BY-SA-4.0"
    note: "Density, inflection points, 68-95-99.7 values, characteristic function, sums of independent normals, maximum entropy, history (de Moivre 1733, Maxwell 1860)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Gaussian (normal) distribution is the bell-shaped curve of probability. It describes a quantity that clusters around a central value, with deviations in either direction equally likely and large deviations increasingly rare. Measurement noise, the velocity components of gas molecules and the ground-state wavefunction of the harmonic oscillator all have this shape. The picture to keep in mind is a symmetric hump fixed by just two numbers: where its centre is (the mean $\mu$) and how wide it is (the standard deviation $\sigma$). Everything else about the curve follows from those two.

The reason it appears so often is the [central limit theorem](central-limit-theorem.md): a quantity built by adding many small independent contributions ends up Gaussian, whatever the individual contributions look like. Abraham de Moivre met the curve in 1733 exactly this way, as the shape of the [binomial distribution](binomial-and-poisson-distributions.md) for many coin tosses.

## The density

A random variable $X$ is Gaussian with mean $\mu$ and standard deviation $\sigma > 0$, written $X \sim N(\mu, \sigma^2)$, when its probability density is

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left[-\frac{(x-\mu)^2}{2\sigma^2}\right], \qquad -\infty < x < \infty .
$$

Here $x$ is a possible value of $X$, and $\mu$ and $\sigma$ carry the same unit as $X$. As for any continuous [random variable](random-variables.md), $f(x)$ is not itself a probability: the probability of landing in a small interval is $f(x)\,\dd x$, and the probability of an interval $[a, b]$ is the area under the curve between $a$ and $b$.

The shape can be read off the formula. The exponent is zero at $x = \mu$ and becomes more negative quadratically on both sides, so the curve is symmetric about $\mu$ and peaks there with height $1/(\sigma\sqrt{2\pi}) \approx 0.399/\sigma$. Differentiating twice shows that $f''(x) = 0$ at $x = \mu \pm \sigma$: the standard deviation is the distance from the centre to the points where the curve changes from bending down to bending up. The density falls to half its peak where $(x-\mu)^2/(2\sigma^2) = \ln 2$, so the full width at half maximum is

$$
\text{FWHM} = 2\sqrt{2\ln 2}\;\sigma \approx 2.355\,\sigma ,
$$

the conversion used whenever a spectral line or a beam profile is quoted by its width rather than by $\sigma$.

## Normalisation, mean and variance

Three facts need checking: that the total area is $1$, that the mean is $\mu$ and that the variance is $\sigma^2$. Substituting $u = (x - \mu)/\sigma$, so $\dd x = \sigma\,\dd u$, reduces all three to integrals of $e^{-u^2/2}$.

**Normalisation.** Let $I = \int_{-\infty}^{\infty} e^{-u^2/2}\,\dd u$. Square it and treat the two copies as coordinates in a plane:

$$
I^2 = \int\!\!\int e^{-(u^2+v^2)/2}\,\dd u\,\dd v = \int_0^{2\pi}\!\!\int_0^\infty e^{-r^2/2}\,r\,\dd r\,\dd\theta = 2\pi \left[-e^{-r^2/2}\right]_0^\infty = 2\pi .
$$

So $I = \sqrt{2\pi}$, and $\int f\,\dd x = \sigma I/(\sigma\sqrt{2\pi}) = 1$. This is why the awkward factor $\sqrt{2\pi}$ sits in front.

**Mean.** $\mathbb{E}[X] = \mu + \sigma\,\mathbb{E}[U]$, and $\mathbb{E}[U] = \int u\,e^{-u^2/2}\,\dd u/\sqrt{2\pi} = 0$ because the integrand is odd. So $\mathbb{E}[X] = \mu$.

**Variance.** $\operatorname{Var}(X) = \sigma^2\,\mathbb{E}[U^2]$. Integrate by parts with $u$ and $u\,e^{-u^2/2}$:

$$
\int_{-\infty}^{\infty} u^2 e^{-u^2/2}\,\dd u = \left[-u\,e^{-u^2/2}\right]_{-\infty}^{\infty} + \int_{-\infty}^{\infty} e^{-u^2/2}\,\dd u = 0 + \sqrt{2\pi},
$$

so $\mathbb{E}[U^2] = 1$ and $\operatorname{Var}(X) = \sigma^2$. The two parameters are therefore exactly the mean and the variance of the distribution, which is why they are given those names.

**Dimensional check.** If $X$ is a length, the exponent $(x-\mu)^2/\sigma^2$ is a ratio of squared lengths and is dimensionless, as an exponent must be, and $f$ has dimension of inverse length, as a density must.

## Standardisation and intervals

Define $Z = (X - \mu)/\sigma$. Then $Z \sim N(0, 1)$, the standard normal, so a single table serves every Gaussian. Its cumulative distribution function $\Phi(z) = P(Z \le z)$ has no expression in elementary functions; it is tabulated, or written with the error function as $\Phi(z) = \tfrac12\left[1 + \operatorname{erf}(z/\sqrt2)\right]$. By symmetry, $\Phi(-z) = 1 - \Phi(z)$. The probability of landing within $k$ standard deviations of the mean is $2\Phi(k) - 1 = \operatorname{erf}(k/\sqrt 2)$:

| Interval | Probability | Outside, one side |
|---|---|---|
| $\mu \pm 1\sigma$ | $0.6827$ | $0.1587$ |
| $\mu \pm 2\sigma$ | $0.9545$ | $0.0228$ |
| $\mu \pm 3\sigma$ | $0.9973$ | $0.00135$ |

A central 95% interval is $\mu \pm 1.960\sigma$ and a 99% interval is $\mu \pm 2.576\sigma$. The figure shows the three nested intervals and the half-maximum width on the standard curve.

![The standard normal density with the regions within one, two and three standard deviations shaded and labelled 68.27, 95.45 and 99.73 percent, and the full width at half maximum, 2.355 standard deviations, marked at half the peak height](../../../figures/probability-and-statistics/probability/gaussian-sigma-intervals.svg)

## Worked examples

**A reading in a window.** A length is measured with $X \sim N(10.0\unit{mm},\,(0.2\unit{mm})^2)$. The probability that a reading falls between $9.8\unit{mm}$ and $10.4\unit{mm}$ corresponds to $z$ from $-1$ to $+2$:

$$
P = \Phi(2) - \Phi(-1) = 0.97725 - 0.15866 \approx 0.819 .
$$

**A tolerance.** Resistors are made with mean $100\unit{\Omega}$ and $\sigma = 2\unit{\Omega}$, and a resistor is rejected if it lies outside $100 \pm 5\unit{\Omega}$. The limits are at $z = \pm 2.5$, and $2\Phi(2.5) - 1 = 0.9876$, so about $1.24\%$ of production is rejected, $0.62\%$ on each side.

**Adding two lengths.** Two rods of $50.0 \pm 0.3\unit{mm}$ and $30.0 \pm 0.4\unit{mm}$ ($\pm$ one standard deviation, independent, Gaussian) are laid end to end. By the rule for sums below, the total is Gaussian with mean $80.0\unit{mm}$ and $\sigma = \sqrt{0.3^2 + 0.4^2} = 0.5\unit{mm}$. The chance that it exceeds $81.0\unit{mm}$, two standard deviations up, is $1 - \Phi(2) \approx 0.023$.

## Sums and the Fourier transform

If $X_1 \sim N(\mu_1, \sigma_1^2)$ and $X_2 \sim N(\mu_2, \sigma_2^2)$ are independent, then $X_1 + X_2 \sim N(\mu_1 + \mu_2,\ \sigma_1^2 + \sigma_2^2)$: means add, variances add, and standard deviations add in quadrature. That means and variances add holds for any independent variables; what is special is that the sum is again exactly Gaussian. The cleanest proof uses the characteristic function, the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the density:

$$
\phi_X(t) = \mathbb{E}\!\left[e^{itX}\right] = e^{i\mu t - \sigma^2 t^2/2} .
$$

For independent variables, the characteristic function of the sum is the product of the two, $e^{i(\mu_1+\mu_2)t - (\sigma_1^2+\sigma_2^2)t^2/2}$, which is again of Gaussian form. The same formula says that the Fourier transform of a Gaussian of width $\sigma$ is a Gaussian of width $1/\sigma$: a narrow curve in one variable is broad in the conjugate one. In quantum mechanics this gives the Gaussian wave packet its minimum uncertainty product $\sigma_x\sigma_p = \hbar/2$.

Averaging $n$ independent readings, each with standard deviation $\sigma$, gives a mean with standard deviation $\sigma/\sqrt{n}$: nine times as much data reduces the uncertainty to a third.

**Limiting case.** As $\sigma \to 0$ the density becomes an ever taller, narrower spike of unit area, the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) $\delta(x - \mu)$: the quantity is no longer random. At the opposite end, as $\sigma \to \infty$ the density flattens towards zero everywhere and no longer describes any useful localisation.

## Common mistakes

- **Reading $f$ as a probability.** A density can exceed $1$ (a Gaussian with $\sigma = 0.1\unit{mm}$ peaks at about $4\unit{mm^{-1}}$); only areas are probabilities.
- **Confusing $\sigma$ and $\sigma^2$.** The notation $N(\mu, \sigma^2)$ lists the variance; some books and software list $\sigma$. Check before using a formula or a library function.
- **Assuming a Gaussian where the data are bounded or skewed.** A count, a lifetime or a concentration cannot be negative, and the "$\pm 1\sigma$ is 68%" rule is only true for Gaussians. A small count, for instance, follows the [Poisson distribution](binomial-and-poisson-distributions.md), which is visibly lopsided when its mean is a few units.
- **Trusting the far tails.** Real noise often has more outliers than a Gaussian predicts. A $5\sigma$ excess has one-sided probability $2.9 \times 10^{-7}$ only if the Gaussian model holds that far out.
- **Using $\sigma$ when $\sigma$ itself was estimated from a few readings.** Intervals then need [Student's $t$ distribution](../statistics/chi-squared-and-student-t-distributions.md), not the table above.

## Where it is used

Of all distributions with a given mean and variance, the Gaussian has the largest entropy: it assumes the least beyond those two numbers. This is one reason it is the default model of an error whose details are unknown. In kinetic theory each velocity component of a molecule in a gas at temperature $T$ is Gaussian with mean $0$ and variance $k_B T/m$, as James Clerk Maxwell argued in 1860; for nitrogen at $300\unit{K}$ that standard deviation is about $298\unit{m/s}$ (see *[distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md)*). The Gaussian is also the large-count limit of the *[binomial and Poisson distributions](binomial-and-poisson-distributions.md)*, the limit law of the *[central limit theorem](central-limit-theorem.md)*, and the building block of the *[chi-squared and Student t distributions](../statistics/chi-squared-and-student-t-distributions.md)* used to judge fits and error bars.
