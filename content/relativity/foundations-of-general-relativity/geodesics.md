---
id: relativity/foundations-of-general-relativity/geodesics
title: Geodesics
summary: Paths of free particles and light in curved spacetime, the generalization of straight lines.
prerequisites: [relativity/foundations-of-general-relativity/christoffel-symbols]
tags: [general-relativity, geodesics, free-fall, proper-time, null-geodesics, conserved-quantities]
aliases: [geodetiche, geodetica, equazione geodetica]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Sections 1.3, 6.3-6.4 and 7.1: geodesic equation from free fall, momentum and photon energy falling as 1/a, great circles."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A ship that never turns its rudder on a calm ocean sails along a great circle. On a flat chart the track looks bent, but no local measurement on board shows any turning. The track is as straight as the round Earth allows. Such a line is a **geodesic**.

In general relativity a body subject to no force except gravity moves on a geodesic of spacetime. A thrown ball does not follow a curve because something pulls it off a straight line. It follows the straightest line available, and the curve we see belongs to our map, drawn from a floor that is itself being pushed upwards. This one rule replaces both Newton's first law and the gravitational force on small bodies.

## Two definitions

We use the signature $(-,+,+,+)$, with $x^0 = ct$ and sums over repeated indices. $\Gamma^\lambda_{\mu\nu}$ are the [Christoffel symbols](christoffel-symbols.md) of the [metric](curved-spacetime.md) $g_{\mu\nu}$.

**Straightest line.** A curve is a geodesic if, with a suitable parameter, its tangent vector is carried along without turning: its covariant derivative along the curve is zero. This reads

$$
\frac{\dd^2x^\lambda}{\dd\tau^2} + \Gamma^\lambda_{\mu\nu}\,\frac{\dd x^\mu}{\dd\tau}\frac{\dd x^\nu}{\dd\tau} = 0
$$

for a massive body, for which the parameter can be the proper time $\tau$. In terms of the four-velocity $U^\mu = \dd x^\mu/\dd\tau$ it says $U^\nu\nabla_\nu U^\mu = 0$: the four-acceleration vanishes, and an accelerometer on the body reads zero.

**Stationary proper time.** Among all timelike worldlines between two given events, a geodesic is one whose proper time does not change, to first order, under small deformations of the path. When the events are close enough, it is the path of *longest* proper time.

The rule holds for **test bodies**: small enough not to feel tidal effects, not spinning appreciably, uncharged or in the absence of electromagnetic fields, and light enough not to alter the metric they move in.

## The two definitions agree

The first definition was obtained from the equivalence principle on the previous page. Now start from the second. For any parameter $\lambda$ along the path (not to be confused with an index $\lambda$) write $\dot x^\mu = \dd x^\mu/\dd\lambda$ and

$$
\tau = \int F\,\dd\lambda,\qquad F = \frac1c\sqrt{-2L},\qquad L = \tfrac12\,g_{\mu\nu}(x)\,\dot x^\mu\dot x^\nu .
$$

The path is stationary if $F$ satisfies the [Euler-Lagrange equations](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md). Any change of $F$ is related to that of $L$ by $\delta F = -\delta L/(c^2F)$. After the variation we are free to choose $\lambda = \tau$ on the path found, and then $F = 1$ all along it. The factor $-1/(c^2F)$ is constant and drops out, so we may use $L$ in place of $F$:

$$
\frac{\dd}{\dd\tau}\frac{\partial L}{\partial\dot x^\sigma} - \frac{\partial L}{\partial x^\sigma} = 0
\quad\Longrightarrow\quad
\frac{\dd}{\dd\tau}\left(g_{\sigma\nu}\dot x^\nu\right) - \tfrac12\,\partial_\sigma g_{\mu\nu}\,\dot x^\mu\dot x^\nu = 0 .
$$

Along the path $\dd g_{\sigma\nu}/\dd\tau = \partial_\mu g_{\sigma\nu}\,\dot x^\mu$. In the product $\partial_\mu g_{\sigma\nu}\dot x^\mu\dot x^\nu$ only the part symmetric in $\mu\nu$ counts, and it can be written $\frac12(\partial_\mu g_{\sigma\nu} + \partial_\nu g_{\sigma\mu})\dot x^\mu\dot x^\nu$. So

$$
g_{\sigma\nu}\ddot x^\nu + \tfrac12\left(\partial_\mu g_{\sigma\nu} + \partial_\nu g_{\sigma\mu} - \partial_\sigma g_{\mu\nu}\right)\dot x^\mu\dot x^\nu = 0,
$$

and multiplying by $g^{\lambda\sigma}$ gives the geodesic equation, with exactly the $\Gamma$ of the metric. In practice, writing the Euler-Lagrange equations of $L$ is often the quickest way to find the Christoffel symbols of a given metric.

## Light and affine parameters

Light has $\dd\tau = 0$ along its path, so $\tau$ cannot label the points. One uses another parameter $\lambda$ for which the equation keeps the same form, called an **affine parameter**. It is defined up to $\lambda\to a\lambda + b$. For any other choice a term proportional to the tangent vector appears on the right-hand side, and the curve is the same. In vacuum, and when the wavelength is much shorter than the scale on which the metric and the wave's envelope vary, light rays are geodesics with

$$
g_{\mu\nu}\,\frac{\dd x^\mu}{\dd\lambda}\frac{\dd x^\nu}{\dd\lambda} = 0 .
$$

The norm of the tangent is constant along any geodesic, since a vector carried without turning keeps its length. It stays $-c^2$ for a massive body with parameter $\tau$, and zero for light. This is a first integral, always available.

