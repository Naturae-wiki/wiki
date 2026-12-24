---
id: relativity/foundations-of-general-relativity/riemann-curvature-tensor
title: Riemann curvature tensor
summary: The tensor measuring the curvature of spacetime through the failure of parallel transport to commute.
prerequisites: [relativity/foundations-of-general-relativity/christoffel-symbols]
tags: [general-relativity, riemann-tensor, curvature, parallel-transport, geodesic-deviation, tidal-forces]
aliases: [tensore di Riemann, tensore di curvatura di Riemann]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Chapters 7-8: geodesic deviation, loop transport, commutator, symmetries, 20 components, Bianchi identity (opposite sign convention)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Gravity can be switched off at a point by falling freely. What cannot be switched off is the difference between the gravity here and the gravity a little farther on: two apples released side by side drift together as they fall, whatever frame we use. That remainder is curvature, and the **Riemann tensor** is its complete measure. If it is zero in a region, the region is a piece of ordinary flat spacetime, perhaps described in odd coordinates. If it is not, matter or gravitational waves have left a mark that no choice of coordinates can remove.

There are two ways to detect it. Carry an arrow around a small closed loop, always parallel to itself, and see if it comes back turned. Or watch two neighbouring free-falling bodies and see if they accelerate relative to each other. Both are controlled by the same tensor.

## Definition

We use the signature $(-,+,+,+)$, $x^0 = ct$, sums over repeated indices, and the [Christoffel symbols](christoffel-symbols.md) $\Gamma^\lambda_{\mu\nu}$ of the metric $g_{\mu\nu}$. The Riemann tensor is

$$
R^\rho{}_{\sigma\mu\nu} = \partial_\mu\Gamma^\rho_{\nu\sigma} - \partial_\nu\Gamma^\rho_{\mu\sigma} + \Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma} - \Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma} ,
$$

the convention of the page on [curvature](../../geometry/differential-geometry/curvature.md). Other books use other signs and index orders. When all coordinates are lengths, its components are in $\mathrm{m^{-2}}$.

## Covariant derivatives do not commute

Partial derivatives commute. Do covariant ones? Apply the rule for $\nabla_\mu$ to $\nabla_\nu V^\rho$, which has one upper and one lower index:

$$
\nabla_\mu\nabla_\nu V^\rho = \partial_\mu(\nabla_\nu V^\rho) + \Gamma^\rho_{\mu\lambda}\nabla_\nu V^\lambda - \Gamma^\lambda_{\mu\nu}\nabla_\lambda V^\rho .
$$

Subtract the same expression with $\mu$ and $\nu$ exchanged. The last term is symmetric in $\mu\nu$ and drops out. Insert $\nabla_\nu V^\rho = \partial_\nu V^\rho + \Gamma^\rho_{\nu\sigma}V^\sigma$ in the first two:

$$
\partial_\mu\partial_\nu V^\rho + (\partial_\mu\Gamma^\rho_{\nu\sigma})V^\sigma + \underbrace{\Gamma^\rho_{\nu\sigma}\partial_\mu V^\sigma + \Gamma^\rho_{\mu\lambda}\partial_\nu V^\lambda}_{\text{symmetric in }\mu\nu} + \Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}V^\sigma .
$$

The first term is symmetric too. What survives the subtraction contains no derivative of $V$:

$$
\left(\nabla_\mu\nabla_\nu - \nabla_\nu\nabla_\mu\right)V^\rho = R^\rho{}_{\sigma\mu\nu}V^\sigma .
$$

The left side is a tensor for every vector field $V$, so $R^\rho{}_{\sigma\mu\nu}$ is a tensor, although the $\Gamma$ it is made of are not. If it vanishes in one coordinate system at an event, it vanishes in all.

## A vector carried round a loop

A vector is **parallel transported** along a curve if its covariant derivative along it is zero, that is $\dd V^\rho = -\Gamma^\rho_{\nu\sigma}V^\sigma\,\dd x^\nu$. Take a small parallelogram starting at $P$, first along $a^\mu$, then along $b^\mu$, then back along $-a^\mu$ and $-b^\mu$. Use coordinates in which $\Gamma = 0$ at $P$, with $P$ at the origin. Near $P$, $\Gamma^\rho_{\nu\sigma}\approx x^\mu\,\partial_\mu\Gamma^\rho_{\nu\sigma}$. To second order in the size of the loop $V^\sigma$ on the right may be kept constant, and

