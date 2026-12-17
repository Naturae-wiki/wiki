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
aliases: [somma di vettori, prodotto di un vettore per uno scalare]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Vectors are added geometrically, by placing arrows one after the other. This is the rule obeyed by displacements, and every physical vector follows it.

## Tip-to-tail rule

To form $\vec A + \vec B$, draw $\vec A$, then draw $\vec B$ starting from the tip of $\vec A$. The sum, or **resultant**, goes from the tail of $\vec A$ to the tip of $\vec B$.

Drawing the two vectors from the same point and completing the parallelogram gives the same result: the sum is the diagonal. This is the **parallelogram rule**.

![Tip-to-tail and parallelogram constructions of $\vec A + \vec B$: both give the same diagonal, which shows that $\vec A + \vec B = \vec B + \vec A$.](../../../figures/geometry/vector-algebra/vector-addition.svg)

## Properties

For any vectors $\vec A$, $\vec B$, $\vec C$:

$$
\vec A + \vec B = \vec B + \vec A, \qquad (\vec A + \vec B) + \vec C = \vec A + (\vec B + \vec C), \qquad \vec A + \vec 0 = \vec A
$$

The first property (commutativity) follows from the two halves of the parallelogram. The second (associativity) means that a chain of displacements can be added in any grouping.

## Subtraction

Subtracting a vector means adding its opposite:

$$
\vec A - \vec B = \vec A + (-\vec B)
$$

Geometrically, if $\vec A$ and $\vec B$ are drawn from the same point, $\vec A - \vec B$ is the arrow from the tip of $\vec B$ to the tip of $\vec A$. This is how a [displacement](../../mechanics/kinematics/position-and-displacement.md) is obtained from two position vectors.

## Multiplication by a scalar

For a real number $c$, the vector $c\vec A$ has magnitude $|c|\,A$. It points along $\vec A$ if $c > 0$ and opposite to it if $c < 0$. Scalar multiplication distributes over sums:

$$
c(\vec A + \vec B) = c\vec A + c\vec B, \qquad (c + d)\vec A = c\vec A + d\vec A
$$

These rules make the set of vectors a [vector space](../../algebra/linear-algebra/vector-spaces.md).

## Magnitude of a sum

Magnitudes do not add in general. From the law of cosines, if $\theta$ is the angle between $\vec A$ and $\vec B$ drawn tail-to-tail,

$$
|\vec A + \vec B|^2 = A^2 + B^2 + 2AB\cos\theta
$$

so $|\vec A + \vec B| \le A + B$ (the **triangle inequality**), with equality only when the vectors point the same way.

**Example.** A hiker walks $3.0\unit{km}$ east and then $4.0\unit{km}$ north. The angle between the two legs is $90^\circ$, so the distance from the start is $\sqrt{3.0^2 + 4.0^2} = 5.0\unit{km}$, not $7.0\unit{km}$.
