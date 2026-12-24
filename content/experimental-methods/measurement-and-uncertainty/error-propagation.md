---
id: experimental-methods/measurement-and-uncertainty/error-propagation
title: Error propagation
summary: "Combining the uncertainties of measured quantities to obtain the uncertainty of a derived quantity."
prerequisites: [experimental-methods/measurement-and-uncertainty/random-and-systematic-errors]
tags: [measurement, uncertainty, error-propagation, covariance, data-analysis]
aliases: [propagazione degli errori, propagazione delle incertezze]
references:
  - title: "Propagation of uncertainty"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Propagation_of_uncertainty"
    license: "CC-BY-SA-4.0"
    note: "Rules for sum, product, power, logarithm and exponential, covariance term, cancellation for fully correlated differences, limits of linearization, Monte Carlo."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Few quantities are measured directly. The acceleration of gravity comes from a length and a period, a density from a mass and a volume, a resistance from a voltage and a current. Each measured quantity has an uncertainty, and the result computed from them must have one too. Error propagation is the rule for finding it.

The idea fits in one sentence. If an input shifts by a small amount, the result shifts by that amount times the slope of the formula; do this for every input, then add the shifts **in quadrature** (the square root of the sum of squares) if the inputs err independently. Quadrature replaces ordinary addition because independent errors rarely all push in the same direction.

## The propagation formula

Let the result be $q = f(x, y, \dots)$. The inputs have measured values $x_0, y_0,\dots$ and standard uncertainties $u_x, u_y,\dots$ (one standard deviation each, in the unit of the input). If the uncertainties are small enough for $f$ to be nearly linear over them, and the errors of different inputs are independent, then

$$
u_q^2 = \left(\frac{\partial f}{\partial x}\right)^2u_x^2 + \left(\frac{\partial f}{\partial y}\right)^2u_y^2 + \dots
$$

with the partial derivatives taken at the measured values. The derivative $\partial f/\partial x$ is the **sensitivity** of the result to $x$: how much $q$ changes per unit change of $x$, with everything else held fixed. If the errors are not independent, further terms appear, given below.

## Where it comes from

Let $\delta x$ and $\delta y$ be the actual, unknown errors of two inputs. To first order in small quantities the function can be replaced by its tangent plane, whose slopes are the components of the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md):

$$
\delta q = f(x_0+\delta x,\,y_0+\delta y) - f(x_0,y_0) \approx f_x\,\delta x + f_y\,\delta y ,
$$

where $f_x$ and $f_y$ are short for the two partial derivatives. Square it:

$$
\delta q^2 = f_x^2\,\delta x^2 + f_y^2\,\delta y^2 + 2f_xf_y\,\delta x\,\delta y .
$$

Now average over an imaginary endless series of repeated experiments, written $\langle\cdot\rangle$. The errors average to zero, any known bias having been corrected, and by definition $\langle\delta x^2\rangle = u_x^2$ and $\langle\delta y^2\rangle = u_y^2$. The average of the product is the **covariance**, $u_{xy} = \langle\delta x\,\delta y\rangle$. So

$$
u_q^2 = f_x^2u_x^2 + f_y^2u_y^2 + 2f_xf_y\,u_{xy} .
$$

If the errors are independent, $\delta x$ averages to zero whatever the value of $\delta y$, so $u_{xy}=0$ and the formula of the previous section follows. More inputs add more squares and one covariance term for every pair.

The derivation used only the averages of squares and products. It does not need Gaussian errors, only a function that is close to its tangent over the range of the errors.

## The common cases

Apply the formula to independent $x$ and $y$.

**Sum or difference**, $q = x\pm y$. Here $f_x = 1$ and $f_y=\pm1$, and the sign disappears on squaring:

$$
u_q = \sqrt{u_x^2 + u_y^2} .
$$

**Multiplication by an exact constant**, $q = Cx$: $u_q = |C|\,u_x$.

