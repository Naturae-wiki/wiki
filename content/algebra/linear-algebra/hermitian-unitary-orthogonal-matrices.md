---
id: algebra/linear-algebra/hermitian-unitary-orthogonal-matrices
title: Hermitian, unitary and orthogonal matrices
summary: Matrices equal to their adjoint, preserving the inner product, or real and length-preserving; central to quantum theory.
prerequisites: [algebra/linear-algebra/inner-product, algebra/linear-algebra/linear-operators]
tags: [linear-algebra, hermitian, unitary, orthogonal]
aliases: ["matrici hermitiane, unitarie e ortogonali", matrici hermitiane, matrici unitarie]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Three families of matrices are tied to the [inner product](inner-product.md): Hermitian matrices, which represent observables; unitary matrices, which preserve lengths and angles in complex spaces; and orthogonal matrices, their real counterpart.

## The adjoint

For a matrix $A$ with entries $A_{ij}$, the adjoint (Hermitian conjugate) $A^\dagger$ has entries $(A^\dagger)_{ij}=\overline{A_{ji}}$: transpose and complex-conjugate. For the standard inner product on $\mathbb{C}^n$ it is characterized by
$$
\langle \vec u, A\vec v\rangle = \langle A^\dagger\vec u,\vec v\rangle
$$
for all $\vec u,\vec v$. Also $(AB)^\dagger=B^\dagger A^\dagger$. For real matrices the adjoint is just the transpose $A^T$.

## Hermitian matrices

A matrix is Hermitian if $A^\dagger=A$ (real symmetric matrices are the real case). Their eigenvalues are real: if $A\vec v=\lambda\vec v$ with $\vec v\ne\vec 0$, then $\lambda\langle\vec v,\vec v\rangle=\langle\vec v,A\vec v\rangle=\langle A\vec v,\vec v\rangle=\bar\lambda\langle\vec v,\vec v\rangle$, so $\lambda=\bar\lambda$. Eigenvectors for different eigenvalues are orthogonal. Observables of quantum mechanics are Hermitian, which guarantees real measurement outcomes.

**Example.** The Pauli matrix $\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$ satisfies $\sigma_y^\dagger=\sigma_y$. Its eigenvalues solve $\lambda^2-1=0$, so $\lambda=\pm1$, with eigenvectors $(1,i)$ and $(1,-i)$. Check: $\sigma_y(1,i)=(-i\cdot i,\ i\cdot1)=(1,i)$, and the inner product $\langle(1,i),(1,-i)\rangle=1+\overline{i}\,(-i)=1+(-i)(-i)=1-1=0$.

## Unitary and orthogonal matrices

A matrix is unitary if $U^\dagger U=I$, i.e. $U^{-1}=U^\dagger$. Equivalent statements: $U$ preserves inner products, $\langle U\vec u,U\vec v\rangle=\langle\vec u,\vec v\rangle$, so it preserves norms; its columns form an orthonormal basis. All eigenvalues have modulus $1$ and $|\det U|=1$. Unitary operators describe time evolution and symmetries in quantum mechanics, because probabilities must stay normalized.

A real matrix with $O^TO=I$ is orthogonal. Then $\det O=\pm1$; $\det O=+1$ corresponds to a rotation, $\det O=-1$ to a reflection (possibly combined with a rotation). The matrix $R_\theta$ in [linear operators](linear-operators.md) is orthogonal.

**Example.** The matrix $U=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ is real and symmetric, hence also Hermitian. We have $U^\dagger U=\frac12\begin{pmatrix}2&0\\0&2\end{pmatrix}=I$, so it is unitary (indeed orthogonal), with $\det U=-1$: a reflection. Its eigenvalues are $\pm1$, both of modulus $1$.

## Why they matter

The three classes are related by exponentiation: if $H$ is Hermitian then $e^{iH}$ is unitary, and if $K$ is real antisymmetric then $e^{K}$ is orthogonal. In a basis-independent way, Hermitian operators are the ones diagonalizable by unitary changes of basis, which is the content of the [spectral theorem](spectral-theorem.md).
