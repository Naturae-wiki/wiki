---
id: mechanics/rigid-body/rigid-body-kinematics
title: "Rigid-body kinematics"
summary: "Degrees of freedom of a rigid body and the velocity field v = v_O + omega x r."
prerequisites: [mechanics/kinematics/angular-velocity-vector]
tags: [rigid-body, kinematics, rotation]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Kinematics\" (rigid-body rotation) and \"Relations between angular quantities and motion of a point\"."
aliases: [cinematica del corpo rigido]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A spinning frisbee contains some $10^{25}$ atoms, yet a few numbers are enough to say how all of them move. The reason is that the body does not deform. A **rigid body** is an idealized body in which the distance between any two points never changes, and this one condition ties the velocities of all its points together. The picture to keep in mind is that, at each instant, a rigid body can only do two things: be carried along, and turn. This page makes that statement exact. It deals with the description of the motion only; its causes come later.

## Degrees of freedom

The position of a rigid body is known once three of its points, not on one line, are known. Three points have $9$ coordinates, and the three fixed distances between them are $3$ conditions, so $9 - 3 = 6$ numbers remain free: a rigid body has **6 degrees of freedom**. A fourth point adds $3$ coordinates and $3$ fixed distances to the first three points, so the count does not grow with the size of the body.

Usually the six are taken as the $3$ coordinates of a reference point, often the [center of mass](../newtonian-dynamics/center-of-mass.md), and $3$ angles for the orientation, such as the [Euler angles](euler-angles.md). Constraints reduce the number. A body moving in a plane has $3$ (two coordinates and one angle), a body with one point fixed has $3$ (the angles), and a body turning about a fixed axis has $1$.

## The velocity field

Let $O$ and $P$ be two points of the body, with positions $\vec r_O$, $\vec r_P$ in meters and velocities $\vec v_O$, $\vec v_P$ in $\mathrm{m/s}$. Then at every instant

$$
\vec v_P = \vec v_O + \vec\omega\times(\vec r_P - \vec r_O),
$$

where $\vec\omega$, in $\mathrm{rad/s}$, is the [angular velocity vector](../kinematics/angular-velocity-vector.md) of the body, the same for all its points.

**Proof.** Fix three perpendicular unit vectors $\vers{e}_1, \vers{e}_2, \vers{e}_3$ to the body. Since $\vers{e}_i\cdot\vers{e}_j$ is constant, its derivative vanishes:

$$
\dot{\vers{e}}_i\cdot\vers{e}_j = -\vers{e}_i\cdot\dot{\vers{e}}_j .
$$

Define $\vec\omega = \frac12\sum_i\vers{e}_i\times\dot{\vers{e}}_i$. With the [triple product](../../geometry/vector-algebra/triple-products.md) rule $(\vec a\times\vec b)\times\vec c = \vec b\,(\vec a\cdot\vec c) - \vec a\,(\vec b\cdot\vec c)$,

$$
\vec\omega\times\vers{e}_j = \tfrac12\sum_i\left[\dot{\vers{e}}_i\,(\vers{e}_i\cdot\vers{e}_j) - \vers{e}_i\,(\dot{\vers{e}}_i\cdot\vers{e}_j)\right] = \tfrac12\Big[\dot{\vers{e}}_j + \sum_i\vers{e}_i\,(\vers{e}_i\cdot\dot{\vers{e}}_j)\Big] = \dot{\vers{e}}_j .
$$

In the last step the sum is just $\dot{\vers{e}}_j$ written out in components. The vector $\vec r_P - \vec r_O$ has constant components along the $\vers{e}_j$, because the body is rigid, so its derivative is $\vec\omega\times(\vec r_P - \vec r_O)$. That derivative is $\vec v_P - \vec v_O$. $\blacksquare$

**The choice of $O$ is free.** For another point $O'$ of the body, subtract the formula for $O'$ from the one for $P$: $\vec v_P - \vec v_{O'} = \vec\omega\times(\vec r_P - \vec r_{O'})$, with the same $\vec\omega$. Changing the reference point changes the translation, never the rotation.

**A check of rigidity.** Take the scalar product of $\vec v_P - \vec v_O$ with $\vec r_P - \vec r_O$. The cross product is perpendicular to $\vec r_P - \vec r_O$, so the result is zero: two points of the body have the same velocity component along the line joining them. This is often the fastest way to solve a problem.

## Special motions

- **Translation:** $\vec\omega = 0$, and all points have the same velocity. The path may still be curved, as for a cabin of a Ferris wheel that stays upright.
- **Rotation about a fixed axis:** points on the axis are at rest and the others move on circles around it ([rotation about a fixed axis](fixed-axis-rotation.md)).
- **Plane motion:** all velocities are parallel to one plane, and $\vec\omega$ is perpendicular to it. Rolling wheels, sliding ladders and connecting rods belong here.

