---
id: mechanics/kinematics/curvilinear-motion
title: Curvilinear motion
summary: Motion along a curved path, with acceleration split into a tangential part that changes the speed and a normal part v^2/rho that turns the velocity.
prerequisites: [mechanics/kinematics/acceleration]
tags: [kinematics, acceleration, curvature]
references:
  - title: "Acceleration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acceleration"
    license: "CC-BY-SA-4.0"
    note: "Tangential and centripetal acceleration: roles of the two components, and the radius of curvature from the osculating circle."
aliases: [moto curvilineo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Drive round a bend with the speedometer needle fixed and you still feel pushed against the door. The speed is constant, but the velocity is not, because its direction is changing, and any change of velocity is an acceleration. **Curvilinear motion** is motion along a curved path, in a plane or in space. The picture to keep in mind is an arrow, the velocity, that rides along with the particle and always points along the path. As the particle moves, the arrow can stretch or shrink, and it can swing round. On a straight line only the first can happen; on a curve both can, and the acceleration has to account for both. This page shows how to read the acceleration vector on a curved path and states its split into two parts.

## Describing the motion

The position of the particle is a vector $\vec r(t)$, in metres, which in Cartesian axes means one function of time for each coordinate:

$$
\vec r(t) = x(t)\,\uI + y(t)\,\uJ + z(t)\,\uK .
$$

The **trajectory** is the set of points visited. It says where the particle goes but not when: the same bend can be taken slowly or fast. The [velocity](velocity.md) and the [acceleration](acceleration.md) follow by differentiating each coordinate, since the Cartesian unit vectors do not change:

$$
\vec v = \dot x\,\uI + \dot y\,\uJ + \dot z\,\uK, \qquad \vec a = \ddot x\,\uI + \ddot y\,\uJ + \ddot z\,\uK ,
$$

in $\mathrm{m/s}$ and $\mathrm{m/s^2}$. The velocity is always tangent to the trajectory, because the displacement between two nearby instants lies along a chord that turns into the tangent as the interval shrinks. The acceleration has no such constraint. It points along the change of the velocity, which on a curve is generally not along the path.

## What the angle between v and a tells

Let $v = |\vec v|$ be the speed. Differentiating $v^2 = \vec v\cdot\vec v$ gives $2v\,\dot v = 2\,\vec v\cdot\vec a$, and therefore, wherever $v \neq 0$,

$$
\frac{\dd v}{\dd t} = \frac{\vec v\cdot\vec a}{v} = |\vec a|\cos\beta ,
$$

where $\beta$ is the angle between the two vectors. This gives a quick reading of any drawing of a motion:

- $\beta < 90^\circ$: the particle is speeding up;
- $\beta = 90^\circ$: the speed is momentarily constant and the velocity only turns;
- $\beta > 90^\circ$: the particle is slowing down.

The side on which $\vec a$ lies tells the rest. The path always bends towards the side of the acceleration, so the acceleration of a particle on a curve never points to the outside of the bend.

## The hodograph

Since $\vec a$ is the rate of change of $\vec v$, it helps to draw the velocities by themselves. Move all the velocity arrows to a common origin; the curve traced by their tips is called the **hodograph**. As $\vec v$ is tangent to the curve traced by $\vec r$, so $\vec a = \dd\vec v/\dd t$ is tangent to the hodograph. In the figure a particle goes round an ellipse, and the hodograph shows directly that the velocity stretches between points 1 and 3 while it swings round by a right angle.

![A particle moving anticlockwise on an ellipse. Left: at points 1 and 3 the acceleration (dashed) is perpendicular to the velocity (solid), at 2 it leans forward and the particle speeds up, at 4 it leans backward and the particle slows down. Right: the same velocities drawn from one origin; their tips move along the hodograph, and the acceleration is tangent to it.](../../../figures/mechanics/kinematics/curvilinear-velocity-hodograph.svg)

## Tangential and normal parts

Write the velocity as $\vec v = v\,\vers t$, where $\vers t$ is the unit vector tangent to the path in the direction of motion. The product rule gives one term for each way the arrow can change:

$$
\vec a = \frac{\dd v}{\dd t}\,\vers t + v\,\frac{\dd\vers t}{\dd t} .
$$

A vector of constant length can only rotate, and its derivative is perpendicular to it. For a unit vector that turns by a small angle $\dd\varphi$, the change has size $\dd\varphi$. Near any point the path can be replaced by the arc of a circle, whose radius $\rho$ is the **radius of curvature**, in metres; moving a distance $v\,\dd t$ along that arc turns the tangent by $\dd\varphi = v\,\dd t/\rho$. So $\dd\vers t/\dd t = (v/\rho)\,\vers n$, where $\vers n$ is the unit vector perpendicular to the path, towards the inside of the bend, and

$$
\vec a = a_t\,\vers t + a_n\,\vers n, \qquad a_t = \frac{\dd v}{\dd t}, \quad a_n = \frac{v^2}{\rho}, \quad |\vec a| = \sqrt{a_t^2 + a_n^2} .
$$

The first part changes the speed, the second turns the velocity. How to find $\rho$, and how the two parts vary along a given path, is the subject of [tangential and normal acceleration](tangential-and-normal-acceleration.md).

## Worked example: an elliptical track

Take the motion of the figure, $x = A\cos\omega t$ and $y = B\sin\omega t$, with $A = 30\unit{m}$, $B = 20\unit{m}$ and $\omega = 0.5\unit{rad/s}$. One lap takes $2\pi/\omega = 12.6\unit{s}$. Differentiating twice,

$$
\vec v = -A\omega\sin\omega t\,\uI + B\omega\cos\omega t\,\uJ, \qquad \vec a = -\omega^2\,\vec r ,
$$

so the acceleration always points to the centre of the ellipse. The four marked points are at $\omega t = 0^\circ$, $45^\circ$, $90^\circ$ and $135^\circ$:

| Point | speed ($\mathrm{m/s}$) | acceleration ($\mathrm{m/s^2}$) | $\beta$ | $a_t$ ($\mathrm{m/s^2}$) | $a_n$ ($\mathrm{m/s^2}$) |
|---|---|---|---|---|---|
| 1 | $10.0$ | $7.50$ | $90^\circ$ | $0$ | $7.50$ |
| 2 | $12.7$ | $6.37$ | $67.4^\circ$ | $+2.45$ | $5.88$ |
| 3 | $15.0$ | $5.00$ | $90^\circ$ | $0$ | $5.00$ |
| 4 | $12.7$ | $6.37$ | $112.6^\circ$ | $-2.45$ | $5.88$ |

At point 2, for instance, $\vec v = (-10.61,\ 7.07)\unit{m/s}$ and $\vec a = (-5.30,\ -3.54)\unit{m/s^2}$, so $\vec v\cdot\vec a = 56.25 - 25.00 = 31.25\unit{m^2/s^3}$ and $a_t = 31.25/12.75 = 2.45\unit{m/s^2}$.

**Check.** At point 1 the radius of curvature must be $\rho = v^2/a_n = 100/7.50 = 13.3\unit{m}$. Geometry gives $B^2/A = 400/30 = 13.3\unit{m}$ for an ellipse at the end of its major axis: the two agree.

## Special cases and limits

- **Straight line.** As $\rho \to \infty$, $a_n \to 0$ and only $\dd v/\dd t$ is left, which is [rectilinear motion](rectilinear-motion.md).
- **Circle at constant speed.** $\rho$ is the radius $R$ and $a_t = 0$, so $|\vec a| = v^2/R$: [uniform circular motion](uniform-circular-motion.md).
- **Constant acceleration.** If $\vec a$ is constant and not parallel to $\vec v$, the path is a parabola, as in [projectile motion](projectile-motion.md). A constant acceleration vector does not mean a constant rate of change of the speed.
- **Dimensions.** $[v^2/\rho] = [L]^2[T]^{-2}/[L] = [L][T]^{-2}$, an acceleration.

The split needs a tangent, so it is not defined at an instant when the particle is at rest, nor at a sharp corner. A real particle cannot take a corner at nonzero speed, since its velocity would have to jump and the acceleration would be infinite.

## Common mistakes

- **"Constant speed means no acceleration."** It means no *tangential* acceleration. A car on a bend of radius $50\unit{m}$ at a steady $20\unit{m/s}$ has $a_n = 8\unit{m/s^2}$, most of $g$.
- **Confusing $|\dd\vec v/\dd t|$ with $\dd v/\dd t$.** The first is the full acceleration, the second only its tangential part. If the same car also speeds up at $2\unit{m/s^2}$, they are $8.25$ and $2\unit{m/s^2}$.
- **Thinking that the acceleration points along the motion.** It does so only on a straight path, or for an instant where the path has no curvature.
- **Expecting an acceleration at every point of a curve.** At an inflection point, where the path changes the side it bends to, a particle of constant speed has zero acceleration for an instant.

## Connections

The page builds on [acceleration](acceleration.md) as a vector and on the derivative of [vector functions](../../geometry/vector-algebra/vector-functions-of-a-scalar.md). The components along and across the path are developed in [tangential and normal acceleration](tangential-and-normal-acceleration.md). When the motion goes round a fixed centre, components along and across the radius are often a better choice: see [kinematics in polar coordinates](kinematics-in-polar-coordinates.md).
