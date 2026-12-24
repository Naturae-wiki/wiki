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
  - title: "Linear motion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Linear_motion"
    license: "CC-BY-SA-4.0"
    note: "Uniform linear motion as motion with constant velocity and zero acceleration; slope and area of the graphs."
  - title: "Harmonic mean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Harmonic_mean"
    license: "CC-BY-SA-4.0"
    note: "Average speed over equal distances is the harmonic mean of the speeds; over equal times, the arithmetic mean."
aliases: [moto rettilineo uniforme]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The simplest motion is along a straight line at **constant velocity**: the particle covers equal distances in equal times and never changes direction. A car on cruise control on a straight motorway, a puck sliding on smooth ice, a raindrop falling at its terminal speed: all are close to it for a while. Uniform motion is the baseline of mechanics. It is what a body does when nothing pushes it, and every other motion is described by how it departs from it.

## Law of motion

Take the $x$ axis along the line, and let the velocity $v$ (in $\mathrm{m/s}$, with a sign) be the same at every instant. Uniform rectilinear motion is defined by

$$
\frac{\dd x}{\dd t} = v = \text{constant}
$$

Integrating both sides from an instant $t_0$, at which the particle is at $x_0$, to a later instant $t$:

$$
\int_{x_0}^{x}\dd x' = \int_{t_0}^{t} v\,\dd t' \quad\Longrightarrow\quad x(t) = x_0 + v\,(t - t_0)
$$

The position is a **linear** function of time. Because $v$ does not change, the acceleration $a = \dd v/\dd t$ is zero. The same result follows without calculus: if the velocity is constant, the average velocity over any interval equals it, so $\Delta x / \Delta t = v$ for every interval and $\Delta x = v\,\Delta t$.

**Check.** Dimensions: $[v\,(t - t_0)] = [L][T]^{-1}[T] = [L]$, the same as $[x_0]$. At $t = t_0$ the law gives $x = x_0$, as it must. With $v = 0$ it describes a particle at rest, the limiting case of uniform motion. With $v < 0$ the position decreases steadily: the particle moves towards smaller $x$.

**Example.** A train passes the kilometre post at $x_0 = 12.0\unit{km}$ when the clock reads $t_0 = 10{:}00$, travelling towards the lower posts at a steady $90\unit{km/h}$, so $v = -25\unit{m/s}$. Four minutes later, $t - t_0 = 240\unit{s}$ and $x = 12\,000 - 25 \times 240 = 6000\unit{m}$: the train is at the $6\unit{km}$ post. Here neither $x_0$ nor $t_0$ is zero, and the minus sign of $v$ is what makes the position decrease.

**Example (echo).** Sound in air at $20^\circ\mathrm{C}$ travels at about $343\unit{m/s}$, uniformly to a good approximation. A shout returns from a cliff after $1.2\unit{s}$; the sound has gone there and back, so the cliff is $343 \times 1.2 / 2 \approx 206\unit{m}$ away. Forgetting the factor 2 is a common slip.

## Graphs

- $x(t)$ is a straight line whose slope is $v$ and which passes through $(t_0, x_0)$. A steeper line is a faster motion; a line sloping down is a motion in the negative direction.
- $v(t)$ is a horizontal line at height $v$.
- $a(t)$ is zero.
- The displacement between $t_1$ and $t_2$ is $v\,(t_2 - t_1)$, the area of the rectangle under the $v(t)$ graph.

![Uniform rectilinear motion: position is linear in time with slope $v$; the velocity is constant and the displacement is the area under the velocity graph.](../../../figures/mechanics/kinematics/uniform-motion-graphs.svg)

The figure shows both graphs. From a measured position-time graph one reads the velocity from any two points of the line, $v = (x_2 - x_1)/(t_2 - t_1)$; if different pairs of points give different values, the motion is not uniform.

## Meeting problems

