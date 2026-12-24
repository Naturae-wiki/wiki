---
id: relativity/foundations-of-general-relativity/curved-spacetime
title: Curved spacetime and the metric
summary: Gravity as the geometry of spacetime, described by a metric tensor.
prerequisites: [relativity/foundations-of-general-relativity/equivalence-principle, relativity/special-relativity/four-vectors]
tags: [general-relativity, metric-tensor, proper-time, local-inertial-frame, light-cone]
aliases: [spaziotempo curvo e metrica, spaziotempo curvo, tensore metrico]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Sections 1.2-1.3, 2.1 and 11.2: locally inertial coordinates, metric from free fall, inverse metric, weak-field metric (interval sign opposite)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A map of a city can be drawn to one scale. A map of the whole Earth cannot: the ground is curved, and near each point the map needs its own rule for turning centimetres of paper into kilometres. If you have that rule at every point, you know the true shape of the ground, however distorted the map looks.

General relativity treats spacetime in the same way. Freely falling laboratories are inertial only locally, and those at different places do not fit together into one inertial frame. So we label events with whatever coordinates are convenient, and carry a rule that says, near each event, how coordinate differences become times on clocks and lengths on rulers. The rule is the **metric**. Gravity is not a force added on top of this geometry. It is contained in the way the metric varies from event to event.

## Definition

Label events by four coordinates $x^\mu$, with $\mu = 0, 1, 2, 3$; usually $x^0 = ct$. The **interval** between two neighbouring events is

$$
\dd s^2 = g_{\mu\nu}(x)\,\dd x^\mu\,\dd x^\nu ,
$$

where an index that appears twice, once up and once down, is summed. The **metric tensor** $g_{\mu\nu}$ is symmetric, so it has $10$ independent components, each a function of the event. If all coordinates are lengths the components are pure numbers.

**Sign convention.** The pages on general relativity use the signature $(-,+,+,+)$, as on the page on the [FLRW metric](../../cosmology/homogeneous-universe/flrw-metric.md). In special relativity the metric is then $\eta_{\mu\nu} = \operatorname{diag}(-1, 1, 1, 1)$. The page on [four-vectors](../special-relativity/four-vectors.md) uses the opposite signs, $\operatorname{diag}(1, -1, -1, -1)$, so every scalar product here is minus the one there: timelike vectors have a negative square, and the four-velocity has $U\cdot U = -c^2$ instead of $+c^2$. The components $A^\mu$ of a vector are the same in both conventions, those with a lowered index, $A_\mu$, change sign. No measurable quantity depends on the choice.

With these signs the interval has a direct meaning:

- $\dd s^2 < 0$, **timelike**: a clock can travel from one event to the other, and it ticks $\dd\tau = \sqrt{-\dd s^2}/c$;
- $\dd s^2 > 0$, **spacelike**: a freely falling observer for whom the events are simultaneous measures the distance $\sqrt{\dd s^2}$;
- $\dd s^2 = 0$, **lightlike**: only something that moves at the speed $c$, such as light in vacuum, can connect them.

The time shown by a clock moving along a worldline $x^\mu(\lambda)$, with $\lambda$ any parameter that increases along it, is the sum of the small pieces:

$$
\tau = \frac1c\int\sqrt{-g_{\mu\nu}\,\frac{\dd x^\mu}{\dd\lambda}\frac{\dd x^\nu}{\dd\lambda}}\;\dd\lambda .
$$

The metric also gives the scalar product $A\cdot B = g_{\mu\nu}A^\mu B^\nu$ of two vectors at the same event, and lowers indices, $A_\mu = g_{\mu\nu}A^\nu$. The inverse matrix $g^{\mu\nu}$, defined by $g^{\mu\lambda}g_{\lambda\nu} = \delta^\mu_\nu$, raises them (see [covariance and contravariance](../../geometry/vector-and-tensor-calculus/covariance-and-contravariance.md)).

## From free fall to the metric

