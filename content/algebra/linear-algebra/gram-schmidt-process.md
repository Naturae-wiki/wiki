---
id: algebra/linear-algebra/gram-schmidt-process
title: "Gram-Schmidt process"
summary: "Turning any basis into an orthonormal one, orthogonal projections and the QR factorisation."
prerequisites: [algebra/linear-algebra/inner-product, algebra/linear-algebra/matrices]
tags: [linear-algebra, orthogonality, qr-factorisation]
aliases: [procedimento di Gram-Schmidt, ortonormalizzazione, fattorizzazione QR]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Understanding Linear Algebra"
    author: "David Austin"
    url: "https://github.com/davidaustinm/ula"
    license: "CC-BY-4.0"
    note: "Section 6.4 (Gram-Schmidt and the QR factorisation with its hypotheses); section 6.3 (projection as closest vector)."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on inner product spaces (inner-form.tex): existence of an orthonormal basis by Gram-Schmidt."
---

Calculations are easiest with basis vectors that are perpendicular to each other and of length one. A basis found in practice rarely has this property. The Gram-Schmidt process repairs it, one vector at a time: keep the direction of the first vector, remove from the second its shadow on the first, remove from the third its shadow on the plane of the first two, and so on. Whatever is left after removing the shadow is perpendicular to everything already built, and it is then rescaled to length one.

## Orthogonal projections

Let $V$ be a real or complex vector space with an [inner product](inner-product.md) $\langle\cdot,\cdot\rangle$, linear in the second argument, and norm $\|\vec v\|=\sqrt{\langle\vec v,\vec v\rangle}$. Vectors $\vec q_1,\dots,\vec q_k$ are **orthonormal** if $\langle\vec q_i,\vec q_j\rangle$ is $1$ for $i=j$ and $0$ otherwise. Let $W$ be their span, and define
$$
\pi_W(\vec v)=\sum_{i=1}^k\langle\vec q_i,\vec v\rangle\,\vec q_i .
$$

> **Projection.** The vector $\vec v-\pi_W(\vec v)$ is orthogonal to every vector of $W$, and $\pi_W(\vec v)$ is the unique point of $W$ closest to $\vec v$.

*Proof.* For each $j$, orthonormality leaves a single term in the sum:
$$
\langle\vec q_j,\vec v-\pi_W(\vec v)\rangle=\langle\vec q_j,\vec v\rangle-\sum_i\langle\vec q_i,\vec v\rangle\langle\vec q_j,\vec q_i\rangle=0 .
$$
A vector orthogonal to each $\vec q_j$ is orthogonal to all their combinations, which is the first claim. If $\vec u\in W$, then $\pi_W(\vec v)-\vec u$ also lies in $W$, so it is orthogonal to $\vec v-\pi_W(\vec v)$. Pythagoras' theorem gives
$$
\|\vec v-\vec u\|^2=\|\vec v-\pi_W(\vec v)\|^2+\|\pi_W(\vec v)-\vec u\|^2 ,
$$
which is smallest exactly when $\vec u=\pi_W(\vec v)$. $\square$

![The projection step in space. The vector v is split into its shadow on the plane W spanned by the orthonormal vectors q1 and q2, and the remainder w, which meets the plane at a right angle; w divided by its length is the next orthonormal vector](../../../figures/algebra/linear-algebra/projection-on-a-plane.svg)

## The process

> **Theorem (Gram-Schmidt).** Let $\vec a_1,\dots,\vec a_n$ be linearly independent vectors of $V$. Define, for $k=1,\dots,n$,
> $$
> \vec w_k=\vec a_k-\sum_{i=1}^{k-1}\langle\vec q_i,\vec a_k\rangle\,\vec q_i,\qquad \vec q_k=\frac{\vec w_k}{\|\vec w_k\|}.
> $$
> Then every $\vec w_k$ is non-zero, $\vec q_1,\dots,\vec q_n$ are orthonormal, and for each $k$ the vectors $\vec q_1,\dots,\vec q_k$ span the same subspace as $\vec a_1,\dots,\vec a_k$.

*Proof.* By induction on $k$. For $k=1$ we have $\vec w_1=\vec a_1\neq\vec 0$ by independence, and $\vec q_1$ is a unit vector with the same span. Suppose the statement holds for $k-1$, and let $W$ be the common span of $\vec q_1,\dots,\vec q_{k-1}$ and $\vec a_1,\dots,\vec a_{k-1}$. By definition $\vec w_k=\vec a_k-\pi_W(\vec a_k)$. If it were zero, $\vec a_k$ would lie in $W$ and would be a combination of the earlier $\vec a_i$, against independence; so the division is allowed. The projection statement says that $\vec w_k$ is orthogonal to $W$, so $\vec q_1,\dots,\vec q_k$ are orthonormal. Finally, $\vec q_k$ is a combination of $\vec a_k$ and vectors of $W$, and conversely $\vec a_k=\|\vec w_k\|\vec q_k+\pi_W(\vec a_k)$, so adding either vector to $W$ produces the same span. $\square$

Consequently every finite-dimensional inner product space has an orthonormal basis. If the starting vectors are dependent, some $\vec w_k$ is zero; this signals that $\vec a_k$ is redundant, and it can be dropped before going on.

## Worked example

In $\mathbb R^3$ take $\vec a_1=(1,1,0)$, $\vec a_2=(1,0,1)$, $\vec a_3=(0,1,1)$.

*First vector.* $\|\vec a_1\|=\sqrt2$, so $\vec q_1=\tfrac1{\sqrt2}(1,1,0)$.

*Second vector.* $\langle\vec q_1,\vec a_2\rangle=\tfrac1{\sqrt2}$, so
$$
\vec w_2=(1,0,1)-\tfrac12(1,1,0)=\left(\tfrac12,-\tfrac12,1\right),\qquad \|\vec w_2\|=\sqrt{\tfrac32},\qquad \vec q_2=\tfrac1{\sqrt6}(1,-1,2).
$$

