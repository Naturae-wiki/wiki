---
id: algebra/linear-algebra/hermitian-unitary-orthogonal-matrices
title: Hermitian, unitary and orthogonal matrices
summary: Matrices equal to their adjoint, preserving the inner product, or real and length-preserving; central to quantum theory.
prerequisites: [algebra/linear-algebra/inner-product, algebra/linear-algebra/linear-operators]
tags: [linear-algebra, hermitian, unitary, orthogonal]
aliases: ["matrici hermitiane, unitarie e ortogonali", matrici hermitiane, matrici unitarie, matrici ortogonali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Hermitian matrix"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hermitian_matrix"
    license: "CC-BY-SA-4.0"
    note: "Real diagonal, real eigenvalues, orthogonal eigenvectors, products only if commuting, Hermitian plus skew-Hermitian split, Hermite (1855)."
  - title: "Unitary matrix"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Unitary_matrix"
    license: "CC-BY-SA-4.0"
    note: "Equivalent conditions (orthonormal columns and rows, isometry), eigenvalues on the unit circle, U = exp(iH) with H Hermitian."
  - title: "Orthogonal matrix"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Orthogonal_matrix"
    license: "CC-BY-SA-4.0"
    note: "Determinant ±1 and its converse failing, O(n) and SO(n), 2 × 2 rotations and reflections, exponential of a skew-symmetric matrix."
---

Three families of matrices are tied to the [inner product](inner-product.md), the structure that gives a vector space lengths and angles. Hermitian matrices are the ones that can be moved freely from one side of the inner product to the other; they represent measurable quantities and always have real eigenvalues. Unitary matrices keep every length and angle unchanged, like rigid motions of a complex space; they describe symmetries and the time evolution of quantum states. Orthogonal matrices are the real unitary ones: the rotations and reflections of ordinary space. The picture to keep in mind is that Hermitian matrices are the "real numbers" among matrices and unitary ones the "numbers of modulus one", linked by $e^{i\theta}$ just as numbers are.

## The adjoint

For a matrix $A$ with entries $A_{ij}$, the adjoint (Hermitian conjugate) $A^\dagger$ has entries $(A^\dagger)_{ij}=\overline{A_{ji}}$: transpose and complex-conjugate. With the standard inner product $\langle\vec u,\vec v\rangle=\sum_i\overline{u_i}\,v_i$ on $\mathbb{C}^n$, conjugate-linear in the first slot, it is characterized by
$$
\langle \vec u, A\vec v\rangle = \langle A^\dagger\vec u,\vec v\rangle\qquad\text{for all }\vec u,\vec v .
$$
Indeed $\langle\vec u,A\vec v\rangle=\sum_{i,j}\overline{u_i}A_{ij}v_j$ and $\langle A^\dagger\vec u,\vec v\rangle=\sum_{i,j}\overline{\overline{A_{ji}}u_j}\,v_i=\sum_{i,j}A_{ji}\overline{u_j}v_i$, the same sum with the indices renamed. From this, $(AB)^\dagger=B^\dagger A^\dagger$ and $(A^\dagger)^\dagger=A$. For real matrices the adjoint is just the transpose $A^T$.

## Hermitian matrices

A matrix is Hermitian (self-adjoint) if $A^\dagger=A$; the real case is a symmetric matrix, $A^T=A$. The diagonal entries are real, since $A_{ii}=\overline{A_{ii}}$, and opposite entries are complex conjugates. The name honours Charles Hermite, who showed in 1855 that these matrices share with real symmetric matrices the property of having real eigenvalues.

*Real expectation values.* For every vector, $\langle\vec v,A\vec v\rangle=\langle A\vec v,\vec v\rangle=\overline{\langle\vec v,A\vec v\rangle}$, so this number is real. For $A=\begin{pmatrix}2&1-i\\1+i&3\end{pmatrix}$ and $\vec v=(1,i)$: $A\vec v=(3+i,\,1+4i)$ and $\langle\vec v,A\vec v\rangle=(3+i)+(-i)(1+4i)=7$.

*Real eigenvalues.* If $A\vec v=\lambda\vec v$ with $\vec v\ne\vec 0$, then $\lambda\langle\vec v,\vec v\rangle=\langle\vec v,A\vec v\rangle=\langle A\vec v,\vec v\rangle=\bar\lambda\langle\vec v,\vec v\rangle$, and since $\langle\vec v,\vec v\rangle>0$, $\lambda=\bar\lambda$.

*Orthogonal eigenvectors.* If $A\vec u=\mu\vec u$ and $A\vec v=\lambda\vec v$ with $\mu\ne\lambda$ (both real), then $\lambda\langle\vec u,\vec v\rangle=\langle\vec u,A\vec v\rangle=\langle A\vec u,\vec v\rangle=\mu\langle\vec u,\vec v\rangle$, so $(\lambda-\mu)\langle\vec u,\vec v\rangle=0$ and $\langle\vec u,\vec v\rangle=0$. For the matrix above, $p(\lambda)=(2-\lambda)(3-\lambda)-2=(\lambda-1)(\lambda-4)$, with eigenvectors $(i-1,1)$ for $\lambda=1$ and $(1-i,2)$ for $\lambda=4$; their inner product is $(-1-i)(1-i)+2=-2+2=0$.

**Example.** The Pauli matrix $\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$ satisfies $\sigma_y^\dagger=\sigma_y$. Its eigenvalues solve $\lambda^2-1=0$, so $\lambda=\pm1$, with eigenvectors $(1,i)$ and $(1,-i)$. Check: $\sigma_y(1,i)=(-i\cdot i,\ i\cdot1)=(1,i)$, and the inner product $\langle(1,i),(1,-i)\rangle=1+\overline{i}\,(-i)=1+(-i)(-i)=1-1=0$.

Any square matrix splits uniquely as $A=\tfrac12(A+A^\dagger)+\tfrac12(A-A^\dagger)$, a Hermitian part plus a skew-Hermitian part ($K^\dagger=-K$), the analogue of splitting a complex number into real and imaginary parts. Observables of quantum mechanics are Hermitian, which guarantees real measurement outcomes.

## Unitary matrices

A matrix is unitary if $U^\dagger U=I$, i.e. $U^{-1}=U^\dagger$. The following are equivalent:

- $U^\dagger U=I$;
- $U$ preserves inner products, $\langle U\vec u,U\vec v\rangle=\langle\vec u,\vec v\rangle$, because $\langle U\vec u,U\vec v\rangle=\langle\vec u,U^\dagger U\vec v\rangle$;
- $U$ preserves norms, $\|U\vec v\|=\|\vec v\|$ (the inner product can be rebuilt from norms by the polarization identity);
- the columns of $U$ form an orthonormal basis, since $(U^\dagger U)_{jk}$ is the inner product of columns $j$ and $k$; equally, the rows do.

Every eigenvalue has modulus $1$: if $U\vec v=\lambda\vec v$ then $\|\vec v\|=\|U\vec v\|=|\lambda|\,\|\vec v\|$. Taking determinants of $U^\dagger U=I$ gives $\overline{\det U}\det U=1$, so $|\det U|=1$. Products and inverses of unitary matrices are unitary, so the $n\times n$ unitary matrices form a group, $U(n)$; those with determinant $1$ form $SU(n)$, whose smallest case is the *[SU(2) group](../lie-groups-and-lie-algebras/su2-group.md)* of spin. Unitary operators describe time evolution and symmetries in quantum mechanics, because the total probability $\|\psi\|^2$ must stay $1$.

## Orthogonal matrices

A real matrix with $O^TO=I$ is orthogonal: its columns are orthonormal, and it preserves the dot product, lengths and angles of $\mathbb{R}^n$. Then $\det O^T\det O=(\det O)^2=1$, so $\det O=\pm1$. In two dimensions the first column is a unit vector $(\cos\theta,\sin\theta)$, and the second, a unit vector perpendicular to it, is either $(-\sin\theta,\cos\theta)$ or $(\sin\theta,-\cos\theta)$:
$$
R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}\ (\det=+1),\qquad
M_\theta=\begin{pmatrix}\cos\theta&\sin\theta\\ \sin\theta&-\cos\theta\end{pmatrix}\ (\det=-1).
$$
$R_\theta$ is the rotation by $\theta$ met in *[linear operators](linear-operators.md)*; $M_\theta$ is the reflection in the line at angle $\theta/2$. The orthogonal matrices form the group $O(n)$, and the rotations ($\det=+1$) the subgroup $SO(n)$; the three-dimensional case is the *[SO(3) group](../lie-groups-and-lie-algebras/so3-group.md)*.

