---
id: mechanics/gravitation-and-central-forces/effective-potential
title: Effective potential
summary: "A one-dimensional potential that adds the centrifugal barrier L^2/(2 mu r^2) to the real potential, turning radial motion in a central force into a problem on a line."
prerequisites: [mechanics/gravitation-and-central-forces/two-body-problem, mechanics/work-and-energy/energy-diagrams]
tags: [central-force, effective-potential, orbits]
aliases: [potenziale efficace]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Why does the Earth not fall into the Sun, although the Sun pulls it all the time? Because it is moving sideways, and conservation of angular momentum forces it to move sideways *faster* the closer it gets. That speeding up costs energy, and the cost grows so steeply near the centre that an approaching planet runs out of radial motion and turns back. The **effective potential** puts this cost on the same graph as the true potential energy. The planar motion then becomes that of a bead sliding on a one-dimensional hill, and one can read off by eye whether an orbit is a circle, an oval or a single passage.

## Reduction to one dimension

Consider a particle of mass $\mu$, in kilograms, moving under a [central force](central-forces.md) with potential energy $U(r)$, in joules, at distance $r$ from the centre. For two interacting bodies, $\mu$ is the [reduced mass](reduced-mass.md) and $r$ their separation. In polar coordinates $(r, \varphi)$ in the plane of the motion, the energy and the angular momentum are both constant:

$$
E = \tfrac12\mu\dot r^2 + \tfrac12\mu r^2\dot\varphi^2 + U(r), \qquad L = \mu r^2\dot\varphi .
$$

Solve the second for $\dot\varphi = L/(\mu r^2)$ and insert it in the first. The angular part becomes $\tfrac12\mu r^2L^2/(\mu^2r^4) = L^2/(2\mu r^2)$, so

$$
E = \tfrac12\mu\dot r^2 + U_\text{eff}(r), \qquad U_\text{eff}(r) = U(r) + \frac{L^2}{2\mu r^2} .
$$

This has the form of the energy of a particle on a line, with position $r > 0$ and potential energy $U_\text{eff}$. Differentiating it with respect to time, $0 = \dot r\,(\mu\ddot r + \dd U_\text{eff}/\dd r)$, gives the matching equation of motion

$$
\mu\ddot r = -\frac{\dd U_\text{eff}}{\dd r} = f(r) + \frac{L^2}{\mu r^3},
$$

where $f = -\dd U/\dd r$ is the true force. The extra term is positive: it pushes outwards.

## The centrifugal barrier

The added energy $L^2/(2\mu r^2)$ is called the **centrifugal barrier**. It is not a new interaction. It is the kinetic energy of the sideways motion, rewritten as a function of $r$ with the help of the conserved $L$. Seen from the radial direction, energy that goes into sideways motion is no longer available for moving in or out, just as if it had been stored in a potential. The term $L^2/(\mu r^3)$ is the [centrifugal force](../kinematics/centrifugal-force.md) in a frame that turns with the particle.

Since $\tfrac12\mu\dot r^2$ cannot be negative, the particle can only be where $E \ge U_\text{eff}(r)$. The points where $E = U_\text{eff}$ are **turning points**: there $\dot r = 0$ and $r$ changes from shrinking to growing, or the reverse. The particle is not at rest there, because it still moves sideways. All the rules for reading [energy diagrams](../work-and-energy/energy-diagrams.md) apply.

## The attractive inverse square

For gravity $U = -k/r$, with $k = Gm_1m_2$ in $\mathrm{J\,m}$; the electric attraction has the same form. Then

$$
U_\text{eff}(r) = -\frac kr + \frac{L^2}{2\mu r^2} .
$$

For $L \ne 0$ the barrier, growing as $1/r^2$, wins at small $r$, and the attraction, fading only as $1/r$, wins at large $r$. In between lies a single minimum. Setting the derivative $k/r^2 - L^2/(\mu r^3)$ to zero,

$$
r_0 = \frac{L^2}{\mu k}, \qquad U_\text{eff}(r_0) = -\frac{k}{r_0} + \frac{k}{2r_0} = -\frac{k}{2r_0} = -\frac{\mu k^2}{2L^2},
$$

where $L^2/\mu = kr_0$ was used in the second term. The energy decides the kind of motion:

- $E = -k/(2r_0)$, the lowest possible for this $L$: $r$ cannot change, and the orbit is a [circle](circular-orbits.md).
- $-k/(2r_0) < E < 0$: $r$ swings between two turning points, $r_\text{min}$ and $r_\text{max}$. The orbit is bound.
- $E \ge 0$: there is only an inner turning point. The particle arrives from far away, is turned back by the barrier and leaves for good.

