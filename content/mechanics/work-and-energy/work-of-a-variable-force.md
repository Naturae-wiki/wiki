---
id: mechanics/work-and-energy/work-of-a-variable-force
title: "Work of a variable force"
summary: "Work as a line integral of force along a path, with the spring as an example."
prerequisites: [mechanics/work-and-energy/work]
tags: [dynamics, energy, work, line-integrals]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, sections \"Work\", \"Energy transferred to a particle\" and \"Work in general\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Varying force\"."
aliases: [lavoro di una forza variabile]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Multiplying force by distance works only while the force stays the same. A spring pulls harder the more it is stretched, gravity weakens with height, and a rope changes direction as the load it pulls moves past. The way out is simple: cut the path into pieces so short that on each one the force hardly changes, compute the [work](work.md) of each piece as if the force were constant, and add. The picture to keep in mind is an area cut into thin strips. This page turns that idea into an integral, shows how to compute it for straight and curved paths, and tests it on a pull whose direction keeps changing.

## From a sum to an integral

Let a body move from $A$ to $B$ along a path $C$, under a force $\vec F(\vec r)$, in newtons, that may differ from point to point. Divide the path into $N$ short displacements $\Delta\vec r_i$, in metres. On each one the force is nearly the constant $\vec F_i$, and the work is nearly $\vec F_i\cdot\Delta\vec r_i$. Adding, and letting the pieces shrink,

$$
W = \lim_{N\to\infty}\sum_{i=1}^{N}\vec F_i\cdot\Delta\vec r_i = \int_C\vec F\cdot\dd\vec r ,
$$

in joules. This is a **line integral**: a sum along a curve, in which each piece counts only the component of the force along the path. In Cartesian components

$$
W = \int_C\left(F_x\,\dd x + F_y\,\dd y + F_z\,\dd z\right) .
$$

If the force is constant it comes out of the sum, the displacements add up to $\vec d$, and we are back to $W = \vec F\cdot\vec d$.

**How to compute it.** Describe the path by a parameter, for instance the time: $\vec r(t)$ for $t_1 \le t \le t_2$. Then $\dd\vec r = \vec v\,\dd t$, where $\vec v$ is the velocity, and the line integral becomes an ordinary one:

$$
W = \int_{t_1}^{t_2}\vec F(\vec r(t))\cdot\vec v(t)\,\dd t .
$$

Any other parameter gives the same value, because the work depends on the path and not on the timetable, as long as the force depends on position alone.

## In one dimension: area under the graph

For motion along the $x$ axis only $F_x$ matters:

$$
W = \int_{x_A}^{x_B}F_x(x)\,\dd x .
$$

This is the signed area under the graph of $F_x$: positive where the force points along the motion, negative where it points against it. Going back from $x_B$ to $x_A$ exchanges the limits and changes the sign.

![In one dimension the work of a variable force is the area under the graph of $F_x(x)$; for a spring the area is a triangle, $\tfrac12 kx^2$.](../../../figures/mechanics/work-and-energy/variable-force-area.svg)

**The spring.** An ideal [spring](../newtonian-dynamics/spring-force.md) of constant $k$ exerts the force $F_x = -kx$ on the body attached to it, where $x$ is the extension. When the extension goes from $x_1$ to $x_2$,

$$
W_\text{spring} = \int_{x_1}^{x_2}(-kx)\,\dd x = -\tfrac12k\,(x_2^2 - x_1^2) .
$$

To stretch the spring slowly from $0$ to $x$ you must do the opposite work, $+\tfrac12kx^2$. It is the triangle in the right panel of the figure, with base $x$ and height $kx$, and it is stored as [elastic potential energy](elastic-potential-energy.md).

## Worked example: a sled pulled by a winch

A sled moves along a straight track. A winch stands $D = 3.0\unit{m}$ to the side and winds in a rope with constant tension $T = 100\unit{N}$. Let $x$ be the distance still to go to the point of the track facing the winch. How much work does the rope do while $x$ goes from $8.0\unit{m}$ to $2.0\unit{m}$?

The tension never changes, but its direction does. The rope has length $\ell = \sqrt{x^2 + D^2}$, so the cosine of its angle with the track is $x/\ell$, and the component of the pull along the motion is

$$
F_\parallel = \frac{Tx}{\sqrt{x^2 + D^2}} .
$$

![Left: a sled on a track, seen from above and to scale, pulled by a winch 3 m to the side. The pull (thin red arrows) always has the same size, but its part along the track (thick blue bars) shrinks as the sled approaches. Right: that part against the distance still to go. The work is the area under the curve between 8 m and 2 m, 494 J; six rectangular strips already give 495 J.](../../../figures/mechanics/work-and-energy/winch-force-and-strips.svg)

