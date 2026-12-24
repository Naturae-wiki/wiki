---
id: experimental-methods/statistics-for-physics/chi-squared-test
title: Chi-squared test
summary: "A statistic measuring the agreement between data and a model, used to assess goodness of fit."
prerequisites: [experimental-methods/statistics-for-physics/least-squares-fitting]
tags: [statistics, data-analysis, goodness-of-fit, chi-squared, p-value, degrees-of-freedom]
aliases: [test del chi quadro, test del chi quadrato]
references:
  - title: Reduced chi-squared statistic
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Reduced_chi-squared_statistic
    license: CC-BY-SA-4.0
    note: Checked the definition as chi-squared per degree of freedom, n - m degrees of freedom, and the reading of values well above 1, near 1 and below 1.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A least squares fit always returns a best curve, even when the curve is the wrong one. Before trusting its parameters we should ask whether the data and the curve are compatible at all. The points will never lie exactly on the curve, because they carry errors. But if the error bars are honest, a correct model misses a typical point by about one error bar. If the misses are much larger, something is wrong.

The chi-squared test turns this judgement by eye into a number. It adds up the squared misses, each measured in units of its own error bar, and compares the total with what pure chance would produce if the model were true.

## The statistic and the p-value

We have $N$ measurements $y_i$ with known standard deviations $\sigma_i$, and a model $f(x_i;\vec\theta)$ whose $m$ parameters have been fitted by [least squares](least-squares-fitting.md). The test statistic is the minimum reached by the fit,

$$
\chi^2_\text{min} = \sum_{i=1}^N\frac{\left[y_i - f(x_i;\hat{\vec\theta})\right]^2}{\sigma_i^2} ,
$$

a pure number. The **null hypothesis** is that the model is correct for some values of its parameters and that the stated errors are correct. Assume in addition that

1. the errors are Gaussian, independent, and have the stated $\sigma_i$;
2. the model is linear in its parameters, or nearly so within their uncertainties.

Then $\chi^2_\text{min}$ follows the [chi-squared distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md) with

$$
k = N - m
$$

**degrees of freedom**. Its mean is $k$ and its standard deviation is $\sqrt{2k}$. The result of the test is the **p-value**,

$$
p = P\left(\chi^2_k \ge \chi^2_\text{min}\right) = \int_{\chi^2_\text{min}}^\infty f_k(x)\,\dd x ,
$$

where $f_k$ is the density of that distribution. In words: if the null hypothesis were true and the experiment were repeated many times, a fraction $p$ of the repetitions would agree with the model as badly as ours, or worse. A small $p$ is evidence against the hypothesis. The limit below which the model is rejected, often $0.05$ or $0.01$, must be chosen before looking at the result.

## Why N minus m

With all parameters known in advance, $\chi^2$ would be a sum of $N$ squared standard Gaussian variables, which is the definition of a chi-squared variable with $N$ degrees of freedom. Fitting changes the count, and the reason is geometrical.

Let $z_i = [y_i - f(x_i;\vec\theta_\text{true})]/\sigma_i$ be the true errors in units of $\sigma_i$: under the assumptions, $N$ independent standard Gaussian variables. Collect them in a vector $\vec z$ with $N$ components. For a linear model $f = \sum_j\theta_jg_j(x)$, changing the parameters by $\delta\vec\theta$ changes the scaled residuals from $\vec z$ to

$$
\vec z - \sum_{j=1}^m\delta\theta_j\,\vec a_j,\qquad (\vec a_j)_i = \frac{g_j(x_i)}{\sigma_i} .
$$

As $\delta\vec\theta$ varies, the subtracted vector sweeps out the $m$-dimensional subspace spanned by $\vec a_1,\dots,\vec a_m$, assumed independent. The fit makes the length of the difference as small as possible, so it subtracts exactly the orthogonal projection of $\vec z$ onto that subspace. What remains is the component of $\vec z$ in the $N-m$ dimensions perpendicular to it.

Now choose new orthonormal axes, the first $m$ in the subspace and the others perpendicular to it, and call $z'_1,\dots,z'_N$ the components of $\vec z$ along them. The joint density of the $z_i$ is proportional to $e^{-|\vec z|^2/2}$. It depends only on the length of $\vec z$, which a rotation leaves unchanged. So the $z'_i$ are again independent standard Gaussians, and

$$
\chi^2_\text{min} = \sum_{i=m+1}^N z_i'^2 ,
$$

a sum of $N-m$ squares. Each fitted parameter absorbs one direction of the noise.

**Comparing two fits.** The discarded part, $\sum_{i\le m}z_i'^2$, is also useful. Suppose a simpler model is obtained by fixing $q$ of the parameters. If the simpler model is true, the rise $\Delta\chi^2$ caused by fixing them is a sum of $q$ squares by the same argument, and follows a chi-squared distribution with $q$ degrees of freedom. This tests whether extra parameters are needed.

## Reading the result

A quick guide is the **reduced chi-squared**, $\chi^2_\text{min}/k$. It should be near $1$, but *how* near depends on $k$: its standard deviation is $\sqrt{2/k}$. A value of $1.5$ is ordinary for $k=10$ ($p = 0.13$) and practically impossible for $k = 100$ ($p = 0.0009$).

