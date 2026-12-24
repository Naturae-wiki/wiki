---
id: experimental-methods/statistics-for-physics/least-squares-fitting
title: Least squares fitting
summary: Fitting a model to data by minimizing the sum of squared residuals.
prerequisites: [experimental-methods/statistics-for-physics/maximum-likelihood-estimation]
tags: [statistics, data-analysis, curve-fitting, linear-regression, uncertainty]
aliases: [metodo dei minimi quadrati, regressione lineare]
references:
  - title: Least squares
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Least_squares
    license: CC-BY-SA-4.0
    note: Checked the history (Legendre 1805, Gauss 1809 and 1822), the Gauss-Markov conditions, the iterative solution of nonlinear problems and the assumption of negligible errors in x.
  - title: Weighted least squares
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Weighted_least_squares
    license: CC-BY-SA-4.0
    note: Checked the weights as inverse variances, the inverse covariance matrix for correlated data, the variance estimate S/(n - m) and that systematic errors are not included.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hang weights on a spring, measure how far it stretches, and plot force against extension. The points should lie on a straight line, but no single line passes through all of them, because each measurement carries an error. Which line should we draw, and how well do we know its slope? Least squares fitting answers both questions. It chooses the curve for which the sum of the squared vertical distances to the points is as small as possible, and it turns the error bars of the points into error bars on the parameters.

Adrien-Marie Legendre published the method in 1805. Gauss, who published it in 1809 and claimed to have used it since 1795, tied it to the probability of errors, which is the point of view taken here.

## Residuals and the quantity to minimize

We have $N$ points $(x_i, y_i)$. The $x_i$ are known with negligible error; each $y_i$ has a known standard deviation $\sigma_i$, in the units of $y$. A model $f(x;\vec\theta)$ predicts $y$ and contains $m$ unknown parameters $\vec\theta=(\theta_1,\dots,\theta_m)$. The **residual** of a point is the measured value minus the predicted one,

$$
r_i = y_i - f(x_i;\vec\theta).
$$

A residual of $0.1\unit{N}$ is alarming if the error is $0.01\unit{N}$ and unimportant if it is $1\unit{N}$, so each one is measured in units of its own error. The least squares estimate $\hat{\vec\theta}$ minimizes

$$
\chi^2(\vec\theta) = \sum_{i=1}^{N}\frac{\left[y_i - f(x_i;\vec\theta)\right]^2}{\sigma_i^2} = \sum_{i=1}^N w_i r_i^2,\qquad w_i = \frac{1}{\sigma_i^2}.
$$

The number $w_i$ is the **weight** of the point. If all the $\sigma_i$ are equal, the weights are a common factor that does not move the minimum, and the rule becomes the plain "smallest sum of squares".

Why squares? If the errors are Gaussian and independent, the log-likelihood is $-\chi^2/2$ plus a constant, as shown in [maximum likelihood estimation](maximum-likelihood-estimation.md). The best-fitting curve is then the one that makes the observed data most probable. The weights are not a matter of taste either: they come out of the same formula.

## Solving the straight line

Take $f(x) = a + bx$. At the minimum both partial derivatives of $\chi^2$ vanish:

$$
\frac{\partial\chi^2}{\partial a} = -2\sum_i w_i(y_i - a - bx_i) = 0,\qquad
\frac{\partial\chi^2}{\partial b} = -2\sum_i w_i x_i(y_i - a - bx_i) = 0 .
$$

Define the sums

$$
S = \sum_i w_i,\quad S_x = \sum_i w_i x_i,\quad S_y = \sum_i w_i y_i,\quad S_{xx} = \sum_i w_i x_i^2,\quad S_{xy} = \sum_i w_i x_i y_i .
$$

The two conditions become a pair of linear equations, the **normal equations**:

$$
S\,a + S_x\,b = S_y,\qquad S_x\,a + S_{xx}\,b = S_{xy} .
$$

Multiply the second by $S$, the first by $S_x$, and subtract to eliminate $a$. Eliminating $b$ in the same way gives the other parameter:

$$
\hat b = \frac{S S_{xy} - S_x S_y}{\Delta},\qquad \hat a = \frac{S_{xx}S_y - S_x S_{xy}}{\Delta},\qquad \Delta = S S_{xx} - S_x^2 .
$$

