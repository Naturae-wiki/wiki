---
id: relativity/foundations-of-general-relativity/christoffel-symbols
title: Christoffel symbols
summary: The connection coefficients built from the metric that define covariant differentiation.
prerequisites: [relativity/foundations-of-general-relativity/curved-spacetime]
tags: [general-relativity, christoffel-symbols, covariant-derivative, levi-civita-connection, free-fall]
aliases: [simboli di Christoffel, connessione di Levi-Civita]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Sections 1.3 and 2.1: symbols from free fall, transformation law, covariant derivative, metric compatibility, formula from the metric."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Walk along a circle holding a stick that always points east. The stick never turns. But describe it with the directions "outwards" and "along the circle", and its components change at every step, because the directions themselves turn. To know whether an arrow really changes, we must subtract the change of the axes we describe it with.

In spacetime we meet this problem everywhere, since no set of axes is uniform over a region with gravity. The **Christoffel symbols** $\Gamma^\lambda_{\mu\nu}$ are the numbers that make the correction. They say how the coordinate axes at one event differ from those at a neighbouring event. In a freely falling laboratory they vanish at its centre. In a laboratory at rest on the ground they do not, and what they describe there is weight.

## Definition

We use the signature $(-,+,+,+)$, coordinates $x^\mu$ with $x^0 = ct$, $\partial_\mu = \partial/\partial x^\mu$, and a sum over repeated indices. For the [metric](curved-spacetime.md) $g_{\mu\nu}$ with inverse $g^{\mu\nu}$,

$$
\Gamma^\lambda_{\mu\nu} = \tfrac12\,g^{\lambda\sigma}\left(\partial_\mu g_{\sigma\nu} + \partial_\nu g_{\sigma\mu} - \partial_\sigma g_{\mu\nu}\right).
$$

They are symmetric in the lower indices, so in four dimensions there are $4\times10 = 40$ of them. They do not change if the metric is multiplied by a constant, in particular by $-1$, so they are the same in either signature. If all coordinates are lengths, $\Gamma$ is in $\mathrm{m^{-1}}$.

The **covariant derivative** of a vector field $V^\nu$ and of a field with a lower index is

$$
\nabla_\mu V^\nu = \partial_\mu V^\nu + \Gamma^\nu_{\mu\lambda}V^\lambda,\qquad
\nabla_\mu\omega_\nu = \partial_\mu\omega_\nu - \Gamma^\lambda_{\mu\nu}\,\omega_\lambda .
$$

A tensor gets one term of the first kind for each upper index and one of the second kind for each lower index. A scalar gets none.

## Where they come from: free fall

Let $\xi^a$ be the coordinates of a local inertial frame at an event $P$. A body on which no force other than gravity acts moves uniformly there, so at $P$ we have $\dd^2\xi^a/\dd\tau^2 = 0$. Rewrite this in general coordinates $x^\mu$. The chain rule gives $\dfrac{\dd\xi^a}{\dd\tau} = \dfrac{\partial\xi^a}{\partial x^\mu}\dfrac{\dd x^\mu}{\dd\tau}$, and a second derivative

$$
0 = \frac{\partial\xi^a}{\partial x^\mu}\frac{\dd^2x^\mu}{\dd\tau^2} + \frac{\partial^2\xi^a}{\partial x^\mu\partial x^\nu}\frac{\dd x^\mu}{\dd\tau}\frac{\dd x^\nu}{\dd\tau} .
$$

Multiply by the inverse matrix $\partial x^\lambda/\partial\xi^a$ and sum over $a$:

$$
\frac{\dd^2x^\lambda}{\dd\tau^2} + \Gamma^\lambda_{\mu\nu}\frac{\dd x^\mu}{\dd\tau}\frac{\dd x^\nu}{\dd\tau} = 0,\qquad
\Gamma^\lambda_{\mu\nu} = \frac{\partial x^\lambda}{\partial\xi^a}\frac{\partial^2\xi^a}{\partial x^\mu\partial x^\nu} .
$$

The coefficients measure how curved the inertial axes look in the chosen coordinates. They are symmetric in $\mu\nu$, because partial derivatives commute. The equation of motion is studied on the page on *geodesics*.

## The formula in terms of the metric

In the local inertial frame at $P$ the covariant derivative is the ordinary one, and the first derivatives of the metric are zero. So $\nabla_\lambda g_{\mu\nu} = 0$ there. This is a tensor equation, so it holds in all coordinates, and $P$ was any event. Written out,

