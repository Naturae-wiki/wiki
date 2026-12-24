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
  - title: "Dot product"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dot_product"
    license: "CC-BY-SA-4.0"
    note: "Geometric and algebraic definitions, scalar projection, properties: no associativity, no cancellation law."
aliases: [prodotto scalare, prodotto interno]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **dot product**, or scalar product, takes two vectors and returns a single number. That number answers one question: how much do the two vectors point the same way? Large and positive when they are nearly aligned, zero when they are at right angles, negative when they point in roughly opposite directions. The picture to keep in mind is a shadow: drop one arrow perpendicularly onto the line of the other and measure how long the shadow is. The dot product is that shadow times the length of the second arrow.

This one operation does a surprising amount of work. It gives the length of a vector, the angle between two vectors, the component of a vector along any direction, and the [work](../../mechanics/work-and-energy/work.md) done by a force. It builds on [vector components](vector-components.md) and on the geometry of [vectors](vectors.md); later pages generalize it to the [inner product](../../algebra/linear-algebra/inner-product.md) of abstract vector spaces.

## Definition

Let $\vec A$ and $\vec B$ be two vectors drawn from the same point (tail to tail), with magnitudes $A = |\vec A|$ and $B = |\vec B|$ and angle $\theta$ between them, $0 \le \theta \le \pi$. Their dot product is

$$
\vec A\cdot\vec B = AB\cos\theta
$$

The result is a scalar, not a vector. Its sign is fixed by the angle alone:

- $\theta < 90^\circ$: $\cos\theta > 0$, so $\vec A\cdot\vec B > 0$;
- $\theta = 90^\circ$: $\vec A\cdot\vec B = 0$, and the vectors are called **orthogonal**;
- $\theta > 90^\circ$: $\vec A\cdot\vec B < 0$.

The units of the product are the product of the units: a force in newtons dotted with a displacement in metres gives newton metres, that is joules. If either vector is the zero vector the product is zero, whatever the angle.

## Geometric meaning: projection

$B\cos\theta$ is the signed length of the projection of $\vec B$ onto the line of $\vec A$: positive if the shadow falls along $\vec A$, negative if it falls behind its tail. Hence

$$
\vec A\cdot\vec B = A\,(\text{component of }\vec B\text{ along }\vec A) = B\,(\text{component of }\vec A\text{ along }\vec B)
$$

Dividing by the length of the direction we project on gives the **scalar projection**. For a unit vector $\vers{u}$ ($|\vers{u}| = 1$), the component of $\vec A$ along $\vers{u}$ is simply $\vec A\cdot\vers{u}$, and the vector projection is $(\vec A\cdot\vers{u})\,\vers{u}$. The Cartesian components are the special case $\vers{u} = \uI, \uJ, \uK$: $A_x = \vec A\cdot\uI$, and so on.

![The dot product $\vec A\cdot\vec B$ equals the length $A$ times the projection $B\cos\theta$ of $\vec B$ on the direction of $\vec A$.](../../../figures/geometry/vector-algebra/dot-product-projection.svg)

The projection picture is what makes the dot product useful in physics. Only the part of a force along the motion does work; only the part of a velocity along a surface normal carries fluid through it. Each time, the dot product picks out "the part along".

## Algebraic properties

For any vectors $\vec A$, $\vec B$, $\vec C$ and any real number $c$:

$$
\vec A\cdot\vec B = \vec B\cdot\vec A, \qquad \vec A\cdot(\vec B + \vec C) = \vec A\cdot\vec B + \vec A\cdot\vec C, \qquad (c\vec A)\cdot\vec B = c\,(\vec A\cdot\vec B)
$$

Symmetry is clear from $AB\cos\theta$, which does not care about order. Scaling by $c > 0$ multiplies the length by $c$ and keeps the angle; scaling by $c < 0$ multiplies the length by $|c|$ and replaces $\theta$ by $\pi - \theta$, which flips the sign of the cosine, so both cases give $c\,(\vec A\cdot\vec B)$. Distributivity follows from the projection picture: projecting $\vec B + \vec C$ onto the line of $\vec A$ gives the sum of the two separate projections, because projecting tip-to-tail arrows onto a line gives tip-to-tail segments on that line.