**Product of powers**, $q = C\,x^a y^b$ with exact $C$, $a$, $b$. Then $f_x = a\,q/x$ and $f_y = b\,q/y$. Dividing the formula by $q^2$,

$$
\frac{u_q}{|q|} = \sqrt{a^2\left(\frac{u_x}{x}\right)^2 + b^2\left(\frac{u_y}{y}\right)^2} .
$$

*Relative* uncertainties combine, each weighted by its exponent. A square doubles the relative uncertainty and a square root halves it. Products ($a=b=1$) and quotients ($a=1$, $b=-1$) follow the same rule.

**Logarithm**, $q=\ln x$: $u_q = u_x/x$. **Exponential**, $q = e^{x}$ with $x$ a pure number: $u_q/q = u_x$.

These rules sharpen those for [significant figures](significant-figures.md): absolute uncertainties for sums, relative ones for products, now with quadrature instead of "the worst one wins".

For a formula too long to differentiate, use small shifts. Compute $\Delta_x = f(x_0+u_x, y_0,\dots) - f(x_0,y_0,\dots)$, do the same for each input in turn, and take $u_q\approx\sqrt{\Delta_x^2+\Delta_y^2+\dots}$. This is the same tangent approximation carried out by a computer.

## Worked example: gravity from a pendulum

A pendulum has length $l = 0.850\pm0.001\unit{m}$ and period $T_p = 1.854\pm0.004\unit{s}$, the value found in [random and systematic errors](random-and-systematic-errors.md). For small swings of a [simple pendulum](../../mechanics/oscillations/simple-pendulum.md),

$$
g = \frac{4\pi^2l}{T_p^2} = \frac{4\pi^2\times0.850\unit{m}}{(1.854\unit{s})^2} = 9.762\unit{m/s^2} .
$$

This is a product of powers with $a = 1$ and $b=-2$. The relative uncertainties are

$$
\frac{u_l}{l} = 0.12\%,\qquad \frac{u_T}{T_p} = 0.22\%,\qquad 2\,\frac{u_T}{T_p} = 0.43\% ,
$$

so

$$
\frac{u_g}{g} = \sqrt{(0.12\%)^2 + (0.43\%)^2} = 0.45\%,\qquad u_g = 0.044\unit{m/s^2} .
$$

The result is $g = 9.76\pm0.04\unit{m/s^2}$. The familiar $9.81\unit{m/s^2}$ lies about one standard uncertainty away, which is unremarkable.

**The error budget.** The timing dominates. Measuring the length twice as well would only reduce $u_g$ from $0.044$ to $0.043\unit{m/s^2}$; timing twice as well would reduce it to $0.024\unit{m/s^2}$. Finding out where effort pays is the most practical use of error propagation, and it can be done before the experiment starts.

**Check by shifts.** Adding $1\unit{mm}$ to $l$ changes $g$ by $+0.0115\unit{m/s^2}$; adding $0.004\unit{s}$ to $T_p$ changes it by $-0.0420\unit{m/s^2}$. In quadrature, $0.044\unit{m/s^2}$, as before.

## Worked example: a small difference

A beaker weighs $25.38\pm0.01\unit{g}$ empty and $25.43\pm0.01\unit{g}$ with a grain of salt, with independent errors. The salt has mass

$$
0.05\pm\sqrt{0.01^2+0.01^2}\unit{g} = 0.050\pm0.014\unit{g} .
$$

Two weighings good to $0.04\%$ give a difference good to $28\%$. The absolute uncertainty hardly grew, but the value it refers to collapsed.

If instead the $0.01\unit{g}$ were a zero error of the balance, the same in both weighings, then $\delta x = \delta y$ and the difference would be free of it altogether.

## When the errors are linked

The last remark is a case of correlation. If two inputs share the same error, $\delta x=\delta y$, then $u_{xy} = u_x^2=u_y^2 = u^2$, and the general formula gives

