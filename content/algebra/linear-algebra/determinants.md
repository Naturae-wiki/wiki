---
id: algebra/linear-algebra/determinants
title: "Determinants"
summary: "The signed volume factor of a square matrix, its computation, and why it vanishes exactly when the matrix is not invertible."
prerequisites: [algebra/linear-algebra/matrices]
tags: [linear-algebra, determinants]
aliases: [determinante, determinanti, sviluppo di Laplace]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "D. Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Section 3.4: signed area, effect of row operations, invertibility criterion, product, cofactor expansion."
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on determinants (tex/linalg/dets.tex): multiplicativity and the formula as a sum over permutations."
---

A square matrix stretches, squeezes, turns or flips space. The determinant is the number that records its effect on volume: in the plane, a determinant of $5$ means that every region is sent to one with five times the area, and a negative sign means that the plane has also been turned over, like a sheet of paper. If the determinant is zero, space has been flattened onto something of lower dimension, and there is no way back. That is why one number can tell whether a [matrix](matrices.md) has an inverse.

## The two-dimensional case

Let $u=(a,c)$ and $v=(b,d)$ be the columns of $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. The unit square is sent to the parallelogram with sides $u$ and $v$. If $\theta$ is the angle between them, the area satisfies
$$
\text{area}^2=|u|^2|v|^2\sin^2\theta=|u|^2|v|^2-(u\cdot v)^2 .
$$
Expanding,
$$
(a^2+c^2)(b^2+d^2)-(ab+cd)^2=a^2d^2+b^2c^2-2abcd=(ad-bc)^2 ,
$$
so the area is $|ad-bc|$. We set $\det A=ad-bc$. It is positive when $v$ lies counterclockwise from $u$ (turning by less than $180^\circ$), negative on the other side, and zero when $u$ and $v$ are parallel or one of them is zero. For $u=(3,1)$ and $v=(1,2)$ the determinant is $3\cdot2-1\cdot1=5$.

![The unit square (left) and its image under the matrix with columns $u=(3,1)$ and $v=(1,2)$ (right), a parallelogram of area 5](../../../figures/algebra/linear-algebra/determinant-area.svg)

## Definition by three properties

Signed area has three properties that make sense in any dimension. Regard an $n\times n$ matrix as the list of its columns $a_1,\dots,a_n$.

**Theorem.** There is exactly one function $\det$ from $n\times n$ real matrices to $\mathbb R$ such that

1. it is linear in each column when the others are kept fixed;
2. it is zero whenever two columns are equal;
3. $\det I=1$.

It is given by
$$
\det A=\sum_{\sigma}\operatorname{sgn}(\sigma)\,a_{\sigma(1)1}a_{\sigma(2)2}\cdots a_{\sigma(n)n},
$$
where $\sigma$ runs over the permutations of $\{1,\dots,n\}$, and $\operatorname{sgn}(\sigma)$ is $+1$ or $-1$ according to whether $\sigma$ is a product of an even or an odd number of swaps.

*Proof of uniqueness.* Let $D$ satisfy 1 and 2. Exchanging two columns changes its sign: showing just those two columns,
$$
0=D(u+v,u+v)=D(u,u)+D(u,v)+D(v,u)+D(v,v)=D(u,v)+D(v,u).
$$
Write each column as $a_j=\sum_ia_{ij}e_i$ and expand by linearity:
$$
D(A)=\sum_{i_1,\dots,i_n}a_{i_11}\cdots a_{i_nn}\,D(e_{i_1},\dots,e_{i_n}).
$$
Terms with a repeated index vanish by 2. In the others the indices form a permutation $\sigma$, and swapping columns back into order gives $D(e_{\sigma(1)},\dots,e_{\sigma(n)})=\operatorname{sgn}(\sigma)D(I)$. Hence
$$
D(A)=D(I)\cdot\sum_\sigma\operatorname{sgn}(\sigma)a_{\sigma(1)1}\cdots a_{\sigma(n)n}. \qquad(*)
$$
With property 3 this is the stated formula.

*Proof of existence.* We check that the formula has the three properties, using the standard fact that the sign is well defined. Each term contains exactly one entry from each column, so 1 holds. For $A=I$ only the identity permutation contributes, so 3 holds. For 2, suppose columns $p$ and $q$ are equal, and let $\tau$ swap $p$ and $q$. The permutations $\sigma$ and $\sigma\tau$ give the same product of entries with opposite signs, so the terms cancel in pairs. $\square$