Two things that look like rules of arithmetic are false. There is no associativity: $(\vec A\cdot\vec B)\cdot\vec C$ has no meaning, since $\vec A\cdot\vec B$ is already a number. And there is no cancellation: $\vec A\cdot\vec B = \vec A\cdot\vec C$ with $\vec A \ne \vec 0$ does not imply $\vec B = \vec C$, only that $\vec A\cdot(\vec B - \vec C) = 0$, so that $\vec B - \vec C$ is perpendicular to $\vec A$.

## Component formula

In a Cartesian basis the unit vectors are of length one and mutually perpendicular:

$$
\uI\cdot\uI = \uJ\cdot\uJ = \uK\cdot\uK = 1, \qquad \uI\cdot\uJ = \uJ\cdot\uK = \uK\cdot\uI = 0
$$

Write $\vec A = A_x\uI + A_y\uJ + A_z\uK$ and the same for $\vec B$. Distributivity expands $\vec A\cdot\vec B$ into nine terms such as $A_xB_y\,(\uI\cdot\uJ)$. The six mixed terms vanish and the three diagonal ones survive:

$$
\vec A\cdot\vec B = A_xB_x + A_yB_y + A_zB_z
$$

With $\vec B = \vec A$ and $\theta = 0$ this gives the squared magnitude, $\vec A\cdot\vec A = A^2 = A_x^2 + A_y^2 + A_z^2$, which is Pythagoras' theorem in three dimensions.

There is a second derivation, which runs the other way and shows that the two definitions are the same thing. Draw $\vec A$ and $\vec B$ tail to tail; the third side of the triangle is $\vec A - \vec B$. The law of cosines gives

$$
|\vec A - \vec B|^2 = A^2 + B^2 - 2AB\cos\theta
$$

In components the left side is $(A_x - B_x)^2 + (A_y - B_y)^2 + (A_z - B_z)^2 = A^2 + B^2 - 2(A_xB_x + A_yB_y + A_zB_z)$. Comparing the two expressions, $AB\cos\theta = A_xB_x + A_yB_y + A_zB_z$.

## Finding angles and projections

Equating the two forms gives the angle between any two vectors given by components:

$$
\cos\theta = \frac{A_xB_x + A_yB_y + A_zB_z}{AB}
$$

Because $\arccos$ returns values between $0$ and $\pi$, this always gives the angle between the vectors as defined above, with no quadrant ambiguity.

**Example 1: an angle.** For $\vec A = (1, 2, 2)$ and $\vec B = (2, 0, 1)$: $\vec A\cdot\vec B = 2 + 0 + 2 = 4$, $A = \sqrt{1 + 4 + 4} = 3$, $B = \sqrt{4 + 0 + 1} = \sqrt 5$, so $\cos\theta = 4/(3\sqrt5) \approx 0.596$ and $\theta \approx 53.4^\circ$. Check with the law of cosines: $\vec A - \vec B = (-1, 2, 1)$ has squared length $6$, and $A^2 + B^2 - 2\,\vec A\cdot\vec B = 9 + 5 - 8 = 6$.

**Example 2: a cube.** The body diagonal of a unit cube is $(1, 1, 1)$, of length $\sqrt3$. Its angle with an edge $(1, 0, 0)$ satisfies $\cos\theta = 1/\sqrt3$, so $\theta \approx 54.7^\circ$. Two body diagonals, $(1, 1, 1)$ and $(1, 1, -1)$, have dot product $1$, so $\cos\theta = 1/3$ and $\theta \approx 70.5^\circ$. Diagonals to alternate corners, such as $(1, 1, 1)$ and $(1, -1, -1)$, have dot product $-1$, so $\cos\theta = -1/3$ and $\theta \approx 109.5^\circ$: the tetrahedral angle between the bonds of a methane molecule, whose four hydrogen atoms sit at alternate corners of a cube around the carbon.

