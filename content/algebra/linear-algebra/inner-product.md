---
id: algebra/linear-algebra/inner-product
title: Inner product
summary: A bilinear or sesquilinear pairing of vectors that defines lengths, angles and orthogonality.
prerequisites: [algebra/linear-algebra/bases-and-dimension]
tags: [linear-algebra, inner-product, orthogonality]
aliases: [prodotto scalare, prodotto interno]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

An inner product adds geometry to a [vector space](vector-spaces.md): with it we can speak of the length of a vector and of the angle between two vectors. It generalizes the dot product of ordinary three-dimensional vectors.

## Definition

An inner product on a complex vector space $V$ assigns to every pair $\vec u, \vec v$ a complex number $\langle \vec u, \vec v\rangle$ such that, for all $\vec u,\vec v,\vec w\in V$ and $a,b\in\mathbb{C}$:

- conjugate symmetry: $\langle \vec u,\vec v\rangle = \overline{\langle \vec v,\vec u\rangle}$;
- linearity in the second argument: $\langle \vec u, a\vec v + b\vec w\rangle = a\langle\vec u,\vec v\rangle + b\langle\vec u,\vec w\rangle$ (hence conjugate-linear in the first);
- positivity: $\langle\vec v,\vec v\rangle \ge 0$, with equality only for $\vec v=\vec 0$.

On a real space the conjugation is dropped and the product is symmetric and bilinear. The standard examples are $\langle\vec u,\vec v\rangle = \sum_i \overline{u_i}\,v_i$ on $\mathbb{C}^n$ and $\langle f,g\rangle = \int_a^b \overline{f(x)}\,g(x)\,\dd x$ on functions. Linearity in the second slot is the convention of quantum mechanics; mathematicians often choose the first.

## Norm, angle, orthogonality

The norm (length) is $\|\vec v\| = \sqrt{\langle\vec v,\vec v\rangle}$. Two vectors are orthogonal if $\langle\vec u,\vec v\rangle = 0$. The Cauchy–Schwarz inequality
$$
|\langle\vec u,\vec v\rangle| \le \|\vec u\|\,\|\vec v\|
$$
holds in every inner-product space. In a real space it allows defining the angle $\theta$ by $\langle\vec u,\vec v\rangle = \|\vec u\|\,\|\vec v\|\cos\theta$. It also implies the triangle inequality $\|\vec u+\vec v\| \le \|\vec u\|+\|\vec v\|$.

## Orthonormal bases

A [basis](bases-and-dimension.md) $\{\vec e_i\}$ is orthonormal if $\langle\vec e_i,\vec e_j\rangle = \delta_{ij}$, equal to $1$ for $i=j$ and $0$ otherwise. Components then come from simple projections: if $\vec v = \sum_i v^i\vec e_i$, then
$$
v^i = \langle\vec e_i,\vec v\rangle,\qquad \|\vec v\|^2 = \sum_i |v^i|^2 .
$$
Any basis can be turned into an orthonormal one by the Gram–Schmidt procedure: subtract from each vector its projections on the previous ones, then normalize.

The figure carries out the procedure in $\mathbb{R}^2$ with the ordinary dot product. Starting from $\vec v_1 = (3,1)$ and $\vec v_2 = (2,2)$, normalizing gives $\vec e_1 = (3,1)/\sqrt{10}$. The projection of $\vec v_2$ on $\vec e_1$ has length $\langle \vec e_1, \vec v_2\rangle = 8/\sqrt{10} \approx 2.53$; removing it leaves $\vec w_2 = (-0.4, 1.2)$, which is orthogonal to $\vec e_1$, and normalizing $\vec w_2$ gives $\vec e_2 \approx (-0.316, 0.949)$.

![Gram–Schmidt in the plane: v1 = (3, 1) is normalized to e1; the projection of v2 = (2, 2) on e1, of length 2.53, is subtracted, leaving w2 = (−0.4, 1.2) at a right angle to e1; normalizing w2 gives e2. Both e1 and e2 end on the unit circle](../../../figures/algebra/linear-algebra/gram-schmidt.svg)

**Example.** In $\mathbb{C}^2$ take $\vec u = (1, i)$ and $\vec v = (1, 2)$. Then $\langle\vec u,\vec v\rangle = \overline{1}\cdot 1 + \overline{i}\cdot 2 = 1 - 2i$, $\|\vec u\|^2 = 1 + 1 = 2$, $\|\vec v\|^2 = 1+4 = 5$. Check Cauchy–Schwarz: $|1-2i| = \sqrt5 \approx 2.236 \le \sqrt{10}\approx 3.162$.

## Use in physics

Quantum probabilities are squared magnitudes of inner products: for normalized states, $|\langle\phi,\psi\rangle|^2$ is the probability of finding the system in state $\phi$ when it is prepared in $\psi$. In mechanics, work is the inner product of force and displacement. Operators compatible with the inner product are the subject of [Hermitian, unitary and orthogonal matrices](hermitian-unitary-orthogonal-matrices.md).