*Third vector.* $\langle\vec q_1,\vec a_3\rangle=\tfrac1{\sqrt2}$ and $\langle\vec q_2,\vec a_3\rangle=\tfrac1{\sqrt6}$, so
$$
\vec w_3=(0,1,1)-\tfrac12(1,1,0)-\tfrac16(1,-1,2)=\left(-\tfrac23,\tfrac23,\tfrac23\right),\qquad \vec q_3=\tfrac1{\sqrt3}(-1,1,1),
$$
with $\|\vec w_3\|=\tfrac2{\sqrt3}$. Check: $\vec q_1\cdot\vec q_3$ is proportional to $-1+1=0$, and $\vec q_2\cdot\vec q_3$ to $-1-1+2=0$. As a by-product, the point of the plane spanned by $\vec a_1,\vec a_2$ closest to $\vec a_3$ is $\vec a_3-\vec w_3=\left(\tfrac23,\tfrac13,\tfrac13\right)$, at distance $\tfrac2{\sqrt3}\approx1.155$.

The process also works on functions. With $\langle f,g\rangle=\int_{-1}^1 f(x)g(x)\,\dd x$, the powers $1,x,x^2$ give, before normalising, $1$, $x$ and $x^2-\tfrac13$, since the average of $x^2$ on the interval is $\tfrac13$ and its product with $x$ integrates to zero. Up to constant factors these are the first Legendre polynomials.

## The QR factorisation

Solve the defining formulas for the original vectors:
$$
\vec a_k=\sum_{i=1}^{k-1}\langle\vec q_i,\vec a_k\rangle\,\vec q_i+\|\vec w_k\|\,\vec q_k .
$$
Only $\vec q_1,\dots,\vec q_k$ appear. Let $A$ be a real $m\times n$ [matrix](matrices.md) with linearly independent columns $\vec a_k$, and let $Q$ be the $m\times n$ matrix with columns $\vec q_k$. The formula says $A=QR$, where $R$ is upper triangular with entries $R_{ik}=\langle\vec q_i,\vec a_k\rangle$ above the diagonal and $R_{kk}=\|\vec w_k\|>0$ on it, and $Q^TQ=I$. In the example
$$
R=\begin{pmatrix}\sqrt2&\tfrac1{\sqrt2}&\tfrac1{\sqrt2}\\[2pt]0&\sqrt{\tfrac32}&\tfrac1{\sqrt6}\\[2pt]0&0&\tfrac2{\sqrt3}\end{pmatrix}.
$$
The product of the diagonal entries is $\sqrt2\cdot\sqrt{3/2}\cdot 2/\sqrt3=2$. This agrees with $|\det A|=2$, as it should, because a square $Q$ with orthonormal columns has [determinant](determinants.md) $\pm1$.

*The factorisation is unique.* Suppose $A=QR=Q'R'$, where both $Q$ and $Q'$ have orthonormal columns and both $R$ and $R'$ are upper triangular with positive diagonal. The first column says $R_{11}\vec q_1=R'_{11}\vec q'_1=\vec a_1$; taking norms gives $R_{11}=R'_{11}$, hence $\vec q_1=\vec q'_1$. If the first $k-1$ columns of $Q$ and $Q'$ agree, the inner product of $\vec a_k$ with each of them gives the same entries $R_{ik}=R'_{ik}$ for $i<k$. Subtracting those terms leaves $R_{kk}\vec q_k=R'_{kk}\vec q'_k$, and the argument used for the first column applies again. The sign condition matters: changing the sign of a column of $Q$ and of the corresponding row of $R$ leaves the product unchanged, which is why software may return a factorisation with negative diagonal entries.

The factorisation is useful for least squares. To minimise $\|Ax-b\|$, project $b$ on the column space: $Ax=QQ^Tb$, that is $QRx=QQ^Tb$. Multiplying by $Q^T$ leaves $Rx=Q^Tb$, a triangular system solved from the last row upwards. This is one way of computing a [linear regression](../../machine-learning/classical-models/linear-regression.md).

## Common mistakes and limits

*Projecting on vectors that are not orthogonal.* The sum of the separate projections of $\vec a_3$ on $\vec a_1$ and $\vec a_2$ is $\tfrac12(1,1,0)+\tfrac12(1,0,1)=\left(1,\tfrac12,\tfrac12\right)$, not the closest point $\left(\tfrac23,\tfrac13,\tfrac13\right)$. The formula for $\pi_W$ needs an orthonormal list.

*Confusing $Q^TQ$ with $QQ^T$.* The first is the $n\times n$ identity. The second is the matrix of the projection on the column space, and equals the identity only when $Q$ is square.

*Expecting one answer whatever the order.* Starting from $\vec a_2$ instead of $\vec a_1$ usually gives a different orthonormal basis.

*Trusting the formula in floating-point arithmetic.* When the vectors are nearly dependent, $\vec w_k$ is a small difference of large vectors and [rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md) can destroy orthogonality. Take the columns $(1,\varepsilon,0,0)$, $(1,0,\varepsilon,0)$, $(1,0,0,\varepsilon)$ with $\varepsilon=10^{-9}$ in double precision, where $1+\varepsilon^2$ is rounded to $1$. The formula above returns $\vec q_2$ and $\vec q_3$ with inner product about $0.5$. The *modified* process, which computes each coefficient from the vector already reduced rather than from $\vec a_k$, gives the same result in exact arithmetic and here returns about $10^{-16}$. Other remedies belong to [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md).

Orthonormal bases of eigenvectors are the subject of the [spectral theorem](spectral-theorem.md).
