---
id: relativity/solutions/kerr-solution
title: Kerr solution
summary: The spacetime of a rotating black hole, with ergosphere and frame dragging.
prerequisites: [relativity/solutions/event-horizons]
tags: [general-relativity, black-holes, exact-solutions, rotation, frame-dragging, ergosphere]
aliases: [soluzione di Kerr, metrica di Kerr, buco nero rotante]
references:
  - title: Kerr metric
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kerr_metric
    license: CC-BY-SA-4.0
    note: Checked the discovery by Kerr in 1963, the ergosphere touching the horizon at the poles, the lack of a known exact stellar interior and the unstable interior.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Newton's gravity does not care whether a sphere spins. A ball at rest and a ball in rotation with the same mass attract in the same way. In general relativity the motion of matter is also a source, and a spinning body drags the space around it, a little like a ball turning in honey. Stars rotate, and a star that collapses keeps much of its rotation, so real black holes should spin. Their geometry was found by Roy Kerr in 1963, almost half a century after Schwarzschild's. It has a new region outside the horizon, the ergosphere, where nothing can stand still.

## The metric

A rotating black hole is described by its mass $M$ and its angular momentum $J$, in $\mathrm{kg\,m^2/s}$. We use two lengths,

$$
r_\text s = \frac{2GM}{c^2},\qquad a = \frac{J}{Mc},
$$

and take $a\ge0$, so that $\varphi$ grows in the sense of the rotation. With signature $(-,+,+,+)$ and

$$
\Sigma = r^2+a^2\cos^2\theta,\qquad \Delta = r^2-r_\text sr+a^2,
$$

both in $\mathrm{m^2}$, the metric in *Boyer-Lindquist coordinates* is

$$
\dd s^2 = -\left(1-\frac{r_\text sr}\Sigma\right)c^2\dd t^2-\frac{2r_\text sra\sin^2\theta}{\Sigma}\,c\,\dd t\,\dd\varphi+\frac\Sigma\Delta\,\dd r^2+\Sigma\,\dd\theta^2+\left(r^2+a^2+\frac{r_\text sra^2\sin^2\theta}{\Sigma}\right)\sin^2\theta\,\dd\varphi^2 .
$$

It assumes vacuum, no charge, no cosmological constant, and a geometry that does not change in time. Deriving it from $R_{\mu\nu} = 0$ is long, and we do not do so here. One can check by computer algebra that all ten components of the Ricci tensor vanish. Here we work out what the metric says.

**Meaning of $a$.** For $r\gg r_\text s$ the mixed term tends to $-(2r_\text sa\sin^2\theta/r)\,c\,\dd t\,\dd\varphi = -(4GJ\sin^2\theta/c^2r)\,\dd t\,\dd\varphi$. This is the field that the linearized equations give for a body of angular momentum $J$, which justifies the name.

**Uniqueness.** Under suitable assumptions of regularity, a stationary, axisymmetric black hole in vacuum must be a Kerr black hole. Two numbers then describe it completely. There is no such theorem for stars: unlike the Schwarzschild metric for spherical bodies, the Kerr metric is not in general the field outside a rotating star.

## Frame dragging

The metric does not depend on $t$ or $\varphi$, so a free body has a constant energy and a constant angular momentum. Write $g_{tt}$, $g_{t\varphi}$, $g_{\varphi\varphi}$ for the coefficients of $c^2\dd t^2$, $2c\,\dd t\,\dd\varphi$ and $\dd\varphi^2$. The angular momentum per unit mass is

$$
L = g_{t\varphi}\,c\,\frac{\dd t}{\dd\tau}+g_{\varphi\varphi}\,\frac{\dd\varphi}{\dd\tau} .
$$

Drop a body from far away with $L = 0$. In Schwarzschild it falls radially. Here $g_{t\varphi}\ne0$, and $L = 0$ gives

$$
\omega = \frac{\dd\varphi}{\dd t} = -\frac{c\,g_{t\varphi}}{g_{\varphi\varphi}}\ \longrightarrow\ \frac{c\,r_\text sa}{r^3} = \frac{2GJ}{c^2r^3}\qquad(r\gg r_\text s).
$$

The body goes round the hole although it has no angular momentum and nothing pushes it sideways. This is **frame dragging**. It exists near any spinning mass.

## What motions are allowed

Consider a body, or a light signal, at fixed $r$ and $\theta$ that turns with angular velocity $\Omega = \dd\varphi/\dd t$. Its path must satisfy $\dd s^2\le0$:

