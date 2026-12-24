---
id: mechanics/kinematics/rotating-reference-frames
title: "Rotating reference frames"
summary: "Time derivatives of vectors in a rotating frame and the general law of transformation of acceleration."
prerequisites: [mechanics/kinematics/non-inertial-frames]
tags: [kinematics, reference-frames, rotation]
aliases: [sistemi di riferimento rotanti]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
We live on a rotating platform. Maps, buildings and weather stations all turn with the Earth, and measurements are made relative to them. To use Newton's laws there, we must translate between what is measured on the platform and what an inertial observer sees. The difficulty is that the two observers do not even agree on whether a vector is changing: an arrow painted on a merry-go-round is constant for the riders and turns for the people on the ground. The picture to keep is that every change seen from the ground is the change seen on the platform **plus** the change due to being carried round. This one rule, used once, transforms velocities; used twice, it transforms accelerations.

## The rate of change of a vector

Let the frame $S'$ rotate with [angular velocity](angular-velocity-vector.md) $\vec\omega$, in $\mathrm{rad/s}$, relative to the inertial frame $S$, with a common origin on the axis. Any vector $\vec A$ can be written with the unit vectors of $S'$:

$$
\vec A = A_x'\,\uI' + A_y'\,\uJ' + A_z'\,\uK' .
$$

An observer in $S'$ sees the unit vectors as fixed, and measures only the change of the components. Call this rate

$$
\left(\frac{\dd\vec A}{\dd t}\right)_\text{rot} = \dot A_x'\,\uI' + \dot A_y'\,\uJ' + \dot A_z'\,\uK' .
$$

In $S$ the unit vectors change too. Each is fixed in the rotating frame, so $\dd\uI'/\dd t = \vec\omega\times\uI'$, and likewise for the others. The product rule adds the terms

$$
A_x'\,\vec\omega\times\uI' + A_y'\,\vec\omega\times\uJ' + A_z'\,\vec\omega\times\uK' = \vec\omega\times\vec A ,
$$

and therefore, for any vector,

$$
\left(\frac{\dd\vec A}{\dd t}\right)_\text{in} = \left(\frac{\dd\vec A}{\dd t}\right)_\text{rot} + \vec\omega\times\vec A .
$$

Part (a) of the figure shows the two steps. Two checks: with $\vec A = \vec\omega$ the extra term vanishes, so both observers agree on $\dot{\vec\omega}$. And the length of a vector changes at the same rate for both, as it must for a scalar, because $\vec A\cdot(\vec\omega\times\vec A) = 0$.

![(a) In a time $\Delta t$ a vector is carried round with the frame and also changes in the frame; the ground sees the sum. (b) A person walks outwards at constant speed on a turning platform. (c) The walking velocity turns, and the velocity of the floor underfoot grows. Each change is $\omega v_\text{rot}\Delta t$ sideways, which gives the 2 in $2\vec\omega\times\vec v_\text{rot}$. The turning of $\vec\omega\times\vec r$ itself is a separate, centripetal change.](../../../figures/mechanics/kinematics/rotating-frame-derivative.svg)

## Velocity

Apply the rule to the position $\vec r$, in metres, which is the same arrow in both frames because the origin is shared. With $\vec v_\text{in}$ and $\vec v_\text{rot}$ the velocities measured in the two frames, in $\mathrm{m/s}$,

$$
\vec v_\text{in} = \vec v_\text{rot} + \vec\omega\times\vec r .
$$

The last term is the velocity of the point of the platform where the particle is at that moment. For someone standing still on the platform it is the whole velocity.

## Acceleration

The inertial acceleration is the inertial rate of change of $\vec v_\text{in}$, so the rule is used again, now on $\vec v_\text{in}$:

$$
\vec a_\text{in} = \left(\frac{\dd\vec v_\text{in}}{\dd t}\right)_\text{rot} + \vec\omega\times\vec v_\text{in} .
$$

Insert $\vec v_\text{in} = \vec v_\text{rot} + \vec\omega\times\vec r$ in both places. In the rotating frame, $\vec v_\text{rot}$ changes at the rate $\vec a_\text{rot}$ and $\vec r$ at the rate $\vec v_\text{rot}$, so

$$
\left(\frac{\dd\vec v_\text{in}}{\dd t}\right)_\text{rot} = \vec a_\text{rot} + \dot{\vec\omega}\times\vec r + \vec\omega\times\vec v_\text{rot}, \qquad
\vec\omega\times\vec v_\text{in} = \vec\omega\times\vec v_\text{rot} + \vec\omega\times(\vec\omega\times\vec r) .
$$

Adding,

$$
\vec a_\text{in} = \vec a_\text{rot} + 2\,\vec\omega\times\vec v_\text{rot} + \vec\omega\times(\vec\omega\times\vec r) + \dot{\vec\omega}\times\vec r .
$$

