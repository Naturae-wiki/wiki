---
id: geometry/vector-algebra/vectors
title: "Vectors"
summary: "Quantities with magnitude and direction, their geometric representation and the difference from scalars."
prerequisites: []
tags: [vectors, scalars]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Vector Notation\": vectors versus scalars, magnitude and direction."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.1 \"Vector Addition and Subtraction: Graphical Methods\": vectors and scalars."
  - title: "Euclidean vector"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Euclidean_vector"
    license: "CC-BY-SA-4.0"
    note: "Free and bound vectors, zero and unit vectors, etymology, transformation of components under a change of basis, pseudovectors."
aliases: [vettori, vettore, grandezze vettoriali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **vector** is a quantity that has both a size and a direction, such as a displacement, a velocity or a force. A **scalar** has only a size: mass, time, temperature and energy are scalars. The name comes from the Latin *vector*, "carrier", from *vehere*, "to carry": the prototype is a displacement, which carries a point from one place to another. The picture to keep in mind is an arrow. Saying "the force is $10\unit{N}$" leaves out half of the information; saying "$10\unit{N}$ pointing straight down" gives all of it. Vectors are the language in which almost every law of mechanics and electromagnetism is written, so it pays to be precise about what they are and how they behave.

## Geometric picture

A vector is drawn as an arrow. Its length represents the **magnitude** and the arrow points in the **direction**. Two arrows with the same length and the same direction represent the same vector, wherever they are drawn: a vector does not carry a fixed starting point. Such vectors are called **free vectors**. Sliding an arrow parallel to itself does not change the vector it represents.

![Three arrows with the same length and direction drawn at different places all represent the same vector $\vec A$; the fourth arrow, $-\vec A$, has the same magnitude and the opposite direction.](../../../figures/geometry/vector-algebra/equal-vectors.svg)

The figure makes the point: the three blue arrows sit in different places but are one and the same vector $\vec A$, while the red arrow, equally long but reversed, is a different vector, $-\vec A$.

Some quantities are tied to a point. The [position vector](../../mechanics/kinematics/position-and-displacement.md) always starts at the chosen origin, and a force acts at a definite point of a body. These are sometimes called **bound vectors**: the arrow itself is still a vector, but where it is applied carries extra physical information, which matters for instance when computing torques.

## Notation and precise statement

We write vectors in bold or with an arrow, $\vec A$, and the magnitude as $|\vec A|$ or simply $A$. The magnitude is a non-negative scalar with the units of the quantity: a displacement of $3\unit{m}$ towards the north has magnitude $3\unit{m}$, and a velocity of $20\unit{m/s}$ eastward has magnitude $20\unit{m/s}$. The direction has no units.

Precisely, a physical vector is a quantity that

1. has a magnitude (with units) and a direction in space;
2. combines with others of the same kind by the head-to-tail, or parallelogram, rule of [vector addition](vector-addition.md), and can be multiplied by a scalar;
3. keeps its meaning when the coordinate axes are rotated, its components changing in a definite way described below.

The first two points make the set of vectors a *vector space* in the sense of [linear algebra](../../algebra/linear-algebra/vector-spaces.md); the third is what makes an abstract vector a physical one.

## Special vectors

- The **zero vector** $\vec 0$ has magnitude zero and no defined direction. Adding it to any vector leaves the vector unchanged.
- The **opposite** of $\vec A$, written $-\vec A$, has the same magnitude and the opposite direction, so that $\vec A + (-\vec A) = \vec 0$.
- A **unit vector** has magnitude 1 and no units; it only describes a direction. The unit vector along a non-zero $\vec A$ is $\vers{A} = \vec A / A$, and then $\vec A = A\,\vers{A}$: magnitude times direction. The zero vector has no unit vector, because it has no direction.

## Why magnitudes do not simply add

Walking $3\unit{m}$ east and then $4\unit{m}$ north leaves you $5\unit{m}$ from the start, not $7\unit{m}$. In general, place $\vec B$ at the tip of $\vec A$, with an angle $\theta$ between their directions. The two arrows and their sum $\vec A + \vec B$ form a triangle whose interior angle opposite the sum is $\pi - \theta$. The law of cosines gives

$$
|\vec A + \vec B|^2 = A^2 + B^2 - 2AB\cos(\pi-\theta) = A^2 + B^2 + 2AB\cos\theta
$$

Since $-1 \le \cos\theta \le 1$, the magnitude of the sum lies between $|A - B|$ and $A + B$. This is the **triangle inequality**, $|\vec A + \vec B| \le A + B$: magnitudes add like numbers only when the two vectors point the same way.

**Check of the limits.** For $\theta = 0$ the formula gives $(A + B)^2$, ordinary addition. For $\theta = \pi$ it gives $(A - B)^2$, the vectors partly cancel. For $\theta = 90^\circ$ it reduces to Pythagoras' theorem, $A^2 + B^2$. Each term has the dimensions of the quantity squared, so the formula only makes sense when $\vec A$ and $\vec B$ are of the same kind: adding a force to a velocity is as meaningless for vectors as for scalars.

## Worked examples

**A walk.** For the walk above, $A = 3\unit{m}$, $B = 4\unit{m}$ and $\theta = 90^\circ$, so the resultant has magnitude $\sqrt{9 + 16} = 5\unit{m}$, at an angle $\arctan(4/3) \approx 53.1^\circ$ north of east. Its unit vector, with $x$ east and $y$ north, is $(3/5, 4/5) = (0.6, 0.8)$, which indeed has length $\sqrt{0.36 + 0.64} = 1$. If instead the second leg made an angle of $60^\circ$ with the first, the distance from the start would be $\sqrt{9 + 16 + 2\cdot 3\cdot 4\cdot 0.5} = \sqrt{37} \approx 6.08\unit{m}$.

**Rotating the axes.** With $x$ east and $y$ north, the same displacement has components $(3, 4)\unit{m}$. Rotate the axes by $\varphi = 30^\circ$ anticlockwise. The new components are

$$
A'_x = A_x\cos\varphi + A_y\sin\varphi, \qquad A'_y = -A_x\sin\varphi + A_y\cos\varphi
$$

which gives $A'_x \approx 4.60\unit{m}$ and $A'_y \approx 1.96\unit{m}$. The numbers changed, but $\sqrt{4.60^2 + 1.96^2} = 5.00\unit{m}$: the magnitude, and the arrow itself, did not.

## Physical vectors and their behaviour under rotation

The example shows the defining property. A law such as $\vec F = m\vec a$ says the same thing whichever way the coordinate axes point; only the numbers describing $\vec F$ and $\vec a$ change, and they change in the same way on both sides. This is why laws are written with vectors.

Not every list of three numbers is a physical vector. A vector is defined by how it behaves when the axes are rotated: its components change in the same way as the components of a displacement, by the formulas above. A list such as (price, weight, volume) of a product does not transform this way and is not a vector; nor are the length, width and height of a box, which do not change when the axes turn. The rule is made precise with [Cartesian tensors](../vector-and-tensor-calculus/cartesian-tensors.md).

## Common mistakes

- **Having a direction is not enough.** Electric current in a wire flows "one way", but currents meeting at a junction add as plain numbers, not as arrows; the current is a scalar (the current *density* is a vector). Large rotations of a rigid body have an axis and an angle, but two of them performed in different orders give different results, so they do not add like vectors.
- **Writing a vector equal to a scalar.** $\vec v = 5\unit{m/s}$ is wrong; write $v = 5\unit{m/s}$ or give the direction too.
- **Adding magnitudes.** $|\vec A + \vec B| = A + B$ only for parallel vectors.
- **Forgetting reflections.** Under a mirror reflection some vector-like quantities, such as angular velocity and the magnetic field, behave differently from displacements; they are *axial vectors* or pseudovectors, discussed with the [cross product](cross-product.md#axial-vectors).

## Where it fits

This page needs no prerequisites. The algebra of vectors is developed in [addition and scalar multiplication](vector-addition.md), [components](vector-components.md), the [dot product](dot-product.md), the [cross product](cross-product.md) and [triple products](triple-products.md); vectors that change with time are treated in [vector functions of a scalar](vector-functions-of-a-scalar.md). In mechanics they describe [position and displacement](../../mechanics/kinematics/position-and-displacement.md), [velocity](../../mechanics/kinematics/velocity.md) and [acceleration](../../mechanics/kinematics/acceleration.md), and vector fields such as the [gradient](../vector-and-tensor-calculus/gradient.md) build on the same idea.
