---
id: algebra/linear-algebra/cayley-hamilton-theorem
title: "Cayley-Hamilton theorem and minimal polynomial"
summary: "A matrix satisfies its own characteristic equation, and the smallest polynomial that annihilates it decides diagonalisability."
prerequisites: [algebra/linear-algebra/diagonalization, algebra/linear-algebra/determinants]
tags: [linear-algebra, characteristic-polynomial, minimal-polynomial]
aliases: [teorema di Cayley-Hamilton, polinomio minimo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on determinants (dets.tex), section on characteristic polynomials and Cayley-Hamilton: statement, 2x2 example, any field."
  - title: "Minimal polynomial (linear algebra)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Minimal_polynomial_(linear_algebra)"
    license: "CC-BY-SA-4.0"
    note: "Definition, relation with the characteristic polynomial, criterion for diagonalisability."
---

The powers $I,A,A^2,\dots$ of an $n\times n$ matrix live in a space of dimension $n^2$, so they cannot be independent for ever: some combination of them must vanish. The Cayley-Hamilton theorem says that we need not go as far as the power $n^2$. The power $n$ is enough, and the combination can be read directly from the characteristic polynomial. Sometimes an even shorter combination vanishes; the shortest one, the minimal polynomial, tells us whether the matrix can be diagonalised.

## Polynomials of a matrix

Let $A$ be an $n\times n$ matrix with entries in a field $\mathbb F$. For a polynomial $f(x)=a_0+a_1x+\dots+a_dx^d$ over $\mathbb F$ set
$$
f(A)=a_0I+a_1A+\dots+a_dA^d .
$$
The constant term is multiplied by the identity matrix. Powers of $A$ commute with each other, so $(fg)(A)=f(A)g(A)=g(A)f(A)$. We say that $f$ **annihilates** $A$ if $f(A)=0$. We use the characteristic polynomial in the form
$$
p(x)=\det(xI-A)=x^n+c_{n-1}x^{n-1}+\dots+c_1x+c_0 ,
$$
which has leading coefficient $1$; the other convention, $\det(A-xI)$, differs by the factor $(-1)^n$.

> **Cayley-Hamilton theorem.** For every square matrix $A$ over a field, $p(A)=0$.

In dimension two this reads $A^2-(\operatorname{tr}A)A+(\det A)I=0$.

![A matrix acting on one vector. For the matrix with rows (1, -1) and (1, 1), trace and determinant are both 2, so A squared v must equal 2Av - 2v: going along Av twice and then back along v twice ends exactly at A squared v](../../../figures/algebra/linear-algebra/cayley-hamilton-vectors.svg)

## Proof

It is tempting to substitute $x=A$ in $\det(xI-A)$ and write $\det(A-A)=0$. This is not a proof. The determinant is a number and $p(A)$ is a matrix, and in $xI-A$ the letter $x$ is a scalar multiplying each diagonal entry of $I$.

A correct proof uses the adjugate. For every square matrix $M$, whose entries may also be polynomials, the [determinant](determinants.md) expansions along rows give $M\operatorname{adj}(M)=\det(M)I$, where the entries of $\operatorname{adj}(M)$ are, up to sign, minors of size $n-1$. Apply this to $M=xI-A$. Its minors of size $n-1$ are polynomials in $x$ of degree at most $n-1$, so we can collect powers of $x$ with matrix coefficients $B_k$ that do not contain $x$:
$$
\operatorname{adj}(xI-A)=B_0+xB_1+\dots+x^{n-1}B_{n-1}.
$$
The identity becomes
$$
(xI-A)(B_0+xB_1+\dots+x^{n-1}B_{n-1})=(x^n+c_{n-1}x^{n-1}+\dots+c_0)I .
$$
Two polynomials in $x$ are equal when their coefficients are equal. Comparing the coefficients of $x^0$, of $x^k$ for $1\le k\le n-1$, and of $x^n$:
$$
-AB_0=c_0I,\qquad B_{k-1}-AB_k=c_kI,\qquad B_{n-1}=I .
$$
Multiply the equation for $x^k$ on the left by $A^k$ and add all of them. The right-hand sides add up to $p(A)$. On the left we get
$$
-AB_0+(AB_0-A^2B_1)+(A^2B_1-A^3B_2)+\dots+(A^{n-1}B_{n-2}-A^nB_{n-1})+A^nB_{n-1} ,
$$
where each term cancels with the next. The sum is $0$, so $p(A)=0$. $\square$

## The minimal polynomial

Among the non-zero polynomials that annihilate $A$, and there are some by the theorem, take one of least degree and divide it by its leading coefficient. The result $m(x)$ is the **minimal polynomial** of $A$.

> **Properties.** (a) $m$ divides every polynomial $f$ with $f(A)=0$; in particular $m$ is unique and divides $p$. (b) $m$ and $p$ have the same roots in $\mathbb F$, namely the eigenvalues of $A$.

*Proof.* (a) Divide with remainder: $f=qm+r$ with $r=0$ or $\deg r<\deg m$. Then $r(A)=f(A)-q(A)m(A)=0$, and the choice of least degree forces $r=0$. If two monic polynomials divide each other they are equal, hence uniqueness. (b) A root of $m$ is a root of its multiple $p$. Conversely let $A\vec v=\lambda\vec v$ with $\vec v\neq\vec 0$. Then $A^k\vec v=\lambda^k\vec v$, so $\vec 0=m(A)\vec v=m(\lambda)\vec v$ and $m(\lambda)=0$. $\square$

The two polynomials can differ as much as this allows. For the identity matrix of size $n$ we have $p(x)=(x-1)^n$ but $m(x)=x-1$. At the other extreme, if $A$ has $n$ different eigenvalues in $\mathbb F$, then $m$ has $n$ different roots and must equal $p$.

To find $m$ when $p$ factors into linear terms, keep every factor $x-\lambda$ at least once and test the possible exponents, from the smallest upwards.

## The test for diagonalisability

> **Theorem.** $A$ is [diagonalisable](diagonalization.md) over $\mathbb F$ if and only if $m(x)=(x-\lambda_1)\cdots(x-\lambda_s)$ with $\lambda_1,\dots,\lambda_s\in\mathbb F$ all different.

*Proof.* Suppose $\mathbb F^n$ has a basis of eigenvectors and let $\lambda_1,\dots,\lambda_s$ be the distinct eigenvalues. The product $(A-\lambda_1I)\cdots(A-\lambda_sI)$ sends each basis vector to zero, because the factors commute and one of them kills it. So $m$ divides $\prod(x-\lambda_i)$, and by (b) it contains every factor: they are equal.

Conversely, let $m$ be such a product. Consider the Lagrange polynomials
$$
L_i(x)=\prod_{j\ne i}\frac{x-\lambda_j}{\lambda_i-\lambda_j},\qquad L_1(x)+\dots+L_s(x)=1 .
$$
The second formula holds because the difference of its two sides has degree less than $s$ and vanishes at the $s$ points $\lambda_i$. Put $A$ in place of $x$ and apply to any vector: $\vec v=\sum_iL_i(A)\vec v$. Moreover $(x-\lambda_i)L_i(x)$ is a constant multiple of $m(x)$, so $(A-\lambda_iI)L_i(A)\vec v=\vec 0$. Each term of the sum is thus zero or an eigenvector. Eigenvectors span $\mathbb F^n$, and a basis can be extracted from them. $\square$

A useful consequence: if $A^2=A$, then $m$ divides $x(x-1)$, so every projection matrix is diagonalisable. If $A^k=I$ for some $k\ge1$, then $A$ is diagonalisable over $\mathbb C$, because $x^k-1$ has $k$ different complex roots.

## Worked example

Let
$$
A=\begin{pmatrix}3&1&1\\1&3&1\\1&1&3\end{pmatrix},\qquad p(x)=(x-2)^2(x-5)=x^3-9x^2+24x-20 .
$$
The candidates for $m$ are $(x-2)(x-5)$ and $p$. In $A-2I$ all entries are $1$, and in $A-5I$ each column is made of one $-2$ and two $1$s, with sum zero, so $(A-2I)(A-5I)=0$. Hence $m(x)=(x-2)(x-5)=x^2-7x+10$ and $A$ is diagonalisable.

*Inverse.* From $A^2-7A+10I=0$ we get $A(7I-A)=10I$, so
$$
A^{-1}=\frac1{10}\begin{pmatrix}4&-1&-1\\-1&4&-1\\-1&-1&4\end{pmatrix}.
$$
Check of the first row times the first column of the product $AA^{-1}$: $(12-1-1)/10=1$.

*Powers.* Dividing $x^k$ by $m$ leaves a remainder $ax+b$ with $2a+b=2^k$ and $5a+b=5^k$, so $A^k=aA+bI$. For $k=3$, $a=(125-8)/3=39$ and $b=8-78=-70$. Then $A^3$ has $3\cdot39-70=47$ on the diagonal and $39$ elsewhere. The trace confirms it: $3\cdot47=141=8+8+125$.

Compare
$$
C=\begin{pmatrix}2&1&0\\0&2&0\\0&0&5\end{pmatrix}.
$$
It has the same characteristic polynomial, but the entry of $(C-2I)(C-5I)$ in row 1, column 2 is $-3$. So its minimal polynomial is $(x-2)^2(x-5)$, and $C$ is not diagonalisable. The characteristic polynomial alone could not tell the two apart.

## Common mistakes and where it leads

*Forgetting the identity.* The constant term contributes $c_0I$, not the number $c_0$.

*Reading $p$ instead of $m$.* A repeated root of $p$ does not prevent diagonalisation, as $A$ shows; a repeated root of $m$ does.

*Ignoring the field.* The matrix of the figure has $m(x)=x^2-2x+2$, with roots $1\pm i$: diagonalisable over $\mathbb C$, not over $\mathbb R$.

*Expecting $m$ to classify matrices.* Two matrices with equal $p$ and equal $m$ need not be [similar](change-of-basis.md). The finer information is in the [Jordan normal form](jordan-normal-form.md), whose construction starts from the theorem of this page.
