---
id: algebra/linear-algebra/change-of-basis
title: "Change of basis"
summary: "How the coordinates of a vector and the matrix of a map change with the basis, and what similar matrices share."
prerequisites: [algebra/linear-algebra/matrices, algebra/linear-algebra/linear-operators]
tags: [linear-algebra, basis, similar-matrices]
aliases: [cambiamento di base, matrici simili]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "David Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Section 3.2 (coordinate systems, matrix converting between two bases) and section 4.3 (definition of similar matrices)."
---

A vector is an arrow, or a polynomial, or a function; its coordinates are numbers that appear only after somebody has chosen a basis. Choose another basis and the same vector gets other numbers, just as the same length is 1 in metres and 100 in centimetres. Changing basis is the dictionary between the two descriptions. It is useful because a map that looks tangled in one basis can look very simple in another.

## Coordinates of a vector

Let $V$ be a [vector space](vector-spaces.md) of finite dimension $n$ over a field $\mathbb F$, with an ordered basis $\mathcal B=(\vec b_1,\dots,\vec b_n)$. Every $\vec v\in V$ is $\vec v=\sum_j x_j\vec b_j$ for exactly one list of scalars, and we write $[\vec v]_{\mathcal B}=(x_1,\dots,x_n)$, thought of as a column.

Take a second basis $\mathcal B'=(\vec b'_1,\dots,\vec b'_n)$ and express each new vector in the old basis:
$$
\vec b'_j=\sum_{i=1}^n P_{ij}\,\vec b_i .
$$
The [matrix](matrices.md) $P=(P_{ij})$ has the old coordinates of the $j$-th new vector in its $j$-th column.

> **Coordinates.** For every $\vec v\in V$,
> $$[\vec v]_{\mathcal B}=P\,[\vec v]_{\mathcal B'},\qquad [\vec v]_{\mathcal B'}=P^{-1}[\vec v]_{\mathcal B}.$$

*Proof.* Write $\vec v=\sum_j x'_j\vec b'_j$ and substitute the definition of $P$:
$$
\vec v=\sum_j x'_j\sum_i P_{ij}\vec b_i=\sum_i\Big(\sum_j P_{ij}x'_j\Big)\vec b_i .
$$
Coordinates in $\mathcal B$ are unique, so $x_i=\sum_j P_{ij}x'_j$, which is the first formula. For the second we need $P$ to be invertible. If $Px'=0$, then the vector $\sum_j x'_j\vec b'_j$ has zero coordinates in $\mathcal B$, so it is the zero vector, and the independence of $\mathcal B'$ gives $x'=0$. A square matrix whose kernel is zero is invertible. $\square$

Notice the direction. The matrix $P$ is built from the *new* vectors, yet multiplying by it turns *new* coordinates into *old* ones. To obtain the new coordinates one uses the inverse. This is reasonable: if every basis vector doubles in length, the numbers needed to reach the same point are halved.

When neither basis is the standard one of $\mathbb F^n$, put the vectors of $\mathcal B$ in the columns of a matrix $M_{\mathcal B}$ and those of $\mathcal B'$ in $M_{\mathcal B'}$. A vector is $M_{\mathcal B}[\vec v]_{\mathcal B}=M_{\mathcal B'}[\vec v]_{\mathcal B'}$, hence $P=M_{\mathcal B}^{-1}M_{\mathcal B'}$: pass through the standard basis and out again.

## The matrix of a map

Let $T:V\to V$ be a [linear operator](linear-operators.md) and let $A$ be its matrix in the basis $\mathcal B$, so that $[T\vec v]_{\mathcal B}=A[\vec v]_{\mathcal B}$ for every $\vec v$. In the new basis,
$$
[T\vec v]_{\mathcal B'}=P^{-1}[T\vec v]_{\mathcal B}=P^{-1}A[\vec v]_{\mathcal B}=P^{-1}AP\,[\vec v]_{\mathcal B'} .
$$
This holds for every coordinate column, so the new matrix is
$$
A'=P^{-1}AP .
$$
Read it from right to left: translate new coordinates into old ones, apply the map there, translate back.

For a map $T:V\to W$ between two different spaces there are two independent choices. If $P$ changes the basis of $V$ and $Q$ the basis of $W$, the same argument gives $A'=Q^{-1}AP$. With so much freedom every matrix of [rank](rank-and-nullity.md) $r$ can be brought to a matrix with $r$ ones on the diagonal and zeros elsewhere: choose a basis of $V$ that ends with a basis of the kernel, and let the images of the other vectors begin the basis of $W$. An operator from a space to itself allows one choice, used on both sides, and its structure is much richer.

## Worked example

In $\mathbb R^2$ let $\mathcal B$ be the standard basis and $\vec b'_1=(2,1)$, $\vec b'_2=(1,1)$. Then
$$
P=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad P^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}.
$$
The vector $\vec v=(5,3)$ has new coordinates $P^{-1}(5,3)=(2,1)$. Check: $2(2,1)+1(1,1)=(5,3)$.

