---
id: algebra/linear-algebra/spectral-theorem
title: Spectral theorem
summary: A Hermitian or normal operator on a finite-dimensional space has an orthonormal eigenbasis and a spectral decomposition.
prerequisites: [algebra/linear-algebra/diagonalization, algebra/linear-algebra/hermitian-unitary-orthogonal-matrices]
tags: [linear-algebra, spectral-theorem, projectors]
aliases: [teorema spettrale]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The spectral theorem says that for a large and important class of operators, including all Hermitian and unitary ones, the [diagonalization](diagonalization.md) can be done with an orthonormal basis, and that the operator can be rebuilt from its eigenvalues and projectors.

## Statement

Call an operator $A$ on a finite-dimensional complex inner-product space normal if $A^\dagger A=AA^\dagger$. Hermitian ($A^\dagger=A$), unitary ($A^\dagger A=I$) and anti-Hermitian operators are all normal. The theorem states: $A$ is normal if and only if $V$ has an orthonormal basis $\{\vec e_k\}$ of eigenvectors of $A$. Equivalently, $A=UDU^\dagger$ with $U$ unitary and $D$ diagonal. For a real symmetric matrix $U$ can be chosen real orthogonal. The eigenvalues are real exactly when $A$ is Hermitian, and have modulus $1$ exactly when $A$ is unitary (see [Hermitian, unitary and orthogonal matrices](hermitian-unitary-orthogonal-matrices.md)).

## Why it works

For the Hermitian case the key steps are: $A$ has at least one eigenvector $\vec e_1$, since the characteristic polynomial has a root over $\mathbb{C}$. The orthogonal complement of $\vec e_1$ is mapped into itself by $A$, because $\langle\vec e_1,A\vec w\rangle=\langle A\vec e_1,\vec w\rangle=\lambda\langle\vec e_1,\vec w\rangle=0$ whenever $\vec w\perp\vec e_1$. Repeating the argument on this smaller space, step by step, produces a full orthonormal eigenbasis. Eigenvectors of distinct eigenvalues are automatically orthogonal; within a degenerate eigenspace one chooses an orthonormal basis, for example by Gram–Schmidt.

## Spectral decomposition

Group the distinct eigenvalues $\lambda_a$ and let $P_a$ be the orthogonal projector onto the eigenspace of $\lambda_a$, i.e. $P_a=\sum_k\vec e_k\vec e_k^{\,\dagger}$ summed over the eigenvectors with that eigenvalue. Then
$$
A=\sum_a\lambda_a P_a,\qquad \sum_aP_a=I,\qquad P_aP_b=\delta_{ab}P_a,\qquad P_a^\dagger=P_a .
$$
For any function $f$ defined on the eigenvalues, $f(A)=\sum_af(\lambda_a)P_a$, which defines $e^{A}$, $\sqrt A$ and the like.

**Example.** For $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ the orthonormal eigenvectors are $(1,-1)/\sqrt2$ for $\lambda=1$ and $(1,1)/\sqrt2$ for $\lambda=3$. The projectors are
$$
P_1=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad P_3=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
Check: $P_1+P_3=I$ and $1\cdot P_1+3\cdot P_3=\frac12\begin{pmatrix}4&2\\2&4\end{pmatrix}=A$. Also $\sqrt A=P_1+\sqrt3\,P_3$, and squaring it returns $A$ because $P_1^2=P_1$, $P_3^2=P_3$, $P_1P_3=0$.

## Use in physics

In quantum mechanics the observable $A$ has a spectral decomposition, and the probability of obtaining the result $\lambda_a$ in a normalized state $\psi$ is $\langle\psi,P_a\psi\rangle=\|P_a\psi\|^2$; after the measurement the state collapses onto $P_a\psi$. The completeness relation $\sum_aP_a=I$ is the statement that these probabilities add up to $1$. The theorem also underlies the principal-axis reduction of [quadratic forms](quadratic-forms.md).
