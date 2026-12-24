---
id: mechanics/kinematics/centrifugal-force
title: "Centrifugal force"
summary: "The fictitious force in a rotating frame directed away from the axis, and its effect on apparent gravity."
prerequisites: [mechanics/kinematics/fictitious-forces, mechanics/kinematics/rotating-reference-frames]
tags: [dynamics, reference-frames, rotation]
aliases: [forza centrifuga]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Stand on a merry-go-round and you must hold on, or you slide outwards. To you, at rest on the platform, it feels as if something pulled you away from the axis. That pull is the **centrifugal force**. It is one of the [fictitious forces](fictitious-forces.md): no body exerts it, and an observer on the ground sees only that your body tends to go straight on while the platform turns. Its great merit is that it turns problems of motion into problems of balance. Water in a spinning bucket, a plumb line on the turning Earth and a sample in a centrifuge are all *at rest* in the rotating frame, so their forces must simply add up to zero.

## Expression

Let a frame rotate with constant angular velocity $\vec\omega$, in $\mathrm{rad/s}$, about an axis fixed in an inertial frame. Take the origin on the axis, and let a body of mass $m$ be at $\vec r$. The acceleration formula for [rotating reference frames](rotating-reference-frames.md) contains the term $\vec\omega\times(\vec\omega\times\vec r)$. Moved to the side of the forces and multiplied by $m$, it becomes

$$
\vec F_\text{cf} = -m\,\vec\omega\times(\vec\omega\times\vec r) .
$$

To see where it points, expand the [triple product](../../geometry/vector-algebra/triple-products.md):

$$
\vec\omega\times(\vec\omega\times\vec r) = \vec\omega\,(\vec\omega\cdot\vec r) - \omega^2\vec r .
$$

Split $\vec r = \vec r_\parallel + \vec R$ into a part along the axis and a part perpendicular to it. Then $\vec\omega\,(\vec\omega\cdot\vec r) = \omega^2\vec r_\parallel$, and the right-hand side is $-\omega^2\vec R$. So

$$
\vec F_\text{cf} = m\omega^2\vec R .
$$

The force points straight away from the **axis** and has magnitude $m\omega^2R$, in newtons, where $R$ is the distance from the axis in metres. It depends on where the body is and not on how it moves in the rotating frame. A moving body feels in addition the [Coriolis force](coriolis-force.md).

**Dimensions.** $[m\omega^2R] = [M][T]^{-2}[L]$, a force. **Limits.** It vanishes on the axis and when the frame stops turning.

## Potential energy

For constant $\omega$ the force depends only on position and is radial from the axis, so it is conservative. The work done as the body moves from the axis to distance $R$ is $\int_0^R m\omega^2R'\,\dd R' = \tfrac12m\omega^2R^2$, and the potential energy, zero on the axis, is minus this:

$$
U_\text{cf} = -\tfrac12 m\omega^2R^2 .
$$

It *decreases* outwards: in the rotating frame, moving away from the axis is like going downhill. The top of the hill is the axis itself.

## Worked example: the surface of a spinning liquid

A bucket of radius $a = 0.10\unit{m}$ holds water and turns about its vertical axis at two turns per second, $\omega = 4\pi = 12.6\unit{rad/s}$. After a while the water turns with the bucket. What shape does its surface take?

In the rotating frame the water is at rest. A liquid at rest cannot resist a force along its free surface, so the surface must be perpendicular everywhere to the total of gravity and centrifugal force; in other words, it is a surface of constant potential energy. For a small mass $m$ at height $z$,

$$
mgz - \tfrac12m\omega^2R^2 = \text{const} \qquad\Rightarrow\qquad z(R) = z_0 + \frac{\omega^2R^2}{2g} ,
$$

a paraboloid, where $z_0$ is the height of the surface at the centre. The rim stands above the centre by

$$
\frac{\omega^2a^2}{2g} = \frac{12.57^2\times0.10^2}{2\times9.81} = 0.080\unit{m} .
$$

The volume under a paraboloid is half that of the cylinder around it, so the water sinks by $4.0\unit{cm}$ at the centre and rises by $4.0\unit{cm}$ at the wall. The left side of the figure is drawn with these numbers. The density does not appear: mercury would take the same shape. Slowly turning dishes of mercury have been used as telescope mirrors, because a paraboloid is just the shape that brings parallel light to a focus.

