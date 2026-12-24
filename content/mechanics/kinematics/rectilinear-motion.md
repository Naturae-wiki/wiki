---
id: mechanics/kinematics/rectilinear-motion
title: Rectilinear motion
summary: Motion along a straight line described by x(t), v(t) and a(t), with the equations for constant acceleration and the graphical meaning of derivatives and integrals.
prerequisites: [mechanics/kinematics/acceleration]
tags: [kinematics, one-dimensional, acceleration]
references:
  - title: "Linear motion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Linear_motion"
    license: "CC-BY-SA-4.0"
    note: "Uniform and non-uniform linear motion, displacement versus distance, slopes and areas of the x-t, v-t and a-t graphs."
aliases: [moto rettilineo, moto rettilineo vario]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A particle in **rectilinear motion** stays on one straight line: a train on a straight track, a lift in its shaft, a stone dropped from a bridge. Because the path is fixed in advance, one number is enough to say where the particle is, and all the questions of kinematics reduce to one function of time, $x(t)$, and its derivatives. This is the simplest setting in which to learn the ideas of [velocity](velocity.md) and [acceleration](acceleration.md) properly, and the model to which many harder problems are reduced.

## Position, velocity and acceleration as signed numbers

Take the line as the $x$ axis, with an origin and a positive direction chosen once and for all. The position is the coordinate $x$ in metres; the vectors $\vec r$, $\vec v$, $\vec a$ of general kinematics each have a single component, and that component carries a sign. The velocity and the acceleration are

$$
v = \frac{\dd x}{\dd t}, \qquad a = \frac{\dd v}{\dd t} = \frac{\dd^2 x}{\dd t^2}
$$

with SI units $\mathrm{m/s}$ and $\mathrm{m/s^2}$ and dimensions $[L][T]^{-1}$ and $[L][T]^{-2}$. The sign of $v$ tells the direction of motion: $v > 0$ means moving towards larger $x$, $v < 0$ towards smaller $x$. The speed is $|v|$. The sign of $a$ alone does **not** say whether the particle speeds up or slows down. Since $\frac{\dd}{\dd t}\left(\tfrac12 v^2\right) = v\,a$, the speed grows when $v$ and $a$ have the same sign and shrinks when they have opposite signs. A particle with $v < 0$ and $a < 0$ is speeding up in the negative direction.

## Graphs: slopes and areas

The three graphs $x(t)$, $v(t)$, $a(t)$ are linked by two operations. Going down the list, each graph is the **slope** of the one above: $v$ is the slope of the tangent to $x(t)$, and $a$ is the slope of $v(t)$. Going up the list, each graph is the **area** under the one below. Integrating the definitions from $t = 0$, with $x_0 = x(0)$ and $v_0 = v(0)$,

