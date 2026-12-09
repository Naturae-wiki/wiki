---
id: mechanics/kinematics/uniformly-accelerated-motion
title: "Uniformly accelerated motion"
summary: "Motion with constant acceleration: the kinematic equations and their derivation by integration."
prerequisites: [mechanics/kinematics/rectilinear-motion]
tags: [kinematics]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Algebraic Results for Constant Acceleration\": derivation of the constant-acceleration equations."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 3.2 \"Representing Acceleration with Equations and Graphs\"."
aliases: [moto uniformemente accelerato, moto rettilineo uniformemente accelerato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Motion along a line with **constant acceleration** $a$ is the model for free fall, braking, and any motion under a constant net force.

## The kinematic equations

Integrate $\dd v/\dd t = a$ with $v(0) = v_0$:

$$
v(t) = v_0 + a t
$$

Integrate again with $x(0) = x_0$:

$$
x(t) = x_0 + v_0 t + \tfrac12 a t^2
$$

Eliminating $t$ between the two, using $t = (v - v_0)/a$, gives a relation without time:

$$
v^2 = v_0^2 + 2a\,(x - x_0)
$$

Finally, because $v(t)$ is linear, the average velocity over an interval is the mean of the initial and final velocities:

$$
x - x_0 = \frac{v_0 + v}{2}\,t
$$

**Check.** All terms have dimensions of length in the second equation: $[v_0 t] = [L]$, $[a t^2] = [L]$. For $a = 0$ the equations reduce to [uniform motion](uniform-rectilinear-motion.md).

## Graphs

$a(t)$ is constant, $v(t)$ is a straight line of slope $a$, and $x(t)$ is a parabola. The displacement is the area under $v(t)$: a trapezoid of area $v_0 t + \frac12 a t^2$, which is the second equation obtained geometrically.

![Constant acceleration: the acceleration graph is flat, the velocity grows linearly, and the position is a parabola whose slope at each instant equals the velocity.](../../../figures/mechanics/kinematics/constant-acceleration-graphs.svg)

## Stopping distance

A vehicle moving at $v_0$ that brakes with deceleration of magnitude $b$ ($a = -b$) stops when $v = 0$:

$$
t_\text{stop} = \frac{v_0}{b}, \qquad d_\text{stop} = \frac{v_0^2}{2b}
$$

The stopping distance grows with the **square** of the speed.

**Example.** At $v_0 = 30\unit{m/s}$ ($108\unit{km/h}$) with $b = 7.0\unit{m/s^2}$: $d_\text{stop} = 900/14 \approx 64\unit{m}$. At half the speed it is a quarter, $16\unit{m}$. Adding a reaction time of $1.0\unit{s}$ at constant speed adds $30\unit{m}$ in the first case.

## Range of validity

These equations hold only while $a$ is constant. When the acceleration depends on time, position or velocity (for example with [drag](../newtonian-dynamics/drag-forces.md)), the general integrals in [rectilinear motion](rectilinear-motion.md) must be used.