$$
g_{tt}+2g_{t\varphi}\frac\Omega c+g_{\varphi\varphi}\frac{\Omega^2}{c^2}\le0 .
$$

So $\Omega$ lies between the two roots

$$
\Omega_\pm = c\,\frac{-g_{t\varphi}\pm\sqrt{g_{t\varphi}^2-g_{tt}g_{\varphi\varphi}}}{g_{\varphi\varphi}} .
$$

The square root is simple. Let $X = r_\text sr/\Sigma$. Then

$$
\frac{g_{t\varphi}^2-g_{tt}g_{\varphi\varphi}}{\sin^2\theta} = X^2a^2\sin^2\theta+(1-X)(r^2+a^2+Xa^2\sin^2\theta) .
$$

The terms in $X^2$ cancel. The rest is $r^2+a^2-X(r^2+a^2-a^2\sin^2\theta) = r^2+a^2-X\Sigma$, and $X\Sigma = r_\text sr$. So the root is $\sqrt\Delta\,\sin\theta$. Two boundaries follow.

**The ergosphere.** Rest with respect to the distant stars, $\Omega = 0$, is allowed only if $g_{tt}\le0$, that is $\Sigma\ge r_\text sr$, or $r\ge r_\text E$ with

$$
r_\text E(\theta) = \frac{r_\text s}2+\sqrt{\frac{r_\text s^2}4-a^2\cos^2\theta} .
$$

Between the horizon, found next, and $r_\text E$, $g_{tt}>0$ and both $\Omega_+$ and $\Omega_-$ are positive. Everything must turn with the hole, light included. This is not a horizon: one can still leave.

**The horizons.** When $\Delta = 0$ the two roots merge, and for $\Delta<0$ there are none: no body stays at fixed $r$. The zeros of $\Delta$ are

$$
r_\pm = \frac{r_\text s}2\pm\sqrt{\frac{r_\text s^2}4-a^2} .
$$

The outer one, $r_+$, is the event horizon. As in Schwarzschild, the infinite coefficient $\Sigma/\Delta$ is a defect of the coordinates and disappears in coordinates attached to infalling light. The region between $r_+$ and $r_\text E$ is the **ergosphere**. It touches the horizon at the poles, and at the equator $r_\text E = r_\text s$.

Horizons exist only if $a\le r_\text s/2$, that is

$$
J\le\frac{GM^2}{c},\qquad a_* = \frac{2a}{r_\text s} = \frac{cJ}{GM^2}\le1 .
$$

$a_*$ is the dimensionless **spin**. A hole with $a_* = 1$ is called extremal.

![Left: section through the axis of a hole with spin 0.9. The ergosphere (shaded, dashed edge) surrounds the event horizon and touches it at the poles; inside are the inner horizon and the ring singularity, cut in two points. Right: angular velocities allowed at fixed r on the equator. Between r₊ and rₛ all are positive, so rest is impossible; at the horizon the range shrinks to one value](../../../figures/relativity/solutions/kerr-ergosphere-and-frame-dragging.svg)

**The horizon turns as a rigid body.** At $r_+$ we have $r_+^2+a^2 = r_\text sr_+$. Then $g_{\varphi\varphi} = r_\text sr_+(\Sigma+a^2\sin^2\theta)\sin^2\theta/\Sigma = (r_\text sr_+)^2\sin^2\theta/\Sigma$, and the common value of $\Omega_\pm$ is

$$
\Omega_\text H = -\frac{c\,g_{t\varphi}}{g_{\varphi\varphi}} = \frac{ca}{r_\text sr_+},
$$

the same at all latitudes. The area follows from $\sqrt{g_{\theta\theta}g_{\varphi\varphi}} = r_\text sr_+\sin\theta$, which integrates to $A = 4\pi r_\text sr_+$.

## Energy from rotation

The energy per unit mass, constant along a free path, is

$$
\mathcal E = -c\left(g_{tt}\,c\,\frac{\dd t}{\dd\tau}+g_{t\varphi}\frac{\dd\varphi}{\dd\tau}\right) = c^2\,\frac{\dd t}{\dd\tau}\left(|g_{t\varphi}|\frac\Omega c-g_{tt}\right).
$$

In the ergosphere $g_{tt}>0$, so $\mathcal E<0$ when $\Omega/c<g_{tt}/|g_{t\varphi}|$. Is that allowed? Multiplying above and below by the conjugate,

$$
\frac{\Omega_-}c = \frac{g_{tt}}{|g_{t\varphi}|+\sqrt\Delta\sin\theta}<\frac{g_{tt}}{|g_{t\varphi}|} .
$$

