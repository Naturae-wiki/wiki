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
  - title: "Equations of motion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Equations_of_motion"
    license: "CC-BY-SA-4.0"
    note: "The constant-acceleration (SUVAT) equations and the name Torricelli equation for the relation without time."
aliases: [moto uniformemente accelerato, moto rettilineo uniformemente accelerato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Motion along a line with **constant acceleration** $a$ is the model for free fall, braking, a car pulling away at a steady rate, and any motion under a constant net force. The picture to keep in mind is a velocity that changes by the same amount in every second: with $a = 2\unit{m/s^2}$ the velocity goes up by $2\unit{m/s}$ each second, so the distance covered in each second grows steadily, and the position traces a parabola in time.

## The kinematic equations

Let the particle move on the $x$ axis with constant acceleration $a$ (in $\mathrm{m/s^2}$, with a sign), and let $x_0$ and $v_0$ be its position and velocity at $t = 0$. Integrate $\dd v/\dd t = a$ from $0$ to $t$; since $a$ is constant it comes out of the integral:

$$
v(t) - v_0 = \int_0^t a\,\dd t' = a t \quad\Longrightarrow\quad v(t) = v_0 + a t
$$

Integrate $\dd x/\dd t = v(t)$ in the same way:

$$
x(t) - x_0 = \int_0^t (v_0 + a t')\,\dd t' \quad\Longrightarrow\quad x(t) = x_0 + v_0 t + \tfrac12 a t^2
$$

Eliminating $t$ between the two, using $t = (v - v_0)/a$ from the first and substituting in the second, gives $x - x_0 = (v^2 - v_0^2)/(2a)$, a relation without time, sometimes called Torricelli's equation:

$$
v^2 = v_0^2 + 2a\,(x - x_0)
$$

Finally, because $v(t)$ is linear in $t$, its average over an interval is the mean of the initial and final values, and the displacement is that average times the duration:

$$
x - x_0 = \frac{v_0 + v}{2}\,t
$$

**Check.** In the position equation every term has the dimensions of length: $[v_0 t] = [L][T]^{-1}[T] = [L]$ and $[a t^2] = [L][T]^{-2}[T]^2 = [L]$. In Torricelli's equation every term is $[L]^2[T]^{-2}$. For $a = 0$ the equations reduce to [uniform motion](uniform-rectilinear-motion.md), $v = v_0$ and $x = x_0 + v_0 t$, and Torricelli's equation says only $v^2 = v_0^2$.

## Choosing the right equation

The equations involve five quantities: the displacement $\Delta x = x - x_0$, $v_0$, $v$, $a$ and $t$. Each equation leaves one of them out: the velocity equation has no $\Delta x$, Torricelli's has no $t$, the average-velocity form has no $a$, and the position equation has no $v$. A fifth, $\Delta x = v t - \tfrac12 a t^2$, has no $v_0$. Given any three of the five, pick the equation that omits the one you neither know nor want. Only two equations are independent; the others are combinations, useful because they save algebra.

**Example.** A car starts from rest and reaches $100\unit{km/h} = 27.8\unit{m/s}$ in $8.0\unit{s}$ with constant acceleration. We know $v_0 = 0$, $v$ and $t$, and want $\Delta x$, so the equation without $a$ is the natural choice: $\Delta x = \tfrac12(0 + 27.8) \times 8.0 \approx 111\unit{m}$. As a cross-check, the velocity equation gives $a = 27.8/8.0 \approx 3.47\unit{m/s^2}$, and then $\tfrac12 a t^2 = \tfrac12 \times 3.47 \times 64 \approx 111\unit{m}$, the same distance by a longer route.

## Graphs

$a(t)$ is constant, $v(t)$ is a straight line of slope $a$, and $x(t)$ is a parabola, opening upwards for $a > 0$ and downwards for $a < 0$, whose slope at each instant is the velocity. The displacement is the area under $v(t)$: a rectangle $v_0 t$ plus a triangle of base $t$ and height $at$, together a trapezoid of area $v_0 t + \frac12 a t^2$. This is the position equation obtained by geometry alone, in the spirit of the medieval mean speed theorem that Galileo also used, and the trapezoid's area written as base times mean height is the average-velocity form.

![Constant acceleration: the acceleration graph is flat, the velocity grows linearly, and the position is a parabola whose slope at each instant equals the velocity.](../../../figures/mechanics/kinematics/constant-acceleration-graphs.svg)

The figure shows the three graphs side by side; reading them together is the quickest way to see that a constant $a$ makes $v$ linear and $x$ quadratic.

## Stopping distance

A vehicle moving at $v_0$ that brakes with deceleration of magnitude $b$ ($a = -b$) stops when $v = 0$. The velocity equation gives the time and Torricelli's equation the distance:

$$
t_\text{stop} = \frac{v_0}{b}, \qquad d_\text{stop} = \frac{v_0^2}{2b}
$$

The stopping distance grows with the **square** of the speed.

**Example.** At $v_0 = 30\unit{m/s}$ ($108\unit{km/h}$) with $b = 7.0\unit{m/s^2}$: $t_\text{stop} = 30/7.0 \approx 4.3\unit{s}$ and $d_\text{stop} = 900/14 \approx 64\unit{m}$. At half the speed it is a quarter, $225/14 \approx 16\unit{m}$. A driver's reaction time of $1.0\unit{s}$, spent at constant speed before braking starts, adds $30\unit{m}$ in the first case, for a total of about $94\unit{m}$. The deceleration $7.0\unit{m/s^2}$ is about $0.7\,g$, a plausible value for hard braking on a dry road.

## Two answers for one position

A cart is pushed up a smooth incline and released at $x_0 = 0$ with $v_0 = 8.0\unit{m/s}$ up the slope, which we take as positive; gravity gives it a constant $a = -2.0\unit{m/s^2}$. When is it $12\unit{m}$ up the slope? The position equation gives $12 = 8t - t^2$, that is $t^2 - 8t + 12 = 0$, with roots $t = 2.0\unit{s}$ and $t = 6.0\unit{s}$. Both are physical: the cart passes $12\unit{m}$ on the way up, stops at $t = 4.0\unit{s}$ and $x = 8 \times 4 - 4^2 = 16\unit{m}$, and passes $12\unit{m}$ again on the way down. The velocities, $v = 8 - 2t$, are $+4\unit{m/s}$ and $-4\unit{m/s}$: the same speed, as Torricelli's equation predicts, since it fixes $v^2$ and so only the magnitude of $v$.

## Common mistakes

- **Mixing sign conventions.** Choose the positive direction once and give $v_0$, $v$, $a$ and $\Delta x$ their signs from it; a "deceleration of $7\unit{m/s^2}$" is $a = -7\unit{m/s^2}$ only if the motion is in the positive direction.
- **Discarding a root without thinking.** A negative time or a second positive time can be a real event (before the clock started, or on the way back), or it can be outside the model, for example after a car has stopped, when braking no longer acts.
- **Taking the square root of Torricelli's equation with the wrong sign.** It gives $|v|$; the direction must come from the physics.
- **Using the equations when $a$ is not constant**, as for a body with air resistance or a spring force. Then the general integrals of [rectilinear motion](rectilinear-motion.md) are needed.

## Range of validity and connections

These equations hold only while $a$ is constant. In dynamics this means a constant net force, by [Newton's second law](../newtonian-dynamics/newtons-laws.md): gravity near the ground in [free fall](free-fall.md), the component of gravity along an [inclined plane](../newtonian-dynamics/inclined-plane.md), [kinetic friction](../newtonian-dynamics/kinetic-friction.md) on a sliding block. When the acceleration depends on time, position or velocity (for example with [drag](../newtonian-dynamics/drag-forces.md)), the model fails. A constant acceleration acting for long enough would also drive the speed past that of light, where special relativity takes over. Applied separately to each axis, the same equations describe [projectile motion](projectile-motion.md), where the acceleration is a constant vector.
