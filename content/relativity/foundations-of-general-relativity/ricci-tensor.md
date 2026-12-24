---
id: relativity/foundations-of-general-relativity/ricci-tensor
title: Ricci tensor and scalar
summary: Contractions of the Riemann tensor that enter the field equations, and the Einstein tensor.
prerequisites: [relativity/foundations-of-general-relativity/riemann-curvature-tensor]
tags: [general-relativity, ricci-tensor, scalar-curvature, einstein-tensor, bianchi-identity]
aliases: [tensore di Ricci, scalare di curvatura, tensore di Einstein]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Sections 8.5-8.6 and 10.2: contraction, symmetry, scalar, contracted Bianchi identity, Einstein tensor (opposite Riemann sign)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Release a small ball of coffee grounds and let every grain fall freely. Above the Earth the ball becomes a rugby ball, longer in the vertical and thinner in the horizontal, but at first its volume does not change. Now imagine a ball of particles that can fall through the Earth's interior without friction. That ball shrinks, because the matter inside it pulls the particles together.

The Riemann tensor describes both effects. The **Ricci tensor** isolates the second: the change of volume. Where there is no matter it is zero (leaving aside a cosmological constant), and what remains of the curvature only changes shapes. This makes it the natural candidate for a law that links curvature to matter at the same place.

## Definitions

We use the signature $(-,+,+,+)$, $x^0 = ct$, and the [Riemann tensor](riemann-curvature-tensor.md) $R^\rho{}_{\sigma\mu\nu}$ in the convention of its page. Setting the first and third index equal and summing gives the **Ricci tensor**,

$$
R_{\mu\nu} = R^\lambda{}_{\mu\lambda\nu} = \partial_\lambda\Gamma^\lambda_{\nu\mu} - \partial_\nu\Gamma^\lambda_{\lambda\mu} + \Gamma^\lambda_{\lambda\sigma}\Gamma^\sigma_{\nu\mu} - \Gamma^\lambda_{\nu\sigma}\Gamma^\sigma_{\lambda\mu} .
$$

One more contraction gives the **Ricci scalar**, or scalar curvature,

$$
R = g^{\mu\nu}R_{\mu\nu},
$$

and the two together give the **Einstein tensor**

$$
G_{\mu\nu} = R_{\mu\nu} - \tfrac12\,R\,g_{\mu\nu} .
$$

All are in $\mathrm{m^{-2}}$ when the coordinates are lengths.

**Nothing else can be formed.** Contracting the first index with the second gives zero, by antisymmetry, and with the fourth gives $-R_{\mu\nu}$. So this is the only independent contraction. The exchange symmetry of the pairs gives

$$
R_{\nu\mu} = g^{\lambda\rho}R_{\rho\nu\lambda\mu} = g^{\lambda\rho}R_{\lambda\mu\rho\nu} = R_{\mu\nu} ,
$$

so the Ricci tensor is symmetric, with $10$ independent components.

**Effect of the signature.** Changing the sign of the metric leaves $\Gamma$, $R^\rho{}_{\sigma\mu\nu}$, $R_{\mu\nu}$ and $G_{\mu\nu}$ unchanged, and reverses the sign of $R$.

## Meaning: how a small volume begins to change

Take a small ball of free particles, at rest relative to each other at $\tau = 0$. Work in the local inertial frame of the central one, whose four-velocity is $U^\mu = (c, 0, 0, 0)$. A particle at position $\xi^i(0)$ is later at $\xi^i(\tau) = M^i{}_j(\tau)\,\xi^j(0)$, with $M(0) = 1$ and $\dot M(0) = 0$. Geodesic deviation gives

$$
\ddot M^i{}_j(0) = -c^2R^i{}_{0j0} .
$$

The volume of the ball is $V(\tau) = V(0)\det M(\tau)$. For $M = 1 + \frac12\ddot M\tau^2 + \dots$ the determinant is $1 + \frac12\tau^2\operatorname{tr}\ddot M + \dots$, because off-diagonal elements enter only through products. Hence $\ddot V/V = \operatorname{tr}\ddot M = -c^2\sum_iR^i{}_{0i0}$ at $\tau = 0$. Since $R^0{}_{000} = 0$, the sum is the Ricci component $R_{00}$, and in any frame

