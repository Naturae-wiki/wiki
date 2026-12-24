---
id: mechanics/kinematics/kinematics-in-polar-coordinates
title: "Kinematics in polar coordinates"
summary: "Radial and transverse components of velocity and acceleration for plane motion."
prerequisites: [mechanics/kinematics/curvilinear-motion, geometry/vector-and-tensor-calculus/curvilinear-coordinates]
tags: [kinematics, coordinates]
references:
  - title: "Polar coordinate system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polar_coordinate_system"
    license: "CC-BY-SA-4.0"
    note: "Vector calculus section: names of the centripetal and Coriolis terms, which arise from differentiating in polar coordinates."
aliases: [cinematica in coordinate polari]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
To follow an aircraft, a radar station does not record how far north and how far east it is. It records a distance and a direction: how far away, and at what bearing. Many motions are naturally seen this way from a centre, such as a planet round the Sun, a bead on a turning rod or a child walking on a merry-go-round. **Polar coordinates** describe them with the distance $r$ from the centre and the angle $\theta$. The price is that the directions "outwards" and "sideways" depend on where the particle is, so they turn as it moves. That turning puts extra terms in the acceleration, and most of this page is about where they come from and what they mean.

## Coordinates and unit vectors

For motion in a plane, let $r \ge 0$ be the distance from the origin, in metres, and $\theta$ the angle from the $x$ axis, in radians, measured anticlockwise, so that $x = r\cos\theta$ and $y = r\sin\theta$. At the position of the particle define

$$
\vers r = \cos\theta\,\uI + \sin\theta\,\uJ, \qquad \vers\theta = -\sin\theta\,\uI + \cos\theta\,\uJ .
$$

The **radial** unit vector $\vers r$ points away from the origin. The **transverse** unit vector $\vers\theta$ is perpendicular to it, in the direction of increasing $\theta$. Both have length $1$, and $\vers r\cdot\vers\theta = 0$. Unlike $\uI$ and $\uJ$, they are different at different points, as the figure shows.

![Polar unit vectors $\vers{r}$ and $\vers{\theta}$ at two points of a trajectory: they rotate with the angle $\theta$, unlike the fixed Cartesian unit vectors.](../../../figures/mechanics/kinematics/polar-unit-vectors.svg)

They depend on $\theta$ but not on $r$, so the chain rule gives their rates of change. With a dot for $\dd/\dd t$,

$$
\dot{\vers r} = \dot\theta\left(-\sin\theta\,\uI + \cos\theta\,\uJ\right) = \dot\theta\,\vers\theta, \qquad \dot{\vers\theta} = \dot\theta\left(-\cos\theta\,\uI - \sin\theta\,\uJ\right) = -\dot\theta\,\vers r .
$$

Each unit vector changes at right angles to itself, at the rate $\dot\theta$ (in $\mathrm{rad/s}$) at which the pair rotates.

## Velocity

The position is simply $\vec r = r\,\vers r$. Differentiating the product,

$$
\vec v = \dot r\,\vers r + r\,\dot{\vers r} = \dot r\,\vers r + r\dot\theta\,\vers\theta .
$$

The radial velocity $v_r = \dot r$ says how fast the distance from the origin changes. The transverse velocity $v_\theta = r\dot\theta$ says how fast the particle goes round; the factor $r$ turns an angular rate into a speed in $\mathrm{m/s}$. Since the unit vectors are perpendicular, $v^2 = \dot r^2 + r^2\dot\theta^2$.

## Acceleration

Differentiate again, one factor at a time. The radial term gives two pieces and the transverse term three:

$$
\vec a = \ddot r\,\vers r + \dot r\,\dot{\vers r} + \dot r\dot\theta\,\vers\theta + r\ddot\theta\,\vers\theta + r\dot\theta\,\dot{\vers\theta} .
$$

Insert $\dot{\vers r} = \dot\theta\,\vers\theta$ and $\dot{\vers\theta} = -\dot\theta\,\vers r$ and collect:

$$
\vec a = \left(\ddot r - r\dot\theta^2\right)\vers r + \left(r\ddot\theta + 2\dot r\dot\theta\right)\vers\theta .
$$

- $\ddot r$ is the rate of change of $\dot r$. It is the whole radial acceleration only when $\dot\theta = 0$.
- $-r\dot\theta^2$ is the **centripetal** term. It points inwards and is present whenever the particle goes round the origin.
- $r\ddot\theta$ comes from a changing angular velocity.
- $2\dot r\dot\theta$ appears when the particle moves in or out while going round. One $\dot r\dot\theta$ comes from the radial velocity being turned, the other from $r\dot\theta$ growing as $r$ grows. The same expression appears, with the opposite sign and a different meaning, in the [Coriolis force](coriolis-force.md) of a rotating frame.

The two transverse terms combine into a single derivative, as the product rule confirms:

