---
id: algebra/linear-algebra/spectral-theorem
title: Spectral theorem
summary: A Hermitian or normal operator on a finite-dimensional space has an orthonormal eigenbasis and a spectral decomposition.
prerequisites: [algebra/linear-algebra/diagonalization, algebra/linear-algebra/hermitian-unitary-orthogonal-matrices]
tags: [linear-algebra, spectral-theorem, projectors]
aliases: [teorema spettrale, decomposizione spettrale]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Spectral theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spectral_theorem"
    license: "CC-BY-SA-4.0"
    note: "Hermitian and normal cases, inductive proof via the invariant orthogonal complement, Cauchy and von Neumann, multiplication by t on L²[0,1]."
  - title: "Diagonalizable matrix"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diagonalizable_matrix"
    license: "CC-BY-SA-4.0"
    note: "Commuting normal matrices are simultaneously diagonalizable by one unitary matrix."
---

The spectral theorem says that for a large and important class of operators, including all Hermitian and unitary ones, the [diagonalization](diagonalization.md) can be done with an orthonormal basis, and that the operator can be rebuilt from its eigenvalues and the orthogonal projectors onto its eigenspaces. Geometrically, a real symmetric matrix does nothing more than stretch space by different factors along a set of mutually perpendicular axes; it never shears. That is why principal axes of inertia, normal modes and the possible results of a quantum measurement all come as perpendicular directions, and why the answers are real numbers.

## Statement

Call an operator $A$ on a finite-dimensional complex inner-product space $V$ normal if $A^\dagger A=AA^\dagger$. Hermitian ($A^\dagger=A$), anti-Hermitian ($A^\dagger=-A$) and unitary ($A^\dagger A=AA^\dagger=I$) operators are all normal (see *[Hermitian, unitary and orthogonal matrices](hermitian-unitary-orthogonal-matrices.md)*).

> **Spectral theorem.** $A$ is normal if and only if $V$ has an orthonormal basis $\{\vec e_1,\dots,\vec e_n\}$ of eigenvectors of $A$. In matrix form: $A=UDU^\dagger$ with $U$ unitary (its columns are the $\vec e_k$) and $D$ diagonal.

The eigenvalues on the diagonal of $D$ are real exactly when $A$ is Hermitian, and have modulus $1$ exactly when $A$ is unitary, since $A^\dagger=UD^\dagger U^\dagger$ and $A^\dagger=A$ or $A^\dagger A=I$ then become conditions on the numbers in $D$. For a real symmetric matrix the theorem holds with real numbers throughout: $A=ODO^T$ with $O$ real orthogonal and $D$ real, a result Cauchy established for symmetric matrices. Compared with ordinary diagonalization, $A=PDP^{-1}$, the gain is that $P^{-1}=P^\dagger$ is free, and that lengths and angles are preserved by the change of basis.

## Proof

*Normal implies an orthonormal eigenbasis.* First a lemma: for normal $A$, $\|A\vec v\|^2=\langle\vec v,A^\dagger A\vec v\rangle=\langle\vec v,AA^\dagger\vec v\rangle=\|A^\dagger\vec v\|^2$ for every $\vec v$. Since $A-\lambda I$ is normal too, $\|(A-\lambda I)\vec v\|=\|(A^\dagger-\bar\lambda I)\vec v\|$: an eigenvector of $A$ with eigenvalue $\lambda$ is an eigenvector of $A^\dagger$ with eigenvalue $\bar\lambda$.

Now induct on $n=\dim V$; for $n=1$ there is nothing to prove. The characteristic polynomial has a root over $\mathbb{C}$, so $A$ has an eigenvector, which we normalize: $A\vec e_1=\lambda_1\vec e_1$, $\|\vec e_1\|=1$. Let $W=\{\vec w:\langle\vec e_1,\vec w\rangle=0\}$, a subspace of dimension $n-1$. For $\vec w\in W$,
$$
\langle\vec e_1,A\vec w\rangle=\langle A^\dagger\vec e_1,\vec w\rangle=\langle\bar\lambda_1\vec e_1,\vec w\rangle=\lambda_1\langle\vec e_1,\vec w\rangle=0,
$$
so $A$ maps $W$ into itself; in the same way, using $A\vec e_1=\lambda_1\vec e_1$, $A^\dagger$ maps $W$ into itself. The restriction of $A$ to $W$ is therefore still normal, and by the induction hypothesis $W$ has an orthonormal eigenbasis $\vec e_2,\dots,\vec e_n$. Together with $\vec e_1$, which is orthogonal to all of $W$, this is an orthonormal eigenbasis of $V$. For a Hermitian $A$ the lemma is not needed, since $A^\dagger=A$ directly.

