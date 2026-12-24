---
id: algebra/linear-algebra/quadratic-forms
title: Quadratic forms
summary: Homogeneous second-degree functions of several variables, classified by definiteness and reduced to principal axes.
prerequisites: [algebra/linear-algebra/diagonalization]
tags: [linear-algebra, quadratic-forms, principal-axes]
aliases: [forme quadratiche, forma quadratica]
references:
  - title: "Sylvester's law of inertia"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sylvester%27s_law_of_inertia"
    license: "CC-BY-SA-4.0"
    note: "Statement of the law for congruent symmetric matrices, inertia and signature, Sylvester 1852."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A quadratic form is a function of several variables in which every term has degree two, such as $5x^2+4xy+2y^2$. It is the simplest function after a linear one, and it is what remains of any smooth function near a point where its first derivatives vanish. That is why quadratic forms are everywhere in physics: kinetic energies, potential energies of small oscillations, the moment of inertia and the metric of space-time are all quadratic forms. The picture to keep in mind is a bowl, a dome or a saddle: the level curves $Q=1$ are ellipses, or hyperbolas, and the whole theory is about finding the axes of those curves and telling which shape one has.

## Definition and matrix form

For real variables $\vec x=(x_1,\dots,x_n)$ a quadratic form is
$$
Q(\vec x)=\sum_{i,j=1}^n x_i\,S_{ij}\,x_j=\vec x^{\,T}S\,\vec x .
$$
The matrix $S$ may always be taken symmetric, $S_{ij}=S_{ji}$: for any square matrix $M$, the antisymmetric part $\tfrac12(M-M^T)$ gives $\vec x^{\,T}(M-M^T)\vec x=0$, because a number equals its own transpose, so only the symmetric part $\tfrac12(M+M^T)$ contributes. With $S$ symmetric the off-diagonal entries are **half** the cross-term coefficients, so $5x^2+4xy+2y^2$ has $S=\begin{pmatrix}5&2\\2&2\end{pmatrix}$. Because $Q(c\vec x)=c^2Q(\vec x)$, the form scales quadratically, and $Q(\vec 0)=0$.

A quadratic form comes from the symmetric bilinear form $B(\vec x,\vec y)=\vec x^{\,T}S\vec y$ by setting $\vec y=\vec x$, and the bilinear form can be recovered from $Q$ by the polarization identity $B(\vec x,\vec y)=\tfrac12\big[Q(\vec x+\vec y)-Q(\vec x)-Q(\vec y)\big]$. An [inner product](inner-product.md) on a real space is exactly a symmetric bilinear form whose quadratic form is positive definite.

## Definiteness

$Q$ is positive definite if $Q(\vec x)>0$ for every $\vec x\ne\vec 0$, negative definite if always $<0$, positive semidefinite if $\ge0$, negative semidefinite if $\le 0$, and indefinite if it takes both signs. Definiteness is decided by the eigenvalues of $S$, which for a real symmetric matrix are real (see [Hermitian, unitary and orthogonal matrices](hermitian-unitary-orthogonal-matrices.md)): positive definite means all $\lambda_k>0$, semidefinite means all $\lambda_k\ge0$, indefinite means eigenvalues of both signs. The reason is the principal-axes form below, in which $Q$ is a weighted sum of squares with the eigenvalues as weights.

A test that avoids computing eigenvalues is **Sylvester's criterion**: $S$ is positive definite if and only if all its leading principal minors, the determinants of the top-left $1\times1$, $2\times2$, …, $n\times n$ blocks, are positive. For $n=2$ this is $S_{11}>0$ and $\det S>0$. For the chain of springs matrix
$$
K=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}
$$
the minors are $2$, $3$ and $4$, all positive, so $K$ is positive definite; its eigenvalues, $2-\sqrt2\approx0.586$, $2$ and $2+\sqrt2\approx3.414$, confirm it.

## Principal axes

A real symmetric matrix has an orthonormal set of eigenvectors (the [spectral theorem](spectral-theorem.md)), so $S=ODO^T$ with $O$ orthogonal and $D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$. In the new coordinates $\vec y=O^T\vec x$, which are the components of $\vec x$ along the eigenvectors (the principal axes), the cross terms disappear:
$$
Q=\vec x^{\,T}ODO^T\vec x=\vec y^{\,T}D\,\vec y=\lambda_1y_1^2+\dots+\lambda_ny_n^2 .
$$
The change is a rotation (or reflection), so lengths are preserved. A consequence is that on the unit sphere $|\vec x|=1$ the form takes values between the smallest and the largest eigenvalue, reaching them along the corresponding eigenvectors, because $\sum\lambda_ky_k^2$ with $\sum y_k^2=1$ is an average of the $\lambda_k$.

