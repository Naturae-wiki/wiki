---
id: mechanics/lagrangian-mechanics/symmetries-and-conservation-laws
title: Symmetries and conservation laws
summary: How translation, rotation and time invariance give conservation of momentum, angular momentum and energy.
prerequisites: [mechanics/lagrangian-mechanics/noethers-theorem]
tags: [symmetry, momentum, angular-momentum, energy]
aliases: [simmetrie e leggi di conservazione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
An experiment gives the same result in the next room, on a bench turned to face the window, and tomorrow instead of today. These three facts look like common sense. In mechanics they are the origin of its three great conservation laws. If moving everything makes no difference, momentum is conserved; if turning everything makes no difference, angular momentum is; if waiting makes no difference, energy is. The picture to keep in mind is an isolated machine floating in empty space, with nothing around it to say where, which way or when. This page takes the general result, [Noether's theorem](noethers-theorem.md), and applies it to a system of many particles. It then turns to the practical question: when the surroundings spoil part of the symmetry, what survives?

## The setting

Take $N$ particles with masses $m_a$, positions $\vec r_a$ and velocities $\vec v_a$ in an inertial frame, and

$$
L = \sum_a\tfrac12m_av_a^2 - V(\vec r_1,\dots,\vec r_N,t) ,
$$

with $V$ the potential energy in joules. The momentum of each particle is $\vec p_a = \partial L/\partial\vec v_a = m_a\vec v_a$. Noether's theorem says: if the small change $\delta\vec r_a = \varepsilon\vec K_a$ alters $L$ by $\varepsilon\,\dd F/\dd t$ for every path, then

$$
G = \sum_a\vec p_a\cdot\vec K_a - F
$$

is constant during the motion. Often $F = 0$. For the shifts and rotations below, the kinetic term never changes, so all the information sits in $V$.

## Translations give momentum

Move every particle by the same small amount along a unit vector $\vec n$: $\vec K_a = \vec n$. Velocities are unchanged. If the particles interact only through their separations $\vec r_a - \vec r_b$, those do not change either, so $\delta L = 0$ and

$$
G = \sum_a\vec p_a\cdot\vec n = \vec P\cdot\vec n .
$$

If this holds for every $\vec n$, the whole total momentum $\vec P$ is conserved. This contains Newton's third law. With $\vec F_a = -\partial V/\partial\vec r_a$, the statement $\delta V = 0$ reads $\sum_a\vec F_a = 0$: for two particles, $\vec F_1 = -\vec F_2$.

## Rotations give angular momentum

Turn everything by a small angle $\varepsilon$ about an axis through the origin along $\vec n$. Each position moves by $\delta\vec r_a = \varepsilon\,\vec n\times\vec r_a$, and each velocity turns in the same way, by $\varepsilon\,\vec n\times\vec v_a$. Lengths are unchanged: the first-order change of $v_a^2$ is $2\varepsilon\,\vec v_a\cdot(\vec n\times\vec v_a) = 0$. If $V$ depends only on the distances $|\vec r_a - \vec r_b|$, it does not change either. Then

$$
G = \sum_a\vec p_a\cdot(\vec n\times\vec r_a) = \vec n\cdot\sum_a\vec r_a\times\vec p_a = \vec n\cdot\vec J ,
$$

using the cyclic property of the triple product. So the component along $\vec n$ of the total [angular momentum](../angular-momentum/angular-momentum-of-a-system.md) $\vec J$ is conserved. If only rotations about one axis are symmetries, only that component is guaranteed to be conserved, and only about points on that axis.

## Time shifts give energy

If $V$ does not contain $t$ explicitly, delaying the whole motion changes nothing in the law. Noether's theorem then gives the [energy function](energy-function.md)

$$
h = \sum_a\vec p_a\cdot\vec v_a - L = 2T - (T - V) = T + V = E ,
$$

where $T$ is the kinetic energy. In general $\dd h/\dd t = -\partial L/\partial t$. In coordinates tied to moving supports $h$ can be conserved without being the energy; that case is worked out on its own page.

## Changing the frame gives the centre of mass

There is a fourth symmetry of an isolated system. Give every particle a small extra velocity $\varepsilon\vec n$, so that $\vec K_a = \vec nt$. Separations stay the same, but the kinetic energy changes, to first order, by

$$
\delta L = \varepsilon\sum_am_a\vec v_a\cdot\vec n = \varepsilon\,\frac{\dd}{\dd t}\left(M\vec R\cdot\vec n\right),
$$

with $M$ the total mass and $\vec R$ the [centre of mass](../newtonian-dynamics/center-of-mass.md). This is a total derivative, with $F = M\vec R\cdot\vec n$, and the conserved quantity is $G = (\vec Pt - M\vec R)\cdot\vec n$. Its constancy says $\vec R = \vec R_0 + \vec Pt/M$: the centre of mass moves in a straight line at constant speed. An isolated system thus has ten conserved quantities: three from shifts, three from rotations, one from time and three from changes of frame.

## Worked example: two pucks on a spring

Two pucks of $m_1 = 1.0\unit{kg}$ and $m_2 = 2.0\unit{kg}$ slide on a smooth level table, joined by a light spring of stiffness $12\unit{N/m}$ and natural length $0.50\unit{m}$. At $t = 0$ they are at $(0, 0)$ and $(0.80, 0)\unit{m}$, with velocities $(0, 1.2)$ and $(0.3, -0.3)\unit{m/s}$. The potential depends only on their distance, so in the plane all the symmetries above hold. At the start

$$
\vec P = (0.6,\,0.6)\unit{kg\,m/s}, \qquad J_z = 0 + 2.0\times0.80\times(-0.3) = -0.48\unit{kg\,m^2/s},
$$

$$
E = \tfrac12(1.0)(1.44) + \tfrac12(2.0)(0.18) + \tfrac12(12)(0.30)^2 = 0.72 + 0.18 + 0.54 = 1.44\unit{J} .
$$

![Left: paths of two pucks joined by a spring, from a numerical solution, with markers every 0.4 s; the centre of mass (dashed) moves in a straight line. Right: the angular momentum of each puck varies strongly, but the total stays at −0.48. If the table is tilted by 3 degrees towards positive x, the total (dotted) changes.](../../../figures/mechanics/lagrangian-mechanics/two-pucks-on-a-spring.svg)

The motion looks complicated, and each puck's own momentum changes all the time. A numerical solution gives at $t = 1.0\unit{s}$ angular momenta $-1.008$ and $+0.528\unit{kg\,m^2/s}$, with the sum still $-0.480$, and energies $T = 0.989$ and $V = 0.451\unit{J}$, with the sum still $1.44$. The centre of mass has moved by $(0.2, 0.2)\unit{m}$, as $\vec P/M$ predicts.

**Tilting the table.** Now let the table slope down by $3^\circ$ towards positive $x$. This adds $-Mg'X$ to $V$, where $g' = g\sin3^\circ = 0.513\unit{m/s^2}$ and $X$ is the $x$ coordinate of the centre of mass.

- *Shifts along $y$* still change nothing: $P_y = 0.6\unit{kg\,m/s}$ for ever.
- *Shifts along $x$* change $V$, so $\dot P_x = Mg' = 1.54\unit{N}$.
- *Rotations* change $V$. The torque about the origin is $-YMg'$, and with $Y = 0.2\,t$ (SI units) the total is $J_z = -0.48 - 0.154\,t^2$. This is $-0.634\unit{kg\,m^2/s}$ at $1\unit{s}$, as in the dotted curve.
- *Time shifts* still change nothing: $E$, now including the new term, is constant.

**Limit.** As the slope goes to zero all the broken laws return, since their rates are proportional to $g'$.

## Reading the surroundings

For a body or system in a given external field, no equations are needed. Ask which movements leave the *field* looking the same.

| External field | unchanged by | conserved |
|---|---|---|
| none (isolated system) | everything | $\vec P$, $\vec J$, $E$ |
| uniform gravity along $z$ | shifts along $x$, $y$; turns about $z$; time | $P_x$, $P_y$, $J_z$, $E$ |
| [central force](../gravitation-and-central-forces/central-forces.md), fixed centre | all turns about the centre; time | $\vec J$, $E$ |
| long uniform straight wire along $z$ | shifts along $z$; turns about $z$; time | $P_z$, $J_z$, $E$ |
| long helix of pitch $h$ about $z$ | a turn combined with a shift; time | $J_z + hP_z/(2\pi)$, $E$ |
| uniform field along $z$, varying in time | shifts along $x$, $y$; turns about $z$ | $P_x$, $P_y$, $J_z$ |

The helix (right-handed, with $h$ its pitch in metres) shows the strength of the method. Turning by $\varepsilon$ while advancing by $h\varepsilon/(2\pi)$ maps it onto itself, so $\vec n\cdot\vec J$ and $P_z$ combine into one conserved quantity, though neither is conserved alone.

## Common mistakes

- **Shifting only part of the system.** A ball falling to Earth does not keep its momentum, because the Earth was not shifted with it. For ball and Earth together $\vec P$ is conserved.
- **Expecting each particle to keep its share.** The laws hold for totals, as the figure shows.
- **Forgetting the axis.** In the field of a fixed centre, $\vec J$ is conserved about that centre and not about other points.
- **Using them with friction.** A uniform floor looks symmetric, but [friction](rayleigh-dissipation-function.md) is not in $L$, and momentum is lost to the floor.
- **Expecting a symmetry for every conserved quantity to be visible.** The [Runge-Lenz vector](../gravitation-and-central-forces/runge-lenz-vector.md) of the Kepler problem comes from a symmetry that is not a movement of space.

## Connections

This page applies [Noether's theorem](noethers-theorem.md); in well-chosen variables each symmetry becomes a [cyclic coordinate](cyclic-coordinates.md). The results are the Newtonian laws of [conservation of momentum](../newtonian-dynamics/conservation-of-momentum.md), [angular momentum](../angular-momentum/conservation-of-angular-momentum.md) and [mechanical energy](../work-and-energy/conservation-of-mechanical-energy.md), now with a common origin. For fields, the same symmetries lead to the [energy-momentum tensor](../classical-field-theory/energy-momentum-tensor.md).