$$
u_{x-y}^2 = u^2+u^2-2u^2 = 0,\qquad u_{x+y}^2 = u^2 + u^2 + 2u^2 = (2u)^2 .
$$

In the sum the uncertainties add directly; in the difference they cancel. The same happens with relative errors. Suppose a tape measure is stretched by an unknown amount of about $0.5\%$, and we use it for both sides of a rectangle of $0.300\unit{m}$ by $0.200\unit{m}$. The area is uncertain by $2\times0.5\% = 1.0\%$, not by $\sqrt2\times0.5\% = 0.7\%$, while the ratio of the sides is not affected at all. Whether a common systematic error hurts or cancels depends on the formula, so experiments are often designed to measure ratios or differences.

Covariances also arise without any shared instrument. The slope and intercept from a *least squares fit* are computed from the same points and are normally correlated.

## When the tangent is not enough

![The function y = 1/x near x = 1, solid, with its tangent, dashed. The grey bell on the lower axis is the distribution of the measured x. On the left axis are the resulting distributions of y: exact (solid, shaded) and according to the tangent line (dashed). With an uncertainty of 8% in x the two almost coincide; with 25% the exact distribution is lopsided, with its peak moved down and a long tail upwards](../../../figures/experimental-methods/measurement-and-uncertainty/tangent-line-propagation.svg)

The formula assumes that $f$ is nearly straight across the interval $x_0\pm u_x$. In the figure, $y = 1/x$ at $x=1$. The tangent predicts $1.00\pm0.25$ when $u_x=0.25$. The interval from $x = 0.75$ to $1.25$ actually maps to $y$ from $0.80$ to $1.33$: the error bar is lopsided. For $u_x = 0.04$ the true range is $0.962$ to $1.042$, and $\pm0.04$ is an excellent description.

A quick test is to compare $f(x_0+u_x)$ and $f(x_0-u_x)$ with $f(x_0)$. If the two shifts differ clearly in size, the tangent is too crude. At a maximum or minimum of $f$ the slope is zero and the formula gives $u_q=0$, which only means that the second-order term has taken over. In such cases one draws many random values of the inputs from their distributions and computes $q$ for each (the **Monte Carlo** method). The spread of the results is the answer, with no linear approximation.

## Checks

- **Dimensions.** $(\partial f/\partial x)\,u_x$ has the unit of $f/x$ times that of $x$, hence the unit of $q$, for each term.
- **One dominant input.** If one contribution $|\partial f/\partial x|\,u_x$ is ten times another, the smaller changes $u_q$ by only $0.5\%$, since $\sqrt{1+0.01}\approx1.005$. It can be ignored.
- **The mean.** For $\bar x = \frac1n\sum_i x_i$ each sensitivity is $1/n$, so $u^2 = n(u_x/n)^2$ and $u = u_x/\sqrt n$, the standard error of the mean.

## Common mistakes

- **Adding relative uncertainties in a sum**, or absolute ones in a product.
- **Treating $x^2$ as a product of independent factors.** That would give $\sqrt2\,u_x/x$. The two factors are the same number with the same error, so the answer is $2u_x/x$.
- **Propagating step by step and losing correlations.** In $q = x/(x+y)$ the numerator and denominator share $x$. Differentiate the complete formula instead.
- **Subtracting variances for a difference.** With independent errors the uncertainties of $x-y$ and $x+y$ are equal.
- **Believing that the formula covers what was left out.** It propagates only the uncertainties it is given. An overlooked bias stays overlooked.

## Connections

The inputs are the uncertainties estimated in [random and systematic errors](random-and-systematic-errors.md). The variance of a sum of independent quantities, used here at first order, belongs to the theory of [random variables](../../probability-and-statistics/probability/random-variables.md). Least squares fitting applies the same rule to get the uncertainty of fitted parameters. The *Guide to the Expression of Uncertainty in Measurement* makes this formula, covariances included, its standard way of combining uncertainties.