![Left: the effective potential (thick) for an attractive inverse-square force is the sum of the attraction (dotted) and the centrifugal term (dashed). The horizontal lines are a bound and an unbound energy, drawn only where the motion is allowed; the dot at the minimum is the circular orbit. Right: the orbit of the bound energy touches the circles of radius $r_\text{min}$ and $r_\text{max}$ in turn.](../../../figures/mechanics/gravitation-and-central-forces/effective-potential-wells.svg)

**Dimensions.** $L^2/(\mu k)$ has $([M][L]^2[T]^{-1})^2/([M]\cdot[M][L]^3[T]^{-2}) = [L]$, a length.

## Worked example: a satellite is kicked outwards

A satellite circles the Earth at $r_0 = 7000\unit{km}$. With $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$ its speed is $v_0 = \sqrt{GM_\oplus/r_0} = 7546\unit{m/s}$, and its energy per kilogram is $-GM_\oplus/(2r_0) = -2.847\times10^7\unit{J/kg}$. A thruster now gives it a purely radial velocity of $100\unit{m/s}$. How far does it stray?

A radial kick does not change $L$, so the curve $U_\text{eff}$ stays the same and only $E$ rises, by $\tfrac12\cdot100^2 = 5000\unit{J/kg}$. The turning points are the roots of $E = U_\text{eff}$. Per kilogram, with $\ell = r_0v_0 = 5.282\times10^{10}\unit{m^2/s}$, this is the quadratic equation

$$
E r^2 + GM_\oplus r - \tfrac12\ell^2 = 0 ,
$$

whose roots are $r_\text{min} = 6908\unit{km}$ and $r_\text{max} = 7094\unit{km}$. The kick does not send the satellite away: it sets the distance oscillating by about $90\unit{km}$ either way around the old circle.

## Small oscillations and closed orbits

Near the minimum any smooth well looks like a parabola, so a slightly disturbed circle has a radius that performs [small oscillations](../oscillations/small-oscillations.md) with angular frequency $\omega_r = \sqrt{U_\text{eff}''(r_0)/\mu}$. For the inverse square,

$$
U_\text{eff}''(r_0) = -\frac{2k}{r_0^3} + \frac{3L^2}{\mu r_0^4} = -\frac{2k}{r_0^3} + \frac{3k}{r_0^3} = \frac{k}{r_0^3},
\qquad \omega_r = \sqrt{\frac{k}{\mu r_0^3}} .
$$

The angular velocity on the circle is $\dot\varphi = L/(\mu r_0^2) = \sqrt{k/(\mu r_0^3)}$, exactly the same. The satellite returns to its starting distance after one full turn, so the orbit closes. In the example both periods are $97\unit{min}$, and the oscillation has amplitude $v_r/\omega_r = 100/(1.078\times10^{-3})\unit{m} = 93\unit{km}$, in agreement with the exact turning points.

For an attraction $f = -Cr^n$, with $C > 0$, the same steps give $\omega_r = \sqrt{n + 3}\,\dot\varphi$. The inverse square ($n = -2$) gives ratio $1$; a spring ($n = 1$) gives $2$, two swings per turn, as for an ellipse centred on the force. A force $1/r$ gives $\sqrt2$, and the orbit does not close. For $n < -3$ the square root has a negative argument: circles exist but are unstable, because $r_0$ is then a *maximum* of $U_\text{eff}$.

## Common mistakes and limits

- **"The barrier always protects the centre."** It does so if the attractive potential grows more slowly than $1/r^2$ towards the centre, but not if it grows faster. For $U = -C/r^3$, for example, a particle with enough energy goes over the top and falls in. Something similar happens around black holes.
- **Changing $L$ and keeping the curve.** Each value of $L$ has its own $U_\text{eff}$. A tangential kick changes both the energy and the graph.
- **Counting the energy twice.** Once $L^2/(2\mu r^2)$ is in the potential, only $\tfrac12\mu\dot r^2$ is left as kinetic energy.
- **Replacing $\dot\varphi$ by $L/(\mu r^2)$ in the Lagrangian.** That gives the barrier the wrong sign. The substitution is safe in the energy and in the equations of motion.
- **$L = 0$.** There is no barrier, and the motion is a straight fall towards the centre.

## Connections

The method combines the [two-body problem](two-body-problem.md) with [energy diagrams](../work-and-energy/energy-diagrams.md). It gives distances but not shapes: the angle comes in with the [orbit equation](orbit-equation.md), and the resulting curves are classified in [orbits](orbits.md). The value of $E$ is tied to the size of the orbit in [orbital energy](orbital-energy.md). The same trick, removing a [cyclic coordinate](../lagrangian-mechanics/cyclic-coordinates.md) through its conserved momentum, also handles the [symmetric top](../rigid-body/symmetric-top.md).