It is. A body may enter the ergosphere and break in two, with one piece on a path of negative energy that falls into the hole. By conservation, the other comes out with more energy than the whole had. This is the **Penrose process**. The negative-energy piece also has negative $L$, so the hole pays by losing spin. The process stops when no rotation is left.

## Circular orbits

On the equator a free circular orbit satisfies $\partial_rg_{tt}+2(\Omega/c)\,\partial_rg_{t\varphi}+(\Omega/c)^2\,\partial_rg_{\varphi\varphi} = 0$, the radial geodesic equation. With $g_{tt} = -1+r_\text s/r$, $g_{t\varphi} = -r_\text sa/r$ and $g_{\varphi\varphi} = r^2+a^2+r_\text sa^2/r$ it becomes

$$
2r\,\frac{\Omega^2}{c^2} = \frac{r_\text s}{r^2}\left(1-\frac{a\Omega}c\right)^2
\quad\Longrightarrow\quad
\Omega = \frac{c\sqrt{r_\text s/2}}{\pm r^{3/2}+a\sqrt{r_\text s/2}} .
$$

The upper sign is for orbits with the rotation. For $a = 0$ it is Kepler's law, $\Omega^2 = GM/r^3$. The energy of these orbits has a minimum at the **innermost stable circular orbit**; closer in, the smallest push sends the body into the hole. Matter that spirals slowly in through a thin disc can radiate at most what it loses down to this radius. Finding the minimum numerically gives, for orbits in the sense of the rotation:

| spin $a_*$ | $r_+/r_\text s$ | last stable orbit $/r_\text s$ | energy released $/mc^2$ |
|---|---|---|---|
| $0$ | $1$ | $3$ | $5.7\%$ |
| $0.8$ | $0.8$ | $1.45$ | $12.2\%$ |
| $1$ (limit) | $0.5$ | $0.5$ | $42.3\%$ |

For $a_* = 0.8$ and opposite sense the orbit is at $4.22\,r_\text s$, with $4.0\%$. The inner edge of a disc is therefore a way to measure spin.

## Worked examples

**Ten solar masses, $a_* = 0.8$.** $r_\text s = 29.5\unit{km}$ and $a = 11.8\unit{km}$. Then $r_+ = 23.6\unit{km}$, $r_- = 5.9\unit{km}$, and the ergosphere reaches $29.5\unit{km}$ at the equator. The angular momentum is $J = 0.8\,GM^2/c = 7.0\times10^{43}\unit{kg\,m^2/s}$. The horizon turns at $\Omega_\text H/2\pi = 808\unit{Hz}$.

**The Earth.** With $J = 5.86\times10^{33}\unit{kg\,m^2/s}$, at $r = 7027\unit{km}$ the dragging rate is $2GJ/c^2r^3 = 2.5\times10^{-14}\unit{rad/s}$, or $0.16$ arcseconds a year. A gyroscope in polar orbit precesses at about a quarter of this rate on average. The Gravity Probe B satellite measured $37.2\pm7.2$ milliarcseconds a year, against a prediction of $39.2$.

## Checks

- **Dimensions.** $J/(Mc)$ is $\mathrm{(kg\,m^2/s)/(kg\,m/s)} = \mathrm m$.
- **No rotation.** For $a\to0$, $\Sigma\to r^2$, $\Delta\to r^2-r_\text sr$, and the metric is [Schwarzschild's](schwarzschild-solution.md). $r_\text E$ and $r_+$ both become $r_\text s$: the ergosphere vanishes.
- **No mass, fixed $a$.** With $r_\text s\to0$ the mixed term disappears and flat spacetime remains, written in spheroidal coordinates.

## Common mistakes

- **Taking the ergosphere for the horizon.** Particles and light can leave it.
- **Reading $r$ as the radius of a sphere.** The surfaces of constant $r$ are flattened. The curvature diverges at $\Sigma = 0$, that is $r = 0$ and $\theta = \pi/2$ together, a ring and not a point.
- **Trusting the interior.** As for the charged hole, the inner horizon $r_-$ is unstable to perturbations. The metric is a model of the exterior.
- **Imagining a solid that spins.** There is no surface. $\Omega_\text H$ is the angular velocity that everything takes on, as seen from afar, on approaching $r_+$.

## Connections

The page builds on [event horizons](event-horizons.md). The *Reissner-Nordstrom solution* has a similar pair of horizons, due to charge. *Black hole thermodynamics* uses $A$ and $\Omega_\text H$, and gives the largest energy that rotation can supply. In astrophysics the Kerr metric is the standard model for accreting black holes and for the final state of their mergers.
