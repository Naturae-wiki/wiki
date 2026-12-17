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
When the force changes along the path, or the path is curved, the work is computed by splitting the path into small pieces on which the force is nearly constant, and adding up.

## Line integral

For a body moving along a path $C$ from $A$ to $B$, the work done by the force $\vec F(\vec r)$ is

$$
W = \int_C \vec F\cdot\dd\vec r = \int_C \left(F_x\,\dd x + F_y\,\dd y + F_z\,\dd z\right)
$$

If the path is given as $\vec r(t)$ for $t_1 \le t \le t_2$, then $\dd\vec r = \vec v\,\dd t$ and

$$
W = \int_{t_1}^{t_2}\vec F\cdot\vec v\,\dd t
$$

In general the value depends on the path, not only on its end points.

## One dimension: area under the graph

For motion along the $x$ axis, $W = \int_{x_A}^{x_B} F_x(x)\,\dd x$: the work is the signed area under the graph of $F_x(x)$.

![In one dimension the work of a variable force is the area under the graph of $F_x(x)$; for a spring the area is a triangle, $\tfrac12 kx^2$.](../../../figures/mechanics/work-and-energy/variable-force-area.svg)

## Spring

The force of a [spring](../newtonian-dynamics/spring-force.md) on a body is $F_x = -kx$. As the body moves from $x_1$ to $x_2$,

$$
W_\text{spring} = \int_{x_1}^{x_2}(-kx)\,\dd x = -\tfrac12k\,(x_2^2 - x_1^2)
$$

The work depends only on the end points. To stretch the spring from $0$ to $x$, an external agent must do the opposite work, $+\frac12 kx^2$, which is stored as [elastic potential energy](elastic-potential-energy.md).

## Gravity over large distances

The [gravitational force](../gravitation-and-central-forces/universal-gravitation.md) $-GMm\,\vers{r}/r^2$ on a body moving radially from $r_1$ to $r_2$ does work

$$
W = \int_{r_1}^{r_2}\left(-\frac{GMm}{r^2}\right)\dd r = GMm\left(\frac1{r_2} - \frac1{r_1}\right)
$$

negative when the body moves away. For $r_2 - r_1 = h \ll r_1$ this reduces to $-mgh$ with $g = GM/r_1^2$.

## Path dependence: an example

Take $\vec F = (y, -x)$ (in suitable units) and go from $(0,0)$ to $(1,1)$. Along the straight line $y = x$: $\vec F\cdot\dd\vec r = (x - x)\,\dd x = 0$, so $W = 0$. Along $x$ first, then $y$: the first leg gives $\int_0^1 0\,\dd x = 0$, the second $\int_0^1(-1)\,\dd y = -1$, so $W = -1$. Forces for which the work never depends on the path are [conservative](conservative-forces.md).
