---
id: mechanics/work-and-energy/conservative-forces
title: "Conservative forces"
summary: "Forces whose work is path-independent, equivalently zero around every closed path or with zero curl."
prerequisites: [mechanics/work-and-energy/work-of-a-variable-force]
tags: [dynamics, energy, conservative-forces]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Work and Potential Energy\" and \"Positive and negative work\"."
aliases: [forze conservative]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A force is **conservative** if the work it does on a body moving between two points does not depend on the path taken, only on the end points. Gravity, the spring force and the electrostatic force are conservative; friction and drag are not.

## Equivalent definitions

For a force field $\vec F(\vec r)$ that depends only on position, the following statements are equivalent:

1. The work $\int_A^B\vec F\cdot\dd\vec r$ is the same for every path from $A$ to $B$.
2. The work around every closed path is zero: $\oint\vec F\cdot\dd\vec r = 0$.
3. There is a scalar function $U(\vec r)$, the [potential energy](potential-energy.md), with $\vec F = -\nabla U$.
4. (In a simply connected region) the force has zero curl: $\nabla\times\vec F = \vec 0$.

**1 ⇔ 2.** Two paths from $A$ to $B$ form, going out along one and back along the other, a closed loop. Equal work along the two paths is the same as zero work around the loop.

**1 ⇒ 3.** Fix a reference point $O$ and define $U(\vec r) = -\int_O^{\vec r}\vec F\cdot\dd\vec r$, unambiguous because the work is path-independent. Then $\dd U = -\vec F\cdot\dd\vec r$, i.e. $\vec F = -\nabla U$.

**3 ⇒ 4.** The curl of a gradient is zero. The converse uses [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md).

![For a conservative force the work from $A$ to $B$ is the same along every path; equivalently, the work around any closed loop is zero.](../../../figures/mechanics/work-and-energy/path-independence.svg)

## Examples

- **Uniform gravity:** $\vec F = -mg\,\uJ$, the work from $A$ to $B$ is $-mg(y_B - y_A)$, whatever the path.
- **Any central force depending only on distance**, $\vec F = f(r)\,\vers{r}$: only radial displacements do work, and $\int f(r)\,\dd r$ depends only on the end radii. This covers [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md) and the Coulomb force.
- **Springs**, in any number of dimensions, when the force is $-k$ times the displacement from a fixed point.

## Non-conservative forces

- **Kinetic friction** opposes the motion, so its work around a closed loop is $-\mu_k N\times(\text{path length}) < 0$.
- **Drag** likewise always does negative work.
- A position-dependent force with nonzero curl, such as $\vec F = (y, -x)$, is not conservative even though it is not dissipative: the work around a circle is nonzero.

Forces that depend on velocity but are always perpendicular to it (the magnetic force, the Coriolis force) do no work at all; they do not spoil energy conservation even though they are not of the form $-\nabla U$.