$$
\delta V^\rho = -\partial_\mu\Gamma^\rho_{\nu\sigma}\,V^\sigma\oint x^\mu\,\dd x^\nu,\qquad
\oint x^\mu\,\dd x^\nu = a^\mu b^\nu - b^\mu a^\nu .
$$

The integral is the area enclosed: for $a$ along $x$ and $b$ along $y$ it is $ab$ when $\mu\nu = xy$. At $P$ the products $\Gamma\Gamma$ vanish, so $\partial_\mu\Gamma^\rho_{\nu\sigma} - \partial_\nu\Gamma^\rho_{\mu\sigma} = R^\rho{}_{\sigma\mu\nu}$, and

$$
\delta V^\rho = -R^\rho{}_{\sigma\mu\nu}\,V^\sigma a^\mu b^\nu .
$$

The change is proportional to the vector, to the area and to the curvature.

![Left: an arrow carried round a triangle on a plane, always parallel to itself, returns as it started. Right: on a sphere the arrow starts at N pointing along the first side (solid arrows), is carried to A, along the equator to B and back to N, and arrives turned by 90 degrees (dashed arrow), in the sense in which the loop was travelled](../../../figures/relativity/foundations-of-general-relativity/parallel-transport-octant.svg)

On a sphere of radius $R$ the arrow turns by the angle (area)$/R^2$, for loops of any size. The octant in the figure has area $4\pi R^2/8$, giving $\pi/2$. For a loop enclosing $1000\unit{km}\times1000\unit{km}$ on the Earth, with $R = 6371\unit{km}$, the angle is $10^6/6371^2 = 0.0246\unit{rad} = 1.4^\circ$.

## Symmetries

With the first index lowered, $R_{\rho\sigma\mu\nu} = g_{\rho\lambda}R^\lambda{}_{\sigma\mu\nu}$, the tensor satisfies

$$
R_{\rho\sigma\mu\nu} = -R_{\rho\sigma\nu\mu} = -R_{\sigma\rho\mu\nu} = R_{\mu\nu\rho\sigma},\qquad
R_{\rho\sigma\mu\nu} + R_{\rho\mu\nu\sigma} + R_{\rho\nu\sigma\mu} = 0 .
$$

They are easiest to verify in a local inertial frame. There $\Gamma = 0$ but its derivatives are not, and inserting the metric gives

$$
R_{\rho\sigma\mu\nu} = \tfrac12\left(\partial_\mu\partial_\sigma g_{\rho\nu} + \partial_\nu\partial_\rho g_{\sigma\mu} - \partial_\mu\partial_\rho g_{\sigma\nu} - \partial_\nu\partial_\sigma g_{\rho\mu}\right),
$$

from which each relation follows by exchanging indices. Being tensor equations, they hold in all coordinates.

**How many components?** Antisymmetry leaves $6$ choices for the pair $\rho\sigma$ and $6$ for $\mu\nu$. Symmetry under exchange of the pairs leaves $6\times7/2 = 21$. The cyclic relation adds one new condition, so there are $20$ independent components. This is the number of second derivatives of the metric that no change of coordinates could remove on the page on [curved spacetime](curved-spacetime.md). In a two-dimensional surface the same counting leaves one component, the Gaussian curvature.

The derivatives satisfy the **Bianchi identity**

$$
\nabla_\lambda R_{\rho\sigma\mu\nu} + \nabla_\mu R_{\rho\sigma\nu\lambda} + \nabla_\nu R_{\rho\sigma\lambda\mu} = 0 .
$$

In a local inertial frame $\nabla\to\partial$, and the derivative of a product $\Gamma\Gamma$ vanishes. Then $\partial_\lambda R^\rho{}_{\sigma\mu\nu} = \partial_\lambda\partial_\mu\Gamma^\rho_{\nu\sigma} - \partial_\lambda\partial_\nu\Gamma^\rho_{\mu\sigma}$, and in the cyclic sum the six terms cancel in pairs.

## Neighbouring free falls

Consider a family of worldlines of free fall $x^\mu(\tau, s)$, each satisfying the geodesic equation $U^\nu\nabla_\nu U^\mu = 0$ (see [connections and covariant derivative](../../geometry/differential-geometry/connections-and-covariant-derivative.md)): $\tau$ is the proper time along each, and $s$ labels them. Let $U^\mu = \partial x^\mu/\partial\tau$, and let $\xi^\mu = \partial x^\mu/\partial s$ point from one to the next. Since $\partial U^\mu/\partial s = \partial\xi^\mu/\partial\tau$ and $\Gamma$ is symmetric, $\xi^\nu\nabla_\nu U^\rho = U^\nu\nabla_\nu\xi^\rho$. Write $\mathrm D/\dd\tau = U^\mu\nabla_\mu$. Then

