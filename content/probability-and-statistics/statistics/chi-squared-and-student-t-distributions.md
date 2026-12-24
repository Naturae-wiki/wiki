---
id: probability-and-statistics/statistics/chi-squared-and-student-t-distributions
title: Chi-squared and Student t distributions
summary: Sampling distributions for goodness of fit and for small-sample estimates of a mean.
prerequisites: [probability-and-statistics/probability/gaussian-distribution]
tags: [statistics, sampling-distributions, data-analysis]
aliases: [distribuzioni chi quadro e t di Student, distribuzione chi quadro, distribuzione t di Student]
references:
  - title: "Chi-squared distribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chi-squared_distribution"
    license: "CC-BY-SA-4.0"
    note: "Density, mode, gamma and exponential special cases, additivity, Cochran's theorem, skewness, table of critical values, history (Helmert 1875-6, Pearson 1900)."
  - title: "Student's t-distribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Student%27s_t-distribution"
    license: "CC-BY-SA-4.0"
    note: "Construction Z / sqrt(V/nu), variance nu/(nu-2), Cauchy case nu = 1, two-sided 95% critical values, history (Gosset 1908, Fisher 1925)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When [Gaussian](../probability/gaussian-distribution.md) variables are squared and summed, or when a Gaussian deviation is divided by a spread that was itself estimated from the data, new distributions appear. Two of them are the everyday tools of data analysis. The **chi-squared** distribution ($\chi^2$) answers "does this model fit my data, given my error bars?". **Student's $t$** distribution answers "how wide must my error bar on a mean be, when I had to estimate the scatter from only a few readings?". Both depend on a single whole number, the degrees of freedom, which counts how many independent pieces of random information went into the statistic.

## The chi-squared distribution

Let $Z_1, \dots, Z_k$ be independent standard normal variables. The sum of their squares,

$$
\chi^2_k = Z_1^2 + Z_2^2 + \dots + Z_k^2 ,
$$

follows the chi-squared distribution with $k$ degrees of freedom. It is the squared distance from the origin of a random point in $k$ dimensions whose coordinates are independent standard normals.

**Density, built up from $k = 1$.** For one variable, $P(Z^2 \le x) = P(-\sqrt x \le Z \le \sqrt x) = 2\Phi(\sqrt x) - 1$. Differentiating with respect to $x$ gives the density $x^{-1/2}e^{-x/2}/\sqrt{2\pi}$ for $x > 0$, which diverges at $x = 0$ because small values of $Z$ crowd together when squared. For general $k$ the density is

$$
f_k(x) = \frac{x^{k/2-1}\,e^{-x/2}}{2^{k/2}\,\Gamma(k/2)}, \qquad x > 0,
$$

where $\Gamma$ is the gamma function. Setting $k = 1$ and using $\Gamma(1/2) = \sqrt\pi$ recovers the formula just derived; $k = 2$ gives the exponential density $\tfrac12 e^{-x/2}$. The general case follows from the fact that independent $\chi^2$ variables add, degrees of freedom and all, which is plain from the definition.

**Mean and variance.** Since $\mathbb{E}[Z^2] = 1$ and $\mathbb{E}[Z^4] = 3$, each term has variance $3 - 1 = 2$, and the terms are independent, so

$$
\mathbb{E}[\chi^2_k] = k, \qquad \operatorname{Var}(\chi^2_k) = 2k .
$$

The most probable value is $k - 2$ for $k \ge 2$ (and $0$ for $k = 1$). The distribution is skewed to the right, with skewness $\sqrt{8/k}$; by the [central limit theorem](../probability/central-limit-theorem.md) it approaches the Gaussian $N(k, 2k)$ as $k$ grows, but slowly.

![Left panel: chi-squared densities for 1, 2, 5 and 10 degrees of freedom, each with a dot at its mean; right panel: Student t densities for 1 and 4 degrees of freedom compared with the standard normal, showing the heavier tails of t](../../../figures/probability-and-statistics/statistics/chi-squared-and-t-densities.svg)

The left panel of the figure shows the shapes: for small $k$ most of the probability sits below the mean, and the peak moves right and the curve becomes more symmetric as $k$ increases.

## Degrees of freedom and the sample variance

Take $n$ independent readings $x_i$ from $N(\mu, \sigma^2)$, with sample mean $\bar x$ and sample variance $s^2 = \frac{1}{n-1}\sum_i (x_i - \bar x)^2$. Then

$$
\frac{(n-1)s^2}{\sigma^2} = \sum_{i=1}^{n}\left(\frac{x_i - \bar x}{\sigma}\right)^2 \sim \chi^2_{n-1},
$$

