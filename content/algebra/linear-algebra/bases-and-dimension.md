---
id: algebra/linear-algebra/bases-and-dimension
title: Bases and dimension
summary: Linearly independent spanning sets of a vector space and the number of vectors they contain.
prerequisites: [algebra/linear-algebra/vector-spaces]
tags: [linear-algebra, basis, dimension]
aliases: [basi e dimensione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A basis lets us describe every vector in a [vector space](vector-spaces.md) by a short list of numbers. The number of vectors needed is a property of the space itself, called its dimension.

## Span and linear independence

Given vectors $\vec v_1, \dots, \vec v_k$ in a vector space $V$ over $\mathbb{F}$, a linear combination is $c_1\vec v_1 + \dots + c_k\vec v_k$ with $c_i \in \mathbb{F}$. Their span is the set of all linear combinations; it is a subspace of $V$.

The vectors are linearly independent if the only solution of
$$
c_1\vec v_1 + c_2\vec v_2 + \dots + c_k\vec v_k = \vec 0
$$
is $c_1 = \dots = c_k = 0$. Otherwise at least one vector is a combination of the others and is redundant.

## Basis and coordinates

A basis of $V$ is a set $\{\vec e_1,\dots,\vec e_n\}$ that is linearly independent and spans $V$. Then every $\vec v \in V$ can be written as
$$
\vec v = \sum_{i=1}^n v^i\,\vec e_i
$$
in exactly one way. The numbers $v^i$ are the components (coordinates) of $\vec v$ in this basis. Uniqueness follows from independence: if two expansions with coefficients $v^i$ and $w^i$ were equal, their difference would be a vanishing linear combination with coefficients $v^i - w^i$, which must all be zero.

The standard basis of $\mathbb{R}^3$ is $\uI, \uJ, \uK$, but many other bases exist, and components change when the basis does.

## Dimension

All bases of a given space $V$ contain the same number of vectors; this number is the dimension $\dim V$. (The reason: more than $n$ vectors in an $n$-dimensional space must be dependent, and fewer than $n$ cannot span.) Examples: $\dim\mathbb{R}^n = n$; $\mathbb{C}^n$ has dimension $n$ over $\mathbb{C}$ but $2n$ over $\mathbb{R}$; polynomials of degree at most $n$ have dimension $n+1$ with basis $1, x, \dots, x^n$. Spaces of functions are typically infinite-dimensional.

**Example.** Are $\vec a = (1,1,0)$, $\vec b = (0,1,1)$, $\vec c = (1,0,1)$ a basis of $\mathbb{R}^3$? Solve $c_1\vec a + c_2\vec b + c_3\vec c = \vec 0$. This gives $c_1 + c_3 = 0$, $c_1 + c_2 = 0$, $c_2 + c_3 = 0$. The first two give $c_3 = c_2$, and the third then gives $2c_2 = 0$, so $c_2 = c_3 = 0$ and $c_1 = 0$. They are independent, and three independent vectors in a 3-dimensional space form a basis. The vector $(2,3,1)$ has components $c_1 = 2$, $c_2 = 1$, $c_3 = 0$: indeed $2(1,1,0) + 1(0,1,1) = (2,3,1)$.

The figure draws this example. On the left are the three basis vectors; on the right the vector $(2,3,1)$ is reached by following $\vec a$ twice and then $\vec b$ once, while $\vec c$ is not needed because its component is $0$. The same arrow has components $(2,3,1)$ in the standard basis and $(2,1,0)$ in the basis $\vec a, \vec b, \vec c$.

![Left: the basis vectors a = (1, 1, 0), b = (0, 1, 1) and c = (1, 0, 1) drawn from the origin in a 3D view. Right: the vector v = (2, 3, 1) obtained tip to tail as a + a + b, so its components in this basis are 2, 1, 0](../../../figures/algebra/linear-algebra/basis-coordinates.svg)

## Use in physics

Choosing coordinates in mechanics, or choosing a set of basis states in quantum mechanics (for example spin up and spin down for a two-level system, dimension $2$), is choosing a basis. The dimension counts the independent degrees of freedom. Changes of basis are handled by [linear operators](linear-operators.md), and lengths and angles require an [inner product](inner-product.md).