$$
\partial_\lambda g_{\mu\nu} = \Gamma_{\nu\lambda\mu} + \Gamma_{\mu\lambda\nu},\qquad \Gamma_{\sigma\mu\nu} \equiv g_{\sigma\rho}\Gamma^\rho_{\mu\nu} .
$$

Write the same equation with the indices renamed in two more ways:

$$
\partial_\mu g_{\sigma\nu} = \Gamma_{\nu\mu\sigma} + \Gamma_{\sigma\mu\nu},\qquad
\partial_\nu g_{\sigma\mu} = \Gamma_{\mu\nu\sigma} + \Gamma_{\sigma\nu\mu},\qquad
\partial_\sigma g_{\mu\nu} = \Gamma_{\nu\sigma\mu} + \Gamma_{\mu\sigma\nu} .
$$

Add the first two and subtract the third. By the symmetry in the last two indices, $\Gamma_{\nu\mu\sigma}$ cancels $\Gamma_{\nu\sigma\mu}$ and $\Gamma_{\mu\nu\sigma}$ cancels $\Gamma_{\mu\sigma\nu}$. What is left is $2\Gamma_{\sigma\mu\nu}$. Raising $\sigma$ with $g^{\lambda\sigma}$ gives the formula of the definition. Two requirements were used, a symmetric connection and a metric with zero covariant derivative, and they fix $\Gamma$ completely. This is the [Levi-Civita connection](../../geometry/differential-geometry/connections-and-covariant-derivative.md).

## Not a tensor

In new coordinates $x'^\mu$, insert $\xi(x(x'))$ in the expression with $\xi$. The second derivative acts on both links of the chain, and the result is

