---
id: mechanics/kinematics/uniform-rectilinear-motion
title: "Uniform rectilinear motion"
summary: "Motion along a line at constant velocity, with position a linear function of time."
prerequisites: [mechanics/kinematics/rectilinear-motion]
tags: [kinematics]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 2.3 \"Position vs. Time Graphs\": straight-line x-t graphs and constant velocity."
aliases: [moto rettilineo uniforme]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The simplest motion is along a straight line at **constant velocity**: the particle covers equal distances in equal times and never changes direction.

## Law of motion

With the $x$ axis along the line and velocity $v$ constant, $\dd x/\dd t = v$ integrates to

$$
x(t) = x_0 + v\,(t - t_0)
$$

where $x_0$ is the position at time $t_0$. The acceleration is zero.

## Graphs

- $x(t)$ is a straight line with slope $v$ and intercept $x_0$ (for $t_0 = 0$).
- $v(t)$ is a horizontal line.
- The displacement between $t_1$ and $t_2$ is $v\,(t_2 - t_1)$, the area under the $v(t)$ graph.

![Uniform rectilinear motion: position is linear in time with slope $v$; the velocity is constant and the displacement is the area under the velocity graph.](../../../figures/mechanics/kinematics/uniform-motion-graphs.svg)

## Meeting problems

Two bodies on the same line with $x_1(t) = x_{01} + v_1 t$ and $x_2(t) = x_{02} + v_2 t$ meet when $x_1 = x_2$:

$$
t_\text{meet} = \frac{x_{02} - x_{01}}{v_1 - v_2}
$$

which is positive only if the one behind is faster. This is the same as saying that the gap $x_{02} - x_{01}$ closes at the [relative velocity](relative-motion.md) $v_1 - v_2$.

**Example.** A cyclist at $x = 0$ moves at $6.0\unit{m/s}$; a walker starts $300\unit{m}$ ahead at $1.5\unit{m/s}$ in the same direction. They meet after $300/(6.0 - 1.5) \approx 67\unit{s}$, at $x \approx 400\unit{m}$.

## Physical meaning

By [Newton's first law](../newtonian-dynamics/newtons-laws.md), a body on which the net force is zero moves in uniform rectilinear motion when seen from an inertial frame. Uniform motion is also relative: in a frame moving with the particle it is at rest, which is the content of [Galilean transformations](galilean-transformations.md).
