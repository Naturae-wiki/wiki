---
id: experimental-methods/measurement-and-uncertainty/gum
title: Guide to the Expression of Uncertainty in Measurement
summary: "The international standard framework for evaluating and reporting measurement uncertainty."
prerequisites: [experimental-methods/measurement-and-uncertainty/error-propagation]
tags: [measurement, uncertainty, metrology, coverage-factor, uncertainty-budget]
aliases: [guida all'espressione dell'incertezza di misura, incertezza estesa e fattore di copertura]
references:
  - title: "Measurement uncertainty"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Measurement_uncertainty"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: measurement model, input quantities, Type A and B, standard uncertainty, sensitivity coefficients, quadrature, rectangular and t distributions, Monte Carlo."
  - title: "Welch–Satterthwaite equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Welch%E2%80%93Satterthwaite_equation"
    license: "CC-BY-SA-4.0"
    note: "Checked in words, not the formula: effective degrees of freedom of a combination of independent variances, as a chi-squared approximation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A laboratory in one country calibrates a weight; a factory in another uses it. The certificate says $\pm0.02\unit{g}$. Is that one standard deviation, or a limit that is never exceeded? Does it contain only the scatter of the readings, or also the uncertainty of the balance? Without a common convention the number cannot be used. The *Guide to the Expression of Uncertainty in Measurement*, known as the **GUM**, supplies that convention. It was first published in 1993 in the name of several international organizations, and is maintained by the Joint Committee for Guides in Metrology.

Its central idea is simple. Whatever its origin, every contribution to the uncertainty is expressed in the same way, as a standard deviation. Contributions of all kinds can then be combined by one rule, and the result can be passed on as the input of somebody else's calculation.

## Measurement model and vocabulary

The quantity we want is the **measurand** $Y$. It is linked to **input quantities** $X_1,\dots,X_N$ by a **measurement model**

$$
Y = f(X_1,\dots,X_N).
$$

The inputs include everything that can influence the result: readings, constants from tables, and also corrections, such as the calibration error of an instrument, even when their best estimate is zero. We insert the best estimates $x_i$ and obtain the best estimate $y = f(x_1,\dots,x_N)$.

- The **standard uncertainty** $u(x_i)$ is the uncertainty of an input expressed as a standard deviation, in the unit of $x_i$.
- The **combined standard uncertainty** $u_c(y)$ is the resulting standard deviation of the result, in the unit of $y$.
- The **expanded uncertainty** $U = k\,u_c(y)$ gives an interval $y\pm U$ meant to contain a large fraction of the values that could reasonably be attributed to $Y$. The pure number $k$, usually between 2 and 3, is the **coverage factor**.

The GUM separates *error* from *uncertainty*. The error is the difference between the result and the true value, which we do not know. Uncertainty describes how incomplete our knowledge is, and that can be evaluated.

## Type A and Type B evaluation

The [distinction between random and systematic errors](random-and-systematic-errors.md) describes how errors behave. The GUM classifies instead the way in which an uncertainty is *found*.

**Type A** is an evaluation by statistical analysis of observations. For $n$ independent repeated readings with sample standard deviation $s$, the mean has $u = s/\sqrt n$, with $\nu = n-1$ **degrees of freedom**. This number tells how well $u$ itself is known.

**Type B** is an evaluation by any other means: a calibration certificate, a manufacturer's specification, earlier experience. We choose a probability distribution that describes what we know, and take its standard deviation. Three cases cover most needs.

- *A certificate quotes $U$ with factor $k$.* Then $u = U/k$.
- *Only limits $\pm a$ are known*, with no reason to prefer any value between them. The distribution is a rectangle of height $1/(2a)$, and

$$
u^2 = \int_{-a}^{a}\frac{x^2}{2a}\,\dd x = \frac{1}{2a}\cdot\frac{2a^3}{3} = \frac{a^2}{3},\qquad u = \frac{a}{\sqrt3}\approx0.58\,a .
$$

- *Limits $\pm a$, with central values more likely.* A triangular density $(a-|x|)/a^2$ gives

$$
u^2 = \frac{2}{a^2}\int_0^a x^2(a-x)\,\dd x = \frac{2}{a^2}\left(\frac{a^4}{3}-\frac{a^4}{4}\right) = \frac{a^2}{6},\qquad u = \frac{a}{\sqrt6}\approx0.41\,a .
$$