**Example.** For $Q=5x^2+4xy+2y^2$, $\det(S-\lambda I)=(5-\lambda)(2-\lambda)-4=\lambda^2-7\lambda+6=(\lambda-1)(\lambda-6)$, so the eigenvalues are $1$ and $6$, both positive: $Q$ is positive definite. Normalized eigenvectors are $(2,1)/\sqrt5$ for $\lambda=6$ and $(1,-2)/\sqrt5$ for $\lambda=1$. With $u=(2x+y)/\sqrt5$ and $v=(x-2y)/\sqrt5$,
$$
Q=6u^2+v^2 .
$$
Check at $(x,y)=(1,0)$: $Q=5$, and $u=2/\sqrt5$, $v=1/\sqrt5$ give $6\cdot\tfrac45+\tfrac15=5$. Two more checks: $\operatorname{tr}S=7=1+6$ and $\det S=6=1\cdot6$. The curve $Q=1$ is an ellipse with semi-axes $1/\sqrt6\approx0.408$ along $(2,1)$ and $1$ along $(1,-2)$, and the region $Q\le1$ has area $\pi/\sqrt{\lambda_1\lambda_2}=\pi/\sqrt{\det S}\approx1.283$.

By contrast $x^2+4xy+y^2$ has $S=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ with eigenvalues $3$ and $-1$, eigenvectors $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$, so it equals $3u^2-v^2$ and is indefinite. Its level curves are hyperbolas, and it vanishes on the two lines $y=(-2\pm\sqrt3)\,x$.

![Left: the ellipse 5x² + 4xy + 2y² = 1 with its principal axes, semi-axis 1/√6 along (2, 1) and 1 along (1, −2). Right: the hyperbolas x² + 4xy + y² = 1 and −1 of an indefinite form, with the two lines where it vanishes](../../../figures/algebra/linear-algebra/quadratic-form-level-curves.svg)

The figure shows both examples. On the left the axes of the ellipse are tilted, which is the visible sign of the cross term $4xy$; in the rotated coordinates $u$, $v$ the ellipse is upright. On the right the form is positive in one pair of opposite sectors and negative in the other, separated by the dashed lines where $Q=0$.

## Congruence and the law of inertia

Diagonalizing by an orthogonal matrix is not the only way to remove cross terms. Completing the square works as well:
$$
5x^2+4xy+2y^2 = 5\left(x+\tfrac25y\right)^2+\tfrac65\,y^2 .
$$
The coefficients are now $5$ and $\tfrac65$, not $1$ and $6$. Under any invertible change of variables $\vec x=P\vec z$ the matrix transforms as $S\mapsto P^TSP$ (congruence), not as $P^{-1}SP$ (similarity), so the eigenvalues change. What survives is the count of signs: **Sylvester's law of inertia**, published by J. J. Sylvester in 1852, states that the numbers of positive, negative and zero coefficients are the same in every diagonal form. Here both methods give two positive coefficients. The pair (number of positive, number of negative) is the inertia of the form and their difference is its signature. The product of coefficients also matches here, $5\cdot\tfrac65=6$, but only because this change of variables has $\det P=1$; in general $\det$ is multiplied by $(\det P)^2$, which keeps its sign.

## Common mistakes

- **Forgetting the factor one half.** The term $4xy$ puts $2$, not $4$, in each off-diagonal slot of $S$.
- **Using Sylvester's criterion for semidefiniteness.** Non-negative leading minors do not imply semidefiniteness: $Q=-y^2$ has $S=\operatorname{diag}(0,-1)$ with leading minors $0$ and $0$, yet it is negative. For semidefiniteness all principal minors, not just the leading ones, must be non-negative.
- **Expecting eigenvalues to survive any change of variables.** Only an orthogonal change preserves them; a general one preserves only their signs.
- **Reading the semi-axes as $\lambda_k$.** On the curve $Q=1$ the semi-axis along an eigenvector is $1/\sqrt{\lambda_k}$: the steeper direction of the bowl gives the shorter axis.

## Use in physics

Near a stable equilibrium the potential energy is $U\approx U_0+\tfrac12\,\vec q^{\,T}K\vec q$, a positive definite quadratic form in the displacements $\vec q$; the kinetic energy is $\tfrac12\,\dot{\vec q}^{\,T}M\dot{\vec q}$. Diagonalizing them together gives the [normal modes](../../mechanics/oscillations/normal-modes.md) of [small oscillations](../../mechanics/oscillations/small-oscillations.md); the matrix $K$ above is the stiffness matrix of three equal masses joined by springs between two walls. The same test classifies critical points of any function: the second-order Taylor term is the quadratic form of the Hessian matrix, and a positive definite one means a minimum, a negative definite one a maximum, an indefinite one a saddle; a merely semidefinite one does not settle the question ($x^4$ and $-x^4$ both have zero second derivative at $0$). The rotational kinetic energy $\tfrac12\,\vec\omega^{\,T}I\vec\omega$ involves the [inertia tensor](../../mechanics/rigid-body/inertia-tensor.md), whose eigenvectors are the [principal axes of inertia](../../mechanics/rigid-body/principal-axes-of-inertia.md). The metric of special relativity, $c^2t^2-x^2-y^2-z^2$, is an indefinite form with one positive and three negative signs, and the law of inertia guarantees that this count, the signature of space-time, does not depend on the linear coordinates used to write it. The eigenvalue machinery is that of [diagonalization](diagonalization.md).
