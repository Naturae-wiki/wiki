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
To say how a globe turns, one number is not enough. You also have to say about which line it turns, and which way round. The **angular velocity vector** $\vec\omega$ packs all three facts into one arrow: it lies along the axis of rotation, its length says how fast the body turns, and its direction along the axis says in which sense. The picture to keep is a corkscrew or an ordinary screw: turn it in the sense of the rotation, and it advances along $\vec\omega$. The payoff is that the velocity of any point of the body follows from a single cross product, and that rotations about different axes can be combined by adding arrows.

## Definition and the right-hand rule

Consider a body that rotates about an axis, and let $\theta$ be the angle turned, in radians. The vector $\vec\omega$ is defined as follows:

- its magnitude is the rate of rotation $|\dd\theta/\dd t|$, in $\mathrm{rad/s}$;
- its direction is along the axis, with the sense given by the **right-hand rule**: curl the fingers of the right hand in the sense of rotation, and the thumb points along $\vec\omega$.

Why along the axis? Points at different places on the body have different velocities, and each velocity keeps changing direction as the body turns. The axis is the one direction that the rotation itself leaves alone, so it is the natural one to use. Nothing moves *along* $\vec\omega$; the arrow is a code for a rotation in the plane perpendicular to it.

## The velocity of a point

Put the origin $O$ on the axis and let $\vec r$, in metres, be the position of a point $P$ of the body. As the body turns, $P$ moves on a circle centred on the axis. If $\phi$ is the angle between $\vec r$ and $\vec\omega$, the radius of the circle is $R = r\sin\phi$, the distance of $P$ from the axis. The speed is therefore

$$
v = \omega R = \omega r\sin\phi ,
$$

which is the magnitude of the [cross product](../../geometry/vector-algebra/cross-product.md) of $\vec\omega$ and $\vec r$. The direction agrees as well. The velocity is tangent to the circle, hence perpendicular both to the axis and to $\vec r$, and the right-hand rule for the cross product picks the same sense as the right-hand rule for $\vec\omega$. So

$$
\vec v = \vec\omega\times\vec r .
$$

![The angular velocity vector lies along the rotation axis; a point at distance $R$ from the axis moves on a circle with velocity $\vec v = \vec\omega\times\vec r$, of magnitude $\omega R$.](../../../figures/mechanics/kinematics/angular-velocity-vector.svg)

**Check with components.** Take $\vec\omega = \omega\,\uK$ and $\vec r = x\,\uI + y\,\uJ + z\,\uK$. Then $\vec v = \omega(-y\,\uI + x\,\uJ)$. For the point $(R, 0, z)$ this is $\omega R\,\uJ$: anticlockwise seen from above, at speed $\omega R$, whatever the height $z$. The choice of origin on the axis does not matter: moving it by $\vec c$ parallel to $\vec\omega$ changes $\vec v$ by $\vec\omega\times\vec c = 0$.

## Any vector carried by the rotation

The argument did not use the fact that $\vec r$ is a position. It holds for any vector $\vec A$ that is fixed in the rotating body, such as an edge of it or a unit vector painted on it. The part of $\vec A$ along the axis stays constant; the perpendicular part, of length $A\sin\phi$, turns at the rate $\omega$. Hence

$$
\frac{\dd\vec A}{\dd t} = \vec\omega\times\vec A .
$$

The length of $\vec A$ cannot change, and indeed $\dd(\vec A\cdot\vec A)/\dd t = 2\,\vec A\cdot(\vec\omega\times\vec A) = 0$, because the cross product is perpendicular to $\vec A$. This relation is the key to [rotating reference frames](rotating-reference-frames.md).

Differentiating $\vec v = \vec\omega\times\vec r$ gives the acceleration of a point of the body. With $\vec\alpha = \dd\vec\omega/\dd t$, the **angular acceleration vector**,

$$
\vec a = \vec\alpha\times\vec r + \vec\omega\times\vec v = \vec\alpha\times\vec r + \vec\omega\times(\vec\omega\times\vec r) .
$$

By the [vector triple product](../../geometry/vector-algebra/triple-products.md), the last term is $\vec\omega(\vec\omega\cdot\vec r) - \omega^2\vec r = -\omega^2\vec R$, where $\vec R$ is the part of $\vec r$ perpendicular to the axis. It points to the axis and is the centripetal acceleration. For a fixed axis the first term is the tangential one, as in [non-uniform circular motion](non-uniform-circular-motion.md).

## Angular velocities add, finite rotations do not

Let a frame turn with $\vec\omega_2$ about a fixed point $O$, and let a body turn with $\vec\omega_1$ relative to that frame, about an axis that also passes through $O$. A point $P$ of the body has velocity $\vec\omega_1\times\vec r$ relative to the frame, and the frame itself carries it along at $\vec\omega_2\times\vec r$. The total is