Dividing the first normal equation by $S$ gives $\bar y = \hat a + \hat b\bar x$, where $\bar x = S_x/S$ and $\bar y = S_y/S$ are weighted means. The fitted line always passes through the weighted centre of the data. The determinant can be written $\Delta = S\sum_i w_i(x_i-\bar x)^2$, so it is positive as soon as two points have different $x$, and the solution is unique. It is a minimum because $\chi^2$ is a sum of squares that grows without bound in every direction of the $(a,b)$ plane.

## Errors of the fitted parameters

The estimates are linear in the data. From the formula for $\hat b$,

$$
\hat b = \sum_i c_i y_i,\qquad c_i = \frac{w_i(S x_i - S_x)}{\Delta}.
$$

For independent measurements the variances add with squared coefficients, $\sigma_b^2 = \sum_i c_i^2\sigma_i^2$. Since $w_i^2\sigma_i^2 = w_i$,

$$
\sigma_b^2 = \frac{1}{\Delta^2}\sum_i w_i\left(S^2x_i^2 - 2S S_x x_i + S_x^2\right) = \frac{S^2S_{xx} - 2S S_x^2 + S S_x^2}{\Delta^2} = \frac{S}{\Delta}.
$$

The same steps for $\hat a$, and for the product of the two sets of coefficients, give

$$
\sigma_a^2 = \frac{S_{xx}}{\Delta},\qquad \mathrm{cov}(\hat a,\hat b) = -\frac{S_x}{\Delta}.
$$

These three numbers are the entries of the inverse of the matrix of the normal equations. The covariance matters. If the data lie at positive $x$, raising the slope forces the intercept down, so the two errors are tied together. The variance of the fitted line at any $x$ must include it:

$$
\sigma_f^2(x) = \sigma_a^2 + x^2\sigma_b^2 + 2x\,\mathrm{cov}(\hat a,\hat b) = \frac{1}{S} + \frac{S}{\Delta}(x-\bar x)^2 .
$$

The line is known best at $\bar x$ and worse the further we go from the data.

## Models with more parameters

The straight line is one case of a **linear model**, $f(x;\vec\theta) = \sum_k\theta_k g_k(x)$. "Linear" refers to the parameters: a parabola $a+bx+cx^2$ qualifies. With the matrix $A_{ik} = g_k(x_i)$ and the diagonal matrix $W$ of the weights, the same derivation gives

$$
(A^{T}WA)\,\hat{\vec\theta} = A^{T}W\vec y,\qquad \mathrm{cov}(\hat{\vec\theta}) = (A^{T}WA)^{-1}.
$$

If the measurements are correlated, $W$ becomes the inverse of their covariance matrix. If the model is nonlinear in its parameters, as in $Ae^{-t/\tau}$, there is usually no closed formula. A program starts from a guess, replaces the model by its tangent (a linear model) near the guess, solves that, and repeats. Such a search may fail to converge or may stop in a local minimum, so the starting values deserve thought.

## Worked example: a spring constant

A spring is stretched by $x$ and the force $y$ is read (illustrative data). The last reading is less precise.

| $x$ (cm) | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $y$ (N) | 0.62 | 1.08 | 1.45 | 2.07 | 2.38 |
| $\sigma$ (N) | 0.05 | 0.05 | 0.05 | 0.05 | 0.10 |

The weights are $400\unit{N^{-2}}$ for the first four points and $100\unit{N^{-2}}$ for the last: doubling the error divides the weight by four. With $x$ in centimetres and $y$ in newtons, the sums are $S = 1700$, $S_x = 4500$, $S_y = 2326$, $S_{xx} = 14500$, $S_{xy} = 7354$, and

$$
\Delta = 1700\times14500 - 4500^2 = 4.40\times10^6 .
$$

Hence

$$
\hat b = \frac{1700\times7354 - 4500\times2326}{4.40\times10^6} = 0.462\unit{N/cm},\qquad \hat a = \frac{14500\times2326-4500\times7354}{4.40\times10^6} = 0.144\unit{N},
$$

