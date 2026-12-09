---
id: analysis/complex-analysis/saddle-point-and-stationary-phase-methods
title: Saddle-point and stationary-phase methods
summary: Asymptotic evaluation of oscillatory or exponentially peaked integrals from points of stationarity.
prerequisites: [analysis/complex-analysis/real-integrals-by-contour-methods]
tags: [complex-analysis, asymptotics, integrals]
aliases: [metodo del punto di sella e della fase stazionaria, metodo del punto di sella, metodo della fase stazionaria]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When an integral contains a large parameter $\lambda$ multiplying an exponent, the integral is dominated by a few special points. The saddle-point (Laplace) method handles real exponentials, and the stationary-phase method handles oscillating ones. Both are large-$\lambda$ approximations, not exact results.

## Laplace's method

Consider $I(\lambda) = \int_a^b h(x)\,e^{\lambda g(x)}\,\dd x$ with real $g$ and $\lambda\to+\infty$. If $g$ has a single interior maximum at $x_0$, with $g'(x_0) = 0$ and $g''(x_0) < 0$, then only a small neighbourhood contributes. Expanding $g(x)\approx g(x_0) + \tfrac12 g''(x_0)(x - x_0)^2$ gives a Gaussian integral:

$$
I(\lambda)\approx h(x_0)\,e^{\lambda g(x_0)}\sqrt{\frac{2\pi}{\lambda\,|g''(x_0)|}} .
$$

The relative error is of order $1/\lambda$.

**Example (Stirling's formula).** $n! = \int_0^\infty t^n e^{-t}\,\dd t$. Substituting $t = ns$ gives $n!\,=\,n^{n+1}\int_0^\infty e^{n(\ln s - s)}\,\dd s$. Here $g(s) = \ln s - s$ has a maximum at $s_0 = 1$, with $g(1) = -1$ and $g''(1) = -1$, so

$$
n!\approx n^{n+1}e^{-n}\sqrt{\frac{2\pi}{n}} = \sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n .
$$

For $n = 10$ the formula gives $3.5987\times10^6$, against the exact $10! = 3\,628\,800$, a relative error of $0.8\%$, consistent with the expected correction factor $1 + 1/(12n)$.

## Stationary phase

For an oscillating integral $I(\lambda) = \int f(x)\,e^{i\lambda\varphi(x)}\,\dd x$ with real phase $\varphi$, contributions from regions where the phase changes rapidly cancel. What survives comes from the **stationary points** $\varphi'(x_0) = 0$:

$$
I(\lambda)\approx f(x_0)\sqrt{\frac{2\pi}{\lambda\,|\varphi''(x_0)|}}\;e^{\,i\lambda\varphi(x_0)\,+\,i\frac\pi4\,\mathrm{sgn}\,\varphi''(x_0)} ,
$$

and several stationary points add. The $\pm\pi/4$ is the phase of the Gaussian-type Fresnel integral. Check: for $\varphi = x^2$, $f = 1$ the exact value of $\int_{-\infty}^\infty e^{i\lambda x^2}\dd x$ is $\sqrt{\pi/\lambda}\,e^{i\pi/4}$, which the formula reproduces since $\varphi'' = 2$ gives $\sqrt{2\pi/(2\lambda)} = \sqrt{\pi/\lambda}$.

## The complex saddle

Both methods are two faces of one idea. For an analytic integrand one deforms the integration path in the complex plane, using [Cauchy's theorem](cauchy-integral-theorem-and-formula.md), so it passes through a saddle point $z_0$ of the exponent (where its derivative vanishes) along the **steepest-descent** direction. There the modulus has a sharp peak and the phase is constant, so the integrand behaves as a Gaussian. This is also how asymptotic expansions of integral representations (Airy, Bessel, Gamma functions) are obtained.

**Use in physics.** The method of steepest descent gives the thermodynamic limit of the partition function, the semiclassical limit of path integrals ($\lambda = 1/\hbar$, where the dominant path is the classical one), and the far-field of waves: the stationary phase points select the rays of geometrical optics and the group velocity of wave packets.