$$
\left.\frac{\ddot V}{V}\right|_{\tau=0} = -R_{\mu\nu}U^\mu U^\nu .
$$

Positive $R_{\mu\nu}U^\mu U^\nu$ means that free particles begin to converge. If we know this for every timelike $U$, we know the whole symmetric tensor $R_{\mu\nu}$.

![Left: a ball of free particles released at rest becomes an ellipsoid in the vacuum above a uniform body (dashed), and a smaller sphere inside its matter (solid); arrows show the relative accelerations. Right: the volume in the two cases. In vacuum it starts with no change and falls only at higher order, in matter it follows at first the parabola set by the Ricci tensor (dotted). The time unit is the inverse square root of 4πGρ](../../../figures/relativity/foundations-of-general-relativity/ball-of-free-particles.svg)

## The Einstein tensor is divergence-free

This property singles out $G_{\mu\nu}$ among combinations of $R_{\mu\nu}$ and $R\,g_{\mu\nu}$. Start from the Bianchi identity

$$
\nabla_\lambda R_{\rho\sigma\mu\nu} + \nabla_\mu R_{\rho\sigma\nu\lambda} + \nabla_\nu R_{\rho\sigma\lambda\mu} = 0 .
$$

The metric has zero covariant derivative, so it may be taken inside $\nabla$. Contract with $g^{\rho\mu}$, using the antisymmetry of the last pair in the third term:

$$
\nabla_\lambda R_{\sigma\nu} + \nabla^\rho R_{\rho\sigma\nu\lambda} - \nabla_\nu R_{\sigma\lambda} = 0 .
$$

Contract with $g^{\sigma\nu}$. In the second term $g^{\sigma\nu}R_{\rho\sigma\nu\lambda} = -g^{\sigma\nu}R_{\sigma\rho\nu\lambda} = -R_{\rho\lambda}$, so

$$
\nabla_\lambda R - \nabla^\rho R_{\rho\lambda} - \nabla^\sigma R_{\sigma\lambda} = 0
\quad\Longrightarrow\quad
\nabla^\mu R_{\mu\lambda} = \tfrac12\nabla_\lambda R .
$$

Therefore

$$
\nabla^\mu G_{\mu\nu} = \nabla^\mu R_{\mu\nu} - \tfrac12\nabla_\nu R = 0 .
$$

It is an identity: it holds for every metric, before any law of physics is imposed. Energy and momentum obey $\nabla^\mu T_{\mu\nu} = 0$, and the match between the two statements is what makes the *Einstein field equations* possible.

**Trace.** In four dimensions $g^{\mu\nu}g_{\mu\nu} = 4$, so $g^{\mu\nu}G_{\mu\nu} = R - 2R = -R$. If $G_{\mu\nu} = 0$ then $R = 0$, and hence $R_{\mu\nu} = 0$. The two conditions for empty space are equivalent.

## Worked examples

**A sphere of radius $a$.** With $\dd s^2 = a^2(\dd\theta^2 + \sin^2\theta\,\dd\varphi^2)$ one finds $R_{\theta\theta} = 1$, $R_{\varphi\varphi} = \sin^2\theta$ (worked out on the page on [curvature](../../geometry/differential-geometry/curvature.md)), so $R = 1/a^2 + 1/a^2 = 2/a^2$. For the Earth's surface, $R = 2/(6.371\times10^6\unit{m})^2 = 4.9\times10^{-14}\unit{m^{-2}}$. This is the curvature of the ground as a surface, not that of spacetime. Notice also that $R_{\mu\nu} = g_{\mu\nu}/a^2 = \frac12Rg_{\mu\nu}$, so $G_{\mu\nu} = 0$: in two dimensions this is always so.

**A weak static field.** From $R^i{}_{0j0} = \partial_i\partial_j\Phi/c^2$, to first order in $\Phi/c^2$,

$$
R_{00} = \frac1{c^2}\sum_i\frac{\partial^2\Phi}{\partial x^i\partial x^i} = \frac{\nabla^2\Phi}{c^2} .
$$

