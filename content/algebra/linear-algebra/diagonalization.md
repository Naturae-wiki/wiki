---
id: algebra/linear-algebra/diagonalization
title: Diagonalization
summary: Choosing a basis of eigenvectors so that an operator is represented by a diagonal matrix.
prerequisites: [algebra/linear-algebra/eigenvalues-and-eigenvectors]
tags: [linear-algebra, diagonalization, matrix-functions]
aliases: [diagonalizzazione, matrice diagonalizzabile]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Diagonalizable matrix"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diagonalizable_matrix"
    license: "CC-BY-SA-4.0"
    note: "Criterion by eigenspace dimensions, defective nilpotent example, real versus complex, density over C, simultaneous diagonalization of commuting matrices, Jordan form."
---

A diagonal matrix is the simplest kind of operator: it just rescales each basis vector by its own factor, and the coordinates never mix. Diagonalization asks whether a given operator becomes diagonal in a suitable basis. The answer lies in its [eigenvectors](eigenvalues-and-eigenvectors.md): if there are enough of them to form a basis, then in that basis the operator is a list of independent multiplications, and anything built from it, powers, exponentials, solutions of differential equations, splits into one-dimensional problems. The picture to keep in mind is a change of coordinates that untangles a coupled system into separate channels.

## The condition

Let $A$ be a linear operator on an $n$-dimensional complex vector space. Suppose $A$ has $n$ linearly independent eigenvectors $\vec p_1,\dots,\vec p_n$ with eigenvalues $\lambda_1,\dots,\lambda_n$ (not necessarily distinct). Write the eigenvectors as the columns of a matrix $P$ and the eigenvalues in $D = \operatorname{diag}(\lambda_1,\dots,\lambda_n)$. Column $k$ of $AP$ is $A\vec p_k$, and column $k$ of $PD$ is $\lambda_k\vec p_k$, so the $n$ eigenvalue equations together read $AP = PD$. Because the columns are independent, $P$ is invertible, hence
$$
P^{-1}AP = D, \qquad A = PDP^{-1}.
$$
This is a [change of basis](linear-operators.md) to the eigenbasis: $P$ converts eigen-coordinates into ordinary ones, $P^{-1}$ converts back. The argument runs in reverse too: if $P^{-1}AP=D$ for some invertible $P$, then $AP=PD$ says that the columns of $P$ are $n$ independent eigenvectors. So

> $A$ is diagonalizable if and only if $V$ has a basis of eigenvectors of $A$, that is, if and only if the dimensions of the eigenspaces add up to $n$.

Since each eigenspace has dimension at most the algebraic multiplicity of its eigenvalue, and the algebraic multiplicities add up to $n$, an equivalent test is that every eigenvalue has geometric multiplicity equal to its algebraic multiplicity. In particular, $n$ distinct eigenvalues guarantee diagonalizability, because eigenvectors of distinct eigenvalues are independent. Distinct eigenvalues are sufficient, not necessary: $2I$ has the eigenvalue $2$ twice and is already diagonal.

## Worked example: Fibonacci numbers

The Fibonacci numbers $1,1,2,3,5,8,\dots$ obey $F_{k+1}=F_k+F_{k-1}$ with $F_0=0$, $F_1=1$. Writing the last two numbers as a vector turns the rule into a matrix:
$$
\begin{pmatrix}F_{k+1}\\F_k\end{pmatrix}=\begin{pmatrix}1&1\\1&0\end{pmatrix}\begin{pmatrix}F_k\\F_{k-1}\end{pmatrix},\qquad\text{so}\qquad \begin{pmatrix}F_{n+1}\\F_n\end{pmatrix}=F^n\begin{pmatrix}1\\0\end{pmatrix},
$$
with $F$ the matrix above. Its characteristic polynomial is $\lambda^2-\lambda-1$, with roots
$$
\varphi=\frac{1+\sqrt5}{2}\approx1.618034,\qquad \psi=\frac{1-\sqrt5}{2}\approx-0.618034 .
$$
Check: $\varphi+\psi=1=\operatorname{tr}F$ and $\varphi\psi=-1=\det F$. The eigenvalues are distinct, so $F$ is diagonalizable. From $(F-\lambda I)\vec v=\vec 0$ the second row gives $v_1=\lambda v_2$, so the eigenvectors are $(\varphi,1)$ and $(\psi,1)$, and
$$
P=\begin{pmatrix}\varphi&\psi\\1&1\end{pmatrix},\qquad P^{-1}=\frac{1}{\sqrt5}\begin{pmatrix}1&-\psi\\-1&\varphi\end{pmatrix},
$$
using $\det P=\varphi-\psi=\sqrt5$. Now $P^{-1}(1,0)=(1,-1)/\sqrt5$, that is, the starting vector is $(1,0)=\big[(\varphi,1)-(\psi,1)\big]/\sqrt5$. Each eigen-component is simply multiplied by its eigenvalue at every step, so after $n$ steps
$$
\begin{pmatrix}F_{n+1}\\F_n\end{pmatrix}=\frac{\varphi^n}{\sqrt5}\begin{pmatrix}\varphi\\1\end{pmatrix}-\frac{\psi^n}{\sqrt5}\begin{pmatrix}\psi\\1\end{pmatrix},
\qquad
F_n=\frac{\varphi^n-\psi^n}{\sqrt5}.
$$
This closed form (Binet's formula) gives, for $n=10$, $\varphi^{10}\approx122.9919$ and $\psi^{10}\approx0.0081$, so $F_{10}=122.9837/2.2361=55.000$, matching the sequence $\dots,21,34,55$. Because $|\psi|<1$ the second term dies away: $F_n$ is the integer nearest to $\varphi^n/\sqrt5$, and for $n=30$ that number is $832040.0000002$, while $F_{30}=832040$.

![Left: the vectors Fᵏ(1, 0) = (Fₖ₊₁, Fₖ) for k from 0 to 6 approach the eigenline of φ ≈ 1.618 (dashed); the other eigenline, of ψ ≈ −0.618, is dotted. Right: the ratio Fₖ₊₁/Fₖ tends to φ from alternate sides](../../../figures/algebra/linear-algebra/fibonacci-eigendirections.svg)

The figure shows what the formula means. The component along $(\varphi,1)$ grows by $1.618$ per step while the component along $(\psi,1)$ shrinks by $0.618$ and changes sign, so the iterates line up with the dominant eigenline, and the ratio of consecutive numbers overshoots and undershoots $\varphi$ alternately as it converges.

## Functions of a matrix

Diagonalization makes powers and other functions easy. Since $A^2=PDP^{-1}PDP^{-1}=PD^2P^{-1}$, and so on, and $D^k=\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)$,
$$
A^k = P\,\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)\,P^{-1},\qquad e^{A} = P\,\operatorname{diag}(e^{\lambda_1},\dots,e^{\lambda_n})\,P^{-1},
$$
the second following term by term from the power series of the exponential. The same rule defines any function given by a power series. In the long run the eigenvalue of largest modulus dominates $A^k$, which is the principle behind power iteration in *[numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md)*.

