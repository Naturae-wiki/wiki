---
id: mechanics/kinematics/angular-velocity-vector
title: "Angular velocity vector"
summary: "Angular velocity as an axial vector, with v = omega x r for rotation about an axis."
prerequisites: [mechanics/kinematics/uniform-circular-motion, geometry/vector-algebra/cross-product]
tags: [kinematics, rotation, vectors]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Relations between angular quantities and motion of a point\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 6.1 \"Angle of Rotation and Angular Velocity\"."
aliases: [velocità angolare, vettore velocità angolare]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For rotation in three dimensions, the angular velocity is described by a **vector** $\vec\omega$ that gives both how fast the body turns and about which axis.

## Definition

For a particle rotating about a fixed axis with angular velocity $\omega = \dd\theta/\dd t$:

- the magnitude of $\vec\omega$ is $|\omega|$;
- its direction is along the axis, given by the **right-hand rule**: curl the fingers of the right hand in the sense of rotation, and the thumb points along $\vec\omega$.

The direction along the axis is the only direction that is the same for every point of the rotating body, which is why it is used.

## Velocity of a rotating point

If the axis passes through the origin, a point at position $\vec r$ has velocity

$$
\vec v = \vec\omega\times\vec r
$$

The [cross product](../../geometry/vector-algebra/cross-product.md) gives the right magnitude, $\omega r\sin\phi = \omega R$, where $\phi$ is the angle between $\vec r$ and the axis and $R = r\sin\phi$ the distance from the axis. It also gives the right direction, tangent to the circle the point describes. Points on the axis do not move.

![The angular velocity vector lies along the rotation axis; a point at distance $R$ from the axis moves on a circle with velocity $\vec v = \vec\omega\times\vec r$, of magnitude $\omega R$.](../../../figures/mechanics/kinematics/angular-velocity-vector.svg)

## Rotating vectors

The same formula applies to any vector $\vec A$ fixed in a body that rotates with angular velocity $\vec\omega$:

$$
\frac{\dd\vec A}{\dd t} = \vec\omega\times\vec A
$$

This is the key relation for [rotating reference frames](rotating-reference-frames.md) and [rigid-body kinematics](../rigid-body/rigid-body-kinematics.md).

## Angular acceleration and centripetal acceleration

The angular acceleration is $\vec\alpha = \dd\vec\omega/\dd t$. For a point of a body rotating about a fixed axis through the origin,

$$
\vec a = \vec\alpha\times\vec r + \vec\omega\times(\vec\omega\times\vec r)
$$

The first term is tangential; the second, by the [vector triple product](../../geometry/vector-algebra/triple-products.md), is $-\omega^2\vec R$, directed to the axis: the centripetal acceleration of [uniform circular motion](uniform-circular-motion.md).

## Finite rotations are not vectors

Angular **velocities** add like vectors: a body rotating with $\vec\omega_1$ relative to a frame that rotates with $\vec\omega_2$ has angular velocity $\vec\omega_1 + \vec\omega_2$. Finite rotation **angles** do not: rotating a book by $90^\circ$ about $x$ and then about $y$ gives a different result from the reverse order, so finite rotations do not commute. Only infinitesimal rotations, and hence their rates, behave as vectors.

**Example.** The Earth rotates once per sidereal day, $T = 86164\unit{s}$, so $\omega = 2\pi/T \approx 7.29\times10^{-5}\unit{rad/s}$, with $\vec\omega$ pointing from the South Pole to the North Pole. A point on the equator moves at $\omega R_\oplus \approx 465\unit{m/s}$.