![The same vector (5, 3) read on two grids. The grey grid is the standard one; the blue grid is made of steps along the new basis vectors (2, 1) and (1, 1), and on it the vector is reached with two steps along the first and one along the second](../../../figures/algebra/linear-algebra/change-of-basis-grids.svg)

Now take the operator with standard matrix
$$
A=\begin{pmatrix}4&-2\\1&1\end{pmatrix},\qquad
P^{-1}AP=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}\begin{pmatrix}6&2\\3&2\end{pmatrix}=\begin{pmatrix}3&0\\0&2\end{pmatrix}.
$$
In the new basis the operator multiplies the first coordinate by $3$ and the second by $2$. Test it on $\vec v$: the new coordinates $(2,1)$ become $(6,2)$, that is $6(2,1)+2(1,1)=(14,8)$; directly, $A(5,3)=(20-6,\,5+3)=(14,8)$. The basis was not found by luck: its vectors are [eigenvectors](eigenvalues-and-eigenvectors.md) of $A$, and choosing them is the subject of [diagonalization](diagonalization.md).

## Similar matrices

Two $n\times n$ matrices $A$ and $A'$ over $\mathbb F$ are **similar** if $A'=P^{-1}AP$ for some invertible $P$ with entries in $\mathbb F$. By the previous section, similar matrices are the matrices of one operator in different bases. Whatever belongs to the operator must therefore be shared:

- the characteristic polynomial, because $xI-P^{-1}AP=P^{-1}(xI-A)P$ and the [determinant](determinants.md) of a product is the product of the determinants, so the factors $\det P^{-1}$ and $\det P$ cancel;
- the eigenvalues with their algebraic multiplicities, the determinant and the trace, which can all be read off that polynomial;
- the rank, since multiplying by an invertible matrix does not change it, and also the rank of $A-\lambda I$ for each scalar $\lambda$, because $P^{-1}(A-\lambda I)P=A'-\lambda I$;
- powers, in the sense that $(P^{-1}AP)^k=P^{-1}A^kP$: the inner factors $PP^{-1}$ disappear.

In the example the trace is $4+1=3+2=5$ and the determinant is $4+2=3\cdot2=6$.

Any one of these tests can prove that two matrices are *not* similar. Passing some of them is not a proof of similarity. The matrices
$$
I=\begin{pmatrix}1&0\\0&1\end{pmatrix},\qquad S=\begin{pmatrix}1&1\\0&1\end{pmatrix}
$$
have the same characteristic polynomial $(x-1)^2$, trace, determinant and rank. Yet $P^{-1}IP=I$ for every $P$, so the identity is similar to itself alone. What separates them is the rank of $A-I$: it is $0$ for $I$ and $1$ for $S$. A complete answer over the complex numbers is given by the [Jordan normal form](jordan-normal-form.md).

## Common mistakes

*Using $P$ where $P^{-1}$ is needed.* Test with a new basis vector: $\vec b'_1$ must get the new coordinates $(1,0,\dots,0)$. If the formula does not do this, it is upside down.

*Replacing $P^{-1}$ by $P^T$.* This is right for a real matrix when the columns of $P$ are orthonormal, so when both bases are orthonormal; see [orthogonal matrices](hermitian-unitary-orthogonal-matrices.md). In the example above $P^T=P\neq P^{-1}$.

*Treating every square matrix as an operator.* The matrix $G$ of a [quadratic form](quadratic-forms.md) $x^TGx$ changes by $P^TGP$, as one sees by substituting $x=Px'$. Its eigenvalues are in general not preserved: with $P=2I$ the form matrix is multiplied by $4$, while an operator matrix would not change at all.

*Forgetting the order.* A basis used for coordinates is an ordered list. Swapping two basis vectors swaps two coordinates, and exchanges two rows and the two corresponding columns of the matrix of an operator.