Two bodies on the same line with $x_1(t) = x_{01} + v_1 t$ and $x_2(t) = x_{02} + v_2 t$ meet when $x_1 = x_2$. Solving the linear equation for $t$:

$$
t_\text{meet} = \frac{x_{02} - x_{01}}{v_1 - v_2}
$$

This is the same as saying that the gap $x_{02} - x_{01}$ closes at the [relative velocity](relative-motion.md) $v_1 - v_2$. A meeting in the future needs $t_\text{meet} > 0$: the gap and the relative velocity must have the same sign. If $v_1 = v_2$ the denominator vanishes: the two lines on the $x$-$t$ graph are parallel and never cross, unless they coincide.

**Example (same direction).** A cyclist at $x = 0$ moves at $6.0\unit{m/s}$; a walker starts $300\unit{m}$ ahead at $1.5\unit{m/s}$ in the same direction. The gap closes at $4.5\unit{m/s}$, so they meet after $300/4.5 \approx 67\unit{s}$, at $x = 6.0 \times 66.7 \approx 400\unit{m}$. The walker has covered $100\unit{m}$ in the same time, which checks the answer.

**Example (opposite directions).** Car A leaves $x = 0$ eastward at $20\unit{m/s}$; car B is at $x = 1500\unit{m}$ moving west, so $v_B = -30\unit{m/s}$. Then $t_\text{meet} = 1500/(20 - (-30)) = 30\unit{s}$ and they meet at $x = 20 \times 30 = 600\unit{m}$. Check with B: $1500 - 30 \times 30 = 600\unit{m}$. The signs do the work: treating both speeds as positive would give $1500/(20 - 30) < 0$, a meaningless negative time.

## Average speed over several legs

Many trips are made of uniform legs at different speeds. The average speed of the whole trip is the total distance divided by the total time, which is **not** in general the mean of the speeds. Suppose a car drives $30\unit{km}$ at $90\unit{km/h}$ and then $30\unit{km}$ at $60\unit{km/h}$. The legs take $1/3\unit{h}$ and $1/2\unit{h}$, so the average is $60\unit{km} / (5/6\unit{h}) = 72\unit{km/h}$, not $75\unit{km/h}$. The car spends longer at the lower speed, which pulls the average down. For legs of equal length the average speed is the harmonic mean, $2v_1v_2/(v_1+v_2)$; only for legs of equal duration is it the arithmetic mean.

## Common mistakes

- **Dropping the sign of $v$.** On a line the velocity is a signed number; a body moving towards smaller $x$ has $v < 0$, and the meeting formula only works with signs.
- **Writing $x = vt$ when the clock does not start at the right place.** The general law has both $x_0$ and $t_0$; $x = vt$ assumes the particle is at the origin when the clock reads zero.
- **Mixing units.** $1\unit{m/s} = 3.6\unit{km/h}$, so $108\unit{km/h} = 30\unit{m/s}$. Convert everything before substituting.
- **Averaging speeds instead of computing distance over time**, as in the trip above.
- **Confusing constant speed with uniform rectilinear motion.** A car going round a bend at constant speed is accelerating, because the direction of its velocity changes; uniform motion requires a constant velocity vector, so a straight path as well.

## Physical meaning and connections

By [Newton's first law](../newtonian-dynamics/newtons-laws.md), a body on which the net force is zero moves in uniform rectilinear motion when seen from an inertial frame: it is the natural state of motion, not one that needs a cause. The converse is also used: if a body moves uniformly, the forces on it balance, as for a raindrop at [terminal velocity](../newtonian-dynamics/terminal-velocity.md). Uniform motion is also relative: in a frame moving with the particle it is at rest, which is the content of [Galilean transformations](galilean-transformations.md).

Uniform motion is the special case $a = 0$ of [rectilinear motion](rectilinear-motion.md) and of [uniformly accelerated motion](uniformly-accelerated-motion.md). In [projectile motion](projectile-motion.md), the horizontal part of the motion is uniform while the vertical part is accelerated.
