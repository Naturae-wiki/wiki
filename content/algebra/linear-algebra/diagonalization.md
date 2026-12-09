---
id: algebra/linear-algebra/diagonalization
title: Diagonalization
summary: Choosing a basis of eigenvectors so that an operator is represented by a diagonal matrix.
prerequisites: [algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [linear-algebra, diagonalization, matrix-functions]
aliases: [diagonalizzazione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A diagonal matrix is the simplest kind of operator: it just rescales each basis vector. Diagonalization asks whether a given operator becomes diagonal in a suitable basis, and the answer lies in its [eigenvectors](eigenvalues-and-eigenvectors.md).

## The condition

Let $A$ be a linear operator on an $n$-dimensional complex vector space. If $A$ has $n$ linearly independent eigenvectors $\vec p_1,\dots,\vec p_n$ with eigenvalues $\lambda_1,\dots,\lambda_n$, then in the basis $\{\vec p_k\}$ its matrix is $D = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$. Writing the eigenvectors as the columns of a matrix $P$, the relation $A\vec p_k=\lambda_k\vec p_k$ for all $k$ reads $AP = PD$, hence
$$
P^{-1}AP = D, \qquad A = PDP^{-1}.
$$
This is a [change of basis](linear-operators.md) to the eigenbasis. The operator is diagonalizable exactly when such a basis exists. This is guaranteed if all $n$ eigenvalues are distinct, because eigenvectors of distinct eigenvalues are independent. It can fail when an eigenvalue is repeated and its eigenspace is too small, as for $\begin{pmatrix}1&1\\0&1\end{pmatrix}$.

## Worked example

Take $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, with eigenvalues $1$ and $3$ and eigenvectors $(1,-1)$ and $(1,1)$. Then
$$
P=\begin{pmatrix}1&1\\-1&1\end{pmatrix},\qquad P^{-1}=\frac12\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad P^{-1}AP=\begin{pmatrix}1&0\\0&3\end{pmatrix}.
$$
To verify, $AP$ has columns $A(1,-1)=(1,-1)$ and $A(1,1)=(3,3)$, i.e. $AP = P\,\operatorname{diag}(1,3)$.

## Functions of a matrix

Diagonalization makes powers and other functions easy. Since $A^k = PD^kP^{-1}$ and $D^k=\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)$,
$$
A^k = P\,\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)\,P^{-1},\qquad e^{A} = P\,\operatorname{diag}(e^{\lambda_1},\dots,e^{\lambda_n})\,P^{-1}.
$$
For the example, $D^5=\operatorname{diag}(1,243)$ and
$$
A^5 = \frac12\begin{pmatrix}1&243\\-1&243\end{pmatrix}\begin{pmatrix}1&-1\\1&1\end{pmatrix}=\begin{pmatrix}122&121\\121&122\end{pmatrix}.
$$
Check by multiplying directly: $A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}$, $A^4=\begin{pmatrix}41&40\\40&41\end{pmatrix}$, and $A^4A=\begin{pmatrix}122&121\\121&122\end{pmatrix}$. In the limit $k\to\infty$ the dominant term is $\lambda_2^k$ with $\lambda_2=3$, which is why repeated application of a matrix aligns vectors with the eigenvector of its largest eigenvalue.

## Use in physics

A system of linear differential equations $\dot{\vec x}=A\vec x$ has solution $\vec x(t)=e^{At}\vec x(0)$; in the eigenbasis it decouples into independent equations $\dot y_k=\lambda_k y_k$, the normal modes. In quantum mechanics the time evolution $e^{-iHt/\hbar}$ is computed the same way from the eigenvalues of the Hamiltonian $H$. For Hermitian operators diagonalization is always possible with orthonormal eigenvectors, see the [spectral theorem](spectral-theorem.md).
