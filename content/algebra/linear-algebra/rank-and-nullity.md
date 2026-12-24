---
id: algebra/linear-algebra/rank-and-nullity
title: "Rank and nullity"
summary: "The dimensions of the image and kernel of a linear map and the theorem that adds them to that of the domain."
prerequisites: [algebra/linear-algebra/matrices, algebra/linear-algebra/linear-operators]
tags: [linear-algebra, rank, kernel]
aliases: [rango di una matrice, teorema del rango, teorema della dimensione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "D. Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Section 3.5: column space, null space, rank as number of pivots, and the sum of the two dimensions."
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/linalg/vector-space.tex: the rank-nullity theorem for linear maps between finite-dimensional spaces."
---

A linear map may lose information: whole directions of the starting space can be crushed to zero. What is not crushed survives in the image. The rank counts the dimensions that survive and the nullity counts those that are lost, and the main theorem is the balance sheet: the two together give the dimension of the space we started from. It is a simple sum, but it links two questions that look different, whether an equation has solutions and how many it has.

## Definitions

Let $V$ and $W$ be vector spaces over the same field, with $V$ finite-dimensional, and let $T:V\to W$ be a [linear map](linear-operators.md). Its **kernel** and **image** are
$$
\ker T=\{v\in V: T(v)=0\},\qquad \operatorname{im}T=\{T(v): v\in V\}.
$$
They are subspaces of $V$ and of $W$ respectively. The **nullity** of $T$ is $\dim\ker T$ and the **rank** of $T$ is $\dim\operatorname{im}T$.

For an $m\times n$ [matrix](matrices.md) $A$ we apply this to the map $x\mapsto Ax$. Since $Ax$ is the combination of the columns with coefficients $x_1,\dots,x_n$, the image is the span of the columns, so the rank is the largest number of linearly independent columns. The kernel is the set of solutions of $Ax=0$.

![Left: the plane, with the kernel of a rank one map (thick line through the origin) and four lines parallel to it. Right: each of these lines is crushed to one point of the image, which is itself a line](../../../figures/algebra/linear-algebra/rank-one-collapse.svg)

The figure shows the map of the plane with matrix $\begin{pmatrix}1&1\\ 1/2&1/2\end{pmatrix}$. Everything on the line $x+y=c$ goes to the single point $(c,c/2)$. The kernel is the line $x+y=0$, the image is the line through $(2,1)$, and $1+1=2$.

## The rank–nullity theorem

**Theorem.** If $V$ is finite-dimensional and $T:V\to W$ is linear, then
$$
\operatorname{rank}T+\operatorname{nullity}T=\dim V .
$$

A proof that extends a basis of the kernel to a basis of $V$ is given in [linear operators](linear-operators.md). Here is another, which also shows how to compute both subspaces.

*Proof for matrices.* Let $A$ be $m\times n$, let $R$ be its reduced row echelon form, and let $r$ be the number of pivots of $R$. Row operations do not change the solutions of a homogeneous [system](systems-of-linear-equations.md), so $Ax=0$ and $Rx=0$ have the same solutions.

*Nullity.* There are $n-r$ free variables. For each of them, let $h$ be the solution with that free variable equal to $1$ and the other free variables equal to $0$. A solution is determined by the values of its free variables, so every solution is the combination of these vectors $h$ whose coefficients are those values. The vectors are independent, because the free entries of a combination are its coefficients. So the nullity is $n-r$.

*Rank.* A relation $x_1a_1+\dots+x_na_n=0$ among the columns of $A$ is the same as $Ax=0$, hence the same as $Rx=0$. So the columns of $A$ and those of $R$ satisfy the same linear relations. In $R$ the pivot columns are $e_1,\dots,e_r$: they are independent, and every other column of $R$ is a combination of them, because its entries below row $r$ are zero. The same is then true in $A$, so the $r$ columns of $A$ in the pivot positions form a basis of the image. The rank is $r$, and $r+(n-r)=n$.

*General case.* The image of $T$ is spanned by the images of a basis of $V$, so it is finite-dimensional and we may replace $W$ by it. Choosing bases turns $T$ into a matrix with $n=\dim V$ columns, and coordinates preserve dimensions. $\square$

## Row rank equals column rank

**Theorem.** The rows of a matrix span a space of the same dimension as its columns; that is, $\operatorname{rank}A^{\mathsf T}=\operatorname{rank}A$.

*Proof.* Each row operation replaces rows by combinations of rows and can be undone, so $A$ and $R$ have the same row space. The $r$ nonzero rows of $R$ span it, and they are independent, because each has a $1$ in a pivot column where the others have $0$. So the row space has dimension $r$, the number of pivots, which is the rank of $A$. $\square$

In particular $\operatorname{rank}A\le\min(m,n)$: a table with $3$ rows and $1000$ columns has rank at most $3$, and so nullity at least $997$.

## Worked example

Let
$$
A=\begin{pmatrix}1&2&0&1\\2&4&1&4\\3&6&1&5\end{pmatrix}
\longrightarrow
R=\begin{pmatrix}1&2&0&1\\0&0&1&2\\0&0&0&0\end{pmatrix}.
$$
(Subtract $2R_1$ from $R_2$ and $3R_1$ from $R_3$; the two new rows are equal, so subtract one from the other.) The pivots are in columns $1$ and $3$, so the rank is $2$ and the nullity is $4-2=2$.

- *Image.* A basis is given by columns $1$ and $3$ of $A$, namely $(1,2,3)$ and $(0,1,1)$. Both satisfy $b_3=b_1+b_2$, so the image is this plane in $\mathbb R^3$. Column $4$ is column $1$ plus twice column $3$, the relation that can be read in $R$.
- *Kernel.* With $x_2$ and $x_4$ free, $x_1=-2x_2-x_4$ and $x_3=-2x_4$. A basis is $(-2,1,0,0)$ and $(-1,0,-2,1)$. Check of the second in the third row of $A$: $-3+0-2+5=0$.

So $Ax=b$ has solutions only for $b$ in a plane, and when it has them, they form a set with $2$ free parameters.

## Consequences

**Square case.** If $\dim V=\dim W=n$ is finite, then $T$ is injective if and only if it is surjective. Injective means nullity $0$, surjective means rank $n$, and the theorem says that one holds exactly when the other does.

**Rank of a product.** Let $B$ be a matrix with $n$ columns and $A$ one with $n$ rows, so that $BA$ applies $A$ first. Then
$$
\operatorname{rank}A+\operatorname{rank}B-n\;\le\;\operatorname{rank}(BA)\;\le\;\min(\operatorname{rank}A,\operatorname{rank}B).
$$
*Proof.* Restrict $B$ to the subspace $U=\operatorname{im}A$. The image of this restriction is $\operatorname{im}(BA)$ and its kernel is $U\cap\ker B$, so by the theorem
$$
\operatorname{rank}(BA)=\operatorname{rank}A-\dim(U\cap\ker B).
$$
This is at most $\operatorname{rank}A$, and it is at least $\operatorname{rank}A-\dim\ker B=\operatorname{rank}A-(n-\operatorname{rank}B)$. Finally $\operatorname{im}(BA)\subseteq\operatorname{im}B$ gives the bound by $\operatorname{rank}B$. $\square$

**Dropping finite dimension.** On the space of all real polynomials, differentiation is surjective, since every polynomial has a polynomial antiderivative, yet its kernel contains all the constants. So the square case fails when the dimension is infinite.

## Common mistakes

- **Using the wrong dimension.** The sum is the dimension of the *domain*, the number of columns. In the example it is $4$, not $3$.
- **Taking the image from the reduced matrix.** The pivot *positions* come from $R$, but the basis vectors are columns of $A$. The columns of $R$ above have third entry $0$ and span a different plane.
- **Thinking that kernel and image split the space.** Even when $V=W$ they can overlap: for $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ both are the line spanned by $(1,0)$. The dimensions still add up to $2$.
- **Trusting the exact rank of rounded data.** A small error can turn a rank of $2$ into $3$. In numerical work one looks at the [singular values](singular-value-decomposition.md) instead.

## Where it leads

For a square matrix of size $n$, rank $n$ is the same as a nonzero [determinant](determinants.md), and the rank refines that yes-or-no test. The nullity of $A-\lambda I$ is the largest number of independent [eigenvectors](eigenvalues-and-eigenvectors.md) with eigenvalue $\lambda$. Comparing it with the multiplicity of $\lambda$, for every complex eigenvalue, decides whether [diagonalization](diagonalization.md) over the complex numbers is possible.
