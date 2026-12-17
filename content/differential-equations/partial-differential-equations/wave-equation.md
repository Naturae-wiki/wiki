---
id: differential-equations/partial-differential-equations/wave-equation
title: Wave equation
summary: The hyperbolic equation describing waves propagating at finite speed, with d'Alembert's solution in one dimension.
prerequisites: [differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, hyperbolic, waves]
aliases: [equazione delle onde, "equazione di d'Alembert"]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The wave equation describes small disturbances of a medium that travel without changing their shape, such as transverse vibrations of a string, sound in a gas, or electromagnetic fields in vacuum. It is the prototype of a [hyperbolic equation](classification-of-pdes.md).

## The equation

For a field $u(\vec x, t)$ and a constant wave speed $c$,

$$
\frac{\partial^2 u}{\partial t^2} = c^2\,\nabla^2 u .
$$

In one dimension it reads $u_{tt} = c^2 u_{xx}$. A dimensional check: $[c^2\,\partial_x^2] = ([L]/[T])^2/[L]^2 = [T]^{-2}$, the same as $\partial_t^2$, so $c$ has dimension of velocity. For a string of tension $\mathcal T$ and mass per unit length $\mu$, $c = \sqrt{\mathcal T/\mu}$.

## d'Alembert's solution

Introduce $\xi = x - ct$ and $\eta = x + ct$. The equation becomes $u_{\xi\eta} = 0$, whose general solution is

$$
u(x,t) = f(x - ct) + g(x + ct),
$$

with arbitrary twice-differentiable functions $f$, $g$. The first term is a profile moving to the right at speed $c$, the second moves to the left. Imposing the [Cauchy data](boundary-and-initial-conditions.md) $u(x,0) = \varphi(x)$ and $u_t(x,0) = \psi(x)$ on the infinite line gives

$$
u(x,t) = \frac{\varphi(x - ct) + \varphi(x + ct)}{2} + \frac{1}{2c}\int_{x-ct}^{x+ct} \psi(s)\,\dd s .
$$

## Finite propagation speed

The value of $u$ at $(x,t)$ depends only on the data in the interval $[x - ct, x + ct]$, the **domain of dependence**. Conversely, data at a point affect only the region $|x - x_0| \le ct$. Characteristics $x \mp ct = \text{const}$ carry the signal.

**Example.** Let $c = 100\unit{m/s}$, $\psi = 0$ and an initial bump $\varphi(x) = A\,e^{-x^2/a^2}$ with $a = 0.5\unit{m}$. At $t = 0.01\unit{s}$ the bump has split into two halves,
$$
u(x,t) = \tfrac{A}{2}\left[e^{-(x-1)^2/a^2} + e^{-(x+1)^2/a^2}\right],
$$
centred at $x = \pm ct = \pm 1\unit{m}$, each of height $A/2$. At $x = 1\unit{m}$, $u = \frac{A}{2}\left(1 + e^{-16}\right) \approx 0.5\,A$, the second term being about $10^{-7}$. A limiting case: for $t \to 0$ the two halves recombine into the initial bump.

**Use in physics.** Strings, sound, light and gravitational waves obey it, perhaps with source terms or damping. Separating the time dependence leads to the [Helmholtz equation](helmholtz-equation.md). In more than one dimension the characteristics become wave fronts, as treated in the [method of characteristics](method-of-characteristics.md).
