---
id: mechanics/work-and-energy/force-and-potential-energy
title: "Force from potential energy"
summary: "F = -grad U, and how to read forces from a potential."
prerequisites: [mechanics/work-and-energy/potential-energy, geometry/vector-and-tensor-calculus/gradient]
tags: [dynamics, energy, gradient]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Force related to interaction energy\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Gradients and line integrals (optional)\"."
aliases: [forza ed energia potenziale, "forza come gradiente dell'energia potenziale"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A conservative force can be recovered from its [potential energy](potential-energy.md) by differentiation. The force points in the direction in which the potential energy decreases fastest.

## One dimension

From $\dd U = -F_x\,\dd x$,

$$
F_x = -\frac{\dd U}{\dd x}
$$

The force is minus the slope of the graph of $U(x)$: the body is pushed "downhill" on the potential-energy curve.

**Check.** For a spring, $U = \frac12 kx^2$ gives $F_x = -kx$ ([Hooke's law](../newtonian-dynamics/spring-force.md)). For uniform gravity, $U = mgy$ gives $F_y = -mg$.

## Three dimensions

Since $\dd U = -\vec F\cdot\dd\vec r$ for every small displacement, and $\dd U = \nabla U\cdot\dd\vec r$,

$$
\vec F = -\nabla U = -\left(\frac{\partial U}{\partial x}\,\uI + \frac{\partial U}{\partial y}\,\uJ + \frac{\partial U}{\partial z}\,\uK\right)
$$

where $\nabla U$ is the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md).

## Geometric meaning

- The force is perpendicular to the **equipotential surfaces** $U = \text{const}$: moving along them takes no work.
- It points towards lower $U$, and its magnitude is the rate of decrease of $U$ per unit distance in that direction.

On a topographic map with contour lines of height, the gravitational force on a ball resting on the ground, projected onto the slope, points straight downhill, perpendicular to the contour lines, and is strongest where they are closest together.

![Equipotential lines of a two-dimensional potential energy and the force field $-\nabla U$, perpendicular to them and pointing towards lower $U$.](../../../figures/mechanics/work-and-energy/gradient-force-field.svg)

## Central potentials

If $U$ depends only on the distance $r$ from a centre, $\nabla U = (\dd U/\dd r)\,\vers{r}$ and the force is radial:

$$
\vec F = -\frac{\dd U}{\dd r}\,\vers{r}
$$

For $U = -GMm/r$ this gives $\vec F = -GMm\,\vers{r}/r^2$, the attractive inverse-square law of [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md).

## Equilibrium

Positions where $\nabla U = 0$ are positions of equilibrium: the force vanishes there. Whether they are stable depends on the second derivatives: see [stability of equilibrium](stability-of-equilibrium.md).