The continuous-time analogue is the system $\dot{\vec x}=A\vec x$. In eigen-coordinates $\vec y=P^{-1}\vec x$ it becomes $\dot y_k=\lambda_ky_k$, $n$ independent equations solved by $y_k(t)=e^{\lambda_kt}y_k(0)$; the details and examples are on *[linear systems of ODEs](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md)*. For oscillating systems these independent coordinates are the *[normal modes](../../mechanics/oscillations/normal-modes.md)*.

## Checks

The diagonal form must have the same trace and determinant as $A$, since both are basis-independent: for the Fibonacci matrix $\operatorname{tr}D=\varphi+\psi=1$ and $\det D=\varphi\psi=-1$, as above. A quick numerical check is to multiply out $PDP^{-1}$ and recover $A$, or, more cheaply, to check $AP=PD$ column by column, which avoids computing $P^{-1}$. A limiting case: if $A$ is already diagonal, its eigenvectors are the standard basis vectors, $P=I$, and nothing changes. Another: for $k=1$ Binet's formula gives $(\varphi-\psi)/\sqrt5=1=F_1$, and for $k=0$ it gives $0=F_0$.

## When diagonalization fails, and common mistakes

*Defective matrices.* The shear $\begin{pmatrix}1&1\\0&1\end{pmatrix}$, and more generally any nonzero nilpotent matrix such as $\begin{pmatrix}0&1\\0&0\end{pmatrix}$, has a repeated eigenvalue whose eigenspace is smaller than its multiplicity; no eigenbasis exists. Such matrices are called defective. The best one can do is the Jordan normal form, in which $A$ is block diagonal with blocks that have $\lambda$ on the diagonal and $1$ just above it; a matrix is diagonalizable exactly when all its Jordan blocks are $1\times1$. In differential equations the larger blocks produce terms like $t\,e^{\lambda t}$. Over $\mathbb{C}$ defective matrices are exceptional: an arbitrarily small perturbation, such as changing one diagonal entry of the shear to $1+\varepsilon$, separates the eigenvalues and makes the matrix diagonalizable.

*The field matters.* The rotation $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ has eigenvalues $\pm i$: it is not diagonalizable with real matrices, but it is over $\mathbb{C}$.

*Order and scale.* The $k$-th column of $P$ must be the eigenvector of the $k$-th diagonal entry of $D$; swapping one without the other gives a wrong answer. $P$ is not unique: any column may be rescaled, and within a repeated eigenvalue any basis of the eigenspace works.

*Inverse versus transpose.* For a general matrix $P^{-1}$ is not $P^T$: for the Fibonacci matrix the eigenvectors $(\varphi,1)$ and $(\psi,1)$ have dot product $\varphi\psi+1=0$ and happen to be orthogonal, because $F$ is symmetric, but they are not unit vectors, so $P^T\ne P^{-1}$. When eigenvectors can be chosen orthonormal, $P$ becomes unitary or orthogonal and $P^{-1}=P^\dagger$; when that is possible is exactly the content of the *[spectral theorem](spectral-theorem.md)*, which relies on the matrices of *[Hermitian, unitary and orthogonal matrices](hermitian-unitary-orthogonal-matrices.md)*.

*Diagonalizable is not invertible.* A zero eigenvalue is allowed ($\operatorname{diag}(1,0)$ is diagonal but singular), and an invertible matrix can be defective (the shear has determinant $1$).

## Simultaneous diagonalization and connections

Two diagonalizable matrices can be diagonalized by the same $P$ if and only if they commute, $AB=BA$. This is why commuting observables in quantum mechanics share a basis of eigenstates, and why a symmetry that commutes with a Hamiltonian can be used to label its energy levels, as in *[group representations](../group-theory/group-representations.md)*. Diagonalization also underlies the principal-axis form of *[quadratic forms](quadratic-forms.md)* and of the inertia tensor in *[principal axes of inertia](../../mechanics/rigid-body/principal-axes-of-inertia.md)*, and the long-run behaviour of *[Markov chains](../../probability-and-statistics/stochastic-processes/markov-chains.md)*, which is governed by the eigenvalues of the transition matrix.