$$
\Gamma'^\lambda_{\mu\nu} = \frac{\partial x'^\lambda}{\partial x^\rho}\frac{\partial x^\alpha}{\partial x'^\mu}\frac{\partial x^\beta}{\partial x'^\nu}\,\Gamma^\rho_{\alpha\beta}
+ \frac{\partial x'^\lambda}{\partial x^\rho}\frac{\partial^2x^\rho}{\partial x'^\mu\partial x'^\nu} .
$$

The first term is the rule for a tensor. The second does not contain $\Gamma$ at all, so symbols that vanish in one system may be nonzero in another. The derivative $\partial_\mu V^\nu$ has an extra term of the same origin with the opposite sign, and in $\nabla_\mu V^\nu$ the two cancel.

The extra term also lets us remove $\Gamma$ at a chosen event $P$. With $P$ at the origin, define $x'^\lambda = x^\lambda + \frac12\Gamma^\lambda_{\mu\nu}(P)\,x^\mu x^\nu$. Then $\partial x'/\partial x$ is the identity at $P$, and $x^\lambda = x'^\lambda - \frac12\Gamma^\lambda_{\mu\nu}(P)\,x'^\mu x'^\nu + \dots$, so the second term is $-\Gamma^\lambda_{\mu\nu}(P)$ and $\Gamma'(P) = 0$. This is the explicit construction of the local inertial frame promised on the previous page. A further linear change makes $g_{\mu\nu}(P) = \eta_{\mu\nu}$.

## A constant vector with changing components

In the plane with polar coordinates, $\dd s^2 = \dd r^2 + r^2\dd\varphi^2$, the symbols different from zero are $\Gamma^r_{\varphi\varphi} = -r$ and $\Gamma^\varphi_{r\varphi} = \Gamma^\varphi_{\varphi r} = 1/r$. Take the uniform field of length $V$ along $x$. Its components are $V^r = V\cos\varphi$ and $V^\varphi = -(V/r)\sin\varphi$. Along the circle,

$$
\nabla_\varphi V^r = \partial_\varphi V^r + \Gamma^r_{\varphi\varphi}V^\varphi = -V\sin\varphi + (-r)\left(-\frac Vr\sin\varphi\right) = 0 .
$$

The partial derivative reports a change, the Christoffel term removes it, and the vector is constant, as it should be.

![Left: the same vector (thick arrows) at eight points of a circle, with the outward and tangential directions (dashed), which turn from point to point. Right, in units of the vector's length: its radial component (solid) varies with the angle although the vector is constant. The partial derivative of that component (dashed) and the Christoffel term (dotted) are opposite at every angle, so the covariant derivative is zero](../../../figures/relativity/foundations-of-general-relativity/uniform-field-polar-components.svg)

## Worked example: the ground on the Earth

Take the weak, static metric with $g_{00} = -(1 + 2\Phi/c^2)$, no mixed terms $g_{0i}$, and $g_{ij} = \delta_{ij}$, where $\Phi(\vec r)$ is the Newtonian potential and $|\Phi|\ll c^2$. The true $g_{ij}$ also differs from $\delta_{ij}$ by terms of order $\Phi/c^2$. As they are static too, they do not affect the two symbols below at first order.

The time derivatives vanish, so with $\lambda = i$, $\mu = \nu = 0$ only the last term of the formula survives:

$$
\Gamma^i_{00} = -\tfrac12\,\partial_ig_{00} = \frac1{c^2}\frac{\partial\Phi}{\partial x^i} .
$$

In the same way $\Gamma^0_{0i} = \frac12g^{00}\partial_ig_{00}\approx\partial_i\Phi/c^2$. At the Earth's surface $|\nabla\Phi| = g = 9.81\unit{m/s^2}$, and

$$
\Gamma^z_{00} = \frac{9.81}{(2.998\times10^8)^2} = 1.09\times10^{-16}\unit{m^{-1}},
$$

with $z$ upwards. The inverse is a length of $9.2\times10^{15}\unit{m}$, almost one light year. It seems negligible, but a body at rest has $\dd x^0/\dd\tau = c$, and the product $\Gamma^z_{00}c^2$ is the full $9.81\unit{m/s^2}$. A lamp on a table therefore has zero coordinate acceleration but covariant acceleration $+g$, upwards: the push of the table. A falling lamp has $\ddot z = -g$ and covariant acceleration zero.

## A useful contraction

Set $\lambda = \mu$ in the formula and sum. The first and third terms cancel, as $g^{\mu\sigma}$ is symmetric, leaving $\Gamma^\mu_{\mu\nu} = \frac12g^{\mu\sigma}\partial_\nu g_{\sigma\mu}$. For any invertible matrix the derivative of the determinant $g$ is $\partial_\nu g = g\,g^{\mu\sigma}\partial_\nu g_{\sigma\mu}$. Therefore

$$
\Gamma^\mu_{\mu\nu} = \partial_\nu\ln\sqrt{-g},\qquad
\nabla_\mu V^\mu = \frac1{\sqrt{-g}}\,\partial_\mu\left(\sqrt{-g}\,V^\mu\right),
$$

with $g < 0$ in spacetime. In the plane $\sqrt{|g|} = r$, and this is the familiar divergence $\frac1r\partial_r(rV^r) + \partial_\varphi V^\varphi$.

## Checks

- **Dimensions.** $\partial\Phi/c^2$ is an acceleration over a squared speed, that is $\mathrm{m^{-1}}$. In polar coordinates the dimensions differ from symbol to symbol, because $\varphi$ is not a length.
- **Constant metric.** All derivatives vanish and $\Gamma = 0$: special relativity in inertial coordinates.
- **Large circle.** As $r\to\infty$, $\Gamma^\varphi_{r\varphi} = 1/r\to0$: neighbouring axes become parallel.

## Common mistakes

- **Taking nonzero $\Gamma$ as a sign of gravity from matter.** They are nonzero in polar coordinates on a flat sheet. Curvature needs their derivatives, combined in the *Riemann tensor*.
- **Transforming them like a tensor.** Under a change of coordinates the second term of the rule above is needed too, also for $\Gamma_{\sigma\mu\nu}$, which is a convenient shorthand and not a tensor with a lowered index.
- **Forgetting the factor 2 in the sums.** $\Gamma^\lambda_{\mu\nu}U^\mu U^\nu$ contains $\Gamma^\lambda_{12}$ and $\Gamma^\lambda_{21}$, equal terms that both count.
- **Setting $\Gamma = 0$ over a region.** This is possible at an event, and even along the whole worldline of a freely falling body, but over a whole region only if spacetime is flat there.

## Connections

The symbols are the first derivatives of the [metric](curved-spacetime.md) in the form that physics needs, and they make the [equivalence principle](equivalence-principle.md) quantitative: gravity as a field that free fall can cancel at a point. With them one writes the *geodesic* equation, and laws of special relativity such as $\partial_\mu T^{\mu\nu} = 0$ become $\nabla_\mu T^{\mu\nu} = 0$. Their derivatives and products form the *Riemann curvature tensor*. A more mathematical account is on the page on [connections and covariant derivative](../../geometry/differential-geometry/connections-and-covariant-derivative.md).