with $\sigma_b = \sqrt{1700/\Delta} = 0.020\unit{N/cm}$ and $\sigma_a = \sqrt{14500/\Delta} = 0.057\unit{N}$. The spring constant is $46.2\pm2.0\unit{N/m}$. The correlation coefficient of the two estimates is $-S_x/\sqrt{S S_{xx}} = -0.91$.

![Left: the five force readings of the example with their error bars and the weighted least squares line. Right: the residuals on a magnified scale. The shaded band is one standard deviation of the fitted line either side; it is narrowest at the weighted mean of x, about 2.65 cm, and opens out away from the data](../../../figures/experimental-methods/statistics-for-physics/weighted-line-fit.svg)

**Extrapolating.** At $x = 10\unit{cm}$ the line gives $4.77\unit{N}$ with $\sigma_f = 0.15\unit{N}$. Leaving out the covariance would give $0.20\unit{N}$; at $x=3\unit{cm}$, inside the data, it would give $0.08\unit{N}$ in place of the correct $0.025\unit{N}$.

**Is the line a good description?** The minimum is $\chi^2 = 5.7$ for five points and two parameters. A correct model gives on average $N - m = 3$, so the value is somewhat high but not remarkable; the *chi-squared test* makes this judgement quantitative.

**Does the intercept matter?** Hooke's law measured from the unstretched length has $a=0$. Forcing the line through the origin leaves one normal equation, $\hat b = S_{xy}/S_{xx} = 0.507\pm0.008\unit{N/cm}$, and $\chi^2$ rises to $12.0$. The increase, $6.3$, equals $(\hat a/\sigma_a)^2$, so the data prefer an offset at about $2.5$ standard deviations. One should check the zero of the force meter and of the ruler before believing the smaller error of the one-parameter fit.

## Checks

- **Dimensions.** $w$ has the units of $1/y^2$, so $\Delta$ has those of $x^2/y^4$ and $\sigma_b^2 = S/\Delta$ those of $(y/x)^2$, as a squared slope must. $\chi^2$ is a pure number.
- **A constant model.** With $f = a$ only, the condition is $S\,a = S_y$, so $\hat a$ is the weighted mean, with variance $1/S$. For $N$ equal errors this is $\sigma/\sqrt N$, the error of an ordinary average.
- **Two points.** With $N = 2$ the line passes through both and $\chi^2 = 0$: the fit works, but nothing is left to test the model.
- **All points at one $x$.** Then $\Delta = 0$ and the slope error diverges. To measure a slope well, spread the points widely in $x$.

## Common mistakes and limits

- **Taking a fit for a proof.** The method returns the best line even for data that lie on a parabola. Plot the residuals: a trend in them means that the model is wrong.
- **Rescaling errors without saying so.** When the $\sigma_i$ are unknown, one can assume the model is right and estimate a common error from $\sigma^2 \approx \sum_i r_i^2/(N-m)$. The fit then can no longer test the model, and many programs do this by default.
- **Ignoring outliers.** Because residuals are squared, one point ten standard deviations away contributes $100$ to $\chi^2$ and can drag the whole curve. Find out what happened to it before deleting it.
- **Fitting transformed data with the old weights.** Fitting $\ln y$ in place of $y$ changes the errors to about $\sigma_i/y_i$, and the weights must follow.
- **Forgetting errors in $x$ or common errors.** The derivation assumes exact $x_i$ and independent errors in $y$. A wrongly calibrated force meter shifts all points together, and no residual reveals it.

Gaussian errors are needed for the likelihood interpretation, but not for everything. For a linear model whose errors have zero mean, known relative variances and no correlation, least squares has the smallest variance among all unbiased estimates that are linear in the data (the Gauss–Markov theorem).

## Connections

Least squares is [maximum likelihood estimation](maximum-likelihood-estimation.md) for [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) errors. The value of $\chi^2$ at the minimum follows the [chi-squared distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md) with $N-m$ degrees of freedom when a linear model is correct and the errors are Gaussian, which is the basis of the *chi-squared test*. *Unfolding* solves a much larger least squares problem, with one parameter per bin of the true distribution, in which the correlations between parameters become the central difficulty.
