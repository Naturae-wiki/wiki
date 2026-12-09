---
id: mechanics/rigid-body/parallel-axis-theorem
title: "Parallel axis theorem"
summary: "Steiner's theorem: I = I_cm + M d^2."
prerequisites: [mechanics/rigid-body/moment-of-inertia, mechanics/newtonian-dynamics/center-of-mass]
tags: [rigid-body, moment-of-inertia]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Parallel axis theorem\"."
aliases: [teorema di Huygens-Steiner, teorema degli assi paralleli, teorema di Steiner]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **parallel axis theorem** (Steiner's theorem) gives the moment of inertia about any axis from the moment about a parallel axis through the center of mass:

$$
I = I_\text{cm} + Md^2
$$

where $M$ is the total mass and $d$ the distance between the two axes.

## Proof

Take the $z$ axis along the axis through the center of mass, and let the other axis pass through the point $(a, b)$ in the $xy$ plane, with $d^2 = a^2 + b^2$. For a mass element at $(x, y, z)$:

$$
I = \int\left[(x - a)^2 + (y - b)^2\right]\dd m = \int(x^2 + y^2)\,\dd m - 2a\int x\,\dd m - 2b\int y\,\dd m + (a^2 + b^2)\int\dd m
$$

The first term is $I_\text{cm}$. The middle terms vanish because the center of mass is on the $z$ axis: $\int x\,\dd m = \int y\,\dd m = 0$. The last is $Md^2$.

## Consequences

- Of all parallel axes, the one through the center of mass has the **smallest** moment of inertia.
- The extra term $Md^2$ is the moment of inertia of a point mass $M$ at the center of mass: rotation about a displaced axis is rotation about the center of mass plus motion of the center of mass on a circle. In energy terms, this is the first of [Koenig's theorems](../angular-momentum/koenigs-theorems.md).

![Parallel axis theorem: the moment of inertia about an axis at distance $d$ from a parallel axis through the center of mass is larger by $Md^2$.](../../../figures/mechanics/rigid-body/parallel-axis.svg)

## Examples

- **Rod about one end:** $\frac1{12}M\ell^2 + M(\ell/2)^2 = \frac13 M\ell^2$.
- **Disc about a point of its rim**, axis perpendicular to the disc: $\frac12 MR^2 + MR^2 = \frac32 MR^2$. This is the moment of inertia about the contact point of a rolling cylinder.
- **Physical pendulum:** a body swinging about a pivot at distance $d$ from its center of mass has $I = I_\text{cm} + Md^2$, which determines its period ([physical pendulum](../oscillations/physical-pendulum.md)).

## Caution

The theorem relates two **parallel** axes, one of which must pass through the center of mass. Between two arbitrary parallel axes, go through the center-of-mass axis: $I_2 = I_1 - Md_1^2 + Md_2^2$. For non-parallel axes use the [inertia tensor](inertia-tensor.md).