![Left: the chi-squared density for three degrees of freedom. The shaded area to the right of the observed value 5.7 is the p-value, 0.13. Right: the range in which a correct model keeps its reduced chi-squared 90 per cent of the time (shaded band), against the number of degrees of freedom on a logarithmic scale. The band closes around 1 as the number grows. The straight-line fit with an offset (circle) lies inside, the line forced through the origin (diamond) outside](../../../figures/experimental-methods/statistics-for-physics/chi-squared-tail-and-band.svg)

- **Much above 1.** The model is wrong, or the $\sigma_i$ are too small, or an unnoticed effect moves the points. The test cannot tell which.
- **About 1.** The data give no reason to reject the model. That does not prove it.
- **Much below 1.** The agreement is too good. Usually the $\sigma_i$ are overestimated or the errors are correlated; sometimes the form of the model was chosen after seeing the data, so that it follows their noise more closely than $k$ allows for. Here one looks at the other tail, $1-p$.

## Worked example: does the spring obey a straight line?

The page on least squares fitting measured the force of a spring at five extensions. The line $y = a+bx$ gave $\chi^2_\text{min} = 5.7$. The residuals divided by their errors are

$$
0.27,\quad 0.22,\quad -1.63,\quad 1.52,\quad -0.76 ,
$$

whose squares add up to $0.07 + 0.05 + 2.65 + 2.32 + 0.58 = 5.67$. There are $k = 5-2=3$ degrees of freedom, so $\chi^2_\text{min}/k = 1.9$ and $p = 0.13$. One correct experiment in eight would look at least this bad. The line survives.

**Forced through the origin**, the model $y = bx$ has one parameter and gives $\chi^2_\text{min} = 12.0$ with $k=4$, so $p = 0.018$. A test at the $5\%$ level rejects it; one at the $1\%$ level does not.

**Is the offset real?** This is the comparison of two fits. Fixing one parameter raised $\chi^2$ by $\Delta\chi^2 = 6.3$, and for one degree of freedom $p = 0.012$. Since $\sqrt{6.3} = 2.5$, this is the same as saying that the offset is $2.5$ standard deviations from zero. The comparison is sharper than the overall test, because it asks one specific question instead of testing for every possible disagreement.

## Worked example: counts in classes

A detector is read in $100$ equal time intervals. It records $0$, $1$, $2$, $3$ and $4$ or more events in $11$, $28$, $26$, $19$ and $16$ intervals (illustrative data), and the mean over all intervals is $\hat\mu = 2.09$. Do the counts follow a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md)?

For counted data the statistic is Pearson's, $\chi^2 = \sum_j(O_j-E_j)^2/E_j$, with observed numbers $O_j$ and expected numbers $E_j$. It follows the chi-squared distribution only approximately, when the $E_j$ are not too small; a common rule asks for at least $5$ in each class. That is why the rare high counts have been merged. The expected numbers are $E_n = 100\,e^{-\hat\mu}\hat\mu^n/n!$, with the last class containing the remainder:

| events | 0 | 1 | 2 | 3 | 4 or more |
|---|---|---|---|---|---|
| observed | 11 | 28 | 26 | 19 | 16 |
| expected | 12.4 | 25.9 | 27.0 | 18.8 | 15.9 |

The sum is $\chi^2 = 0.37$. Of the five classes, one degree of freedom is lost because the totals must agree and one because $\hat\mu$ was estimated from the data, leaving $k=3$ and $p = 0.95$. The Poisson hypothesis is entirely compatible with the counts. The fit is good but not suspiciously so: one time in twenty, chance gives an even smaller $\chi^2$.

## Checks

- **Dimensions.** Every term is a ratio of squares of the same quantity, so $\chi^2$ has no unit and does not depend on whether $y$ is in newtons or millinewtons.
- **As many parameters as points.** For $m = N$ the curve passes through every point, $\chi^2_\text{min}=0$ and $k=0$: nothing is left to test.
- **Many degrees of freedom.** For large $k$ the distribution approaches a Gaussian of mean $k$ and width $\sqrt{2k}$, by the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md).
- **Wrong error bars.** If every $\sigma_i$ is overestimated by a factor $2$, $\chi^2$ is divided by $4$. The result depends strongly on the errors one claims.

## Common mistakes and limits

- **Reading $p$ as the probability that the model is true.** It is the probability of data this extreme *given* the model, a different thing.
- **Rescaling the errors to get $\chi^2/k = 1$ and then quoting the test.** Once the errors have been adjusted using the fit, the test is empty.
- **Ignoring the order of the residuals.** Squaring throws away the signs. Ten residuals of $+0.9$ followed by ten of $-0.9$ give a good $\chi^2$ and obviously a wrong curve. Always plot them.
- **Judging $\chi^2/k$ without $k$.** The figure shows how the acceptable range narrows.
- **Applying $k=N-m$ to strongly nonlinear models.** The projection argument needs a flat subspace. When in doubt, simulate many data sets from the fitted model and use the distribution of $\chi^2_\text{min}$ they give.
- **Testing many models and reporting the best.** Among twenty tests of true hypotheses, one on average has $p<0.05$.

## Connections

The test uses the minimum computed in [least squares fitting](least-squares-fitting.md) and, through it, the Gaussian likelihood of [maximum likelihood estimation](maximum-likelihood-estimation.md). It is one example of the general procedure of *hypothesis testing*, where the choice of the limit on $p$ and the two ways of being wrong are studied. The curve $\Delta\chi^2 = 1$ around the minimum, read in the opposite direction, gives *confidence intervals* for the parameters.