and, for Gaussian data, $s^2$ is independent of $\bar x$ (a special case of Cochran's theorem). One degree of freedom is lost because the deviations $x_i - \bar x$ are not free: they always sum to zero, so only $n - 1$ of them are independent. This is also why $s^2$ divides by $n - 1$: its expectation is then exactly $\sigma^2$.

**Example.** Five readings give $s = 0.4\unit{V}$. The 2.5% and 97.5% points of $\chi^2_4$ are $0.484$ and $11.14$, so a 95% interval for $\sigma$ runs from $\sqrt{4 \times 0.16/11.14} = 0.24\unit{V}$ to $\sqrt{4 \times 0.16/0.484} = 1.15\unit{V}$. Five readings pin down the scatter only to within a factor of about two each way, which is the root of the next section.

## Goodness of fit

Suppose $N$ measurements $y_i$ with known Gaussian uncertainties $\sigma_i$ are compared with a model $y(x_i)$ whose $m$ free parameters have been fitted to the same data. The statistic

$$
\chi^2 = \sum_{i=1}^{N} \frac{\big(y_i - y(x_i)\big)^2}{\sigma_i^2}
$$

is a sum of squared standardised residuals, and if the model is right it behaves as $\chi^2_k$ with $k = N - m$ degrees of freedom; each fitted parameter removes one, just as $\bar x$ did above. A good fit has $\chi^2/k \approx 1$, with a typical scatter of this ratio of $\sqrt{2/k}$.

**Example.** A straight line ($m = 2$) is fitted to $N = 12$ points, so $k = 10$, and gives $\chi^2 = 18$. The reduced value is $1.8$, which is $0.8/\sqrt{0.2} \approx 1.8$ standard scatters above $1$. The exact probability of $\chi^2 \ge 18$ for $k = 10$ is $0.055$, so the fit is marginal: either the model is imperfect or the $\sigma_i$ are underestimated. A value much *below* $k$ is also a warning, usually of overestimated error bars.

**Counts.** Karl Pearson's test of 1900 applies the same idea to counts $O_j$ in categories with expected values $E_j$: $\chi^2 = \sum_j (O_j - E_j)^2/E_j$, where the denominator is the [Poisson](../probability/binomial-and-poisson-distributions.md) variance of each count. A die rolled $120$ times gives faces 1 to 6 with counts $14, 22, 16, 25, 19, 24$, against $20$ each expected. Then $\chi^2 = (36 + 4 + 16 + 25 + 1 + 16)/20 = 4.90$ with $k = 6 - 1 = 5$ (the total is fixed). The probability of a value this large or larger is $0.43$, far above the usual 5% threshold, whose critical value for $k = 5$ is $11.07$: no evidence that the die is biased.

## Student's t distribution

If $Z$ is standard normal and $V$ is an independent $\chi^2_\nu$ variable, the ratio

$$
T = \frac{Z}{\sqrt{V/\nu}}
$$

has the Student $t$ distribution with $\nu$ degrees of freedom. Its density is

$$
f_\nu(t) = \frac{\Gamma\!\left(\frac{\nu+1}{2}\right)}{\sqrt{\nu\pi}\;\Gamma\!\left(\frac{\nu}{2}\right)}\left(1 + \frac{t^2}{\nu}\right)^{-(\nu+1)/2} .
$$

It is symmetric and bell-shaped, but its tails fall off as a power of $t$ rather than as $e^{-t^2/2}$. Its variance is $\nu/(\nu - 2)$ for $\nu > 2$, larger than $1$; for $\nu = 1$ it is the Cauchy distribution, which has no mean at all. As $\nu \to \infty$, $V/\nu \to 1$ and $T$ becomes standard normal. The right panel of the figure shows the heavier tails: $P(|T| > 3)$ is $0.040$ for $\nu = 4$, fifteen times the Gaussian $0.0027$.

**Where it is used.** For $n$ Gaussian readings, $(\bar x - \mu)/(\sigma/\sqrt n)$ is standard normal and $(n-1)s^2/\sigma^2$ is an independent $\chi^2_{n-1}$. Their ratio, built exactly as above, cancels the unknown $\sigma$:

$$
t = \frac{\bar x - \mu}{s/\sqrt{n}} \sim t_{n-1} .
$$

A confidence interval for $\mu$ is $\bar x \pm t_{\nu}\,s/\sqrt{n}$, where $t_\nu$ is the critical value for the chosen confidence level. The two-sided 95% values are $12.71$ for $\nu = 1$, $4.30$ for $\nu = 2$, $2.776$ for $\nu = 4$, $2.262$ for $\nu = 9$ and $2.042$ for $\nu = 30$, approaching the Gaussian $1.960$.

**Example.** Five measurements give $\bar x = 10.2\unit{V}$ and $s = 0.4\unit{V}$, so $s/\sqrt 5 = 0.179\unit{V}$. With $\nu = 4$, the 95% interval is $10.2 \pm 2.776 \times 0.179 = 10.2 \pm 0.50\unit{V}$; the Gaussian factor $1.96$ would have claimed $\pm 0.35\unit{V}$. Testing the hypothesis $\mu = 10.0\unit{V}$ gives $t = 0.2/0.179 = 1.12$, well inside $\pm 2.776$ (a two-sided probability of $0.33$), so the data do not contradict it.

The distribution was published in 1908 in *Biometrika* by William Sealy Gosset, who worked for the Guinness brewery in Dublin and signed himself "Student"; Ronald Fisher later proved its form and made it widely used. The chi-squared distribution had been found by Friedrich Robert Helmert in 1875–76, as the distribution of the sample variance, before Pearson rediscovered it.

## Checks and common mistakes

**Dimensional check.** The numerator and denominator of $t$ both carry the unit of $x$, so $t$ is dimensionless; so is each term of $\chi^2$, a ratio of squares of the same quantity. **Limits:** $\nu \to \infty$ turns $t$ into the standard normal, and $k = 1$ turns $\chi^2$ into the square of a single Gaussian.

- **Miscounting degrees of freedom.** Every parameter fitted to the data, and every constraint such as a fixed total, removes one.
- **Using $\chi^2/k \approx 1$ with wrong error bars.** The test judges model and uncertainties together; it cannot tell which is wrong.
- **Small expected counts.** Pearson's approximation needs each $E_j$ to be reasonably large (a common rule asks for at least $5$); otherwise categories must be merged or exact methods used.
- **Non-Gaussian data with tiny samples.** Both results rely on Gaussian readings. For large $n$ the central limit theorem rescues the $t$ interval for the mean, but not the $\chi^2$ interval for $\sigma$.
- **Confusing $s$ with $s/\sqrt n$.** The first is the scatter of single readings, the second the uncertainty of their mean.
