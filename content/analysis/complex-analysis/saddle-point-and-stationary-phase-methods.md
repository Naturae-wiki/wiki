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

Many integrals in physics have the form "slowly varying amplitude times $e^{\lambda\cdot(\text{something})}$" with a large parameter $\lambda$: the number of particles, a distance measured in wavelengths, or $1/\hbar$. For large $\lambda$ such an integral is dominated by a few special points, and a Gaussian integral around each of them gives its leading behaviour. If the exponent is real, the integrand is a sharp peak at the maximum of the exponent and everything else is exponentially small: this is the saddle-point or Laplace method. If the exponent is imaginary, the integrand oscillates faster and faster and the oscillations cancel, except near points where the phase is momentarily stationary: this is the method of stationary phase. In the complex plane both are one method, steepest descent. All three give [asymptotic expansions](../variational-and-asymptotic-methods/asymptotic-expansions.md): approximations that improve as $\lambda\to\infty$, not exact results and not convergent series.

## Laplace's method

Consider $I(\lambda) = \int_a^b h(x)\,e^{\lambda g(x)}\,\dd x$ with real smooth $g$ and $h$, and $\lambda\to+\infty$. Suppose $g$ has a single interior maximum at $x_0$, with $g'(x_0) = 0$, $g''(x_0) < 0$, and $h(x_0) \ne 0$.

**Derivation.** Away from $x_0$ the factor $e^{\lambda[g(x) - g(x_0)]}$ is exponentially small, so only a neighbourhood of width about $1/\sqrt{\lambda|g''(x_0)|}$ matters. There $g(x) \approx g(x_0) - \tfrac12|g''(x_0)|(x - x_0)^2$ and $h(x) \approx h(x_0)$. Extending the limits to $\pm\infty$ costs only exponentially small terms, and the Gaussian integral $\int_{-\infty}^{\infty} e^{-a u^2}\dd u = \sqrt{\pi/a}$ with $a = \lambda|g''(x_0)|/2$ gives

$$
I(\lambda) \sim h(x_0)\,e^{\lambda g(x_0)}\sqrt{\frac{2\pi}{\lambda\,|g''(x_0)|}} .
$$

Keeping the next terms of the Taylor expansions of $g$ and $h$ produces corrections of relative order $1/\lambda$; odd terms vanish by symmetry of the Gaussian. If instead the maximum sits at an endpoint, say at $a$ with $g'(a) < 0$, the exponent falls off linearly and $I \sim h(a)\,e^{\lambda g(a)}/(\lambda|g'(a)|)$, one power of $\lambda^{-1/2}$ smaller. For example $\int_0^\infty e^{-\lambda x}/(1 + x)\,\dd x \sim 1/\lambda$; at $\lambda = 10$ this gives $0.1$ against the exact $0.0916$.

