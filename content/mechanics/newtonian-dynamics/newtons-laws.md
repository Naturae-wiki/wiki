---
id: mechanics/newtonian-dynamics/newtons-laws
title: Newton's laws
summary: "The three laws of motion: free particles move uniformly in inertial frames, the net force equals the rate of change of momentum, and forces between two bodies come in equal and opposite pairs."
prerequisites: [mechanics/kinematics/acceleration, mechanics/kinematics/reference-frames]
tags: [dynamics, force, newton]
aliases: [principi della dinamica, leggi di Newton, F = ma, laws of motion, secondo principio della dinamica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Kinematics describes motion; dynamics explains it. Newton's three laws, published in 1687, state how the motion of a body is determined by the forces acting on it. They are valid in [inertial frames](../kinematics/reference-frames.md) and for speeds much smaller than the speed of light.

## First law: inertia

A particle on which no net force acts moves with constant [velocity](../kinematics/velocity.md): it stays at rest or in uniform straight-line motion. This defines the inertial frames: those in which the law holds. Forces are what change the state of motion; no force is needed to keep a velocity constant.

## Second law

The **momentum** of a particle of mass $m$ and velocity $\vec v$ is $\vec p = m\vec v$. The net force $\vec F$ on the particle, the vector sum of all forces acting on it, is the rate of change of momentum:

$$
\vec F = \frac{\dd \vec p}{\dd t}
$$

For constant mass this becomes

$$
\vec F = m\vec a
$$

where $\vec a$ is the acceleration. The SI unit of force is the newton, $1\unit{N} = 1\unit{kg\,m/s^2}$; the dimensions are $[M][L][T]^{-2}$. The law has three consequences. Forces add as vectors, so each Cartesian component can be treated separately: $F_x = m a_x$, and so on. The acceleration has the direction of the net force. And mass is the proportionality constant: for the same force, a larger $m$ gives a smaller acceleration. In the limit $m \to \infty$ the body cannot be accelerated.

**Example.** A car of mass $1200\unit{kg}$ is pushed along a level road by a net force of $3000\unit{N}$. Then $a = 3000/1200 = 2.5\unit{m/s^2}$. Starting from rest, after $4\unit{s}$ the speed is $10\unit{m/s}$ and the car has travelled $\tfrac12\cdot 2.5\cdot 16 = 20\unit{m}$.

Since $\vec a = \dd^2\vec r/\dd t^2$, the second law is a differential equation for $\vec r(t)$: given the forces and the initial position and velocity, the motion is determined for all times.

## Third law: action and reaction

If body $A$ exerts a force $\vec F_{AB}$ on body $B$, then $B$ exerts on $A$ a force $\vec F_{BA}$ with

$$
\vec F_{BA} = -\vec F_{AB}
$$

The two forces have equal magnitude and opposite direction, act on different bodies, and are of the same nature (both gravitational, both contact, and so on). Because they act on different bodies they never cancel in the equation of motion of a single body.

**Example.** Two skaters, $60\unit{kg}$ and $90\unit{kg}$, push off each other on frictionless ice with a force of $90\unit{N}$ lasting $0.5\unit{s}$. The accelerations are $90/60 = 1.5\unit{m/s^2}$ and $90/90 = 1.0\unit{m/s^2}$ in opposite directions, so the final speeds are $0.75\unit{m/s}$ and $0.50\unit{m/s}$. Check: $60\cdot 0.75 = 45\unit{kg\,m/s}$ equals $90\cdot 0.50 = 45\unit{kg\,m/s}$: the total momentum is still zero, as the third law requires.

## Scope

The laws are not independent definitions: the first singles out the frames in which the second applies, and the third gives the link between the forces on different bodies, from which the conservation of momentum follows. In non-inertial frames the second law needs the extra terms of [fictitious forces](../kinematics/fictitious-forces.md).