$$
a_\theta = \frac1r\,\frac{\dd}{\dd t}\left(r^2\dot\theta\right) = \frac1r\left(2r\dot r\dot\theta + r^2\ddot\theta\right) .
$$

If the acceleration is purely radial, as under a [central force](../gravitation-and-central-forces/central-forces.md), then $a_\theta = 0$ and $r^2\dot\theta$ is constant. This is the angular momentum per unit mass, and twice the area swept by the radius per unit time, which gives [Kepler's second law](../gravitation-and-central-forces/keplers-laws.md).

## Worked example: a straight line seen from a centre

The best test of the formulas is a motion whose acceleration is known in advance. Let a particle move at constant speed $v = 2\unit{m/s}$ in the negative $x$ direction along the line $y = d = 3\unit{m}$. In Cartesian coordinates there is nothing to do: $\vec a = 0$. In polar coordinates everything changes with time.

Projecting $\vec v = -v\,\uI$ on the unit vectors gives $\dot r = -v\cos\theta$ and $r\dot\theta = v\sin\theta$. When the particle is at $x = 4\unit{m}$, $r = 5\unit{m}$, $\cos\theta = 0.8$ and $\sin\theta = 0.6$, so

$$
\dot r = -1.6\unit{m/s}, \qquad r\dot\theta = 1.2\unit{m/s}, \qquad \dot\theta = 0.24\unit{rad/s} .
$$

The speed is $\sqrt{1.6^2 + 1.2^2} = 2\unit{m/s}$, as it should be. For the acceleration, use $\sin\theta = d/r$:

$$
r^2\dot\theta = r\,v\sin\theta = v d = 6\unit{m^2/s} .
$$

This is constant, so $a_\theta = 0$. For the radial part, differentiate $\dot r = -v\cos\theta$: $\ddot r = v\sin\theta\,\dot\theta = r\dot\theta^2$. The two radial terms are equal, both $5\times0.24^2 = 0.288\unit{m/s^2}$, and cancel: $a_r = 0$. The distance from the origin has a nonzero second derivative although the particle does not accelerate.

![A particle moves left along the line $y = 3\unit{m}$ with the same velocity, $2\unit{m/s}$, at every point. Its radial component (dashed) goes from $-1.6$ through $0$ to $+1.6\unit{m/s}$, and its transverse component from $1.2$ through $2.0$ and back to $1.2\unit{m/s}$, because the polar directions turn with the position.](../../../figures/mechanics/kinematics/polar-straight-line.svg)

## Second example: walking on a merry-go-round

A child walks outwards at a steady $\dot r = 1.0\unit{m/s}$ along a painted radius of a platform that turns at a constant $\dot\theta = 0.50\unit{rad/s}$. When the child is at $r = 2.0\unit{m}$, seen from the ground,

$$
a_r = 0 - 2.0\times0.50^2 = -0.50\unit{m/s^2}, \qquad a_\theta = 0 + 2\times1.0\times0.50 = 1.0\unit{m/s^2} .
$$

The transverse part is the larger one, although neither the walking speed nor the rotation rate changes. The floor has to push the child sideways, half of it to turn the walking velocity with the platform and half to bring the feet up to the higher speed of its outer part.

## Checks

- **Dimensions.** Radians are dimensionless, so $r\dot\theta^2$, $r\ddot\theta$ and $\dot r\dot\theta$ all have dimensions $[L][T]^{-2}$.
- **Circle.** With $r$ constant, $\vec a = -r\dot\theta^2\,\vers r + r\ddot\theta\,\vers\theta$, the result for [non-uniform circular motion](non-uniform-circular-motion.md).
- **Line through the origin.** With $\dot\theta = 0$, $\vec a = \ddot r\,\vers r$, as for motion along one axis.

## Common mistakes and limits

- **Writing $\vec a = \ddot r\,\vers r + \ddot\theta\,\vers\theta$.** Differentiating the coordinates is not enough; the unit vectors change too. The second term does not even have the right dimensions.
- **Reading $\ddot r = 0$ as "no radial acceleration".** A body in a circular orbit has $\ddot r = 0$ and still accelerates towards the centre.
- **Confusing radial and transverse with [normal and tangential](tangential-and-normal-acceleration.md).** The first pair is fixed by the origin, the second by the path. They agree on a circle centred on the origin.
- **Using degrees.** The formulas for $\dot{\vers r}$ and $r\dot\theta$ assume radians.
- **At the origin** $\theta$ is undefined and the unit vectors have no meaning. A path through $r = 0$ needs Cartesian coordinates there.

## Connections

The unit vectors are a special case of those of [curvilinear coordinates](../../geometry/vector-and-tensor-calculus/curvilinear-coordinates.md). Adding a fixed axis $z$ gives cylindrical coordinates, whose acceleration has the extra term $\ddot z\,\uK$; the spherical formulas are derived in the same way with three turning unit vectors. The results are used for [central forces](../gravitation-and-central-forces/central-forces.md) and the [orbit equation](../gravitation-and-central-forces/orbit-equation.md).
