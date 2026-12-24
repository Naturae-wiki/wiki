---
id: algebra/linear-algebra/matrices
title: "Matrices"
summary: "Arrays of numbers that represent linear maps, their product as composition, transpose and inverse."
prerequisites: [algebra/linear-algebra/systems-of-linear-equations]
tags: [linear-algebra, matrices]
aliases: [matrici, prodotto di matrici, matrice inversa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "D. Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Sections 2.2 and 2.5 (products, matrix transformations and composition), 3.1 (inverse and its computation), 6.2 (transpose)."
---

A matrix is a rectangular table of numbers, but it is best thought of as a machine: it takes a list of numbers and returns another list, each output being a weighted sum of the inputs. Two such machines can be connected, the output of the first feeding the second, and the result is again a machine of the same kind. The rule for multiplying matrices, which looks odd when it is first met, is just the table of the combined machine. Its main properties, including the fact that order matters, follow from this.

## A matrix acts on vectors

An $m\times n$ matrix $A=(a_{ij})$ has $m$ rows and $n$ columns; $a_{ij}$ is the entry in row $i$ and column $j$. The entries here are real numbers, though any field would do. Matrices of the same shape are added entry by entry, and multiplied by a number entry by entry.

A column $x$ with $n$ entries is sent by $A$ to the column $Ax$ with $m$ entries
$$
(Ax)_i=\sum_{j=1}^n a_{ij}x_j .
$$
With this notation a [system of linear equations](systems-of-linear-equations.md) becomes the single equation $Ax=b$. Expanding the sum column by column, $Ax=x_1a_1+\dots+x_na_n$, where $a_j$ is column $j$ of $A$. In particular, if $e_j$ has $1$ in place $j$ and $0$ elsewhere, then $Ae_j=a_j$: **the columns are the images of the vectors $e_j$**.

From the formula, $A(sx+ty)=sAx+tAy$, so $x\mapsto Ax$ is a linear map from $\mathbb R^n$ to $\mathbb R^m$. Conversely every linear map $T$ between these spaces is of this form, since $T(x)=T\big(\sum_jx_je_j\big)=\sum_jx_jT(e_j)$ is $Ax$ for the matrix $A$ with columns $T(e_j)$. The version for general vector spaces, with a choice of bases, is in [linear operators](linear-operators.md).

## The product is composition

Let $B$ be $n\times p$ and $A$ be $m\times n$. Apply $B$ first and then $A$ to a column $x$ with $p$ entries:
$$
\big(A(Bx)\big)_i=\sum_{j=1}^n a_{ij}\sum_{k=1}^p b_{jk}x_k=\sum_{k=1}^p\Big(\sum_{j=1}^n a_{ij}b_{jk}\Big)x_k .
$$
The composite is therefore given by the $m\times p$ matrix
$$
(AB)_{ik}=\sum_{j=1}^n a_{ij}b_{jk},
$$
and this is the definition of the product. The number of columns of $A$ must equal the number of rows of $B$. The matrix written on the right acts first.

Composition of functions is associative, so $(AB)C=A(BC)$ whenever the shapes fit: both sides send $x$ to $A(B(Cx))$, and a matrix is determined by its action on the $e_j$. The identity matrix $I$, with ones on the diagonal and zeros elsewhere, satisfies $AI=A$ and $IA=A$ for the appropriate sizes.

**Order matters.** Let $R$ be the counterclockwise rotation by $90^\circ$ and $S$ a horizontal shear:
$$
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
S=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
RS=\begin{pmatrix}0&-1\\1&1\end{pmatrix},\quad
SR=\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
$$
The figure shows what they do to the same shape.

![An L-shaped tile (left), its image when it is sheared and then rotated (middle, matrix $RS$), and its image when it is rotated and then sheared (right, matrix $SR$). The two results differ](../../../figures/algebra/linear-algebra/shear-rotation-order.svg)

## Transpose

The transpose $A^{\mathsf T}$ is the $n\times m$ matrix with $(A^{\mathsf T})_{ij}=a_{ji}$: rows become columns. It reverses products:
$$
\big((AB)^{\mathsf T}\big)_{ki}=(AB)_{ik}=\sum_ja_{ij}b_{jk}=\sum_j(B^{\mathsf T})_{kj}(A^{\mathsf T})_{ji}=(B^{\mathsf T}A^{\mathsf T})_{ki},
$$
so $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$. For columns $x,y$ of equal length, $x^{\mathsf T}y=\sum_ix_iy_i$ is the usual dot product. If $x$ has $n$ entries and $y$ has $m$, the rule gives $(Ax)^{\mathsf T}y=x^{\mathsf T}(A^{\mathsf T}y)$. This is how the transpose enters the theory of the [inner product](inner-product.md).

## Inverse

A square matrix $A$ is **invertible** if there is a matrix $B$ with $AB=BA=I$. There is at most one: if $C$ is another, $C=C(AB)=(CA)B=B$. We write $B=A^{-1}$. If $A$ and $B$ are invertible, so is $AB$, with $(AB)^{-1}=B^{-1}A^{-1}$, because $AB\,B^{-1}A^{-1}=AA^{-1}=I$ and similarly on the other side.

**Theorem.** For an $n\times n$ matrix $A$ the following are equivalent:

- (a) $A$ is invertible;
- (b) $Ax=0$ has the single solution $x=0$;
- (c) row operations reduce $A$ to $I$;
- (d) there is $C$ with $CA=I$;
- (e) there is $B$ with $AB=I$.

*Proof.* First, a row operation on an $n\times n$ matrix $M$ equals multiplication on the left by a fixed matrix $E$, namely the result of the same operation on $I$: rows of $EM$ are combinations of rows of $M$, with coefficients in the rows of $E$. Row operations can be undone, so each such $E$ is invertible.

(a) implies (d) and (e) by definition. (d) implies (b): if $Ax=0$ then $x=CAx=0$. (b) implies (c): by the theorem on [linear systems](systems-of-linear-equations.md), a unique solution means no free variables, so there are $n$ pivots in $n$ rows and $n$ columns; they must lie on the diagonal, and the reduced form is $I$. (c) implies (a): if $E_k\cdots E_1A=I$, multiply on the left by the inverses to get $A=E_1^{-1}\cdots E_k^{-1}$, a product of invertible matrices.

So (a), (b), (c), (d) are equivalent. Finally, (e) implies (a): $AB=I$ says that $B$ satisfies (d), so $B$ is invertible, and $A=ABB^{-1}=B^{-1}$ is invertible too. $\square$

The proof also gives a method. The product $E_k\cdots E_1$ equals $A^{-1}$, and it is what the same operations make of $I$. So reduce $(A\,|\,I)$ until the left half is $I$; the right half is then $A^{-1}$.

## Worked example

Take
$$
A=\begin{pmatrix}1&2&-1\\2&5&1\\1&1&-2\end{pmatrix}.
$$
Subtract $2R_1$ from $R_2$ and $R_1$ from $R_3$, then add $R_2$ to $R_3$:
$$
(A\,|\,I)\longrightarrow
\left(\begin{array}{rrr|rrr}1&2&-1&1&0&0\\0&1&3&-2&1&0\\0&0&2&-3&1&1\end{array}\right).
$$
Halve $R_3$, subtract $3R_3$ from $R_2$, and add $R_3-2R_2$ to $R_1$. The right half becomes
$$
A^{-1}=\frac12\begin{pmatrix}-11&3&7\\5&-1&-3\\-3&1&1\end{pmatrix}.
$$
Check the first row of $A$ against the columns of $2A^{-1}$: $-11+10+3=2$, $3-2-1=0$, $7-6-1=0$, which is twice the first row of $I$, as it should be. The solution of $Ax=(1,5,2)^{\mathsf T}$ is $A^{-1}(1,5,2)^{\mathsf T}=\tfrac12(18,-6,4)^{\mathsf T}=(9,-3,2)^{\mathsf T}$, in agreement with elimination.

**Dropping a hypothesis.** The theorem needs a square matrix. With
$$
P=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}
$$
we have $PP^{\mathsf T}=I$ of size $2$, yet $P^{\mathsf T}P$ has diagonal entries $1,1,0$ and is not the identity of size $3$. A one-sided inverse of a non-square matrix is not an inverse.

## Common mistakes

- **Cancelling.** From $AB=AC$ one may conclude $B=C$ if $A$ is invertible, but not in general. Even $N^2=0$ does not force $N=0$: take $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$.
- **Expanding squares as for numbers.** $(A+B)^2=A^2+AB+BA+B^2$, and the middle terms merge into $2AB$ only when $A$ and $B$ commute.
- **Keeping the order in an inverse or a transpose.** Both reverse it. To undo "socks, then shoes", the shoes come off first.
- **Multiplying entry by entry.** That operation exists, but it does not represent composition.

## Where it leads

A single number, the [determinant](determinants.md), decides whether a square matrix is invertible. For matrices that are not invertible, or not square, [rank and nullity](rank-and-nullity.md) measure how much is lost. The same linear map has different matrices in different bases, which is the subject of [change of basis](change-of-basis.md).