A digital display with last-digit step $q$ is a rectangle with $a = q/2$, so $u = q/\sqrt{12}$.

Type A is not automatically better. A standard deviation estimated from four readings is itself uncertain by some $40\%$, while a sound certificate may be much more reliable.

## Combining the contributions

The combination is the rule derived in [error propagation](error-propagation.md). With the **sensitivity coefficients** $c_i = \partial f/\partial x_i$, evaluated at the estimates,

$$
u_c^2(y) = \sum_{i=1}^N c_i^2\,u^2(x_i) + 2\sum_{i<j}c_i c_j\,u(x_i,x_j),
$$

where $u(x_i,x_j)$ is the covariance of two inputs. The formula assumes that $f$ is nearly linear over the range of the uncertainties. It treats Type A and Type B terms identically.

Covariances often arise because two readings share an instrument. The simplest cure is to rewrite the model so that the shared effect appears once, as an input of its own. The example below does this.

## From a standard deviation to a stated coverage

If the result is distributed like a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md), $k=2$ covers $95.4\%$ of the probability and $k=3$ covers $99.7\%$. The distribution tends to be nearly Gaussian when many independent inputs of comparable size contribute, by the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md). It is not when one rectangular input dominates.

When $u_c$ rests on few readings, the interval must be wider, and $k$ is taken from the [Student t distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md). For $95\%$ coverage $k = 2.36$ with $\nu=7$, against $1.96$ for very large $\nu$. But which $\nu$ belongs to a combination of terms? The **Welch–Satterthwaite formula** answers by matching variances.

For Gaussian readings, an estimated variance $u^2$ with $\nu$ degrees of freedom fluctuates from one experiment to another with variance $2u^4/\nu$, because $\nu s^2/\sigma^2$ is a chi-squared variable, of variance $2\nu$. For independent inputs $u_c^2 = \sum_i c_i^2u^2(x_i)$, so the variances of the terms add:

$$
\mathrm{var}(u_c^2) = \sum_i\frac{2\,c_i^4u^4(x_i)}{\nu_i} .
$$

Demand that $u_c^2$ fluctuate like a single estimate with $\nu_\text{eff}$ degrees of freedom, whose variance is $2u_c^4/\nu_\text{eff}$. Then

$$
\nu_\text{eff} = \frac{u_c^4(y)}{\displaystyle\sum_i c_i^4u^4(x_i)/\nu_i} .
$$

A Type B contribution regarded as exactly known has $\nu_i\to\infty$ and drops out of the sum. This is an approximation, since $u_c^2$ is not exactly distributed like a single estimate.

## Worked example: the density of a brass cylinder

The model is $\rho = 4m/(\pi d^2h)$, with illustrative data.

- **Mass:** $m = 133.52\unit{g}$; the certificate of the balance states $U = 0.02\unit{g}$ with $k=2$, so $u = 0.010\unit{g}$.
- **Diameter:** eight readings with a caliper have mean $d = 20.0025\unit{mm}$ and $s = 0.0212\unit{mm}$, so $u = 0.0212/\sqrt8 = 0.0075\unit{mm}$ with $\nu = 7$ (Type A).
- **Height:** $h = 50.02\unit{mm}$; the ends are not quite parallel, within $\pm0.02\unit{mm}$, so $u = 0.02/\sqrt3 = 0.0115\unit{mm}$.
- **Caliper calibration:** an unknown offset $\delta$, best estimate zero, certified with $U = 0.02\unit{mm}$, $k=2$: $u(\delta) = 0.010\unit{mm}$.
- **Caliper display:** step $0.01\unit{mm}$, so $u = 0.01/\sqrt{12} = 0.0029\unit{mm}$ on $d$. Its effect on $h$ is negligible.

The estimate is $\rho = 8.4946\unit{g/cm^3}$. The sensitivities are

$$
c_m = \frac{\rho}{m} = 0.0636\unit{cm^{-3}},\quad c_d = -\frac{2\rho}{d} = -0.849\unit{\frac{g/cm^3}{mm}},\quad c_h = -\frac{\rho}{h} = -0.170\unit{\frac{g/cm^3}{mm}} .
$$