*An orthonormal eigenbasis implies normal.* If $A=UDU^\dagger$, then $A^\dagger A=UD^\dagger U^\dagger UDU^\dagger=U\,\overline{D}D\,U^\dagger$ and $AA^\dagger=U\,D\overline{D}\,U^\dagger$, and diagonal matrices commute.

*The real symmetric case.* The eigenvalues are real, so each $A-\lambda I$ is a real matrix and its kernel has a real basis; the induction can be carried out entirely in $\mathbb{R}^n$. Eigenvectors of distinct eigenvalues come out orthogonal automatically; inside a degenerate eigenspace the induction picks an orthonormal basis, which in practice can be done with Gram–Schmidt.

## Spectral decomposition

Group the distinct eigenvalues $\lambda_a$ and let $P_a$ be the orthogonal projector onto the eigenspace of $\lambda_a$, i.e. $P_a=\sum_k\vec e_k\vec e_k^{\,\dagger}$ summed over the eigenvectors with that eigenvalue. Then
$$
A=\sum_a\lambda_a P_a,\qquad \sum_aP_a=I,\qquad P_aP_b=\delta_{ab}P_a,\qquad P_a^\dagger=P_a .
$$
For any function $f$ defined on the eigenvalues, $f(A)=\sum_af(\lambda_a)P_a$, which defines $e^{A}$, $\sqrt A$ and the like. The projectors depend only on $A$, not on the choice of orthonormal basis inside a degenerate eigenspace, so the decomposition is unique even when the eigenbasis is not.

**Example.** For $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ the orthonormal eigenvectors are $(1,-1)/\sqrt2$ for $\lambda=1$ and $(1,1)/\sqrt2$ for $\lambda=3$. The projectors are
$$
P_1=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad P_3=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
Check: $P_1+P_3=I$ and $1\cdot P_1+3\cdot P_3=\frac12\begin{pmatrix}4&2\\2&4\end{pmatrix}=A$. Also $\sqrt A=P_1+\sqrt3\,P_3$, whose entries are $(1+\sqrt3)/2=1.3660$ on the diagonal and $(\sqrt3-1)/2=0.3660$ off it, and squaring it returns $A$ because $P_1^2=P_1$, $P_3^2=P_3$, $P_1P_3=0$.

![The unit circle (dashed) and its image under the matrix with rows (2, 1) and (1, 2), an ellipse with perpendicular axes along the orthonormal eigenvectors u₁ and u₂ and semi-axes equal to the eigenvalues 3 and 1](../../../figures/algebra/linear-algebra/spectral-ellipse.svg)

The figure is the theorem in one picture: the image of the unit circle is an ellipse whose axes are the orthonormal eigenvectors and whose semi-axes are the eigenvalues. A generic vector such as $(1,0)$ is turned, but only because its two eigen-components are stretched by different factors. Compare *[eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md)*, whose non-symmetric example has eigenvectors that are not perpendicular.

**A degenerate example.** Let $J$ be the $3\times3$ matrix with every entry $1$. It is real symmetric, with $J(1,1,1)=3(1,1,1)$ and $J\vec w=\vec 0$ for every $\vec w$ whose components add to zero, so the eigenvalues are $3$ (once) and $0$ (twice). Any orthonormal pair in the plane $w_1+w_2+w_3=0$ serves as eigenvectors for $0$, but the projectors are fixed: $P_3=J/3$ and $P_0=I-J/3$. Then $J=3P_3$, which also shows $J^2=9P_3=3J$, and
$$
e^{J}=e^3P_3+e^0P_0=I+\frac{e^3-1}{3}\,J ,
$$
a matrix with $7.3618$ on the diagonal and $6.3618$ elsewhere, in agreement with a direct numerical evaluation of the exponential series.

