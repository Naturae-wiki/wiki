---
id: mechanics/kinematics/rectilinear-motion
title: Rectilinear motion
summary: Motion along a straight line described by x(t), v(t) and a(t), with the equations for constant acceleration and the graphical meaning of derivatives and integrals.
prerequisites: [mechanics/kinematics/acceleration]
tags: [kinematics, one-dimensional, acceleration]
aliases: [moto rettilineo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

In rectilinear motion the particle stays on a line, which we take as the $x$ axis, so vectors reduce to signed numbers: the sign of $v$ tells the direction of motion. The whole problem is then the function $x(t)$ and its derivatives.

## Position, velocity, acceleration

The [velocity](velocity.md) is $v = \dd x/\dd t$. The **acceleration** is the rate of change of velocity,

$$
a = \frac{\dd v}{\dd t} = \frac{\dd^2 x}{\dd t^2}
$$

with dimensions $[L][T]^{-2}$ and SI unit $\mathrm{m/s^2}$. Graphically, $v$ is the slope of the $x(t)$ graph and $a$ the slope of the $v(t)$ graph. Conversely, integrating:

$$
v(t) = v_0 + \int_0^t a\,\dd t', \qquad x(t) = x_0 + \int_0^t v\,\dd t'
$$

where $x_0, v_0$ are the position and velocity at $t=0$. The displacement is the area under the $v(t)$ graph, signed: area below the axis counts negative. If $v$ and $a$ have the same sign the speed grows; if opposite, it shrinks.

## Constant acceleration

If $a$ is constant, the integrals give

$$
v = v_0 + a t, \qquad x = x_0 + v_0 t + \tfrac12 a t^2
$$

Eliminating $t$ gives a relation without time, with $\Delta x = x - x_0$:

$$
v^2 = v_0^2 + 2a\,\Delta x
$$

Dimensional check: each term has dimensions $[L]^2[T]^{-2}$. Setting $a=0$ recovers uniform motion $x = x_0 + v_0 t$. Free fall near the Earth's surface is the standard case, with $a = -g \approx -9.81\unit{m/s^2}$ for $x$ pointing up.

**Example 1.** A car at $v_0 = 10\unit{m/s}$ accelerates at $a = 2\unit{m/s^2}$ for $5\unit{s}$. Then $v = 10 + 2\cdot 5 = 20\unit{m/s}$ and $\Delta x = 10\cdot 5 + \tfrac12 \cdot 2 \cdot 25 = 75\unit{m}$. Check with the time-free formula: $v^2 = 100 + 2\cdot 2\cdot 75 = 400$, so $v = 20\unit{m/s}$. 

**Example 2.** A car at $v_0 = 25\unit{m/s}$ brakes with $a = -5\unit{m/s^2}$. It stops when $v=0$: $t = 25/5 = 5\unit{s}$, and $\Delta x = -v_0^2/(2a) = 625/10 = 62.5\unit{m}$. Doubling the initial speed quadruples the stopping distance, because $\Delta x \propto v_0^2$.

## Non-constant acceleration

When $a$ depends on time the integrals above must be done explicitly. If $a$ depends on position or velocity, use the chain rule: $a = v\,\dd v/\dd x$, so $v\,\dd v = a(x)\,\dd x$, which leads directly to the work-energy relation. For example, with $a = -\omega^2 x$ one gets $v^2 + \omega^2 x^2 = \text{const}$, the energy of a harmonic oscillator.