The offset $\delta$ shifts $d$ and $h$ together, so its coefficient is $c_d+c_h = -1.019$ in the same unit.

| Input | Type | $u(x_i)$ | $\lvert c_i\rvert u(x_i)$ in $\mathrm{g/cm^3}$ | share of $u_c^2$ |
|---|---|---|---|---|
| calibration $\delta$ | B | $0.010\unit{mm}$ | 0.0102 | 67% |
| diameter, scatter | A | $0.0075\unit{mm}$ | 0.0064 | 26% |
| display | B | $0.0029\unit{mm}$ | 0.0025 | 4% |
| height, parallelism | B | $0.0115\unit{mm}$ | 0.0020 | 2% |
| mass | B | $0.010\unit{g}$ | 0.0006 | 0.3% |

This table is the **uncertainty budget**. Adding the squares gives $u_c = 0.0124\unit{g/cm^3}$. The effective number of degrees of freedom is $\nu_\text{eff} = 0.0124^4/(0.0064^4/7) \approx 100$, so $k=2$ is justified for about $95\%$ coverage, and $U = 0.025\unit{g/cm^3}$. The report reads:

> $\rho = (8.495\pm0.025)\unit{g/cm^3}$, where the number after $\pm$ is the expanded uncertainty with coverage factor $k=2$, corresponding to a coverage probability of about $95\%$.

![Left: two distributions with the same limits, plus and minus a. The rectangle has a standard uncertainty of 0.58 a, the triangle, dashed, of 0.41 a; the short vertical lines mark these values on both sides. Right: the uncertainty budget of the brass cylinder. Each bar is one contribution to the uncertainty of the density, and the hatched bar is their combination in quadrature, only slightly longer than the largest](../../../figures/experimental-methods/measurement-and-uncertainty/uncertainty-budget.svg)

**What the budget teaches.** Taking 32 diameter readings instead of eight would reduce $u_c$ only to $0.0111\unit{g/cm^3}$. A better-calibrated caliper would help more.

**Check by simulation.** Drawing four million sets of inputs from their distributions (a Student t distribution for the averaged readings) and computing $\rho$ each time, $95\%$ of the results lie between $8.469$ and $8.520\unit{g/cm^3}$, in agreement with $8.495\pm0.025$. This **Monte Carlo** propagation is the subject of a supplement to the GUM, for models that are strongly nonlinear or results that are far from Gaussian.

## Checks

- **Dimensions.** Each product $c_iu(x_i)$ has the unit of $y$; for the mass, $\mathrm{cm^{-3}\times g} = \mathrm{g/cm^3}$.
- **One input only.** If a single Type A term is present, the Welch–Satterthwaite formula gives $\nu_\text{eff} = \nu_1$, as it must.
- **Shared effect.** Treating the caliper offset as two independent errors would give $0.0087$ instead of $0.0102\unit{g/cm^3}$ for that line: too small, because the two shifts act in the same direction.

## Common mistakes and limits

- **Taking a certificate's $U$ for $u$.** Divide by the stated $k$ first; otherwise, for $k=2$, the contribution is doubled.
- **Reporting $\pm$ without saying what it is.** State whether the number is $u_c$ or $U$, and in the second case $k$.
- **Equating Type A with random and Type B with systematic.** A calibration offset can be evaluated from repeated comparisons, which is Type A.
- **Counting twice.** If the scatter of the readings already includes the rounding of the display, adding a display term again overestimates slightly. Here it was kept as a cautious choice.
- **Dividing Type B terms by $\sqrt n$.** Repeating readings does not reduce a calibration uncertainty common to all of them.
- **Expecting the budget to reveal what it omits.** A forgotten influence stays forgotten. A known bias should be corrected, not hidden in a larger $U$.

## Connections

The GUM turns the formula of [error propagation](error-propagation.md) into a complete procedure: model, standard uncertainties, sensitivities, combination, coverage, report. Certified values lead back to the [SI units](si-units.md) through an unbroken chain of calibrations, each with its own uncertainty, which is what *traceability* means. The probability assigned in a Type B evaluation expresses knowledge, not a frequency, and is close in spirit to *Bayesian methods*, while intervals with a guaranteed long-run frequency are the subject of *confidence intervals*.
