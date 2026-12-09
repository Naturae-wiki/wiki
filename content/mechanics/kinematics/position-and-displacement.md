---
id: mechanics/kinematics/position-and-displacement
title: Position and displacement
summary: How to describe where a point particle is and how far it moves, telling displacement apart from distance travelled.
prerequisites: []
tags: [kinematics, vectors]
status: reviewed
generated_by: claude-opus-5-5
reviews:
  - by: "naturae:marchicag"
    date: 2026-12-09
    note: "Ok."
---

To describe the motion of a **point particle** we first need a **frame of reference**: an origin $O$, three mutually perpendicular Cartesian axes, and a clock.

## Position vector

The position of the particle at time $t$ is the vector from the origin to the particle:

$$
\vec r(t) = x(t)\,\uI + y(t)\,\uJ + z(t)\,\uK
$$

where $x(t)$, $y(t)$, $z(t)$ are the coordinates and $\uI$, $\uJ$, $\uK$ the unit vectors of the axes. As $t$ varies, the tip of $\vec r$ traces a curve called the **trajectory**.

In SI units position is measured in metres: $[\vec r] = [L]$.

## Displacement

The displacement between times $t_1$ and $t_2$ is the difference between the two positions:

$$
\Delta \vec r = \vec r(t_2) - \vec r(t_1)
$$

Displacement depends only on the initial and final points, not on the path taken nor on the choice of origin: shifting $O$ by a constant vector $\vec a$ changes both positions by $\vec a$, and their difference stays the same.

## Displacement and distance travelled

The **distance travelled** $s$ is the length of the arc of trajectory between $t_1$ and $t_2$. In general

$$
|\Delta \vec r| \le s
$$

with equality only if the particle moves along a straight line without reversing direction.

**Example.** A runner completes one lap of a $400\unit{m}$ track: the distance travelled is $s = 400\unit{m}$, but the displacement is zero because they end where they started, $\Delta \vec r = \vec 0$.
