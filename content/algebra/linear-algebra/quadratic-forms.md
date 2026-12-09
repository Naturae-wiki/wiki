---
id: algebra/linear-algebra/quadratic-forms
title: Quadratic forms
summary: Homogeneous second-degree functions of several variables, classified by definiteness and reduced to principal axes.
prerequisites: [algebra/linear-algebra/diagonalization]
tags: [linear-algebra, quadratic-forms, principal-axes]
aliases: [forme quadratiche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A quadratic form is a function of several variables in which every term has degree two, such as $5x^2+4xy+2y^2$. Kinetic energies, potential energies of small oscillations and the moment of inertia are all quadratic forms.

## Definition and matrix form

For real variables $\vec x=(x_1,\dots,x_n)$ a quadratic form is
$$
Q(\vec x)=\sum_{i,j=1}^n x_i\,S_{ij}\,x_j=\vec x^{\,T}S\,\vec x,
$$
where $S$ may be taken symmetric: $S_{ij}=S_{ji}$, since only the symmetric part of a matrix contributes. The off-diagonal entries are half the cross-term coefficients, so $5x^2+4xy+2y^2$ has $S=\begin{pmatrix}5&2\\2&2\end{pmatrix}$. Because $Q(c\vec x)=c^2Q(\vec x)$, the form scales quadratically.

## Definiteness

$Q$ is positive definite if $Q(\vec x)>0$ for every $\vec x\ne\vec 0$, negative definite if always $<0$, positive semidefinite if $\ge0$, and indefinite if it takes both signs. Definiteness is decided by the eigenvalues of $S$, which for a real symmetric matrix are real (see [Hermitian matrices](hermitian-unitary-orthogonal-matrices.md)): positive definite means all $\lambda_k>0$, indefinite means eigenvalues of both signs. For $n=2$ a positive definite form needs $S_{11}>0$ and $\det S>0$.

## Principal axes

A real symmetric matrix has an orthonormal set of eigenvectors, so $S=ODO^T$ with $O$ orthogonal and $D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$. In the new coordinates $\vec y=O^T\vec x$, which are components along the eigenvectors (the principal axes), the cross terms disappear:
$$
Q=\vec y^{\,T}D\,\vec y=\lambda_1y_1^2+\dots+\lambda_ny_n^2 .
$$
The change is a rotation (or reflection), so lengths are preserved.

**Example.** For $Q=5x^2+4xy+2y^2$, $\det(S-\lambda I)=(5-\lambda)(2-\lambda)-4=\lambda^2-7\lambda+6=(\lambda-1)(\lambda-6)$, so the eigenvalues are $1$ and $6$, both positive: $Q$ is positive definite. Normalized eigenvectors are $(2,1)/\sqrt5$ for $\lambda=6$ and $(1,-2)/\sqrt5$ for $\lambda=1$. With $u=(2x+y)/\sqrt5$ and $v=(x-2y)/\sqrt5$,
$$
Q=6u^2+v^2 .
$$
Check at $(x,y)=(1,0)$: $Q=5$, and $u=2/\sqrt5$, $v=1/\sqrt5$ give $6\cdot\tfrac45+\tfrac15=5$. The curve $Q=1$ is an ellipse with semi-axes $1/\sqrt6$ along $(2,1)$ and $1$ along $(1,-2)$.

## Use in physics

Near a stable equilibrium the potential energy is $U\approx U_0+\tfrac12\,\vec q^{\,T}K\vec q$, a positive definite quadratic form in the displacements $\vec q$; the kinetic energy is $\tfrac12\,\dot{\vec q}^{\,T}M\dot{\vec q}$. Diagonalizing them together gives the normal modes. The rotational kinetic energy $\tfrac12\,\vec\omega^{\,T}I\vec\omega$ involves the inertia tensor, whose eigenvectors are the principal axes of a rigid body. The eigenvalue machinery is that of [diagonalization](diagonalization.md).
