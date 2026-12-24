---
id: algebra/linear-algebra/eigenvalues-and-eigenvectors
title: Eigenvalues and eigenvectors
summary: Vectors that an operator only rescales, and the scale factors, found from the characteristic equation.
prerequisites: [algebra/linear-algebra/linear-operators]
tags: [linear-algebra, eigenvalues, characteristic-equation]
aliases: [autovalori e autovettori, autovalori, equazione caratteristica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Eigenvalues and eigenvectors"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Eigenvalues_and_eigenvectors"
    license: "CC-BY-SA-4.0"
    note: "Definition, characteristic polynomial, algebraic and geometric multiplicity, trace and determinant, triangular matrices, Hilbert's use of 'eigen' (1904)."
---

Most vectors change direction when a [linear operator](linear-operators.md) acts on them. Eigenvectors are the exceptions: the operator only stretches, shrinks or flips them, and the factor is the eigenvalue. The picture to keep in mind is a handful of special lines through the origin that the operator maps onto themselves. Along those lines a complicated matrix behaves like plain multiplication by a number, which is why so many problems, from vibrating molecules to quantum energy levels, are solved by first finding them. The German word *eigen* means "own" or "characteristic": an eigenvector is a direction that belongs to the operator. David Hilbert used the prefix in this sense in 1904.

## Definition

Let $A$ be a linear operator on a vector space $V$ over $\mathbb{C}$ (or an $n\times n$ matrix acting on column vectors). A nonzero vector $\vec v$ is an eigenvector of $A$ with eigenvalue $\lambda\in\mathbb{C}$ if
$$
A\vec v = \lambda\,\vec v .
$$
The zero vector is excluded by definition, since $A\vec 0=\lambda\vec 0$ holds for every $\lambda$ and would say nothing; the value $\lambda=0$, on the other hand, is allowed, and it means that $\vec v$ lies in the kernel of $A$. Any nonzero multiple of an eigenvector is again an eigenvector with the same eigenvalue, so an eigenvector really names a direction, not a particular arrow. The eigenvectors for a given $\lambda$, together with $\vec 0$, form a subspace, the eigenspace $E_\lambda=\ker(A-\lambda I)$. The set of all eigenvalues is the spectrum of $A$.

The eigenvalue carries the units of the operator. If $A$ maps a displacement in metres to a force in newtons (a stiffness matrix), its eigenvalues are in $\mathrm{N/m}$; if $A$ is dimensionless, so are its eigenvalues. Eigenvectors have no fixed size or units of their own, because only their direction is defined.

## The characteristic equation

Rewrite the definition as $(A-\lambda I)\vec v=\vec 0$, where $I$ is the identity. A nonzero solution exists exactly when the kernel of $A-\lambda I$ is not $\{\vec 0\}$, that is when $A-\lambda I$ is not invertible:
$$
p(\lambda)=\det(A-\lambda I) = 0 .
$$
Expanding the determinant, each term is a product of $n$ entries, one from each row, and the entries on the diagonal contain $\lambda$; so $p$ is a polynomial of degree $n$, the characteristic polynomial, with leading term $(-\lambda)^n$. By the fundamental theorem of algebra it has $n$ complex roots counted with multiplicity, so an operator on a finite-dimensional complex space always has at least one eigenvalue.

Factoring, $p(\lambda)=(\lambda_1-\lambda)(\lambda_2-\lambda)\cdots(\lambda_n-\lambda)$. Setting $\lambda=0$ gives $\det A=\lambda_1\lambda_2\cdots\lambda_n$. The coefficient of $\lambda^{n-1}$ is $(-1)^{n-1}(\lambda_1+\dots+\lambda_n)$ from the factored form, while in the determinant only the product of diagonal entries $(A_{11}-\lambda)\cdots(A_{nn}-\lambda)$ reaches that power, giving $(-1)^{n-1}(A_{11}+\dots+A_{nn})$. Hence
$$
\lambda_1+\dots+\lambda_n=\operatorname{tr}A,\qquad \lambda_1\cdots\lambda_n=\det A .
$$
If $S$ is invertible, $\det(S^{-1}AS-\lambda I)=\det\big(S^{-1}(A-\lambda I)S\big)=\det(A-\lambda I)$, so similar matrices share the characteristic polynomial: eigenvalues belong to the operator, not to the basis in which it is written. For a triangular matrix, $A-\lambda I$ is triangular too and its determinant is the product of the diagonal entries, so the eigenvalues can be read straight off the diagonal: $\begin{pmatrix}2&5&-1\\0&3&4\\0&0&-1\end{pmatrix}$ has eigenvalues $2$, $3$ and $-1$.

## Multiplicities and independence

An eigenvalue has two multiplicities. The algebraic multiplicity is how many times it appears as a root of $p$; the geometric multiplicity is $\dim E_\lambda$, the number of independent eigenvectors it has. Always
$$
1\le \dim E_\lambda \le \text{algebraic multiplicity of }\lambda .
$$
The shear $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ shows that the inequality can be strict: $p(\lambda)=(1-\lambda)^2$, so $\lambda=1$ is a double root, but $(A-I)\vec v=(v_2,0)=\vec 0$ forces $v_2=0$, leaving the single direction $(1,0)$.

Eigenvectors belonging to distinct eigenvalues are always linearly independent. For two of them: suppose $a\vec v_1+b\vec v_2=\vec 0$ with $\lambda_1\ne\lambda_2$. Applying $A$ gives $a\lambda_1\vec v_1+b\lambda_2\vec v_2=\vec 0$; subtracting $\lambda_2$ times the first equation leaves $a(\lambda_1-\lambda_2)\vec v_1=\vec 0$, so $a=0$, and then $b=0$. The same step, repeated by induction, works for any number of distinct eigenvalues. Whether these independent eigenvectors are numerous enough to form a basis is the question of [diagonalization](diagonalization.md).

## Worked example

Take the matrix
$$
A = \begin{pmatrix}4&1\\2&3\end{pmatrix}.
$$
Then $\det(A-\lambda I) = (4-\lambda)(3-\lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda-5)(\lambda-2)$, so $\lambda_1=5$ and $\lambda_2=2$. Check: the sum is $7=\operatorname{tr}A$ and the product is $10=12-2=\det A$.

For $\lambda_1=5$: $(A-5I)\vec v = \begin{pmatrix}-1&1\\2&-2\end{pmatrix}\vec v=\vec 0$ gives $v_1=v_2$, so $\vec v_1 = (1,1)$. For $\lambda_2=2$: $\begin{pmatrix}2&1\\2&1\end{pmatrix}\vec v=\vec 0$ gives $v_2=-2v_1$, so $\vec v_2=(1,-2)$. Verification: $A(1,1)=(5,5)=5\,(1,1)$ and $A(1,-2)=(2,-4)=2\,(1,-2)$. Note that $\vec v_1\cdot\vec v_2=1-2=-1\ne0$: the eigenvectors of a general matrix are independent but not perpendicular. Perpendicular eigenvectors are a special property of Hermitian and, more generally, normal matrices, treated in *[Hermitian, unitary and orthogonal matrices](hermitian-unitary-orthogonal-matrices.md)* and the *[spectral theorem](spectral-theorem.md)*.

![Four vectors and their images under the matrix with rows (4, 1) and (2, 3): the basis vectors e₁ and e₂ are turned as well as stretched, while the eigenvectors v₁ = (1, 1) and v₂ = (1, −2) stay on their own lines, stretched by 5 and 2](../../../figures/algebra/linear-algebra/eigenvector-directions.svg)

The figure shows the same computation geometrically. The basis vector $\vec e_1=(1,0)$ goes to $(4,2)$ and $\vec e_2=(0,1)$ to $(1,3)$: both are rotated off their original lines. The images of $\vec v_1$ and $\vec v_2$ stay on the dash-dot eigenlines, five and two times longer.

Eigenvalues of related matrices follow at once, without new determinants: $A^2$ has eigenvalues $25$ and $4$ (apply $A$ twice to $\vec v$), $A^{-1}$ has $1/5$ and $1/2$, and $A+3I$ has $8$ and $5$, all with the same eigenvectors.

## Checks, subtleties and common mistakes

*Limiting cases.* For $A=cI$ every nonzero vector is an eigenvector with eigenvalue $c$, the extreme case of a degenerate eigenvalue. For $\det A=0$ the product of eigenvalues vanishes, so $0$ is an eigenvalue and its eigenvectors span the kernel.

*Real matrices can have complex eigenvalues.* The rotation by $90^\circ$, $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, has $p(\lambda)=\lambda^2+1$, so $\lambda=\pm i$ with eigenvectors $(1,\mp i)$: no real direction is left unchanged by a quarter turn. In general a rotation by $\theta$ has $\lambda=e^{\pm i\theta}$ and no real eigenvector unless $\theta$ is a multiple of $\pi$.

*Row reduction changes eigenvalues.* Gaussian elimination preserves the solutions of $A\vec x=\vec b$, not the spectrum. Subtracting half the first row of the example from the second gives $\begin{pmatrix}4&1\\0&5/2\end{pmatrix}$, with eigenvalues $4$ and $5/2$ instead of $5$ and $2$. Row reduction is used only on $A-\lambda I$, after $\lambda$ is known, to find the eigenvectors.

*Eigenvalues do not add or multiply simply.* The eigenvalues of $A+B$ or $AB$ are not sums or products of those of $A$ and $B$ unless the two matrices share their eigenvectors, which happens for commuting diagonalizable matrices. Likewise $A^T$ has the same eigenvalues as $A$ (same determinant) but in general different eigenvectors: for the example they are $(2,1)$ and $(-1,1)$.

*Normalization is a convention.* Software returns unit-length eigenvectors with an arbitrary sign (or complex phase), so $(1,1)/\sqrt2$ and $-(1,1)/\sqrt2$ are equally correct answers.

## Where eigenvalues are used

*[Normal modes](../../mechanics/oscillations/normal-modes.md)* of [coupled oscillators](../../mechanics/oscillations/coupled-oscillators.md) are eigenvectors of the stiffness matrix (relative to the mass matrix), and the squared mode frequencies are its eigenvalues; the [principal axes of inertia](../../mechanics/rigid-body/principal-axes-of-inertia.md) of a rigid body are eigenvectors of the inertia tensor. The stationary states of a quantum system are eigenvectors of the Hamiltonian, with the energies as eigenvalues, and the possible results of measuring an observable are the eigenvalues of its operator. In [linear systems of ODEs](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md) the signs of the real parts of the eigenvalues decide stability, and in [Markov chains](../../probability-and-statistics/stochastic-processes/markov-chains.md) the stationary distribution is a left eigenvector of the transition matrix (an eigenvector of its transpose) with eigenvalue $1$. For large matrices the characteristic polynomial is never formed: iterative methods such as power iteration and the QR algorithm, described in *[numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md)*, find the eigenvalues directly. Collecting enough eigenvectors into a basis is the topic of [diagonalization](diagonalization.md).