## Products and invertibility

**Theorem.** For $n\times n$ matrices, $\det(AB)=\det A\,\det B$. Moreover $A$ is invertible if and only if $\det A\neq0$, and then $\det(A^{-1})=1/\det A$.

*Proof.* Fix $A$ and put $D(B)=\det(AB)$. The columns of $AB$ are $Ab_1,\dots,Ab_n$, so $D$ is linear in each column of $B$ and vanishes when two of them are equal. By $(*)$, $D(B)=D(I)\det B=\det A\,\det B$.

If $A$ is invertible, $1=\det I=\det A\,\det(A^{-1})$, so $\det A\neq0$. If $A$ is not invertible, then $Ax=0$ has a solution $x\neq0$, as shown in [matrices](matrices.md). This says that some column of $A$ is a combination of the others. Replacing it by that combination and expanding by linearity gives a sum of determinants with two equal columns, so $\det A=0$. $\square$

What about volume in dimension $n$? For parallelepipeds, $|\det A|$ is the volume of the image of the unit cube. The key step is that adding to one edge a multiple of another slides a face parallel to itself and leaves both the volume and the determinant unchanged. We do not prove the general statement here.

The product rule fits this picture. If $B$ multiplies volumes by $2$ and $A$ multiplies them by $3$, doing one after the other multiplies them by $6$, in either order, even when $AB$ and $BA$ are different matrices.

## Computing by elimination

The formula has $n!$ terms, already $3\,628\,800$ for $n=10$. Row reduction is much faster. First, $\det A^{\mathsf T}=\det A$: reordering the factors in each term replaces $\sigma$ by $\sigma^{-1}$, which has the same sign. So columns and rows play the same role, and

- swapping two rows changes the sign;
- multiplying a row by $c$ multiplies the determinant by $c$;
- adding to a row a multiple of another changes nothing, since the extra term has two proportional rows;
- the determinant of a triangular matrix is the product of its diagonal entries, because any permutation other than the identity picks some entry on the zero side.

**Example.** For a number $a$, subtracting multiples of the first row and then adding the second row to the third,
$$
\det\begin{pmatrix}1&2&-1\\2&5&1\\1&1&a\end{pmatrix}
=\det\begin{pmatrix}1&2&-1\\0&1&3\\0&-1&a+1\end{pmatrix}
=\det\begin{pmatrix}1&2&-1\\0&1&3\\0&0&a+4\end{pmatrix}=a+4 .
$$
Check with the six terms of the formula: $5a+2-2+5-4a-1=a+4$. The matrix is invertible except for $a=-4$, the value at which the corresponding [linear system](systems-of-linear-equations.md) stops having a unique solution.

For small matrices, or those with many zeros, one can also expand along the first row, $\det A=\sum_j(-1)^{1+j}a_{1j}\det A_{1j}$, where $A_{1j}$ is $A$ without row $1$ and column $j$; we quote this cofactor expansion without proof. For $a=-2$ it gives $1\cdot(-11)-2\cdot(-5)+(-1)\cdot(-3)=2$, again $a+4$.

## Common mistakes

- **Taking a scalar out once.** Since each of the $n$ columns is multiplied, $\det(cA)=c^n\det A$. For $n=2$, $\det(-A)=\det A$.
- **Adding determinants.** In general $\det(A+B)\neq\det A+\det B$: with $A=B=I$ of size $2$ the left side is $4$ and the right side is $2$. Linearity holds in one column at a time.
- **Reading a small determinant as "almost singular".** The matrix $\tfrac1{10}I$ of size $10$ has determinant $10^{-10}$, yet its inverse is simply $10I$.
- **Forgetting where the entries live.** Over the integers, "nonzero" is not enough: the matrix with diagonal $2,1$ has determinant $2$, but its inverse contains $\tfrac12$. An integer matrix has an integer inverse exactly when its determinant is $\pm1$.

## Where it leads

The equation $\det(A-\lambda I)=0$ finds the [eigenvalues](eigenvalues-and-eigenvectors.md) of $A$. Since $\det(S^{-1}AS)=\det A$, the determinant belongs to the [linear operator](linear-operators.md) and not to the basis used to describe it, a point taken up in [change of basis](change-of-basis.md). When it is zero, [rank and nullity](rank-and-nullity.md) say how many dimensions have been lost.