## Checks and consequences

*Normal but not Hermitian.* The rotation $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ is unitary, hence normal. Its eigenvalues are $\pm i$, of modulus $1$, with eigenvectors $(1,-i)/\sqrt2$ and $(1,i)/\sqrt2$, whose inner product is $\tfrac12\big(1+\overline{(-i)}\,i\big)=\tfrac12(1-1)=0$: an orthonormal eigenbasis, but only over $\mathbb{C}$.

*Not normal.* $N=\begin{pmatrix}1&1\\0&2\end{pmatrix}$ has distinct eigenvalues $1$ and $2$ and is diagonalizable, but $N^\dagger N=\begin{pmatrix}1&1\\1&5\end{pmatrix}\ne\begin{pmatrix}2&2\\2&4\end{pmatrix}=NN^\dagger$; its eigenvectors $(1,0)$ and $(1,1)$ meet at $45^\circ$, and no unitary change of basis diagonalizes it.

*Rayleigh quotient.* For Hermitian $A$ with eigenvalues $\lambda_\text{min}\le\dots\le\lambda_\text{max}$, expanding $\vec v=\sum_kc_k\vec e_k$ gives $\langle\vec v,A\vec v\rangle/\langle\vec v,\vec v\rangle=\sum_k\lambda_k|c_k|^2/\sum_k|c_k|^2$, a weighted average of the eigenvalues, so it lies between $\lambda_\text{min}$ and $\lambda_\text{max}$. For the $2\times2$ example and $\vec v=(1,0)$ it equals $2$, between $1$ and $3$. This is the basis of variational estimates of ground-state energies.

*Dimensions.* $U$ is dimensionless, so the eigenvalues in $D$ carry the units of $A$, and each projector is dimensionless, as $A=\sum_a\lambda_aP_a$ requires.

## Common mistakes and limits

- Diagonalizable does not imply unitarily diagonalizable: $N$ above is the counterexample. The orthonormal eigenbasis is special to normal operators.
- A real normal matrix need not be orthogonally diagonalizable over $\mathbb{R}$: the rotation $R$ needs complex eigenvectors. Only real *symmetric* matrices have a real orthonormal eigenbasis.
- In a degenerate eigenspace, eigenvectors returned by a computation need not be orthogonal; they must be orthonormalized by hand, while the projector $P_a$ is unaffected.
- Commuting normal matrices can be diagonalized by one and the same unitary matrix; non-commuting ones cannot.
- In infinite dimensions the statement changes. Compact self-adjoint operators still have an orthonormal eigenbasis, and the eigenfunctions of regular *[Sturm–Liouville problems](../../differential-equations/ordinary-differential-equations/sturm-liouville-problems.md)* form an orthonormal basis for a closely related reason, but a bounded self-adjoint operator may have no eigenvectors at all: multiplication by $t$ on square-integrable functions on $[0,1]$ has spectrum $[0,1]$ and no eigenvector in that space. The sum over projectors becomes an integral over a projection-valued measure, the generalization due to John von Neumann.

## Use in physics

In quantum mechanics the observable $A$ has a spectral decomposition, and the probability of obtaining the result $\lambda_a$ in a normalized state $\psi$ is $\langle\psi,P_a\psi\rangle=\|P_a\psi\|^2$; after the measurement the state collapses onto $P_a\psi$. The completeness relation $\sum_aP_a=I$ is the statement that these probabilities add up to $1$, and the time evolution $e^{-iHt/\hbar}=\sum_ae^{-iE_at/\hbar}P_a$ follows from the same functional calculus. The theorem also underlies the principal-axis reduction of *[quadratic forms](quadratic-forms.md)* and of the inertia tensor in *[principal axes of inertia](../../mechanics/rigid-body/principal-axes-of-inertia.md)*, and the orthogonality of *[normal modes](../../mechanics/oscillations/normal-modes.md)*.
