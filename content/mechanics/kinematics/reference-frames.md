---
id: mechanics/kinematics/reference-frames
title: Reference frames
summary: A frame of reference is an origin, a set of axes and a clock; positions and velocities are only meaningful relative to one, and inertial frames are those in which free particles move uniformly.
prerequisites: []
tags: [kinematics, frames, galilean-relativity]
aliases: [sistemi di riferimento]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Saying that a body is "at rest" or "moving at $20\unit{m/s}$" has no meaning until we say with respect to what. A **reference frame** is that "what": a rigid set of axes with an origin, together with a clock, relative to which the [position](position-and-displacement.md) $\vec r(t)$ of a particle is measured.

## Frames and coordinates

A frame $S$ fixes an origin $O$ and three perpendicular axes $x,y,z$. The coordinate system (Cartesian, polar, spherical) is a separate choice of labels inside the frame: changing from Cartesian to polar coordinates does not change the frame, whereas moving the origin to a point that travels relative to the first one does. Two observers in different frames generally assign different positions, velocities and accelerations to the same particle, though they describe the same physical event.

## Inertial frames

A frame is **inertial** if a particle on which no net force acts moves in it with constant velocity (this is Newton's first law, see [Newton's laws](../newtonian-dynamics/newtons-laws.md), read as the definition of the class of frames in which the laws take their simple form). A frame in uniform rectilinear motion relative to an inertial frame is also inertial; a frame that accelerates or rotates relative to it is not (see [non-inertial frames](non-inertial-frames.md)). A laboratory on Earth is inertial only approximately, because the Earth rotates and orbits the Sun; the error is usually far smaller than the quantities being measured.

## The Galilean transformation

Let $S'$ move with constant velocity $\vec u$ relative to $S$, with axes parallel to those of $S$, and let the origins coincide at $t=0$. In classical mechanics time is the same in both frames, so

$$
\vec r' = \vec r - \vec u\,t, \qquad t' = t
$$

where $\vec r$ and $\vec r'$ are the positions of the same particle in $S$ and $S'$. Differentiating once gives $\vec v' = \vec v - \vec u$, and again $\vec a' = \vec a$: **accelerations are the same in all frames related by a Galilean transformation**. Because forces in Newtonian mechanics depend only on relative positions and relative velocities, the equation $\vec F = m\vec a$ has the same form in every inertial frame. This is the Galilean principle of relativity: no mechanical experiment can tell uniform motion from rest.

**Example.** A train moves at $u = 20\unit{m/s}$ along $x$ relative to the ground ($S$). A passenger walks forward at $v' = 1.5\unit{m/s}$ relative to the train ($S'$). Then $v = v' + u = 21.5\unit{m/s}$ relative to the ground. After $t = 10\unit{s}$ the passenger has moved $15\unit{m}$ in the train and $215\unit{m}$ on the ground; consistently $x' = x - ut = 215 - 200 = 15\unit{m}$. The acceleration is zero in both frames.

The figure draws this example to scale at $t = 0$, when the origins $O$ and $O'$ coincide, and at $t = 10\unit{s}$. The origin $O'$, fixed to the carriage, has moved $ut = 200\unit{m}$ along the ground; the passenger is $x' = 15\unit{m}$ ahead of it, and the two lengths add up to the ground coordinate $x = 215\unit{m}$.

![Galilean transformation for a passenger walking in a train: at $t = 10\unit{s}$ the ground coordinate $x = 215\unit{m}$ is the sum of $ut = 200\unit{m}$ and $x' = 15\unit{m}$.](../../../figures/mechanics/kinematics/galilean-train.svg)

**Limiting case.** For $u \to 0$ the frames coincide and the transformation reduces to the identity. The Galilean law $v = v'+u$ fails when speeds approach the speed of light, where special relativity replaces it.