$$
v(t) = v_0 + \int_0^t a(t')\,\dd t', \qquad x(t) = x_0 + \int_0^t v(t')\,\dd t'
$$

The integral is a signed area: area where $v < 0$ counts negative. So the area under $v(t)$ between two instants is the **displacement** $\Delta x$, not the distance travelled. The distance is the integral of the speed, $\int |v|\,\dd t$, and the two differ whenever the particle turns round. A turning point is an instant where $v$ changes sign; there $x(t)$ has a horizontal tangent, a local maximum or minimum.

![The motion $x = t^3 - 6t^2 + 9t$ (metres, seconds). Top: position, with turning points at $t = 1\unit{s}$ and $t = 3\unit{s}$. Middle: velocity, with the forward areas (plain fill) and the backward area (hatched) of $4\unit{m}$ each. Bottom: acceleration (dashed), zero at $t = 2\unit{s}$.](../../../figures/mechanics/kinematics/rectilinear-motion-graphs.svg)

The figure shows all three graphs for the motion of the worked example below. Read it column by column: wherever $x(t)$ is flat, $v$ crosses zero; wherever $v(t)$ has its lowest point, $a$ crosses zero; and the shaded areas of the middle panel add up, with their signs, to the change of height of the top curve.

## Worked example: a motion that turns round

A particle moves with $x(t) = t^3 - 6t^2 + 9t$, where $x$ is in metres and $t$ in seconds (the coefficients carry the units $\mathrm{m/s^3}$, $\mathrm{m/s^2}$ and $\mathrm{m/s}$). Differentiating,

$$
v(t) = 3t^2 - 12t + 9 = 3(t-1)(t-3), \qquad a(t) = 6t - 12
$$

At $t = 0$ the particle is at the origin moving forward at $9\unit{m/s}$ while braking at $12\unit{m/s^2}$. It stops at $t = 1\unit{s}$, at $x = 4\unit{m}$, and moves back. Between $1$ and $2\unit{s}$ both $v$ and $a$ are negative, so it speeds up backwards; at $t = 2\unit{s}$ the acceleration is zero and it moves back at its fastest, $3\unit{m/s}$; between $2$ and $3\unit{s}$ the signs differ and it slows down, stopping at the origin at $t = 3\unit{s}$. It then moves forward again and reaches $x = 4\unit{m}$ at $t = 4\unit{s}$.

Over the four seconds the displacement is $x(4) - x(0) = 4\unit{m}$, so the average velocity is $1\unit{m/s}$. The distance travelled is the sum of the three legs, $4 + 4 + 4 = 12\unit{m}$, so the average speed is $3\unit{m/s}$, three times larger. Checking with areas: $\int_0^1 v\,\dd t = [t^3 - 6t^2 + 9t]_0^1 = 4\unit{m}$, $\int_1^3 v\,\dd t = 0 - 4 = -4\unit{m}$ and $\int_3^4 v\,\dd t = 4\unit{m}$, which add to $4\unit{m}$ with signs and to $12\unit{m}$ without them.

## Constant acceleration as a special case

If $a$ is constant the integrals are elementary and give $v = v_0 + at$ and $x = x_0 + v_0 t + \tfrac12 a t^2$, together with the relation without time $v^2 = v_0^2 + 2a\,(x - x_0)$. Every term of the last relation has dimensions $[L]^2[T]^{-2}$, and for $a = 0$ the motion is [uniform rectilinear motion](uniform-rectilinear-motion.md), $x = x_0 + v_0 t$. The derivation, the graphs and the applications (braking, [free fall](free-fall.md)) are on the page on [uniformly accelerated motion](uniformly-accelerated-motion.md). The point here is that these formulas are one case of the general integrals above, and they are wrong as soon as $a$ varies: in the worked example, using $v_0 = 9\unit{m/s}$ and the initial $a = -12\unit{m/s^2}$ in them would predict the first stop at $t = 0.75\unit{s}$ and $x \approx 3.4\unit{m}$, instead of the true $1\unit{s}$ and $4\unit{m}$, and a backward motion that never ends.

## Acceleration that depends on position or velocity

Forces often depend on where the particle is or how fast it moves, so Newton's second law gives $a(x)$ or $a(v)$ rather than $a(t)$. The chain rule turns the problem into one about $v$ as a function of $x$:

$$
a = \frac{\dd v}{\dd t} = \frac{\dd v}{\dd x}\,\frac{\dd x}{\dd t} = v\,\frac{\dd v}{\dd x}
$$

For $a(x)$ this gives $v\,\dd v = a(x)\,\dd x$, which integrates to $\tfrac12 v^2 - \tfrac12 v_0^2 = \int_{x_0}^{x} a(x')\,\dd x'$: multiplied by the mass, this is the [work-energy theorem](../work-and-energy/work-energy-theorem.md). With $a = -\omega^2 x$ one gets $v^2 + \omega^2 x^2 = \text{const}$, the energy relation of the [harmonic oscillator](../oscillations/harmonic-oscillator.md).

For $a(v)$ one separates variables. Take a boat that coasts with the engine off and is slowed by water with $a = -kv$, $k = 0.5\unit{s^{-1}}$, starting at $v_0 = 5\unit{m/s}$. In time, $\dd v/v = -k\,\dd t$ gives $v = v_0 e^{-kt}$: after $2\unit{s}$, $v = 5e^{-1} \approx 1.84\unit{m/s}$ and $x = (v_0/k)(1 - e^{-kt}) \approx 6.32\unit{m}$. In space, $\dd v/\dd x = -k$ gives $v = v_0 - kx$, so the boat never stops in a finite time but never passes $x = v_0/k = 10\unit{m}$. The two results agree: $5 - 0.5 \times 6.32 \approx 1.84\unit{m/s}$. Linear [drag](../newtonian-dynamics/drag-forces.md) of this kind is a good model only at low speed.

## Common mistakes

- **Reading the sign of $a$ as speeding up or slowing down.** Only the relative sign of $v$ and $a$ decides it. A ball thrown upwards has $a = -g$ all the time, on the way up and on the way down.
- **Calling the area under $v(t)$ the distance.** It is the displacement; for the distance, split the interval at the turning points and add the absolute values.
- **Thinking $v = 0$ means $a = 0$.** At a turning point the velocity vanishes but the acceleration is what reverses the motion: in the example $a = -6\unit{m/s^2}$ at $t = 1\unit{s}$.
- **Using the constant-acceleration formulas for any motion.** Check first that $a$ really is constant; otherwise integrate.
- **Forgetting the initial conditions.** The acceleration alone fixes the motion only up to the two constants $x_0$ and $v_0$.

## Where it fits

Rectilinear motion uses the definitions of [position and displacement](position-and-displacement.md), velocity and acceleration with one component. Its special cases, [uniform motion](uniform-rectilinear-motion.md) and [uniformly accelerated motion](uniformly-accelerated-motion.md), have their own pages. Motion in two or three dimensions, as in [projectile motion](projectile-motion.md), is often a set of independent rectilinear motions along the axes, and [Newton's laws](../newtonian-dynamics/newtons-laws.md) supply the acceleration from which the whole motion follows.
