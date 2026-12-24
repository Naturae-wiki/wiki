---
id: algebra/linear-algebra/singular-value-decomposition
title: "Singular value decomposition"
summary: "Every matrix is a rotation, a stretch along axes and another rotation, with the best low-rank approximations."
prerequisites: [algebra/linear-algebra/spectral-theorem, algebra/linear-algebra/rank-and-nullity]
tags: [linear-algebra, singular-values, low-rank-approximation]
aliases: [decomposizione ai valori singolari, valori singolari]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "David Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Section 7.4 (theorem, Gram matrix, reduced form, bases of the four subspaces) and section 7.5 (rank k approximations)."
---

A matrix with two columns sends the unit circle to an ellipse, possibly squashed flat. The singular value decomposition describes a matrix by that ellipse, or by its analogue in higher dimension: which perpendicular directions of the input become the axes of the ellipse, how long the semi-axes are, and where they point in the output. Diagonalization uses one basis and fails for some square matrices. Here we allow two orthonormal bases, one for the input and one for the output, and in exchange the description exists for every real matrix, square or not.

The word "rotation" is used loosely in the summary above: the two orthogonal matrices involved may also contain a reflection.

## Statement

> **Theorem.** Let $A$ be a real $m\times n$ matrix of [rank](rank-and-nullity.md) $r$. There are an orthogonal $m\times m$ matrix $U$, an orthogonal $n\times n$ matrix $V$ and an $m\times n$ matrix $\Sigma$, whose entries are zero except for $\Sigma_{ii}=\sigma_i$ with
> $$\sigma_1\ge\sigma_2\ge\dots\ge\sigma_r>0,\qquad \sigma_i=0\ \text{ for } i>r,$$
> such that $A=U\Sigma V^T$. The numbers $\sigma_i$ are determined by $A$.

The $\sigma_i$, for $i\le\min(m,n)$, are the **singular values**. The columns $\vec v_i$ of $V$ are right singular vectors and the columns $\vec u_i$ of $U$ are left singular vectors. Column by column, $AV=U\Sigma$ says
$$
A\vec v_i=\sigma_i\vec u_i\ \ (i\le r),\qquad A\vec v_i=\vec 0\ \ (i>r).
$$
For complex matrices the same holds with unitary $U,V$ and the conjugate transpose in place of $V^T$.

## Proof

The matrix $G=A^TA$ is symmetric, $n\times n$. By the [spectral theorem](spectral-theorem.md) there is an orthonormal basis $\vec v_1,\dots,\vec v_n$ of $\mathbb R^n$ with $G\vec v_i=\lambda_i\vec v_i$. The images of these vectors are mutually orthogonal, since
$$
(A\vec v_i)\cdot(A\vec v_j)=\vec v_i^{\,T}A^TA\vec v_j=\lambda_j\,\vec v_i\cdot\vec v_j ,
$$
which is $0$ for $i\ne j$ and $\|A\vec v_i\|^2=\lambda_i$ for $i=j$. In particular $\lambda_i\ge0$. Order the vectors so that $\lambda_1\ge\dots\ge\lambda_n$ and set $\sigma_i=\sqrt{\lambda_i}$.

Let $s$ be the number of positive $\lambda_i$. For $i\le s$ define $\vec u_i=A\vec v_i/\sigma_i$; by the computation above these are orthonormal vectors of $\mathbb R^m$. For $i>s$ we have $\|A\vec v_i\|=0$, so $A\vec v_i=\vec 0$. The image of $A$ is spanned by all the $A\vec v_i$, hence by $\vec u_1,\dots,\vec u_s$, which are independent; so $s=r$. Complete $\vec u_1,\dots,\vec u_r$ to an orthonormal basis of $\mathbb R^m$, for instance with the [Gram-Schmidt process](gram-schmidt-process.md). With these columns, $AV=U\Sigma$, and since $VV^T=I$ we get $A=U\Sigma V^T$.

Finally, if $A=U\Sigma V^T$ is any decomposition of this kind, then $A^TA=V\Sigma^T\Sigma V^T$. So the squares $\sigma_i^2$, completed with zeros when $m<n$, are the eigenvalues of $A^TA$ with their multiplicities, and $A$ determines them. $\square$

Dropping the zero terms gives the reduced form
$$
A=\sum_{i=1}^r\sigma_i\,\vec u_i\vec v_i^{\,T},
$$
a sum of $r$ matrices of rank one. It also displays the main subspaces of $A$: $\vec u_1,\dots,\vec u_r$ is an orthonormal basis of the image and $\vec v_{r+1},\dots,\vec v_n$ one of the kernel, in agreement with the dimension count $r+(n-r)=n$.

Read from right to left, $A\vec x=U\Sigma V^T\vec x$ is a recipe in three steps. First, $V^T$ computes the coordinates of $\vec x$ in the basis of right singular vectors. Then $\Sigma$ multiplies each coordinate by its singular value, dropping coordinates or adding zeros if the two dimensions differ. Finally, $U$ uses the results as coordinates in the basis of left singular vectors. The first and the last step preserve lengths and angles, so every distortion produced by $A$ happens in the middle one.

## Worked example