It falls from $93.6\unit{N}$ to $55.5\unit{N}$, as the figure shows. Since the derivative of $\sqrt{x^2 + D^2}$ is $x/\sqrt{x^2 + D^2}$, the integral can be done exactly:

$$
W = \int_{2}^{8}\frac{Tx}{\sqrt{x^2 + D^2}}\,\dd x = T\left(\sqrt{73} - \sqrt{13}\right) = 100\cdot(8.544 - 3.606) = 494\unit{J} .
$$

**Check with strips.** Use rectangles as high as the curve at the middle of each strip. One strip gives $514\unit{J}$, three give $497\unit{J}$, six give $494.6\unit{J}$, closing in on the exact $493.8\unit{J}$. The same method works when the force is known only from measurements.

**Check by another route.** The bracket is the change in the length of the rope. The winch has wound in $4.94\unit{m}$ of rope with a pull of $100\unit{N}$, so it has supplied $494\unit{J}$. The two shortcuts one might try both fail: $100\cdot6.0 = 600\unit{J}$ ignores the direction, and the average of the two end values times $6.0\unit{m}$ gives $447\unit{J}$, because the graph is not a straight line.

## Gravity over large distances

The [gravitational force](../gravitation-and-central-forces/universal-gravitation.md) of a body of mass $M$ on a mass $m$ at distance $r$ is $-GMm\,\vers{r}/r^2$, with $G$ the gravitational constant. If $m$ moves radially from $r_1$ to $r_2$,

$$
W = \int_{r_1}^{r_2}\left(-\frac{GMm}{r^2}\right)\dd r = GMm\left(\frac1{r_2} - \frac1{r_1}\right) ,
$$

which is negative when the body moves away.

**Limiting case.** With $r_2 = r_1 + h$ the bracket is $-h/(r_1r_2)$. For $h \ll r_1$ the two radii are nearly equal, and $W \approx -mgh$ with $g = GM/r_1^2$, the familiar result near the ground. How good is it? Lift $1\unit{kg}$ from the Earth's surface ($r_1 = 6371\unit{km}$, $GM = 3.986\times10^{14}\unit{m^3/s^2}$) to a height of $400\unit{km}$. The exact work of gravity is $-3.70\unit{MJ}$, while $-mgh$ gives $-3.93\unit{MJ}$, about $6\,\%$ too much.

## The path can matter

Take the force $\vec F = k\,(y, -x)$ with $k = 1\unit{N/m}$, and go from $(0, 0)$ to $(1, 1)$, in metres, along three routes.

- **Straight line**, $y = x$ and $\dd y = \dd x$: $\vec F\cdot\dd\vec r = k(x - x)\,\dd x = 0$, so $W = 0$.
- **Along $x$, then along $y$:** on the first leg $y = 0$, so $F_x = 0$; on the second $x = 1\unit{m}$ and $F_y = -1\unit{N}$ over $1\unit{m}$. Hence $W = -1\unit{J}$.
- **Parabola**, $y = x^2$ and $\dd y = 2x\,\dd x$: $\vec F\cdot\dd\vec r = k(x^2 - 2x^2)\,\dd x$, and $W = -k\int_0^1x^2\,\dd x = -\tfrac13\unit{J}$.

Same ends, three different works. The recipe was the same each time: write everything on the path in terms of one variable, then integrate. Forces for which the route never matters, such as the spring and gravity above, are called [conservative](conservative-forces.md).

## Common mistakes and limits

- **Multiplying the final force by the distance.** For a spring this gives $kx^2$, twice the right answer.
- **Integrating the magnitude of the force.** Only the component along the path counts; the angle belongs inside the integral.
- **Treating $x$ and $y$ as independent on a path.** They are tied together by the curve, and the relation must be used before integrating.
- **Fixing the sign twice.** The limits already carry the direction of travel. Do not insert an extra minus sign because the body moves towards negative $x$.
- **Forces that depend on velocity.** For [air drag](../newtonian-dynamics/drag-forces.md) the integral still holds, but only along the motion as it really happens, so the speed at each point must be known.

**Dimensions.** The integral is a sum of force times length, so it has the units $\mathrm{N\,m} = \mathrm{J}$, whatever the shape of the path.

## Connections

This page extends [work](work.md) to any force and any path. The line integral is what makes the [work-energy theorem](work-energy-theorem.md) hold in general, and the question of when it depends on the route leads to [conservative forces](conservative-forces.md) and [potential energy](potential-energy.md). The integrand $\vec F\cdot\vec v$ in the time form is the [power](power.md) of the force. The same integral, with pressure and volume in place of force and distance, gives the [work of a gas](../../thermodynamics/first-law/thermodynamic-work.md).
