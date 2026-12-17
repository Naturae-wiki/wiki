---
id: geometry/vector-algebra/dot-product
title: "Dot product"
summary: "The scalar product, its geometric meaning as projection and its component formula."
prerequisites: [geometry/vector-algebra/vector-components]
tags: [vectors, scalar-product]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The Dot Product\": definition, projection meaning, component formula."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"The dot product\"."
aliases: [prodotto scalare]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **dot product**, or scalar product, combines two vectors into a number. It measures how much two vectors point in the same direction, and it is the operation behind [work](../../mechanics/work-and-energy/work.md), projections and lengths.

## Definition

For two vectors $\vec A$ and $\vec B$ drawn from the same point, with angle $\theta$ between them ($0 \le \theta \le \pi$),

$$
\vec A\cdot\vec B = AB\cos\theta
$$

The result is a scalar. It is positive when $\theta < 90^\circ$, zero when the vectors are perpendicular and negative when $\theta > 90^\circ$.

## Geometric meaning: projection

$B\cos\theta$ is the signed length of the projection of $\vec B$ on the direction of $\vec A$. Hence

$$
\vec A\cdot\vec B = A\,(\text{component of }\vec B\text{ along }\vec A) = B\,(\text{component of }\vec A\text{ along }\vec B)
$$

In particular the component of $\vec A$ along a unit vector $\vers{u}$ is $\vec A\cdot\vers{u}$, and $A_x = \vec A\cdot\uI$.

![The dot product $\vec A\cdot\vec B$ equals the length $A$ times the projection $B\cos\theta$ of $\vec B$ on the direction of $\vec A$.](../../../figures/geometry/vector-algebra/dot-product-projection.svg)

## Algebraic properties

$$
\vec A\cdot\vec B = \vec B\cdot\vec A, \qquad \vec A\cdot(\vec B + \vec C) = \vec A\cdot\vec B + \vec A\cdot\vec C, \qquad (c\vec A)\cdot\vec B = c\,(\vec A\cdot\vec B)
$$

The dot product cannot be "divided": $\vec A\cdot\vec B = \vec A\cdot\vec C$ does not imply $\vec B = \vec C$, only that $\vec B - \vec C$ is perpendicular to $\vec A$.

## Component formula

For the unit vectors of a Cartesian basis, $\uI\cdot\uI = \uJ\cdot\uJ = \uK\cdot\uK = 1$ and $\uI\cdot\uJ = \uJ\cdot\uK = \uK\cdot\uI = 0$. Writing both vectors in [components](vector-components.md) and using distributivity, the nine terms reduce to three:

$$
\vec A\cdot\vec B = A_xB_x + A_yB_y + A_zB_z
$$

With $\vec B = \vec A$ this gives the magnitude, $\vec A\cdot\vec A = A^2$.

## Finding angles

Combining the two expressions,

$$
\cos\theta = \frac{A_xB_x + A_yB_y + A_zB_z}{AB}
$$

**Example.** For $\vec A = (1, 2, 2)$ and $\vec B = (2, 0, 1)$: $\vec A\cdot\vec B = 2 + 0 + 2 = 4$, $A = 3$, $B = \sqrt 5$, so $\cos\theta = 4/(3\sqrt5) \approx 0.596$ and $\theta \approx 53.4^\circ$.

## Independence of the axes

The definition $AB\cos\theta$ uses only lengths and angles, so the dot product has the same value in every rotated coordinate system, even though the individual components change. This is why it can appear in physical laws: the work $W = \vec F\cdot\vec d$ does not depend on how the axes are drawn.
