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
A **rigid body** is an idealized body whose points keep fixed distances from each other. Its motion is described by far fewer numbers than the positions of all its particles.

## Degrees of freedom

The position of a rigid body is fixed by the positions of three of its points not on a line: $9$ coordinates minus $3$ fixed distances, i.e. **6 degrees of freedom**. Usually they are taken as the 3 coordinates of a reference point (often the [center of mass](../newtonian-dynamics/center-of-mass.md)) and 3 angles giving the orientation, such as the [Euler angles](euler-angles.md). A body rotating about a fixed axis has 1 degree of freedom, the rotation angle.

## The velocity field

At every instant, the velocities of all points of a rigid body are given by

$$
\vec v_P = \vec v_O + \vec\omega\times(\vec r_P - \vec r_O)
$$

where $O$ is any point of the body and $\vec\omega$ the [angular velocity vector](../kinematics/angular-velocity-vector.md), the same for all points and independent of the choice of $O$.

**Why.** The distance between $P$ and $O$ is fixed, so the vector $\vec r_P - \vec r_O$ has constant length and can only rotate; every vector fixed in the body rotates with the same $\vec\omega$, so $\frac{\dd}{\dd t}(\vec r_P - \vec r_O) = \vec\omega\times(\vec r_P - \vec r_O)$.

## Translation plus rotation

The formula says that the motion is, at each instant, a translation with the velocity of $O$ plus a rotation about an axis through $O$. Different choices of $O$ give different translations but the same $\vec\omega$.

- **Pure translation:** $\vec\omega = 0$, all points have the same velocity.
- **Rotation about a fixed axis:** points on the axis are at rest, the others move on circles ([rotation about a fixed axis](fixed-axis-rotation.md)).
- **Plane motion:** all velocities lie in parallel planes; $\vec\omega$ is perpendicular to them.

## Instantaneous axis of rotation

In plane motion with $\vec\omega \neq 0$, there is always a point (possibly outside the body) whose velocity is zero at that instant: the **instantaneous centre of rotation**. All points move, at that instant, as if the body were rotating about it. For a wheel [rolling](rolling-motion.md) without slipping it is the contact point with the ground: the top of the wheel moves at twice the speed of the axle.

![Velocity field of a rolling wheel: the sum of the translation of the centre and the rotation about it, equivalent to a rotation about the contact point.](../../../figures/mechanics/rigid-body/rolling-velocity-field.svg)

## Accelerations

Differentiating the velocity field,

$$
\vec a_P = \vec a_O + \dot{\vec\omega}\times\vec r_{OP} + \vec\omega\times(\vec\omega\times\vec r_{OP})
$$

with $\vec r_{OP} = \vec r_P - \vec r_O$: translation, tangential and centripetal terms.
