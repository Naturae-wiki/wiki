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
aliases: [vettori]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **vector** is a quantity that has both a size and a direction, such as a displacement, a velocity or a force. A **scalar** has only a size: mass, time, temperature and energy are scalars.

## Geometric picture

A vector is drawn as an arrow. Its length represents the **magnitude** and the arrow points in the **direction**. Two arrows with the same length and the same direction represent the same vector, wherever they are drawn: a vector does not carry a fixed starting point.

We write vectors in bold or with an arrow, $\vec A$, and the magnitude as $|\vec A|$ or simply $A$. The magnitude is a non-negative scalar with the units of the quantity: a displacement of $3\unit{m}$ towards the north has magnitude $3\unit{m}$.

![Three arrows with the same length and direction drawn at different places all represent the same vector $\vec A$; the fourth arrow, $-\vec A$, has the same magnitude and the opposite direction.](../../../figures/geometry/vector-algebra/equal-vectors.svg)

## Special vectors

- The **zero vector** $\vec 0$ has magnitude zero and no defined direction.
- The **opposite** of $\vec A$, written $-\vec A$, has the same magnitude and the opposite direction.
- A **unit vector** has magnitude 1 and no units; it only describes a direction. The unit vector along $\vec A$ is $\vers{A} = \vec A / A$.

## Why the distinction matters

The rules for combining vectors are not the rules for numbers. Walking $3\unit{m}$ east and then $4\unit{m}$ north leaves you $5\unit{m}$ from the start, not $7\unit{m}$: magnitudes do not simply add. The algebra of vectors, [addition](vector-addition.md), [components](vector-components.md), the [dot product](dot-product.md) and the [cross product](cross-product.md), is built so that physical laws written with vectors hold in every orientation of the axes. A law such as $\vec F = m\vec a$ says the same thing whichever way the coordinate axes point; only the numbers describing $\vec F$ and $\vec a$ change.

## Physical vectors and their behaviour under rotation

Not every list of three numbers is a physical vector. A vector is defined by how it behaves when the axes are rotated: its components change in the same way as the components of a displacement. A list such as (price, weight, volume) does not transform this way and is not a vector. This rule is made precise with [Cartesian tensors](../vector-and-tensor-calculus/cartesian-tensors.md).