By [Poisson's equation](../../mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md), $\nabla^2\Phi = 4\pi G\rho$, this is zero in vacuum and $4\pi G\rho/c^2$ in matter. For the mean density of the Earth, $5513\unit{kg/m^3}$, $R_{00} = 5.1\times10^{-23}\unit{m^{-2}}$. Particles released at rest inside such matter have $\ddot V/V = -4\pi G\rho = -4.6\times10^{-6}\unit{s^{-2}}$, and lose about one percent of their volume in $\sqrt{0.02/4.6\times10^{-6}}\unit{s} = 66\unit{s}$.

**An expanding universe.** Take the flat [FLRW metric](../../cosmology/homogeneous-universe/flrw-metric.md) $\dd s^2 = -(\dd x^0)^2 + a^2\,\delta_{ij}\,\dd x^i\dd x^j$, and let a prime be $\dd/\dd x^0$. The symbols needed are $\Gamma^i_{0j} = (a'/a)\,\delta_{ij}$ and $\Gamma^\lambda_{00} = 0$. Two terms of the formula survive:

$$
R_{00} = -\partial_0\Gamma^\lambda_{\lambda0} - \Gamma^\lambda_{0\sigma}\Gamma^\sigma_{\lambda0}
= -3\left(\frac{a'}a\right)' - 3\left(\frac{a'}a\right)^2 = -3\,\frac{a''}a = -\frac{3\ddot a}{c^2a} .
$$

If the expansion slows down, $R_{00} > 0$, as for attracting matter. In the same way $R_{ij} = (a\ddot a + 2\dot a^2)\,\delta_{ij}/c^2$. Then $R = -R_{00} + 3(a\ddot a + 2\dot a^2)/(c^2a^2) = 6(a\ddot a + \dot a^2)/(c^2a^2)$, and

$$
G_{00} = R_{00} + \tfrac12R = \frac{3\dot a^2}{c^2a^2} .
$$

The second derivative has cancelled, and this becomes the left side of the first *Friedmann equation*.

## What the Ricci tensor leaves out

In four dimensions the Riemann tensor has $20$ independent components and the Ricci tensor $10$. The other $10$ form the **Weyl tensor**, the part of the curvature with zero contractions. It describes the tides outside a planet and gravitational waves. In three dimensions both tensors have $6$ components, so $R_{\mu\nu} = 0$ would mean flat space, with no gravity in empty regions. Four is the smallest number of dimensions in which general relativity allows a planet to act through a vacuum by curving it.

## Checks

- **Dimensions.** $4\pi G\rho/c^2$: $(\mathrm{m^3\,kg^{-1}\,s^{-2}})(\mathrm{kg\,m^{-3}})/(\mathrm{m^2\,s^{-2}}) = \mathrm{m^{-2}}$.
- **Flat limit.** For $a\to\infty$ the sphere has $R\to0$; for $\dot a = \ddot a = 0$ the universe above is flat spacetime.
- **Vacuum tides.** Outside a mass $GM/r^3 + GM/r^3 - 2GM/r^3 = 0$: two squeezes and one stretch, with no change of volume at first.

## Common mistakes

- **"Ricci-flat means flat."** In four dimensions $R_{\mu\nu} = 0$ allows curvature: the space around a star is an example.
- **Judging by $R$ alone.** $R$ can vanish while $R_{\mu\nu}$ does not, as for a gas of radiation. The scalar is one number, not a summary of all curvature.
- **Applying the volume rule at late times.** It holds at the first instant, for particles initially at relative rest. Later the shape distortion also reduces the volume, as the figure shows.
- **Confusing symbols.** $R$ is the scalar curvature here, not a radius.

## Connections

The Ricci tensor is the part of the [Riemann tensor](riemann-curvature-tensor.md) that matter determines directly. The Einstein tensor, with its identically zero divergence, forms the left side of the *Einstein field equations*, and $R_{00} = \nabla^2\Phi/c^2$ fixes their constant through the *Newtonian limit*. The *Schwarzschild solution* is the simplest curved spacetime with $R_{\mu\nu} = 0$.