![Left: a flag rotated by 30°, determinant +1. Right: the same flag reflected in the line at 30°, determinant −1. Both images stay on the circle through the flag's outermost corner, but only the reflection turns the flag over](../../../figures/algebra/linear-algebra/rotation-and-reflection.svg)

The figure shows the difference that the sign of the determinant makes. Both maps keep every point at its distance from the origin, so the images stay on the same circle; the rotation keeps the shape's handedness, while the reflection produces a mirror image that no rotation can undo.

**Example.** The matrix $U=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ is real and symmetric, hence also Hermitian. We have $U^\dagger U=\frac12\begin{pmatrix}2&0\\0&2\end{pmatrix}=I$, so it is unitary (indeed orthogonal), with $\det U=-1$: it is $M_\theta$ for $\theta=45^\circ$, the reflection in the line at $22.5^\circ$. Its eigenvalues are $\pm1$, both real because $U$ is Hermitian and both of modulus $1$ because it is unitary.

## From Hermitian to unitary: a worked example

The three classes are related by exponentiation. If $H$ is Hermitian then $U=e^{iH}$ is unitary, because $(e^{iH})^\dagger=e^{-iH^\dagger}=e^{-iH}$ is its inverse; if $K$ is real antisymmetric ($K^T=-K$) then $e^{K}$ is orthogonal for the same reason, with determinant $e^{\operatorname{tr}K}=e^0=1$, a rotation.

Take $H=-\theta\sigma_y$ with $\theta=30^\circ=\pi/6$. Since $\sigma_y^2=I$, the power series splits into even and odd terms:
$$
e^{-i\theta\sigma_y}=\Big(1-\frac{\theta^2}{2!}+\dots\Big)I-i\Big(\theta-\frac{\theta^3}{3!}+\dots\Big)\sigma_y=\cos\theta\,I-i\sin\theta\,\sigma_y=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}.
$$
Numerically, $\cos30^\circ=0.8660$ and $\sin30^\circ=0.5000$, so the result is the rotation $\begin{pmatrix}0.8660&-0.5000\\0.5000&0.8660\end{pmatrix}$, as a direct numerical evaluation of the matrix exponential confirms. The exponent $-i\theta\sigma_y=\begin{pmatrix}0&-\theta\\ \theta&0\end{pmatrix}$, with $\theta=0.5236$, is exactly a real antisymmetric $K$. The eigenvalues fit the picture: $\sigma_y$ has $\pm1$, so $e^{-i\theta\sigma_y}$ has $e^{\mp i\theta}$, on the unit circle.

