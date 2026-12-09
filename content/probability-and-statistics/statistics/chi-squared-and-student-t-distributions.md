---
id: probability-and-statistics/statistics/chi-squared-and-student-t-distributions
title: Chi-squared and Student t distributions
summary: Sampling distributions for goodness of fit and for small-sample estimates of a mean.
prerequisites: [probability-and-statistics/probability/gaussian-distribution]
tags: [statistics, sampling-distributions, data-analysis]
aliases: [distribuzioni chi quadro e t di Student, distribuzione chi quadro, distribuzione t di Student]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When a [Gaussian](../probability/gaussian-distribution.md) variable is squared, summed or divided by an estimated spread, new distributions appear. Two of them are the working tools of data analysis: $\chi^2$ judges whether a model fits, and Student's $t$ gives honest error bars when the standard deviation must itself be estimated from few data.

## The chi-squared distribution

Let $Z_1, \dots, Z_k$ be independent standard normal variables. The sum of their squares,

$$
\chi^2_k = Z_1^2 + Z_2^2 + \dots + Z_k^2
$$

follows the chi-squared distribution with $k$ degrees of freedom. Since $\mathbb{E}[Z^2] = 1$ and $\operatorname{Var}(Z^2) = 2$ (using $\mathbb{E}[Z^4] = 3$), the mean and variance are

$$
\mathbb{E}[\chi^2_k] = k, \qquad \operatorname{Var}(\chi^2_k) = 2k
$$

The distribution is skewed to the right for small $k$ and approaches a Gaussian for large $k$.

## Goodness of fit

Suppose $N$ measurements $y_i$ with known Gaussian uncertainties $\sigma_i$ are compared with a model $y(x_i)$ that has $m$ free parameters fitted to the data. The statistic

$$
\chi^2 = \sum_{i=1}^{N} \frac{\big(y_i - y(x_i)\big)^2}{\sigma_i^2}
$$

is a sum of squared standardised residuals and behaves as $\chi^2_k$ with $k = N - m$ degrees of freedom. A good fit has $\chi^2/k \approx 1$; the typical scatter of this ratio is $\sqrt{2/k}$.

**Example.** A straight line ($m = 2$) is fitted to $N = 12$ points, so $k = 10$, and gives $\chi^2 = 18$. The reduced value is $1.8$, which is $0.8/\sqrt{0.2} \approx 1.8$ standard scatters above $1$. The exact probability of obtaining $\chi^2 \ge 18$ for $k = 10$ is about $0.055$, so the fit is marginal: either the model is imperfect or the $\sigma_i$ are underestimated.

## Student's t distribution

For $n$ independent readings from a Gaussian with true mean $\mu$, let $\bar x$ be their sample mean and $s^2 = \frac{1}{n-1}\sum_i (x_i - \bar x)^2$ the sample variance. If the true $\sigma$ were known, $(\bar x - \mu)/(\sigma/\sqrt{n})$ would be standard normal. Replacing $\sigma$ by $s$ gives

$$
t = \frac{\bar x - \mu}{s/\sqrt{n}}
$$

which follows the Student $t$ distribution with $\nu = n - 1$ degrees of freedom. It is symmetric and bell shaped but with heavier tails than a Gaussian, reflecting the extra uncertainty in $s$. As $\nu \to \infty$ it converges to the standard normal. A confidence interval for $\mu$ is $\bar x \pm t_{\nu}\,s/\sqrt{n}$, where $t_\nu$ is the critical value for the chosen confidence level.

**Example.** Five measurements give $\bar x = 10.2\unit{V}$ and $s = 0.4\unit{V}$, so $s/\sqrt 5 = 0.179\unit{V}$. For a 95% interval with $\nu = 4$ the critical value is $t_4 = 2.776$ (compared with $1.96$ for a Gaussian). The interval is $10.2 \pm 2.776 \times 0.179 = 10.2 \pm 0.50\unit{V}$. Testing the hypothesis $\mu = 10.0\unit{V}$ gives $t = 0.2/0.179 = 1.12$, well inside $\pm 2.776$, so the data do not contradict it.

**Dimensional check.** Both numerator and denominator of $t$ have the dimension of $x$, so $t$ is dimensionless, as is $\chi^2$ since each term is a ratio of squares of the same quantity.