Take
$$
A=\begin{pmatrix}3&0\\4&5\end{pmatrix},\qquad A^TA=\begin{pmatrix}25&20\\20&25\end{pmatrix}.
$$
The eigenvalues of $A^TA$ are $25\pm20$, with eigenvectors $\vec v_1=\tfrac1{\sqrt2}(1,1)$ for $45$ and $\vec v_2=\tfrac1{\sqrt2}(1,-1)$ for $5$. So $\sigma_1=3\sqrt5\approx6.71$ and $\sigma_2=\sqrt5\approx2.24$. The left vectors follow:
$$
\vec u_1=\frac{A\vec v_1}{\sigma_1}=\frac{(3,9)}{\sqrt2\cdot3\sqrt5}=\frac{(1,3)}{\sqrt{10}},\qquad
\vec u_2=\frac{A\vec v_2}{\sigma_2}=\frac{(3,-1)}{\sqrt2\cdot\sqrt5}=\frac{(3,-1)}{\sqrt{10}} .
$$
They are orthogonal, as promised. Two checks: $\sigma_1\sigma_2=15=\det A$, up to sign, because orthogonal matrices have determinant $\pm1$; and $\sigma_1^2+\sigma_2^2=50=9+0+16+25$, the sum of the squares of the entries, which is the trace of $A^TA$.

Compare with the eigenvalues of $A$, which are $3$ and $5$, on the diagonal of the triangular matrix. Singular values are not eigenvalues: no unit vector is stretched by more than $6.71$, yet some are stretched by more than the largest eigenvalue, $5$.

![The matrix of the example acts on the unit circle. The perpendicular unit vectors v1 and v2 on the left go to the perpendicular semi-axes of the ellipse on the right, with lengths 6.71 and 2.24](../../../figures/algebra/linear-algebra/svd-circle-to-ellipse.svg)

## Best approximation of low rank

Let $\|A\|=\max_{\|\vec x\|=1}\|A\vec x\|$ be the operator norm. Writing $\vec x=\sum c_i\vec v_i$ with $\sum c_i^2=1$, we find $\|A\vec x\|^2=\sum\sigma_i^2c_i^2\le\sigma_1^2$, with equality at $\vec x=\vec v_1$. Hence $\|A\|=\sigma_1$. For $k<r$ let
$$
A_k=\sum_{i=1}^k\sigma_i\vec u_i\vec v_i^{\,T}
$$
be the matrix obtained by keeping the first $k$ terms.

> **Theorem.** If $B$ is an $m\times n$ matrix of rank at most $k$, then $\|A-B\|\ge\sigma_{k+1}=\|A-A_k\|$.

*Proof.* The difference $A-A_k=\sum_{i>k}\sigma_i\vec u_i\vec v_i^{\,T}$ has largest singular value $\sigma_{k+1}$, which is its norm. Now let $B$ have rank at most $k$. By rank and nullity $\dim\ker B\ge n-k$. The span $S$ of $\vec v_1,\dots,\vec v_{k+1}$ has dimension $k+1$. The two dimensions add up to more than $n$, so $S$ and $\ker B$ share a unit vector $\vec x=\sum_{i\le k+1}c_i\vec v_i$. For this vector
$$
\|(A-B)\vec x\|^2=\|A\vec x\|^2=\sum_{i\le k+1}\sigma_i^2c_i^2\ge\sigma_{k+1}^2\sum_{i\le k+1}c_i^2=\sigma_{k+1}^2. \qquad\square
$$

The matrix $A_k$ is also a best approximation when the error is measured by the square root of the sum of the squared entries (the Frobenius norm); we do not prove that version here.

In the example, $A_1=\sigma_1\vec u_1\vec v_1^{\,T}=\begin{pmatrix}1.5&1.5\\4.5&4.5\end{pmatrix}$, and the error $A-A_1=\begin{pmatrix}1.5&-1.5\\-0.5&0.5\end{pmatrix}$ has squared entries adding up to $5=\sigma_2^2$. A matrix of size $m\times n$ needs $mn$ numbers, while $A_k$ needs about $k(m+n+1)$. When the singular values fall quickly, a few terms are a good and much shorter description.

## Common mistakes and where it leads

*Choosing the $\vec u_i$ independently.* Eigenvectors of $AA^T$ do give left singular vectors, but signs, and bases inside repeated eigenvalues, must match those of the $\vec v_i$. Computing $\vec u_i=A\vec v_i/\sigma_i$ settles this automatically.

*Believing that $U$ and $V$ are unique.* Replacing $\vec u_i,\vec v_i$ by $-\vec u_i,-\vec v_i$ changes nothing in $A$. For $A=I$ every orthogonal $U=V$ works.

*Identifying $\sigma_i$ with $|\lambda_i|$.* That is correct for symmetric matrices. The matrix $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ has only the eigenvalue $0$, but singular values $1$ and $0$.

*Forming $A^TA$ on a computer.* The proof does it, but squaring the singular values can lose the small ones to rounding, so practical algorithms avoid it; see [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md).

*Expecting the kernel to need separate work.* The right singular vectors with singular value zero, together with the columns of $V$ beyond the number of rows, already form an orthonormal basis of it.

Applied to a table of centred data, the right singular vectors are the directions found by [principal component analysis](../../machine-learning/classical-models/principal-component-analysis.md). The ratio $\sigma_1/\sigma_n$ of an invertible matrix measures how strongly relative errors in $\vec b$ can be amplified, in the worst case, when solving $A\vec x=\vec b$.