- **Centripetal term.** By the [vector triple product](../../geometry/vector-algebra/triple-products.md), $\vec\omega\times(\vec\omega\times\vec r) = -\omega^2\vec R$, where $\vec R$ is the vector to the particle from the axis, perpendicular to it. This is the acceleration of a point fixed on a steadily turning platform.
- **Coriolis term**, $2\,\vec\omega\times\vec v_\text{rot}$. It exists only for a particle that moves relative to the platform, and vanishes if the motion is parallel to the axis.
- **Euler term**, $\dot{\vec\omega}\times\vec r$. It is present while the platform is being spun up or slowed down, or its axis is turning.

If the origin of $S'$ also accelerates, its acceleration is added, as in the general formula for [non-inertial frames](non-inertial-frames.md).

## Where the factor 2 comes from

The term $\vec\omega\times\vec v_\text{rot}$ appears twice for two different physical reasons. Follow a person who walks outwards at constant $v_\text{rot}$, as in parts (b) and (c) of the figure. In a time $\Delta t$ the platform turns by $\omega\Delta t$.

1. The walking velocity turns with the platform, which changes it sideways by $v_\text{rot}\,\omega\Delta t$.
2. The person reaches a radius larger by $v_\text{rot}\Delta t$, where the floor moves faster by $\omega\,v_\text{rot}\Delta t$, also sideways.

Together they give a sideways acceleration $2\omega v_\text{rot}$. Leaving out one of the two is a classic error.

## Worked example: walking round the rim

A platform turns anticlockwise at $\omega = 0.50\unit{rad/s}$. A child walks along a painted circle of radius $R = 3.0\unit{m}$, in the sense of the rotation, at $v_\text{rot} = 1.0\unit{m/s}$ relative to the floor. On the platform the child moves on a circle, with $a_\text{rot} = 1.0^2/3.0 = 0.333\unit{m/s^2}$ towards the centre. The other terms also point to the centre: $\omega^2R = 0.750\unit{m/s^2}$ and $2\omega v_\text{rot} = 1.000\unit{m/s^2}$. The sum is $2.083\unit{m/s^2}$.

From the ground the motion is again a circle, at speed $1.0 + 0.50\times3.0 = 2.5\unit{m/s}$, so the acceleration must be $2.5^2/3.0 = 2.083\unit{m/s^2}$. The agreement is an identity: for any speed along the circle,

$$
\frac{(v_\text{rot} + \omega R)^2}{R} = \frac{v_\text{rot}^2}{R} + 2\omega v_\text{rot} + \omega^2R .
$$

If the child walks the other way at $1.5\unit{m/s}$, then $v_\text{rot} = -1.5\unit{m/s}$ and the terms are $0.75 - 1.50 + 0.75 = 0$. The child is treading on the spot, at rest over the ground, yet moves in a circle for the riders.

## Worked example: an aircraft over the equator

An aircraft flies level at $250\unit{m/s}$ relative to the ground, along the equator, where $R = 6.378\times10^6\unit{m}$ and $\omega = 7.292\times10^{-5}\unit{rad/s}$. The acceleration towards the Earth's centre has the same three parts, here in $10^{-3}\unit{m/s^2}$:

| Direction | $v_\text{rot}^2/R$ | $2\omega v_\text{rot}$ | $\omega^2R$ | Total |
|---|---|---|---|---|
| east | $9.80$ | $+36.46$ | $33.91$ | $80.2$ |
| west | $9.80$ | $-36.46$ | $33.91$ | $7.3$ |

The larger the inward acceleration, the smaller the lift that has to hold the aircraft up. Between the two directions the difference is $0.073\unit{m/s^2}$, or $0.7\,\%$ of $g$. Gravity surveys made from ships and aircraft must correct for this *Eötvös effect*.

## Checks and common mistakes

**A body at rest in the inertial frame.** Then $\vec v_\text{rot} = -\vec\omega\times\vec r$ and $\vec a_\text{in} = 0$. For constant $\vec\omega$ the formula gives

$$
\vec a_\text{rot} = -2\,\vec\omega\times(-\vec\omega\times\vec r) - \vec\omega\times(\vec\omega\times\vec r) = \vec\omega\times(\vec\omega\times\vec r) = -\omega^2\vec R ,
$$

exactly the centripetal acceleration of the backward circle that the riders see. **Dimensions.** $[\omega v] = [T]^{-1}[L][T]^{-1}$ and $[\omega^2r] = [T]^{-2}[L]$, both accelerations.

- **Mixing the velocities.** The Coriolis term contains $\vec v_\text{rot}$, not $\vec v_\text{in}$.
- **Forgetting that $\vec v_\text{rot}$ also turns.** Constant velocity on the platform does not mean zero acceleration.
- **Measuring $R$ from the origin.** It is the distance from the axis; on the Earth at latitude $\lambda$ it is $R_\oplus\cos\lambda$.
- **Confusing accelerations with forces.** The terms here belong to the acceleration seen from the inertial frame. The fictitious forces carry the opposite sign.

## Connections

This page applies the rule $\dd\vec A/\dd t = \vec\omega\times\vec A$ of the [angular velocity vector](angular-velocity-vector.md). Moved to the force side of Newton's second law, the terms become the [centrifugal](centrifugal-force.md) and [Coriolis](coriolis-force.md) forces. The same derivative rule, applied to angular momentum in axes fixed to a body, gives [Euler's equations](../rigid-body/eulers-equations.md).
