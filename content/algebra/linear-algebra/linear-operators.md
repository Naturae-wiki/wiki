---
id: algebra/linear-algebra/linear-operators
title: Linear operators
summary: Linear maps between vector spaces and their representation as matrices in a chosen basis.
prerequisites: [algebra/linear-algebra/bases-and-dimension]
tags: [linear-algebra, operators, matrices]
aliases: [operatori lineari]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A linear operator is a function between vector spaces that respects addition and scaling. Once [bases](bases-and-dimension.md) are chosen, it becomes a matrix, and composition of operators becomes matrix multiplication.

## Definition

A map $A: V \to W$ between vector spaces over the same field is linear if for all $\vec u,\vec v\in V$ and scalars $a,b$
$$
A(a\vec u + b\vec v) = a\,A\vec u + b\,A\vec v .
$$
In particular $A\vec 0 = \vec 0$. When $W = V$ we call $A$ a linear operator on $V$. Rotations, projections, reflections, differentiation $\dd/\dd x$ on polynomials and multiplication by $x$ on functions are all linear. The map $\vec v \mapsto \vec v + \vec c$ with $\vec c\neq\vec 0$ is not.

## Matrix representation

Let $\{\vec e_j\}$ be a basis of $V$ (dimension $n$) and $\{\vec f_i\}$ a basis of $W$ (dimension $m$). Since $A\vec e_j \in W$ it can be expanded: $A\vec e_j = \sum_i A_{ij}\,\vec f_i$. The $m\times n$ array $A_{ij}$ is the matrix of $A$: column $j$ holds the components of the image of $\vec e_j$. For $\vec v = \sum_j v^j\vec e_j$, linearity gives
$$
(A\vec v)^i = \sum_j A_{ij}\,v^j ,
$$
the ordinary matrix–vector product. Composition corresponds to the matrix product, $(BA)_{ik} = \sum_j B_{ij}A_{jk}$, which in general is not commutative.

## Change of basis

If a new basis of $V$ is $\vec e'_j = \sum_i S_{ij}\vec e_i$ with $S$ invertible, the matrix of an operator $A$ on $V$ in the new basis is
$$
A' = S^{-1} A\, S .
$$
Matrices related this way are called similar; they represent the same operator. Quantities that do not depend on the basis, such as the trace $\operatorname{tr}A = \sum_i A_{ii}$ and the determinant $\det A$, are properties of the operator itself.

**Example.** Let $R_\theta$ rotate vectors of $\mathbb{R}^2$ counterclockwise by $\theta$. It sends $\vec e_1 = (1,0)$ to $(\cos\theta,\sin\theta)$ and $\vec e_2=(0,1)$ to $(-\sin\theta,\cos\theta)$, so
$$
R_\theta = \begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}.
$$
For $\theta = 90^\circ$ this is $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, which sends $(2,1)$ to $(-1,2)$. Check of a limit: $\theta\to0$ gives the identity matrix, and $\det R_\theta = \cos^2\theta+\sin^2\theta = 1$ for every $\theta$.

## Kernel and image

The kernel $\ker A = \{\vec v : A\vec v=\vec 0\}$ and the image $\operatorname{im}A = \{A\vec v\}$ are subspaces, and the rank–nullity theorem states $\dim\ker A + \dim\operatorname{im}A = \dim V$. An operator on a finite-dimensional space is invertible exactly when its kernel is $\{\vec 0\}$, that is when $\det A \ne 0$.

## Use in physics

Observables in quantum mechanics are operators, symmetry transformations such as rotations are operators, and linearized equations of motion for coupled oscillators are matrix equations. Their special directions are found through [eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md).
