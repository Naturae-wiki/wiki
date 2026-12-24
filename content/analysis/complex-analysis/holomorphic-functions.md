---
id: analysis/complex-analysis/holomorphic-functions
title: Holomorphic functions
summary: Complex functions that are differentiable in a neighborhood, with strong smoothness properties.
prerequisites: []
tags: [complex-analysis, holomorphic, derivative]
aliases: [funzioni olomorfe]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A function of a complex variable is called holomorphic when it has a complex derivative at every point of an open region. This looks like the ordinary definition from real calculus, but because the complex plane is two-dimensional it is a far stronger requirement and has remarkable consequences.

## Complex differentiability

Let $f$ be a function defined near $z_0 \in \mathbb C$. Its derivative is

$$
f'(z_0) = \lim_{h\to 0}\frac{f(z_0 + h) - f(z_0)}{h},
$$

where $h$ is a complex number. The limit must exist and have the same value no matter from which direction $h$ approaches $0$ in the plane. A function that is complex-differentiable at every point of an open set $\Omega$ is **holomorphic** on $\Omega$. The word **analytic** is used for the same property, because holomorphic functions are exactly those that equal their Taylor series locally. A holomorphic function on the whole plane is called **entire**.

The usual rules hold: sums, products, quotients (where the denominator is nonzero) and compositions of holomorphic functions are holomorphic, and $\frac{\dd}{\dd z}z^n = nz^{n-1}$, $\frac{\dd}{\dd z}e^z = e^z$.

## Examples and counterexamples

The polynomial $f(z) = z^2$ is entire, with $f'(z) = 2z$. At $z_0 = 1 + i$, $f'(z_0) = 2 + 2i$. The function $1/z$ is holomorphic everywhere except $z = 0$, with derivative $-1/z^2$. At $z = i$, $f' = -1/i^2 = 1$.

The figure shows what the complex derivative does geometrically for $f(z) = z^2$. The lines $x = \text{const}$ and $y = \text{const}$ of a square grid are carried to two families of parabolas, $u = x^2 - y^2$, $v = 2xy$, which still cross at right angles. At $z_0 = 1 + i$ a small real step and a small imaginary step are both multiplied by the same number $f'(z_0) = 2 + 2i$: each is stretched by $|f'(z_0)| = 2\sqrt2 \approx 2.83$ and turned by $\arg f'(z_0) = 45^\circ$. That every direction is treated alike is exactly the direction independence in the definition.

![The map w = z² carries a square grid to orthogonal parabolas; at z₀ = 1 + i a real and an imaginary step are both stretched by 2√2 and turned by 45°, the action of f′(z₀) = 2 + 2i](../../../figures/analysis/complex-analysis/square-map-conformal-grid.svg)

By contrast, $f(z) = \bar z = x - iy$ is nowhere holomorphic. Taking $h$ real gives difference quotient $+1$, while taking $h = i\,\epsilon$ imaginary gives $\overline{i\epsilon}/(i\epsilon) = -1$. The two directions disagree, so no limit exists. Similarly $|z|^2$ is differentiable only at $z=0$, and so is not holomorphic anywhere, since holomorphy requires an open neighborhood.

The direction-independence condition can be written as two real equations, the [Cauchy-Riemann equations](cauchy-riemann-equations.md).

## Consequences

Holomorphy on a region has several striking consequences, proved from [Cauchy's integral formula](cauchy-integral-theorem-and-formula.md):

- A holomorphic function is infinitely differentiable, and equals its Taylor series in any disk inside its domain.
- **Liouville's theorem**: a bounded entire function is constant. In particular $\sin z$ must be unbounded in the complex plane, even though it is bounded on the real axis.
- **Maximum modulus principle**: $|f|$ has no strict local maximum inside the domain.
- The real and imaginary parts are harmonic functions, solving the 2D Laplace equation.

**Use in physics.** Holomorphic functions describe two-dimensional electrostatics and ideal fluid flow through conformal maps, and they underlie the analytic structure of response functions and scattering amplitudes in quantum theory. They also provide a powerful way to compute real integrals using [contour methods](real-integrals-by-contour-methods.md).