**Example 3: a projection.** Split $\vec v = (3, 4, 0)$ into a part along $\vers{u} = (1, 1, 0)/\sqrt2$ and a part across it. The component is $\vec v\cdot\vers{u} = 7/\sqrt2 \approx 4.95$, the parallel part is $4.95\,\vers{u} = (3.5, 3.5, 0)$, and the rest is $\vec v - (3.5, 3.5, 0) = (-0.5, 0.5, 0)$. Check: $(-0.5, 0.5, 0)\cdot(1, 1, 0) = 0$, so the remainder is indeed perpendicular.

**Example 4: work.** A sled is pulled $12\unit{m}$ along level ground by a rope at $30^\circ$ above the horizontal, with tension $50\unit{N}$. The work is $W = Fd\cos\theta = 50 \cdot 12 \cdot \cos 30^\circ \approx 520\unit{J}$. In components, with $x$ along the ground and $y$ up, $\vec F = (43.3, 25.0)\unit{N}$ and $\vec d = (12, 0)\unit{m}$, so $W = 43.3 \cdot 12 + 25.0 \cdot 0 \approx 520\unit{J}$: the vertical pull does no work.

## Checks and limiting cases

Three checks catch most errors. First, the size: since $|\cos\theta| \le 1$, every dot product satisfies $|\vec A\cdot\vec B| \le AB$ (the Cauchy–Schwarz inequality), with equality only for parallel or antiparallel vectors. A computed cosine outside $[-1, 1]$ means an arithmetic slip. Second, the limits: $\theta = 0$ gives $AB$, the full product of lengths; $\theta = 90^\circ$ gives zero, which is why perpendicular forces do no work, as for the [normal force](../../mechanics/newtonian-dynamics/normal-force.md) on a body sliding along a floor. Third, the units: the product carries the product of the two units, so a force dotted with a velocity must come out in watts, as in [power](../../mechanics/work-and-energy/power.md).

## Independence of the axes

The definition $AB\cos\theta$ uses only lengths and an angle, which do not depend on how the axes are drawn. So the dot product has the same value in every Cartesian coordinate system, even though the individual components change when the axes are rotated. This invariance is why the dot product can appear in physical laws: the work $W = \vec F\cdot\vec d$ or the kinetic energy $\tfrac12 m\,\vec v\cdot\vec v$ must not depend on the observer's choice of axes, and they do not.

## Common mistakes

- **Treating the result as a vector.** $\vec A\cdot\vec B$ is a number; writing an arrow over it, or dotting it with a third vector, is meaningless.
- **Measuring the wrong angle.** $\theta$ is the angle between the vectors drawn tail to tail. If $\vec B$ is drawn starting at the tip of $\vec A$, the angle at the joint is $\pi - \theta$, and using it flips the sign.
- **Multiplying components without adding.** $(A_xB_x, A_yB_y, A_zB_z)$ is not the dot product; the three products must be summed.
- **Cancelling a vector.** From $\vec A\cdot\vec B = \vec A\cdot\vec C$ one cannot conclude $\vec B = \vec C$.
- **Confusing it with the cross product.** The dot product measures alignment and vanishes for perpendicular vectors; the [cross product](cross-product.md) measures how far from aligned they are and vanishes for parallel vectors.

## Where it is used

The dot product turns up wherever a vector meets a direction. In mechanics it gives work, power and the [work–energy theorem](../../mechanics/work-and-energy/work-energy-theorem.md). In vector calculus, the rate of change of a field in a direction $\vers{u}$ is the [gradient](../vector-and-tensor-calculus/gradient.md) dotted with $\vers{u}$, and the flux of a field through a small surface is the field dotted with the surface's normal vector. Combined with the cross product it gives the scalar [triple product](triple-products.md), a volume. In linear algebra the same three properties (symmetry, linearity, $\vec A\cdot\vec A > 0$ for $\vec A \ne \vec 0$) are taken as the axioms of an [inner product](../../algebra/linear-algebra/inner-product.md), which brings lengths and angles to spaces of functions and to quantum states.
