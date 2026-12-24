---
id: mechanics/newtonian-dynamics/coefficient-of-restitution
title: "Coefficient of restitution"
summary: "The ratio of separation to approach speed, interpolating between elastic and perfectly inelastic collisions."
prerequisites: [mechanics/newtonian-dynamics/elastic-collisions, mechanics/newtonian-dynamics/inelastic-collisions]
tags: [dynamics, collisions]
references:
  - title: "Coefficient of restitution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coefficient_of_restitution"
    license: "CC-BY-SA-4.0"
    note: "Definition, Newton 1687, values for table tennis, basketball and golf drivers, dependence on impact speed."
aliases: [coefficiente di restituzione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Drop a rubber ball and a lump of putty from the same height. The ball comes back almost to your hand, the putty stays on the floor. Both hit with the same speed, and what differs is how much of that speed they give back. Newton found that a single number describes this quite well: the ratio between the speed at which two bodies separate and the speed at which they approached. It is the **coefficient of restitution**, $e$. The picture to keep in mind is an imperfect spring at the contact, which is squeezed during the approach and pushes back with less than full strength. Together with momentum conservation, $e$ is all that is needed to solve a head-on collision.

## Definition

Two bodies move along a line with velocities $v_1$, $v_2$ before and $v_1'$, $v_2'$ after the collision, in $\mathrm{m/s}$, with signs. Body 1 is behind and catches up, so $v_1 > v_2$. Then

$$
e = \frac{\text{speed of separation}}{\text{speed of approach}} = \frac{v_2' - v_1'}{v_1 - v_2} .
$$

It is a ratio of two speeds, hence a pure number, and it has the same value in every inertial frame because only relative velocities enter.

- $e = 1$: the bodies separate as fast as they met. The collision is [elastic](elastic-collisions.md).
- $e = 0$: they do not separate. The collision is [perfectly inelastic](inelastic-collisions.md).
- $0 < e < 1$: everything in between, which means nearly all everyday impacts.

A value above $1$ requires an energy source, such as a small explosive charge at the contact.

## Velocities after the collision

Let the masses be $m_1$, $m_2$, in $\mathrm{kg}$, with sum $M$. The definition and [momentum conservation](conservation-of-momentum.md) give two equations:

$$
v_2' - v_1' = e\,(v_1 - v_2), \qquad m_1v_1' + m_2v_2' = m_1v_1 + m_2v_2 .
$$

Take $v_2' = v_1' + e(v_1 - v_2)$ from the first and insert it in the second:

$$
M\,v_1' + m_2e\,(v_1 - v_2) = m_1v_1 + m_2v_2 .
$$

Divide by $M$ and recognise the velocity of the [center of mass](center-of-mass.md), $V = (m_1v_1 + m_2v_2)/M$. Then

$$
v_1' = V - \frac{m_2}{M}\,e\,(v_1 - v_2), \qquad v_2' = V + \frac{m_1}{M}\,e\,(v_1 - v_2) .
$$

The bodies leave the center of mass in inverse ratio to their masses, with speeds scaled by $e$. For $e = 0$ both move at $V$; for $e = 1$ these are the elastic formulas.

**Worked example.** A $2\unit{kg}$ cart at $3\unit{m/s}$ hits a $1\unit{kg}$ cart at rest, with $e = 0.5$. Here $V = 6/3 = 2\unit{m/s}$, so $v_1' = 2 - \frac13\times0.5\times3 = 1.5\unit{m/s}$ and $v_2' = 2 + \frac23\times0.5\times3 = 3.0\unit{m/s}$. Momentum: $2\times1.5 + 1\times3.0 = 6\unit{kg\,m/s}$, as before. Separation: $1.5\unit{m/s}$, half the approach speed.

## Energy lost

The kinetic energy is that of the center of mass, which cannot change, plus $\frac12\mu v_\text{rel}^2$ in the [center-of-mass frame](center-of-mass-frame.md), with $\mu = m_1m_2/M$. The collision multiplies the relative speed by $e$, and therefore the second part by $e^2$. The loss is

$$
\Delta K = \tfrac12\mu\,(1 - e^2)(v_1 - v_2)^2 .
$$

For the two carts, $\Delta K = \frac12\times\frac23\times0.75\times9 = 2.25\unit{J}$. Directly, the energy goes from $9\unit{J}$ to $\frac12\times2\times1.5^2 + \frac12\times1\times3^2 = 6.75\unit{J}$, a loss of $2.25\unit{J}$.

## Where the energy goes

During contact the bodies first compress each other, until their relative velocity is zero, and then push each other apart. If the force in the second phase is smaller, at equal compression, than in the first, less work is given back than was stored.

A simple model makes this quantitative. While the contact is loaded the force grows as $F = kx$, where $x$ is the compression in meters and $k$ the stiffness in $\mathrm{N/m}$. While it is unloaded the force falls along a steeper line of slope $k' > k$, and vanishes before $x$ returns to zero: a dent is left. If the largest force is $F_m$, the work stored is the area of a triangle, $F_m^2/2k$, and the work returned is $F_m^2/2k'$. Their ratio is the ratio of the kinetic energies of relative motion, so

$$
e^2 = \frac{k}{k'} .
$$

![Contact force against compression in the model of the text, for e = 0.8. The force rises along the solid line and falls along the steeper dashed line, reaching zero with 36% of the largest compression left as a dent. The area under the dashed line, 64% of the energy stored, is given back as motion; the area between the lines, 36%, is lost.](../../../figures/mechanics/newtonian-dynamics/restitution-force-loop.svg)

For $e = 0.8$ the unloading line is $1/0.64 = 1.56$ times steeper than the loading line. The model is a caricature, since real contacts are not linear, but the lesson is general: **$e^2$ is the fraction of the energy of relative motion that comes back**, and the area enclosed by the loop is what is lost.

## Bouncing ball

The floor is a body of practically infinite mass, so its velocity stays zero, and a ball that arrives with speed $v$ rebounds with $ev$. A drop from height $h_0$ gives $v = \sqrt{2gh_0}$, and the rebound height is $h_1 = (ev)^2/2g = e^2h_0$. Hence

$$
e = \sqrt{\frac{h_1}{h_0}} ,
$$

a measurement that needs only a ruler. A tennis ball dropped from $2.54\unit{m}$ that rises to $1.40\unit{m}$ has $e = \sqrt{1.40/2.54} = 0.74$ and loses $45\,\%$ of its energy at the bounce.

After $n$ bounces the height is $e^{2n}h_0$. The first fall lasts $T = \sqrt{2h_0/g}$, and the flight after bounce $n$, up and down, lasts $2e^nT$. Adding the geometric series,

$$
t = T + 2T\,(e + e^2 + e^3 + \dots) = T\left(1 + \frac{2e}{1 - e}\right) = T\,\frac{1 + e}{1 - e} .
$$

In this model infinitely many bounces take a finite time. For $h_0 = 1\unit{m}$ and $e = 0.8$, $T = 0.452\unit{s}$ and $t = 9T = 4.06\unit{s}$.

![Height of a bouncing ball with $e = 0.8$: each rebound reaches $e^2$ of the previous height and lasts $e$ times as long.](../../../figures/mechanics/newtonian-dynamics/bouncing-ball.svg)

## Typical values and limits

| Impact | $e$ |
|---|---|
| table tennis ball, regulation bounce ($24$–$26\unit{cm}$ from $30.5\unit{cm}$) | $0.89$–$0.92$ |
| basketball, regulation bounce ($1.035$–$1.085\unit{m}$ from $1.80\unit{m}$) | $0.76$–$0.78$ |
| golf ball on a driver, upper limit in the rules | $0.83$ |

The number is not a property of one material, nor a true constant. It belongs to a *pair* of bodies, and it usually falls as the impact gets faster, because deformation grows. For golf drivers it has been reported to drop from $0.845$ to $0.797$ as the speed of the club rises from about $40$ to $58\unit{m/s}$. Temperature and shape matter too. In an oblique impact $e$ applies only to the velocity component along the line perpendicular to the contact surface; the other component depends on friction and spin.

## Common mistakes

- **"$e$ is the fraction of energy kept."** That is $e^2$, and only of the relative motion, not of the total kinetic energy.
- **Applying $e$ to one body's speed.** The ratio $v'/v$ equals $e$ only against a fixed, very heavy target.
- **Getting the sign wrong.** The order of the labels is exchanged between numerator and denominator, so that both are positive.
- **Quoting "the $e$ of steel".** Without the other body and the speed, the number means little.

## Connections

This page joins [elastic](elastic-collisions.md) and [inelastic collisions](inelastic-collisions.md) in a single formula. The general classification is in [collisions](collisions.md), and the fall between bounces is ordinary [free fall](../kinematics/free-fall.md).