**Example (Stirling's formula).** $n! = \int_0^\infty t^n e^{-t}\,\dd t$, the [Gamma function](../../differential-equations/special-functions/gamma-and-beta-functions.md) at $n+1$. The peak of $t^ne^{-t}$ moves with $n$, so substitute $t = ns$: $n! = n^{n+1}\int_0^\infty e^{n(\ln s - s)}\,\dd s$. Now $\lambda = n$ and $g(s) = \ln s - s$ has its maximum at $s_0 = 1$, with $g(1) = -1$ and $g''(1) = -1$, so

$$
n! \sim n^{n+1}e^{-n}\sqrt{\frac{2\pi}{n}} = \sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n .
$$

For $n = 10$ the formula gives $3\,598\,696$, against the exact $10! = 3\,628\,800$: a relative error of $0.83\%$. The first correction factor, $1 + 1/(12n)$, raises the estimate to $3\,628\,685$, within $0.003\%$. Even at $n = 1$ the leading formula gives $0.922$ instead of $1$.

## Stationary phase

For an oscillating integral $I(\lambda) = \int f(x)\,e^{i\lambda\varphi(x)}\,\dd x$ with real phase $\varphi$, consider an interval where $\varphi' \ne 0$. As $\lambda$ grows, the integrand turns through many cycles while $f$ hardly changes, and neighbouring half-cycles cancel; integrating by parts shows the contribution of such an interval is $O(1/\lambda)$ and comes only from its ends. What survives at the larger order $\lambda^{-1/2}$ comes from **stationary points**, $\varphi'(x_0) = 0$, where the phase lingers. Expanding $\varphi \approx \varphi(x_0) + \tfrac12\varphi''(x_0)(x - x_0)^2$ and using the Fresnel integral $\int_{-\infty}^{\infty} e^{i a u^2}\dd u = \sqrt{\pi/|a|}\,e^{i\frac\pi4\operatorname{sgn} a}$,

$$
I(\lambda) \sim f(x_0)\sqrt{\frac{2\pi}{\lambda\,|\varphi''(x_0)|}}\;e^{\,i\lambda\varphi(x_0)\,+\,i\frac\pi4\,\operatorname{sgn}\varphi''(x_0)} ,
$$

and the contributions of several stationary points add. **Check.** For $\varphi = x^2$, $f = 1$ the exact value of $\int_{-\infty}^\infty e^{i\lambda x^2}\dd x$ is $\sqrt{\pi/\lambda}\,e^{i\pi/4}$, which the formula reproduces since $\varphi'' = 2$ gives $\sqrt{2\pi/(2\lambda)} = \sqrt{\pi/\lambda}$.

**Example (Bessel function at large argument).** The [Bessel function](../../differential-equations/special-functions/bessel-functions.md) $J_0$ has the integral representation $J_0(x) = \frac{1}{2\pi}\int_0^{2\pi} e^{ix\cos\theta}\,\dd\theta$. Here $\lambda = x$ and $\varphi = \cos\theta$, stationary at $\theta = 0$ ($\varphi = 1$, $\varphi'' = -1$) and $\theta = \pi$ ($\varphi = -1$, $\varphi'' = +1$). The periodic integrand has no endpoint contributions. Adding the two terms,

$$
J_0(x) \sim \frac{1}{2\pi}\sqrt{\frac{2\pi}{x}}\left[e^{i(x - \pi/4)} + e^{-i(x - \pi/4)}\right] = \sqrt{\frac{2}{\pi x}}\,\cos\!\Bigl(x - \frac\pi4\Bigr) .
$$

At $x = 2$ this gives $0.197$ against the exact $0.224$; at $x = 10$, $-0.2468$ against $-0.2459$; at $x = 20$, $0.16666$ against $0.16702$. The relative error falls roughly as $1/x$ away from the zeros, as the next term of the expansion predicts.

![The Bessel function J0 from 0 to 20 with its stationary-phase approximation, which is visually indistinguishable beyond x of about 3, and their difference in a lower panel](../../../figures/analysis/complex-analysis/stationary-phase-bessel.svg)

The figure compares the two curves. Below $x \approx 1$ the approximation blows up as $x^{-1/2}$, since the parameter is not large; beyond $x \approx 3$ the curves are hard to tell apart, and the lower panel shows the difference shrinking.

## The complex saddle and steepest descent

For an analytic integrand $e^{\lambda S(z)}$ one may deform the integration path, by [Cauchy's theorem](cauchy-integral-theorem-and-formula.md), without changing the integral. Where $S'(z_0) = 0$, the real part of $S$ has a saddle: since $\operatorname{Re}S$ is harmonic it has no maxima, so a stationary point is always a mountain pass. Through it run two special directions: along one $\operatorname{Re}S$ falls fastest (steepest descent) and $\operatorname{Im}S$ is constant, so the integrand does not oscillate. Routing the path through $z_0$ along that direction turns the integral into a real Laplace integral, giving $I \sim e^{\lambda S(z_0)}\sqrt{2\pi/(\lambda|S''(z_0)|)}$ times a phase set by the direction of the path. Laplace's method is the case of a real saddle on a real path, and stationary phase the case of a purely imaginary exponent.

**Example (Airy function).** $\mathrm{Ai}(x) = \frac{1}{2\pi}\int_{-\infty}^{\infty} e^{i(t^3/3 + xt)}\,\dd t$ (see *[Airy functions](../../differential-equations/special-functions/airy-functions.md)*). For $x > 0$ the exponent $S = i(t^3/3 + xt)$ is stationary where $t^2 = -x$; the saddle $t_0 = i\sqrt x$ in the upper half-plane is the relevant one. There $S(t_0) = -\tfrac23x^{3/2}$ and $S''(t_0) = 2it_0 = -2\sqrt x$, real and negative, so the steepest-descent path runs parallel to the real axis. Shifting the real line up to it and doing the Gaussian integral,

$$
\mathrm{Ai}(x) \sim \frac{1}{2\pi}\sqrt{\frac{\pi}{\sqrt x}}\,e^{-\frac23x^{3/2}} = \frac{e^{-\frac23x^{3/2}}}{2\sqrt\pi\,x^{1/4}} .
$$

At $x = 2$ this is $0.03599$ against $\mathrm{Ai}(2) = 0.03492$, a $3\%$ error; at $x = 5$ the error is under $1\%$. Here $\lambda$ is hidden in $x$ itself: rescaling $t = \sqrt x\,s$ makes the exponent $x^{3/2}\,i(s^3/3 + s)$.

**Dimensional check.** The exponent $\lambda g$ must be dimensionless, so $\lambda|g''|$ has the dimension of $1/x^2$ and $\sqrt{2\pi/(\lambda|g''|)}$ has the dimension of $x$, as the integral $\int\dd x$ requires.

## Common mistakes and limits

- **Forgetting endpoints.** In stationary phase, endpoint contributions are $O(1/\lambda)$, smaller than $O(\lambda^{-1/2})$ but not exponentially small; in Laplace's method a maximum at an endpoint with $g' = 0$ gives half the Gaussian.
- **Degenerate points.** If $g''(x_0) = 0$ the formulas diverge. A cubic stationary point, as where two stationary points merge at a caustic, gives a contribution scaling as $\lambda^{-1/3}$ and described by an Airy function.
- **The sign of the $\pi/4$** follows the sign of $\varphi''$; mixing it up shifts every interference pattern.
- **Choosing the wrong saddle.** In the complex plane only the saddles the deformed path actually has to cross contribute, and which ones those are can change as a parameter varies (the Stokes phenomenon).
- **Expecting convergence.** Adding more correction terms improves the answer only up to a point, as for any asymptotic series.

## Use in physics

The method of steepest descent gives the thermodynamic limit of partition functions, where $\lambda$ is the number of particles and the saddle is the equilibrium state. In the semiclassical limit of quantum mechanics, $\lambda = 1/\hbar$ and the stationary-phase condition on the path integral selects the classical path of the [principle of least action](../../mechanics/lagrangian-mechanics/principle-of-least-action.md); the [WKB approximation](../variational-and-asymptotic-methods/wkb-approximation.md) and its connection formulas near turning points rest on the Airy example above. In wave optics, stationary phase picks out the rays of [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md), and applied to a wave packet $\int A(k)\,e^{i(kx - \omega(k)t)}\dd k$ it shows that the packet is found where $x = \omega'(k)\,t$, travelling at the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md). The [Gamma](../../differential-equations/special-functions/gamma-and-beta-functions.md), Bessel and Airy functions all obtain their large-argument forms this way.
