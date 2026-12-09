---
id: algebra/linear-algebra/eigenvalues-and-eigenvectors
title: Eigenvalues and eigenvectors
summary: Vectors that an operator only rescales, and the scale factors, found from the characteristic equation.
prerequisites: [algebra/linear-algebra/linear-operators]
tags: [linear-algebra, eigenvalues, characteristic-equation]
aliases: [autovalori e autovettori]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Most vectors change direction when a [linear operator](linear-operators.md) acts on them. Eigenvectors are the exceptions: the operator only stretches or shrinks them, and the factor is the eigenvalue.

## Definition

Let $A$ be a linear operator on a vector space $V$ over $\mathbb{C}$ (or a square matrix). A nonzero vector $\vec v$ is an eigenvector of $A$ with eigenvalue $\lambda$ if
$$
A\vec v = \lambda\,\vec v .
$$
The zero vector is excluded by definition, though $\lambda=0$ is allowed. Any nonzero multiple of an eigenvector is again an eigenvector, and the eigenvectors for a given $\lambda$, together with $\vec 0$, form a subspace called the eigenspace.

## The characteristic equation

Rewrite the definition as $(A-\lambda I)\vec v=\vec 0$, where $I$ is the identity. A nonzero solution exists only if $A-\lambda I$ is not invertible, that is
$$
\det(A-\lambda I) = 0 .
$$
For an $n\times n$ matrix the left side is a polynomial of degree $n$ in $\lambda$, the characteristic polynomial. Over $\mathbb{C}$ it has $n$ roots counted with multiplicity, so eigenvalues always exist. Two facts follow from the polynomial's coefficients: the sum of the eigenvalues equals $\operatorname{tr}A$ and their product equals $\det A$. Similar matrices share the same characteristic polynomial, so eigenvalues belong to the operator, not to the basis.

## Worked example

Take
$$
A = \begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$
Then $\det(A-\lambda I) = (2-\lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = (\lambda-1)(\lambda-3)$, so $\lambda_1=1$ and $\lambda_2=3$. Check: the sum is $4=\operatorname{tr}A$ and the product is $3=\det A$.

For $\lambda_1=1$: $(A-I)\vec v = \begin{pmatrix}1&1\\1&1\end{pmatrix}\vec v=\vec 0$ gives $v_1=-v_2$, so $\vec v_1 = (1,-1)$. For $\lambda_2=3$: $\begin{pmatrix}-1&1\\1&-1\end{pmatrix}\vec v=\vec 0$ gives $v_1=v_2$, so $\vec v_2=(1,1)$. Verification: $A(1,1) = (3,3) = 3\,(1,1)$.

## Subtleties

Eigenvalues of a real matrix can be complex: the rotation matrix of angle $\theta$ has $\lambda = e^{\pm i\theta}$ and no real eigenvector unless $\theta$ is a multiple of $\pi$. A repeated root may have fewer independent eigenvectors than its multiplicity; for instance $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ has $\lambda=1$ twice but only the eigenvector $(1,0)$. Eigenvectors belonging to distinct eigenvalues are always linearly independent.

## Use in physics

The stationary states of a quantum system are eigenvectors of the Hamiltonian, with the energies as eigenvalues; the measurable values of an observable are the eigenvalues of its operator. Normal modes of coupled oscillators are eigenvectors of a matrix, and the mode frequencies come from its eigenvalues. Collecting enough eigenvectors into a basis is the topic of [diagonalization](diagonalization.md).
