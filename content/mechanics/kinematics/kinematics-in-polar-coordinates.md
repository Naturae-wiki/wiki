---
id: mechanics/kinematics/kinematics-in-polar-coordinates
title: "Kinematics in polar coordinates"
summary: "Radial and transverse components of velocity and acceleration for plane motion."
prerequisites: [mechanics/kinematics/curvilinear-motion, geometry/vector-and-tensor-calculus/curvilinear-coordinates]
tags: [kinematics, coordinates]
aliases: [cinematica in coordinate polari]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For plane motion around a centre, such as orbits or circular motion, polar coordinates $(r, \theta)$ are often simpler than Cartesian ones. Velocity and acceleration then split into a **radial** part along $\vers{r}$ and a **transverse** part along $\vers{\theta}$.

## Unit vectors

At the position of the particle define

$$
\vers{r} = \cos\theta\,\uI + \sin\theta\,\uJ, \qquad \vers{\theta} = -\sin\theta\,\uI + \cos\theta\,\uJ
$$

$\vers{r}$ points away from the origin and $\vers{\theta}$ in the direction of increasing $\theta$. Unlike $\uI$ and $\uJ$, they turn as the particle moves. Differentiating with respect to time:

$$
\dot{\vers{r}} = \dot\theta\,\vers{\theta}, \qquad \dot{\vers{\theta}} = -\dot\theta\,\vers{r}
$$

![Polar unit vectors $\vers{r}$ and $\vers{\theta}$ at two points of a trajectory: they rotate with the angle $\theta$, unlike the fixed Cartesian unit vectors.](../../../figures/mechanics/kinematics/polar-unit-vectors.svg)

## Velocity

From $\vec r = r\,\vers{r}$,

$$
\vec v = \dot r\,\vers{r} + r\dot\theta\,\vers{\theta}
$$

The radial velocity $\dot r$ measures how fast the distance from the origin changes; the transverse velocity $r\dot\theta$ measures how fast the particle goes around.

## Acceleration

Differentiating once more and using the derivatives of the unit vectors:

$$
\vec a = \left(\ddot r - r\dot\theta^2\right)\vers{r} + \left(r\ddot\theta + 2\dot r\dot\theta\right)\vers{\theta}
$$

The terms have names:

- $\ddot r$: radial acceleration in the usual sense;
- $-r\dot\theta^2$: **centripetal** term, present whenever the particle goes around the origin;
- $r\ddot\theta$: tangential term from angular acceleration;
- $2\dot r\dot\theta$: a term from moving radially while rotating, related to the [Coriolis](coriolis-force.md) term in rotating frames.

The transverse component can also be written

$$
a_\theta = \frac{1}{r}\frac{\dd}{\dd t}\left(r^2\dot\theta\right)
$$

so if the force is purely radial ([central force](../gravitation-and-central-forces/central-forces.md)), $r^2\dot\theta$ is constant. This is the conservation of angular momentum per unit mass, and the reason for [Kepler's second law](../gravitation-and-central-forces/keplers-laws.md).

## Checks

- Circle of fixed radius, $\dot r = 0$: $\vec a = -r\dot\theta^2\,\vers{r} + r\ddot\theta\,\vers{\theta}$, the results of [circular motion](non-uniform-circular-motion.md).
- Straight line through the origin, $\dot\theta = 0$: $\vec a = \ddot r\,\vers{r}$.
- Uniform motion along $y = d$: $r = d/\sin\theta$ and $r^2\dot\theta = v d$ is constant, so $a_\theta = 0$; one can check that $a_r = 0$ too, as it must for zero acceleration.

## Cylindrical and spherical coordinates

Adding a $z$ coordinate gives cylindrical coordinates, with $\vec a$ gaining the term $\ddot z\,\uK$. The analogous formulas in spherical coordinates are derived the same way from the [curvilinear coordinate](../../geometry/vector-and-tensor-calculus/curvilinear-coordinates.md) unit vectors.
