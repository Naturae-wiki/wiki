---
id: geometry/vector-algebra/vector-addition
title: "Vector addition and scalar multiplication"
summary: "Adding vectors by the parallelogram rule and scaling them, with the algebraic properties."
prerequisites: [geometry/vector-algebra/vectors]
tags: [vectors]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Vector Notation\" and graphical addition of vectors."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.1 \"Vector Addition and Subtraction: Graphical Methods\": head-to-tail method, subtraction."
aliases: [somma di vettori, prodotto di un vettore per uno scalare, regola del parallelogramma]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Vectors are added geometrically, by placing arrows one after the other. The model is a walk: go $3\unit{km}$ east, then $4\unit{km}$ north, and the single displacement that would have taken you straight from start to finish is the sum. Every physical vector, from velocities to forces, follows the same rule as displacements, and this is part of what makes it a vector rather than just a quantity with a direction (see [vectors](vectors.md)). Alongside addition comes **scalar multiplication**, which stretches, shrinks or reverses an arrow. Together the two operations are all that is needed to build every other vector out of a few, which is what [components](vector-components.md) do.

## Tip-to-tail rule

To form $\vec A + \vec B$, draw $\vec A$, then draw $\vec B$ starting from the tip of $\vec A$. The sum, or **resultant**, is the arrow from the tail of $\vec A$ to the tip of $\vec B$. This is allowed because a vector has no fixed starting point: moving an arrow parallel to itself does not change it.

Drawing the two vectors from the same point and completing the parallelogram gives the same result: the sum is the diagonal that starts at the common tail. This is the **parallelogram rule**. It is the natural picture for forces acting on one point, where both arrows already start at the same place; the tip-to-tail rule is the natural picture for successive displacements.

![Tip-to-tail and parallelogram constructions of $\vec A + \vec B$: both give the same diagonal, which shows that $\vec A + \vec B = \vec B + \vec A$.](../../../figures/geometry/vector-algebra/vector-addition.svg)

For more than two vectors the tip-to-tail rule simply continues: chain all the arrows, and the sum runs from the first tail to the last tip. If the chain closes on itself, the sum is the zero vector. A body at rest under several forces is exactly such a case: its force arrows, laid tip to tail, form a closed polygon.

## Properties of addition

For any vectors $\vec A$, $\vec B$, $\vec C$:

$$
\vec A + \vec B = \vec B + \vec A, \qquad (\vec A + \vec B) + \vec C = \vec A + (\vec B + \vec C), \qquad \vec A + \vec 0 = \vec A, \qquad \vec A + (-\vec A) = \vec 0
$$

Each has a short geometric proof. **Commutativity**: the two sides of the parallelogram give two tip-to-tail paths, $\vec A$ then $\vec B$ along one pair of sides and $\vec B$ then $\vec A$ along the other, and both end at the same corner. **Associativity**: chaining $\vec A$, $\vec B$, $\vec C$ tip to tail gives one path from the first tail to the last tip; grouping the first two arrows or the last two only changes which intermediate diagonal we draw, not where the path ends. The zero vector, of zero length, adds nothing, and the opposite $-\vec A$, of the same length and reversed direction, brings the path back to its start.

These properties mean that in a sum of many vectors the order and grouping do not matter, so a long chain of displacements or a list of forces can be added in whatever order is convenient.

## Subtraction

Subtracting a vector means adding its opposite:

$$
\vec A - \vec B = \vec A + (-\vec B)
$$

Geometrically, if $\vec A$ and $\vec B$ are drawn from the same point, $\vec A - \vec B$ is the arrow from the tip of $\vec B$ to the tip of $\vec A$: it is the vector that must be added to $\vec B$ to get $\vec A$, since $\vec B + (\vec A - \vec B) = \vec A$. This is how a [displacement](../../mechanics/kinematics/position-and-displacement.md) $\Delta\vec r = \vec r_2 - \vec r_1$ is obtained from two position vectors, and how a change of velocity $\Delta\vec v$ is found when a velocity changes direction. In the parallelogram of $\vec A$ and $\vec B$, the sum is one diagonal and the difference is the other.

## Multiplication by a scalar

For a real number $c$, the vector $c\vec A$ has magnitude $|c|\,A$. It points along $\vec A$ if $c > 0$ and opposite to it if $c < 0$; $0\,\vec A = \vec 0$ and $(-1)\vec A = -\vec A$. Doubling a velocity doubles the speed and keeps the heading; multiplying by $-1$ reverses it. If $c$ carries units, so does the product: the force $m\vec a$ is a mass, a scalar in kilograms, times an acceleration.

Scalar multiplication distributes over both kinds of sum and combines with itself in the obvious way:

$$
c(\vec A + \vec B) = c\vec A + c\vec B, \qquad (c + d)\vec A = c\vec A + d\vec A, \qquad c(d\vec A) = (cd)\vec A, \qquad 1\,\vec A = \vec A
$$

The first rule is similar triangles: scaling the triangle of $\vec A$, $\vec B$ and $\vec A + \vec B$ by $c$ scales all three sides by the same factor. The second says that going $c$ times along $\vec A$ and then $d$ times more is going $c + d$ times along it.