$$
\frac{\mathrm D^2\xi^\rho}{\dd\tau^2} = U^\mu\nabla_\mu\left(\xi^\nu\nabla_\nu U^\rho\right)
= (U^\mu\nabla_\mu\xi^\nu)\nabla_\nu U^\rho + \xi^\nu U^\mu\left(\nabla_\nu\nabla_\mu U^\rho + R^\rho{}_{\sigma\mu\nu}U^\sigma\right).
$$

Replace $U^\mu\nabla_\mu\xi^\nu$ by $\xi^\mu\nabla_\mu U^\nu$. The terms without $R$ are then exactly $\xi^\nu\nabla_\nu(U^\mu\nabla_\mu U^\rho)$, which is zero because each curve is a geodesic. What remains is the **geodesic deviation equation**,

$$
\frac{\mathrm D^2\xi^\rho}{\dd\tau^2} = R^\rho{}_{\sigma\mu\nu}\,U^\sigma U^\mu\xi^\nu = -R^\rho{}_{\sigma\mu\nu}\,U^\sigma\xi^\mu U^\nu .
$$

## Worked example: tides near the Earth

In a weak static field with potential $\Phi$, $\Gamma^i_{00} = \partial_i\Phi/c^2$. To first order in $\Phi/c^2$ the products $\Gamma\Gamma$ are negligible and time derivatives vanish, so

$$
R^i{}_{0j0} = \partial_j\Gamma^i_{00} = \frac1{c^2}\frac{\partial^2\Phi}{\partial x^i\partial x^j} .
$$

For slow bodies $U^\mu\approx(c, 0)$, and the deviation equation becomes $\ddot\xi^i = -(\partial_i\partial_j\Phi)\,\xi^j$: the Newtonian [tidal acceleration](../../mechanics/gravitation-and-central-forces/tides.md). Outside a sphere $\Phi = -GM/r$. With $z$ vertical, $\partial_x^2\Phi = \partial_y^2\Phi = GM/r^3$ and $\partial_z^2\Phi = -2GM/r^3$. At the Earth's surface, with $M = 5.97\times10^{24}\unit{kg}$,

$$
R^x{}_{0x0} = \frac{GM}{c^2r^3} = 1.7\times10^{-23}\unit{m^{-2}},\qquad R^z{}_{0z0} = -3.4\times10^{-23}\unit{m^{-2}} .
$$

Two apples $1\unit{m}$ apart horizontally approach with $c^2R^x{}_{0x0}\times1\unit{m} = 1.5\times10^{-6}\unit{m/s^2}$, the value found on the page on the [equivalence principle](equivalence-principle.md). The curvature corresponds to a length $1/\sqrt{1.7\times10^{-23}}\unit{m} = 2.4\times10^{11}\unit{m}$, more than the distance from the Earth to the Sun: spacetime here is very nearly flat.

## Checks

- **Flat spacetime.** In inertial coordinates $\Gamma = 0$ everywhere and $R = 0$. For the accelerated rocket, $\Gamma\neq0$ but the derivative and product terms cancel, and $R = 0$ as it must.
- **Uniform field.** $\partial_i\partial_j\Phi = 0$ gives no curvature at this order: a uniform field is equivalent to an acceleration.
- **Converse.** If $R^\rho{}_{\sigma\mu\nu} = 0$ throughout a region without holes, transport does not depend on the path, and coordinates with $g_{\mu\nu} = \eta_{\mu\nu}$ exist there.

## Common mistakes

- **Judging curvature from $\Gamma$ or from how the metric looks.** Only $R^\rho{}_{\sigma\mu\nu}$ decides.
- **Equating curvature with the strength of gravity.** The acceleration $g$ is a first derivative of the potential, curvature a second derivative. A very large black hole can have weaker curvature at its horizon than the Earth has at its surface.
- **Using "force" for geodesic deviation.** Each body is in free fall. The relative acceleration is geometry.
- **Mixing sign conventions.** Check the definition before taking a component from a book.

## Connections

The Riemann tensor combines first derivatives and products of the [Christoffel symbols](christoffel-symbols.md). Its contractions, on the page on the *Ricci tensor*, enter the *Einstein field equations*; the rest of it describes tides and gravitational waves in empty space. The purely mathematical side, with the sphere worked out in components, is on the page on [curvature](../../geometry/differential-geometry/curvature.md).