In the general case $\vec v_P\cdot\vec\omega$ is the same for all points, since the cross product does not contribute to it. If it is not zero, no point is at rest, and the motion at that instant is that of a screw: a rotation about a line together with a translation along it.

## Instantaneous center of rotation

In plane motion $\vec v_O\perp\vec\omega$. If $\vec\omega\neq0$ there is then a point $C$ in the plane, possibly outside the body, whose velocity as part of the body would be zero. Try

$$
\vec r_C = \vec r_O + \frac{\vec\omega\times\vec v_O}{\omega^2} .
$$

Its velocity is $\vec v_O + \vec\omega\times(\vec\omega\times\vec v_O)/\omega^2 = \vec v_O - \vec v_O = 0$, because $\vec\omega\times(\vec\omega\times\vec v_O) = -\omega^2\vec v_O$ when the two are perpendicular. $C$ is the **instantaneous center of rotation**. Taking it as reference point, $\vec v_P = \vec\omega\times(\vec r_P - \vec r_C)$: every velocity is perpendicular to the line from $C$, and every speed is $\omega$ times the distance from $C$. So $C$ can be found by drawing: it lies where the perpendiculars to two velocities meet. If the two velocities are parallel this may fail, and the ratio of the speeds locates $C$ instead.

For a wheel [rolling](rolling-motion.md) without slipping $C$ is the contact point. The axle, at distance $R$, moves at $v$; the top, at distance $2R$, moves at $2v$.

![Velocity field of a rolling wheel: the sum of the translation of the center and the rotation about it, equivalent to a rotation about the contact point.](../../../figures/mechanics/rigid-body/rolling-velocity-field.svg)

## Worked example: a sliding ladder

A ladder $AB$ of length $3.0\unit{m}$ leans on a wall at $60^\circ$ to the floor. Its foot $A$ slides away from the wall at $0.50\unit{m/s}$. How fast does the top $B$ come down?

The velocity of $A$ is horizontal, so $C$ is vertically above $A$. The velocity of $B$ is vertical, so $C$ is level with $B$. Hence $CA = 3.0\sin60^\circ = 2.60\unit{m}$ and $CB = 3.0\cos60^\circ = 1.50\unit{m}$, and

$$
\omega = \frac{v_A}{CA} = \frac{0.50}{2.60} = 0.192\unit{rad/s}, \qquad v_B = \omega\,CB = 0.289\unit{m/s}.
$$

The figure shows both descriptions of the same motion. On the left each velocity is built from that of $A$ plus a rotation about $A$; on the right the same arrows come from a single rotation about $C$.

![A ladder 3.0 m long sliding down a wall. Left: the velocity of each point (solid) is the velocity of the foot $A$ (dashed) plus a rotation about $A$ (dotted). Right: the same velocities are those of a rotation about the instantaneous center $C$, each perpendicular to the line from $C$ and proportional to its length.](../../../figures/mechanics/rigid-body/ladder-instantaneous-centre.svg)

**Check.** Along the ladder, the component of $\vec v_A$ towards $B$ is $-0.50\cos60^\circ = -0.25\unit{m/s}$, and that of $\vec v_B$ is $-0.289\sin60^\circ = -0.25\unit{m/s}$. They agree, as rigidity demands.

## Accelerations

Differentiate the velocity field, writing $\vec r_{OP} = \vec r_P - \vec r_O$ and using $\dot{\vec r}_{OP} = \vec\omega\times\vec r_{OP}$:

$$
\vec a_P = \vec a_O + \dot{\vec\omega}\times\vec r_{OP} + \vec\omega\times(\vec\omega\times\vec r_{OP}) .
$$

The three terms are the acceleration of the reference point, a term due to the change of $\vec\omega$, and a centripetal term directed towards the axis through $O$. In plane motion the last is $-\omega^2\vec r_{OP}$. All terms have dimensions $[L][T]^{-2}$, since radians are pure numbers.

## Common mistakes and limits

- **Taking $C$ to be at rest for good.** Only its velocity is zero, and only at that instant. The contact point of a wheel rolling at constant speed has acceleration $\omega^2R$ towards the axle. Accelerations must not be computed as if $C$ were a fixed pivot.
- **Speaking of the angular velocity "about a point".** The body has one $\vec\omega$, whichever reference point is used.
- **Using the formula for points that are not in the same rigid body.** Two linked rods have two angular velocities.
- **Forgetting that rigidity is a model.** Real bodies bend and vibrate, and a push travels through them at the speed of sound. The model is good when deformations are small and changes slow compared with that travel time.

## Connections

The page extends the [angular velocity vector](../kinematics/angular-velocity-vector.md) from a body with a fixed point to any rigid motion. [Rotation about a fixed axis](fixed-axis-rotation.md) adds the dynamics in the simplest case, [rolling motion](rolling-motion.md) uses the instantaneous center, and [Euler's equations](eulers-equations.md) treat rotation in three dimensions.