Two uses recur constantly. Dividing by the magnitude gives the **unit vector** $\vers{A} = \vec A / A$, so that any vector is "magnitude times direction", $\vec A = A\,\vers{A}$. And a **linear combination** $c\vec A + d\vec B$ of two non-parallel vectors in a plane can reach every vector of that plane; choosing $\vec A$ and $\vec B$ as perpendicular unit vectors gives the [Cartesian components](vector-components.md). The rules above are exactly the axioms of a [vector space](../../algebra/linear-algebra/vector-spaces.md), so everything proved there applies to arrows.

## Magnitude of a sum

Magnitudes do not add in general. Let $\theta$ be the angle between $\vec A$ and $\vec B$ drawn tail to tail. In the tip-to-tail triangle, the angle between the two sides at the joint is $\pi - \theta$, and the law of cosines gives

$$
|\vec A + \vec B|^2 = A^2 + B^2 - 2AB\cos(\pi - \theta) = A^2 + B^2 + 2AB\cos\theta
$$

Since $\cos\theta \le 1$, $|\vec A + \vec B|^2 \le (A + B)^2$, so

$$
|\vec A + \vec B| \le A + B
$$

the **triangle inequality**: a straight path is never longer than a detour. Equality holds only when the vectors point the same way. With the [dot product](dot-product.md), the same formula reads $|\vec A + \vec B|^2 = A^2 + B^2 + 2\,\vec A\cdot\vec B$.

**Checks.** The limiting cases are what intuition expects. For $\theta = 0$ the formula gives $(A + B)^2$: aligned vectors add like numbers. For $\theta = 180^\circ$ it gives $(A - B)^2$: opposed vectors partly cancel, and the sum has length $|A - B|$. For $\theta = 90^\circ$ the cross term vanishes and we get Pythagoras' theorem. As for units, only vectors of the same kind and units can be added: a force cannot be added to a velocity, any more than metres to seconds.

## Worked examples

**Example 1: a walk.** A hiker walks $3.0\unit{km}$ east and then $4.0\unit{km}$ north. The legs are at $90^\circ$, so the distance from the start is $\sqrt{3.0^2 + 4.0^2} = 5.0\unit{km}$, not $7.0\unit{km}$. The direction is $\arctan(4.0/3.0) \approx 53^\circ$ north of east.

**Example 2: two forces at an angle.** Forces of $5.0\unit{N}$ and $8.0\unit{N}$ pull on a ring, with $60^\circ$ between them. Then $|\vec R|^2 = 25 + 64 + 2\cdot5.0\cdot8.0\cos60^\circ = 129\unit{N^2}$ and $|\vec R| \approx 11.4\unit{N}$, well short of $13\unit{N}$. In the tip-to-tail triangle the resultant faces the $120^\circ$ angle at the joint, and the $8.0\unit{N}$ side faces the angle $\alpha$ between $\vec R$ and the $5.0\unit{N}$ force, so the law of sines gives $\sin\alpha = 8.0\sin120^\circ/11.36 \approx 0.610$, $\alpha \approx 37.6^\circ$. Check with components, taking $x$ along the first force: $\vec R = (5.0 + 8.0\cos60^\circ,\ 8.0\sin60^\circ) = (9.0, 6.93)\unit{N}$, whose length is $11.4\unit{N}$ and whose angle is $\arctan(6.93/9.0) \approx 37.6^\circ$.

**Example 3: crossing a river.** A boat heads due north at $3.0\unit{m/s}$ relative to the water while the current flows east at $1.2\unit{m/s}$. Its velocity relative to the bank is the sum, of magnitude $\sqrt{3.0^2 + 1.2^2} \approx 3.23\unit{m/s}$, pointing $\arctan(1.2/3.0) \approx 21.8^\circ$ east of north. This is the addition of velocities treated in [relative motion](../../mechanics/kinematics/relative-motion.md).

## Common mistakes

- **Adding magnitudes.** $|\vec A + \vec B| = A + B$ only for parallel vectors; in general the sum is shorter.
- **Reversing a difference.** $\vec B - \vec A = -(\vec A - \vec B)$ points the other way; a displacement is "final minus initial".
- **Joining arrows the wrong way.** In the tip-to-tail rule the second arrow starts at the *tip* of the first; joining tail to tail and drawing the line between the tips gives the difference, not the sum.
- **Forgetting the sign of the scalar.** $-2\vec A$ is twice as long as $\vec A$ and points the other way; its magnitude is $2A$, not $-2A$.
- **Ignoring where a force acts.** For the net force on a body, forces add as free vectors. Their points of application still matter for rotation: two equal and opposite forces sum to zero but can exert a [torque](../../mechanics/angular-momentum/torque.md).

## Where it is used

Addition and scaling are the ground floor of vector algebra. [Components](vector-components.md) turn them into arithmetic on lists of numbers. The [net force](../../mechanics/newtonian-dynamics/newtons-laws.md) on a body is the vector sum of the forces on it, the [centre of mass](../../mechanics/newtonian-dynamics/center-of-mass.md) is a weighted sum of position vectors, and velocities seen from moving frames add as in [relative motion](../../mechanics/kinematics/relative-motion.md). The [dot product](dot-product.md) and [cross product](cross-product.md) are built to be compatible with these operations: both distribute over sums and both scale with a scalar factor.