$$
\vec v = \vec\omega_1\times\vec r + \vec\omega_2\times\vec r = (\vec\omega_1 + \vec\omega_2)\times\vec r ,
$$

so the body turns with angular velocity $\vec\omega_1 + \vec\omega_2$: **angular velocities add as vectors**.

It is tempting to treat rotation *angles* the same way, as arrows of length $\theta$ along the axis. That fails, because vector addition does not depend on the order and rotations do. The figure shows a book turned by $90^\circ$ about $x$ and then about $y$, and the same two turns in the opposite order.

![A book is turned by $90^\circ$ about the fixed axis $x$ and then about $y$ (top), or first about $y$ and then about $x$ (bottom). The final positions differ: the cover, marked F, faces the viewer in one case and to the right in the other.](../../../figures/mechanics/kinematics/finite-rotations-order.svg)

Why, then, do the *rates* add? A small rotation by $\varepsilon$ about the unit vector $\vers n$ changes $\vec r$ by $\varepsilon\,\vers n\times\vec r$, up to terms of order $\varepsilon^2$. For two small rotations in a row the first-order changes simply add, in either order, and the disagreement is of order $\varepsilon^2$. The numbers show it: the two final positions of the book differ by a rotation of $120^\circ$ for turns of $90^\circ$, of $1.74^\circ$ for turns of $10^\circ$, and of only $0.0175^\circ$ for turns of $1^\circ$. Dividing by the time and letting it go to zero removes the disagreement altogether.

## Worked examples

**The Earth.** The Earth turns once per sidereal day, $T = 86164\unit{s}$, so $\omega = 2\pi/T = 7.292\times10^{-5}\unit{rad/s}$. It turns eastwards, so $\vec\omega$ points from the South Pole to the North Pole. With the origin at the centre and $R_\oplus = 6.378\times10^6\unit{m}$, a point at latitude $\lambda$ makes an angle $90^\circ - \lambda$ with $\vec\omega$, and its speed is $\omega R_\oplus\cos\lambda$: $465\unit{m/s}$ at the equator, $329\unit{m/s}$ at $45^\circ$ and zero at the poles.

**An oblique axis.** A body turns with $\vec\omega = (1, 2, 2)\unit{rad/s}$, so $\omega = \sqrt{1 + 4 + 4} = 3\unit{rad/s}$. The point at $\vec r = (0.3, 0, 0.4)\unit{m}$ has

$$
\vec v = \vec\omega\times\vec r = (2\times0.4 - 0,\; 2\times0.3 - 1\times0.4,\; 0 - 2\times0.3) = (0.8,\, 0.2,\, -0.6)\unit{m/s},
$$

a speed of $1.02\unit{m/s}$. As a check, $\vec v\cdot\vec\omega = 0.8 + 0.4 - 1.2 = 0$ and $\vec v\cdot\vec r = 0.24 - 0.24 = 0$.

**A pivoting fan.** The blades spin at $30\unit{rad/s}$ about a horizontal shaft while the head pivots at $0.5\unit{rad/s}$ about the vertical. The total angular velocity has magnitude $\sqrt{30^2 + 0.5^2} = 30.004\unit{rad/s}$ and is tilted by $0.95^\circ$ from the shaft.

## Common mistakes and limits

- **Writing $\vec r\times\vec\omega$.** The order matters: this gives $-\vec v$.
- **Expecting $\vec\omega$ to point where something moves.** It is perpendicular to the velocities of all the points.
- **Using $v = \omega r$ with the distance from the origin.** The distance that counts is the one from the axis, $R$.
- **Putting the origin off the axis.** Then $\vec v = \vec\omega\times\vec r$ fails, and the velocity of the origin's point of the body must be added, as in [rigid-body kinematics](../rigid-body/rigid-body-kinematics.md).
- **Treating $\vec\omega$ as an ordinary vector under reflection.** In a mirror a rotation about an axis perpendicular to the mirror keeps its sense, so $\vec\omega$ is unchanged where a displacement would be reversed. Such vectors are called *axial*.

**Dimensions.** $[\vec\omega\times\vec r] = [T]^{-1}[L]$, a velocity, since the radian is a pure number.

## Connections

This page gives a direction to the $\omega$ of [uniform circular motion](uniform-circular-motion.md). It is used for the [angular momentum](../angular-momentum/angular-momentum.md) of rotating bodies, for the [gyroscope](../rigid-body/gyroscope.md), and for every formula in a rotating frame. Finite rotations are described instead by matrices, which form the [group SO(3)](../../algebra/lie-groups-and-lie-algebras/so3-group.md).