![Left: water in a bucket of radius 0.10 m turning at 2 turns per second. At every point the surface is perpendicular to effective gravity, the sum of weight and centrifugal force. Right: on the Earth at latitude $\lambda$ the centrifugal acceleration $\omega^2R$ points away from the axis, not from the centre, so it both weakens gravity and tilts the plumb line towards the equator (greatly exaggerated).](../../../figures/mechanics/kinematics/centrifugal-bucket-and-earth.svg)

## Effective gravity on the Earth

A scale and a plumb line cannot separate the Earth's attraction $m\vec g_0$ from the centrifugal force. They measure the sum, the **effective gravity**

$$
\vec g_\text{eff} = \vec g_0 + \omega^2\vec R .
$$

Treat the Earth as a sphere of radius $R_\oplus = 6.378\times10^6\unit{m}$ with $\omega = 7.292\times10^{-5}\unit{rad/s}$. At latitude $\lambda$ the distance from the axis is $R = R_\oplus\cos\lambda$. The right side of the figure shows the geometry. Along the local vertical the centrifugal acceleration has the component $\omega^2R_\oplus\cos^2\lambda$, upwards; along the ground it has $\omega^2R_\oplus\cos\lambda\sin\lambda$, towards the equator. The plumb line is therefore tilted from the direction of the centre by an angle $\delta$ with

$$
\tan\delta = \frac{\omega^2R_\oplus\sin\lambda\cos\lambda}{g_0 - \omega^2R_\oplus\cos^2\lambda} .
$$

- **At the equator** gravity is reduced by $\omega^2R_\oplus = 0.034\unit{m/s^2}$, or $0.35\,\%$, with no tilt.
- **At $45^\circ$** the tilt is $\delta = 0.10^\circ$, close to its largest value.
- **At the poles** both effects vanish.

The real Earth has yielded to this force and bulges at the equator, so that its mean surface is again perpendicular to $\vec g_\text{eff}$, just like the water in the bucket. The bulge matters. Measured gravity is $0.052\unit{m/s^2}$ weaker at the equator than at the poles, and rotation accounts directly for only $0.034$ of it. The rest comes from the shape. [Gravimetry](../../geophysics/solid-earth/gravimetry.md) corrects for both.

How fast would the Earth have to turn for bodies at the equator to weigh nothing? Setting $\omega^2R_\oplus = 9.81\unit{m/s^2}$ gives a day of $84\unit{min}$. This is also the period of a satellite skimming the surface: a weightless body on the ground would be in orbit.

## Centrifugal and centripetal

These two words describe the same situation from two frames. A car takes a left-hand bend and the passenger is pressed against the right-hand door.

- **From the road**, the passenger moves on a circle and needs a net force towards its centre. The door supplies this *centripetal* force. No outward force acts on the passenger.
- **From the car**, the passenger is at rest. The inward push of the door is balanced by the outward centrifugal force.

Both give the same push, $mv^2/R$. For a $70\unit{kg}$ person at $15\unit{m/s}$ on a bend of radius $50\unit{m}$ it is $315\unit{N}$, shared by the door, the seat and the belt.

## Common mistakes

- **Taking it as the reaction to the centripetal force.** The third-law partner of the door's push on the passenger is the passenger's push on the door. The centrifugal force acts on the passenger and has no partner.
- **Including both forces in one frame.** If you write $mv^2/R$ as mass times acceleration, you are in the inertial frame, and there is no centrifugal force there.
- **Measuring from the centre of the Earth.** The distance that counts is the one from the axis.
- **"A released stone flies off radially."** Seen from the ground it leaves along the tangent. Only in the rotating frame does it set off outwards, and it then curves.
- **Confusing it with the centrifugal barrier.** The term $L^2/2\mu r^2$ in the [effective potential](../gravitation-and-central-forces/effective-potential.md) keeps the angular momentum fixed, while $-\tfrac12m\omega^2R^2$ keeps $\omega$ fixed. They have different shapes and belong to different problems.

## Connections

The expression comes from [rotating reference frames](rotating-reference-frames.md) and takes its place among the [fictitious forces](fictitious-forces.md). In the inertial frame the same problems are treated in [dynamics of circular motion](../newtonian-dynamics/dynamics-of-circular-motion.md). Added to the gravity of two bodies, the potential $U_\text{cf}$ gives the [Lagrange points](../gravitation-and-central-forces/lagrange-points.md).
