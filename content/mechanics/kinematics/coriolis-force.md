---
id: mechanics/kinematics/coriolis-force
title: "Coriolis force"
summary: "The velocity-dependent fictitious force in a rotating frame, with effects on projectiles, winds and rivers."
prerequisites: [mechanics/kinematics/fictitious-forces, mechanics/kinematics/rotating-reference-frames]
tags: [dynamics, reference-frames, rotation]
aliases: [forza di Coriolis]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A body that **moves** relative to a rotating frame is deflected sideways, as if acted on by a force perpendicular to its velocity. This apparent force is the **Coriolis force**.

## Expression

From the acceleration in [rotating reference frames](rotating-reference-frames.md), Newton's second law in the rotating frame acquires the term

$$
\vec F_\text{C} = -2m\,\vec\omega\times\vec v_\text{rot}
$$

where $\vec v_\text{rot}$ is the velocity relative to the rotating frame.

Properties:

- it vanishes for bodies at rest in the rotating frame and for velocities parallel to $\vec\omega$;
- it is perpendicular to the velocity, so it **does no work** and does not change the speed, only the direction;
- for a frame rotating counterclockwise (seen from above, $\vec\omega$ up) it deflects moving bodies **to the right**.

![Seen from a counterclockwise-rotating platform, a puck launched in a straight line in the inertial frame follows a path curving to the right: the Coriolis deflection.](../../../figures/mechanics/kinematics/coriolis-deflection.svg)

## On the Earth

At latitude $\lambda$ take local axes $x$ east, $y$ north, $z$ up. Then $\vec\omega = \omega(0, \cos\lambda, \sin\lambda)$. For horizontal motion the relevant part is the vertical component $\omega\sin\lambda$: the horizontal Coriolis acceleration has magnitude $2\omega v\sin\lambda$ and deflects to the **right in the northern hemisphere** and to the left in the southern one. The quantity $f = 2\omega\sin\lambda$ is the **Coriolis parameter** of meteorology.

**Example.** A body moving horizontally at $v = 10\unit{m/s}$ at latitude $45^\circ$ has Coriolis acceleration $2\cdot7.29\times10^{-5}\cdot10\cdot0.707 \approx 1.0\times10^{-3}\unit{m/s^2}$, about $10^{-4}\,g$. The effect is tiny over short times but dominates large-scale motion of the atmosphere and oceans.

## Effects

- **Winds and cyclones.** Air flowing towards a low-pressure region is deflected and starts to circulate around it: counterclockwise in the northern hemisphere, clockwise in the southern. At large scales winds blow nearly along the isobars (geostrophic balance).
- **Falling bodies.** A body dropped from a height $h$ at the equator lands slightly to the east, by $\frac13\omega g t^3\cos\lambda$ with $t = \sqrt{2h/g}$: about $2\unit{cm}$ for $h = 100\unit{m}$ at the equator.
- **The [Foucault pendulum](foucault-pendulum.md)**, whose plane of oscillation turns slowly.
- **Not** the direction in which a sink drains: there the Coriolis acceleration is far smaller than the effects of the initial motion of the water and the shape of the basin.

## The Coriolis force in the inertial frame

In an inertial frame there is no deflecting force: the body moves in a straight line while the frame rotates beneath it. The Coriolis term is the price of describing that straight motion with rotating axes.