By the [equivalence principle](equivalence-principle.md), a small freely falling laboratory around an event has coordinates $\xi^a$ in which special relativity holds: $\dd s^2 = \eta_{ab}\,\dd\xi^a\dd\xi^b$. Now use other coordinates $x^\mu$, for example some fixed to the ground. The chain rule gives $\dd\xi^a = (\partial\xi^a/\partial x^\mu)\,\dd x^\mu$, and

$$
\dd s^2 = \eta_{ab}\frac{\partial\xi^a}{\partial x^\mu}\frac{\partial\xi^b}{\partial x^\nu}\,\dd x^\mu\dd x^\nu
\quad\Longrightarrow\quad
g_{\mu\nu} = \eta_{ab}\frac{\partial\xi^a}{\partial x^\mu}\frac{\partial\xi^b}{\partial x^\nu} .
$$

So the metric records how the local inertial frame sits with respect to the chosen coordinates. Since $\dd s^2$ does not depend on the coordinates, in a second system $x'^\mu$ the same argument gives $g'_{\mu\nu} = \dfrac{\partial x^\alpha}{\partial x'^\mu}\dfrac{\partial x^\beta}{\partial x'^\nu}\,g_{\alpha\beta}$, the rule for a tensor with two lower indices.

**How flat can the metric be made?** Choose a point $P$ and look for new coordinates that make the metric as simple as possible there. Write the old coordinates as a power series in the new ones and count the free coefficients against the quantities to be adjusted.

| Order | Free coefficients | To adjust | Left over |
|---|---|---|---|
| $g_{\mu\nu}$ at $P$ | $4\times4 = 16$ | $10$ | $6$ free: rotations and boosts |
| $\partial_\lambda g_{\mu\nu}$ at $P$ | $4\times10 = 40$ | $10\times4 = 40$ | none |
| $\partial_\kappa\partial_\lambda g_{\mu\nu}$ at $P$ | $4\times20 = 80$ | $10\times10 = 100$ | $20$ cannot be removed |

At any one event we can reach $g_{\mu\nu} = \eta_{\mu\nu}$ with zero first derivatives: this is a **local inertial frame**. (The counting makes this plausible; the page on *Christoffel symbols* gives the coordinates explicitly.) The second derivatives cannot all be removed. The $20$ numbers that survive are the curvature, the true sign of a gravitational field, and they are what the tidal accelerations measure.

## A metric that varies in flat spacetime

A metric with varying components does not prove that spacetime is curved. Take empty, flat spacetime with inertial coordinates $(ct, x)$, and a rocket whose floor has constant proper acceleration $\alpha$. Label events by a rocket time $T$ and a height $h$ above the floor through

$$
ct = \left(\frac{c^2}{\alpha} + h\right)\sinh\frac{\alpha T}{c},\qquad
x = \left(\frac{c^2}{\alpha} + h\right)\cosh\frac{\alpha T}{c} .
$$

For $h = 0$ this is the accelerated worldline found on the four-vectors page, with the origin of $x$ shifted. Put $\varphi = \alpha T/c$ and differentiate:

$$
c\,\dd t = \sinh\varphi\,\dd h + \left(1 + \frac{\alpha h}{c^2}\right)\cosh\varphi\;c\,\dd T,\qquad
\dd x = \cosh\varphi\,\dd h + \left(1 + \frac{\alpha h}{c^2}\right)\sinh\varphi\;c\,\dd T .
$$

In $-c^2\dd t^2 + \dd x^2$ the mixed terms cancel, and $\cosh^2\varphi - \sinh^2\varphi = 1$ leaves

$$
\dd s^2 = -\left(1 + \frac{\alpha h}{c^2}\right)^2c^2\,\dd T^2 + \dd h^2 .
$$

A clock at rest at height $h$ ticks $\dd\tau = (1 + \alpha h/c^2)\,\dd T$: higher clocks run faster, as the equivalence principle requires. Yet a change of coordinates brings the metric back to $\eta_{\mu\nu}$ everywhere, so there is no curvature.

![The same flat spacetime in two coordinate systems, with lengths in units of the acceleration length. Left: lines of constant height in the rocket (solid) are hyperbolas, lines of constant rocket time (dashed) fan out, and a light ray (thick) sent from the floor to the ceiling is straight. Right: with rocket coordinates as axes the grid is square, but the same ray bends and the light cones (crosses) open more widely near the ceiling than near the floor, because the metric depends on the height](../../../figures/relativity/foundations-of-general-relativity/rocket-coordinates.svg)