## Conserved quantities

The Euler-Lagrange form shows more. If no component of the metric depends on one coordinate $x^\kappa$, then $\partial_\kappa g_{\mu\nu} = 0$ and

$$
p_\kappa = g_{\kappa\nu}\,\frac{\dd x^\nu}{\dd\lambda} = \text{constant along the geodesic}.
$$

If the metric does not depend on $x^0$, $-p_0$ is conserved: it is proportional to the energy, and the minus sign, which makes it positive, comes from the signature. In the same way symmetry about an axis gives a conserved angular momentum, as with [cyclic coordinates](../../mechanics/lagrangian-mechanics/cyclic-coordinates.md) in mechanics.

**Example: light in an expanding universe.** Take $\dd s^2 = -c^2\dd t^2 + a(t)^2\dd x^2$, a spatially flat FLRW metric along one direction. Nothing depends on $x$, so $a^2\,\dd x/\dd\lambda = P$ is constant. The ray is null, hence $c\,\dd t/\dd\lambda = a\,\dd x/\dd\lambda = P/a$. For a clock at rest in these coordinates the frequency of the light is proportional to $\dd t/\dd\lambda$, so it falls as $1/a$. This is the cosmological redshift.

## Worked example: a thrown ball

Two clocks start together on the ground. One stays there. The other is thrown straight up and lands beside it $T = 2\unit{s}$ later. Which one shows more time?

For slow motion in the weak field $\Phi = gz$, take $\dd s^2\approx-(1 + 2gz/c^2)\,c^2\dd t^2 + \dd z^2$. A clock with velocity $v = \dd z/\dd t$ shows

$$
\dd\tau = \sqrt{1 + \frac{2gz}{c^2} - \frac{v^2}{c^2}}\;\dd t \approx \left(1 + \frac{gz}{c^2} - \frac{v^2}{2c^2}\right)\dd t .
$$

Height speeds the clock up, motion slows it down. Compared with the clock at $z = 0$ the gain is

$$
\Delta\tau = \frac1{c^2}\int_0^T\left(gz - \tfrac12v^2\right)\dd t .
$$

Try the family of paths $z = 4ht(T-t)/T^2$ with peak height $h$. The integrals are $\int z\,\dd t = \frac23hT$ and $\int v^2\,\dd t = 16h^2/(3T)$, so

$$
\Delta\tau(h) = \frac1{c^2}\left(\frac{2ghT}{3} - \frac{8h^2}{3T}\right).
$$

The maximum is at $h = gT^2/8 = 4.905\unit{m}$, exactly the height reached in free fall, and the gain there is $g^2T^3/(24c^2) = 3.6\times10^{-16}\unit{s}$. The figure shows the curve. The integrand is minus the [Lagrangian](../../mechanics/lagrangian-mechanics/principle-of-least-action.md) $\frac12v^2 - gz$ of the ball per unit mass. In this limit, least action is longest proper time.

![Left: four paths between the same two events, for peak heights 0, 2, 4.9 and 8 m. Right: extra time shown by a clock carried along each path, compared with one left on the ground, against the peak height; the symbols mark the four paths. A low path wastes the faster ticking at height, a high path needs too much speed, and the free fall (circle) has the longest proper time](../../../figures/relativity/foundations-of-general-relativity/ball-proper-time.svg)

**How curved is the path?** In space the ball's path is strongly bent, but in spacetime it extends $cT = 6.0\times10^8\unit{m}$ along the time axis and only $4.9\unit{m}$ upwards. On such a drawing it is an arc of radius $c^2/g = 9.2\times10^{15}\unit{m}$, almost a light year. That is why a ball and a bullet, whose paths in space look so different, can follow the same slight bending of the time direction.

## Checks

- **No gravity.** In inertial coordinates $\Gamma = 0$, and $\ddot x^\mu = 0$ gives straight lines at constant velocity.
- **Exact version of the example.** In the rocket coordinates of the page on [curved spacetime](curved-spacetime.md) the clock on the floor has proper acceleration $\alpha$. A body released upwards that meets the floor again after floor time $T$ moves inertially, and shows $\frac{2c}\alpha\sinh\frac{\alpha T}{2c} \approx T + \frac{\alpha^2T^3}{24c^2}$: the same gain, with $\alpha = g$.
- **Dimensions.** $\Gamma$ in $\mathrm{m^{-1}}$ times $U^2$ in $\mathrm{m^2/s^2}$ is an acceleration.

## Common mistakes

- **"Geodesics are the shortest paths."** On a sphere the short arc is, but the long way round the same great circle is also a geodesic. In spacetime, timelike geodesics are locally the *longest* in proper time. Between distant events there may be several, and not all are maxima.
- **Calling an orbiting satellite accelerated.** Its coordinate acceleration is not zero, its four-acceleration is. The person standing on the ground is the one off a geodesic.
- **Using $t$ in place of $\tau$ in the equation.** Coordinate time is in general not affine, and extra terms appear.
- **Applying the equation when other forces act.** Then the right-hand side is the four-force divided by the mass, for example the Lorentz force for a charge.

## Connections

The geodesic equation is the equation of motion of general relativity. It uses only the first derivatives of the metric; how neighbouring geodesics separate depends on the *Riemann curvature tensor*. For weak fields and slow motion it becomes Newton's law, as shown in the *Newtonian limit*. In the *Schwarzschild solution* the conserved quantities found here give the orbits of planets and the bending of light.
