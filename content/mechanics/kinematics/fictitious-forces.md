---
id: mechanics/kinematics/fictitious-forces
title: Fictitious forces
summary: The inertial, centrifugal and Coriolis terms that must be added to Newton's second law when it is applied in an accelerating or rotating frame, with Earth-based examples.
prerequisites: [mechanics/kinematics/non-inertial-frames, mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, frames, rotation, coriolis]
aliases: [forze apparenti, forze fittizie]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Rearranging the acceleration relation for [non-inertial frames](non-inertial-frames.md) gives Newton's second law as seen by a non-inertial observer, with extra terms that behave like forces. They are called **fictitious** (or inertial) forces: they are not due to any other body, they have no reaction partner, and they disappear in an inertial frame.

## The terms

Let $S'$ rotate with constant angular velocity $\vec\Omega$ and have origin acceleration $\vec A$ relative to an inertial frame. A particle of mass $m$, acted on by the real force $\vec F$, has in $S'$ position $\vec r'$ and velocity $\vec v'$, and obeys

$$
m\vec a' = \vec F \;-\; m\vec A \;-\; 2m\,\vec\Omega\times\vec v' \;-\; m\,\vec\Omega\times(\vec\Omega\times\vec r')
$$

The three added terms are:

- **Translational inertial force** $-m\vec A$, opposite to the acceleration of the frame (the push felt in a braking car).
- **Coriolis force** $-2m\,\vec\Omega\times\vec v'$, perpendicular to the velocity in the frame, so it deflects moving bodies without changing their speed or doing work.
- **Centrifugal force** $-m\,\vec\Omega\times(\vec\Omega\times\vec r') = m\Omega^2\vec r'_\perp$, where $\vec r'_\perp$ is the component of $\vec r'$ perpendicular to the axis: it points away from the axis with magnitude $m\Omega^2 r_\perp$.

## Centrifugal examples

A laboratory centrifuge turns at $3000$ revolutions per minute, so $\Omega = 2\pi\cdot 3000/60 = 314.2\unit{rad/s}$. A sample at $r = 0.10\unit{m}$ from the axis experiences an outward acceleration $\Omega^2 r \approx 9.87\times 10^3\unit{m/s^2}$, about $1006\,g$. In the inertial frame the same physics is the sample moving in a circle with centripetal acceleration provided by the tube wall.

On Earth, $\Omega = 7.292\times 10^{-5}\unit{rad/s}$. At the equator, with $R = 6.378\times 10^6\unit{m}$, the centrifugal acceleration is $\Omega^2 R \approx 0.0339\unit{m/s^2}$, about $0.35\%$ of $g$. This is one reason the measured weight is smaller at the equator than at the poles.

## Coriolis examples

The Coriolis acceleration has magnitude $2\Omega v' \sin\lambda$ for horizontal motion at latitude $\lambda$. For a projectile moving horizontally at $v' = 100\unit{m/s}$ at $\lambda = 45^\circ$,

$$
a_\text{Cor} = 2\cdot 7.292\times10^{-5}\cdot 100\cdot \sin 45^\circ \approx 1.03\times 10^{-2}\unit{m/s^2}
$$

Over $10\unit{s}$ this gives a deflection $\tfrac12 a t^2 \approx 0.5\unit{m}$, to the right in the northern hemisphere. The same effect gives the sense of rotation of large weather systems and the slow turn of a Foucault pendulum's plane. The deflection is negligible for a ball thrown across a room, since $a_\text{Cor} \propto v'$ is tiny for small $v'$.

**Why "fictitious" is still useful.** Using these terms in the rotating frame is often easier than going back to the inertial frame: the effective force is simply added to the real ones, and statics (equilibrium in the rotating frame) becomes possible.