## The metric of a weak static field

What does $g_{00}$ look like near a real mass? Suppose the metric does not depend on $t$, and there are no mixed terms $\dd t\,\dd x^i$. An emitter at rest sends two pulses a coordinate time $\Delta t$ apart. The second follows the same path as the first, shifted in $t$ only, so the pulses also arrive $\Delta t$ apart. Clocks at rest at the two ends measure $\sqrt{-g_{00}}\,\Delta t$ each at its own place, and the ratio of frequencies is

$$
\frac{\nu_\text{rec}}{\nu_\text{em}} = \sqrt{\frac{g_{00}(\text{em})}{g_{00}(\text{rec})}} .
$$

The equivalence principle gave the ratio as $1 - \Delta\Phi/c^2$ for a small difference $\Delta\Phi$ of the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md) between receiver and emitter. Both statements agree, to first order in $\Phi/c^2$, if $\sqrt{-g_{00}} = 1 + \Phi/c^2$, that is

$$
g_{00} \approx -\left(1 + \frac{2\Phi}{c^2}\right),
$$

with $\Phi$ in $\mathrm{m^2/s^2}$, zero far from all masses, where $t$ is the time of clocks at rest. The Newtonian potential has become a component of the metric.

## Worked examples

**A mountain clock.** Two clocks at rest differ in height by $1000\unit{m}$, with $g = 9.81\unit{m/s^2}$ taken uniform. The rates differ by the fraction $gh/c^2 = 9.81\times1000/(2.998\times10^8)^2 = 1.09\times10^{-13}$. In a year of $3.156\times10^7\unit{s}$ the upper clock gains $3.4\unit{\mu s}$.

**Seeing curvature from inside.** On the Earth, taken as a sphere of radius $R = 6371\unit{km}$, all points at a distance $s = 1000\unit{km}$ from the North Pole, measured along the ground, form a circle of circumference $2\pi R\sin(s/R) = 6257\unit{km}$. A flat plane would give $2\pi s = 6283\unit{km}$. The missing $26\unit{km}$ reveal the curvature to a surveyor who never leaves the surface. For $s = 1\unit{km}$ the deficit is only $26\unit{\mu m}$: locally the ground is flat.

## Checks

- **Dimensions.** $\Phi/c^2$ and $\alpha h/c^2$ are ratios of squared speeds, pure numbers, as metric components should be when all $x^\mu$ are lengths.
- **No gravity.** For $\Phi = 0$, or $\alpha\to0$, the metrics above become $\eta_{\mu\nu}$.
- **Rocket against field.** For $\alpha h\ll c^2$, $(1 + \alpha h/c^2)^2\approx1 + 2\alpha h/c^2$, which is the weak-field form with $\Phi = \alpha h$.

## Common mistakes

- **Reading coordinates as distances or times.** Only $\dd s^2$ is measured. A coordinate difference means nothing until the metric has multiplied it.
- **Concluding "curved" from a complicated metric.** Polar coordinates, or the rocket above, give varying components in flat space. Curvature is what no choice of coordinates removes.
- **Imagining only space as curved.** For slow bodies the important component is $g_{00}$, which concerns time.
- **Forcing one inertial frame on the whole region.** $g_{\mu\nu} = \eta_{\mu\nu}$ with vanishing first derivatives holds at one event, and approximately in a small region around it.

## Connections

The metric replaces the constant matrix $\eta_{\mu\nu}$ of [four-vectors](../special-relativity/four-vectors.md) and gives the [equivalence principle](equivalence-principle.md) a mathematical form. Its first derivatives are collected in the *Christoffel symbols*, which determine the *geodesics*, the paths of free fall. Its second derivatives give the *Riemann curvature tensor*. The *Einstein field equations* say which metric a given distribution of matter produces. The mathematical setting is that of [manifolds](../../geometry/differential-geometry/manifolds.md).