*Checks.* For $\theta\to0$ the result tends to $I$, the trivial rotation. In physics the exponent is $-iHt/\hbar$ with $H$ an energy; $Ht/\hbar$ is dimensionless, as an exponent must be, while a unitary matrix itself carries no units.

## Common mistakes

- *Transpose is not enough for complex matrices.* $\begin{pmatrix}0&i\\i&0\end{pmatrix}$ is symmetric but not Hermitian, and its eigenvalues are $\pm i$, not real.
- *Orthogonal means orthonormal columns.* Columns that are merely perpendicular, as in $\operatorname{diag}(2,1)$, do not make a matrix orthogonal; and $\det=\pm1$ does not either: $\operatorname{diag}(2,\tfrac12)$ has determinant $1$ but stretches lengths.
- *Unitary eigenvalues are complex in general.* They lie anywhere on the unit circle, not only at $\pm1$.
- *Products.* The product of two Hermitian matrices is Hermitian only if they commute, since $(AB)^\dagger=BA$. Unitary matrices, by contrast, are closed under products.

## Why they matter

Hermitian and unitary matrices are both *normal*, $A^\dagger A=AA^\dagger$, and the *[spectral theorem](spectral-theorem.md)* shows that normal matrices are exactly the ones that can be [diagonalized](diagonalization.md) by a unitary change of basis; the orthogonality of eigenvectors proved above for Hermitian matrices is the first step of its proof. The general theory of [eigenvalues and eigenvectors](eigenvalues-and-eigenvectors.md) does not give orthogonality; these matrices do. The exponential link between Hermitian (or antisymmetric) generators and unitary (or orthogonal) groups is the starting point of *[Lie groups and Lie algebras](../lie-groups-and-lie-algebras/lie-groups-and-lie-algebras.md)*, and real symmetric matrices reappear as the matrices of *[quadratic forms](quadratic-forms.md)* and of the inertia tensor.
