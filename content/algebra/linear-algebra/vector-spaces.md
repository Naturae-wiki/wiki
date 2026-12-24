---
id: algebra/linear-algebra/vector-spaces
title: Vector spaces
summary: Sets closed under addition and scalar multiplication, the stage on which linear algebra and quantum states live.
prerequisites: []
tags: [linear-algebra, vector-spaces, quantum-mechanics]
aliases: [spazi vettoriali, spazio vettoriale]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A vector space is a collection of objects that can be added together and multiplied by numbers, with the usual rules of arithmetic holding. Arrows in space are the model case, but the definition covers many other things: lists of numbers, polynomials, functions, and the state vectors of quantum mechanics.

## Definition

A vector space $V$ over a field $\mathbb{F}$ (here $\mathbb{R}$ or $\mathbb{C}$) is a set with two operations: addition $\vec u + \vec v \in V$ and scalar multiplication $c\,\vec v \in V$ for $c \in \mathbb{F}$. For all $\vec u, \vec v, \vec w \in V$ and $a, b \in \mathbb{F}$ the following axioms must hold:

- addition is commutative and associative: $\vec u + \vec v = \vec v + \vec u$ and $(\vec u + \vec v) + \vec w = \vec u + (\vec v + \vec w)$;
- there is a zero vector $\vec 0$ with $\vec v + \vec 0 = \vec v$, and every $\vec v$ has an inverse $-\vec v$ with $\vec v + (-\vec v) = \vec 0$;
- scalar multiplication is compatible: $a(b\,\vec v) = (ab)\,\vec v$ and $1\,\vec v = \vec v$;
- it distributes over both kinds of addition: $a(\vec u + \vec v) = a\vec u + a\vec v$ and $(a+b)\vec v = a\vec v + b\vec v$.

Closure is the key point: sums and scalar multiples never leave the set.

## Examples

- $\mathbb{R}^n$: columns of $n$ real numbers, added and scaled entry by entry. The displacements of [position and displacement](../../mechanics/kinematics/position-and-displacement.md) form $\mathbb{R}^3$.
- $\mathbb{C}^n$: the same with complex entries and complex scalars.
- Polynomials of degree at most $n$, with the usual addition and scaling of coefficients.
- Real functions on an interval, added pointwise: $(f+g)(x) = f(x) + g(x)$.

Not every set of "arrows" qualifies. The set of unit vectors in $\mathbb{R}^3$ is not a vector space, since $\vec v + \vec v$ has length $2$.

## Subspaces

A subset $W \subseteq V$ is a subspace if it is itself a vector space under the same operations. It is enough to check that $\vec 0 \in W$ and that $a\vec u + b\vec v \in W$ whenever $\vec u, \vec v \in W$. A plane through the origin in $\mathbb{R}^3$ is a subspace; the same plane shifted off the origin is not, because it does not contain $\vec 0$.

The same test is easiest to see one dimension lower, in the plane $\mathbb{R}^2$. The figure compares a line through the origin, where the sum of two vectors on the line stays on it, with a parallel line shifted off the origin, where the sum of $\vec u = (-2, 0.5)$ and $\vec v = (1, 2)$ is $(-1, 2.5)$ and lands off the line. The third panel shows why the unit vectors fail as well: $\vec v + \vec v$ has length $2$.

![Three panels in the plane. A line through the origin contains u, v and u + v, so it is closed under addition. A parallel line shifted off the origin contains u and v but not u + v, nor the origin. A unit vector v added to itself gives a vector of length 2, outside the unit circle](../../../figures/algebra/linear-algebra/subspace-closure.svg)

**Example.** In $\mathbb{R}^3$ let $W = \{(x,y,z) : x + y + z = 0\}$. Take $\vec u = (1,-1,0)$ and $\vec v = (0,2,-2)$, both in $W$. Then $2\vec u + 3\vec v = (2,-2,0) + (0,6,-6) = (2,4,-6)$, and $2+4-6 = 0$, so the combination stays in $W$, as closure demands.

## Use in physics

The superposition principle is linear algebra in disguise: solutions of a linear equation (waves, small oscillations, the Schrödinger equation) form a vector space, so a sum of solutions is a solution. In quantum mechanics the state of a system is a vector in a complex vector space, and the fact that $\alpha\,\vec u + \beta\,\vec v$ is again a valid state is exactly the closure axiom. See [bases and dimension](bases-and-dimension.md) for how such spaces are given coordinates.
