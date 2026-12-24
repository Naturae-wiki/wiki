---
id: algebra/linear-algebra/jordan-normal-form
title: "Jordan normal form"
summary: "The simplest matrix of an operator that cannot be diagonalised, built from chains of generalised eigenvectors."
prerequisites: [algebra/linear-algebra/cayley-hamilton-theorem, algebra/linear-algebra/rank-and-nullity]
tags: [linear-algebra, jordan-form, generalised-eigenvectors]
aliases: [forma canonica di Jordan, forma normale di Jordan]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on eigen-things (eigenvalues.tex): Jordan form theorem, nilpotent maps as staircases, proof, multiplicities."
---

Some operators have too few eigenvectors to form a basis. The next best thing is to accept vectors that are not multiplied by a number straight away, but become eigenvectors after a few applications of $T-\lambda I$. Arranged in chains, they give a matrix that is almost diagonal: eigenvalues on the diagonal, some ones just above it, zeros elsewhere. Over the complex numbers every operator on a finite-dimensional space has such a matrix, and it is essentially unique.

## Statement

A **Jordan block** of size $k$ with eigenvalue $\lambda$ is the $k\times k$ matrix
$$
J_k(\lambda)=\begin{pmatrix}\lambda&1&&\\&\lambda&\ddots&\\&&\ddots&1\\&&&\lambda\end{pmatrix},
$$
with $\lambda$ on the diagonal, $1$ just above it, and $0$ elsewhere; $J_1(\lambda)=(\lambda)$.

> **Theorem.** Let $V\ne\{\vec 0\}$ be a finite-dimensional vector space over $\mathbb C$ and $T:V\to V$ linear. Then $V$ has a basis in which the matrix of $T$ is block diagonal, with Jordan blocks on the diagonal. The list of blocks is determined by $T$ up to order.

The field $\mathbb C$ may be replaced by any field in which the characteristic polynomial of $T$ splits into linear factors. Diagonal matrices are the case in which all blocks have size $1$.

What does a block say about the basis? If $\vec e_1,\dots,\vec e_k$ are the basis vectors of a block and $N=T-\lambda I$, its columns say $N\vec e_1=\vec 0$ and $N\vec e_j=\vec e_{j-1}$ for $j>1$. This is a **chain**
$$
\vec e_k\mapsto\vec e_{k-1}\mapsto\dots\mapsto\vec e_1\mapsto\vec 0 .
$$
Its last non-zero vector $\vec e_1$ is an eigenvector. The others are **generalised eigenvectors**: non-zero vectors killed by some power of $T-\lambda I$. The proof has two steps: separate the eigenvalues, then find chains for each of them.

## Step 1: separating the eigenvalues

Let $p(x)=\prod_{i=1}^s(x-\lambda_i)^{a_i}$ be the characteristic polynomial, with the $\lambda_i$ distinct, and let $V_i=\ker(T-\lambda_iI)^{a_i}$ be the generalised eigenspaces. We claim $V=V_1\oplus\dots\oplus V_s$.

Let $g_i(x)=p(x)/(x-\lambda_i)^{a_i}$. The polynomials $g_1,\dots,g_s$ have no common root, so their greatest common divisor is $1$, and there are polynomials $h_i$ with $\sum_ih_ig_i=1$. Put $T$ in place of $x$: every $\vec v$ is $\sum_i\vec v_i$ with $\vec v_i=h_i(T)g_i(T)\vec v$. By the [Cayley-Hamilton theorem](cayley-hamilton-theorem.md), $(T-\lambda_iI)^{a_i}\vec v_i=h_i(T)p(T)\vec v=\vec 0$, so $\vec v_i\in V_i$ and the subspaces span $V$.

For the sum to be direct, let $\vec v_1+\dots+\vec v_s=\vec 0$ with $\vec v_i\in V_i$. The polynomial $g_i$ contains the factor $(x-\lambda_j)^{a_j}$ for each $j\neq i$, so $g_i(T)\vec v_j=\vec 0$ for those $j$, and applying $g_i(T)$ to the sum gives $g_i(T)\vec v_i=\vec 0$. Also $g_j(T)\vec v_i=\vec 0$ for $j\ne i$. Therefore $\vec v_i=\sum_jh_j(T)g_j(T)\vec v_i=\vec 0$.

Each $V_i$ is mapped into itself by $T$, because $T$ commutes with $(T-\lambda_iI)^{a_i}$. On $V_i$ the operator $N=T-\lambda_iI$ is **nilpotent**: $N^{a_i}=0$.

## Step 2: chains for a nilpotent operator

> **Lemma.** If $N:W\to W$ is nilpotent and $W$ is finite-dimensional, then $W$ has a basis made of chains $\vec w,N\vec w,\dots,N^{k-1}\vec w$ with $N^k\vec w=\vec 0$.

*Proof.* Induction on $\dim W$; for $W=\{\vec 0\}$ there is nothing to do. If $\dim W>0$, then $N(W)\neq W$, since otherwise all powers of $N$ would have image $W$. By induction $N(W)$ has a basis of chains. Their first vectors lie in the image, so call them $N\vec w_1,\dots,N\vec w_\ell$, and let $k_i$ be the length of the $i$-th chain. The last vectors $N^{k_i}\vec w_i$ are independent and lie in $\ker N$; complete them with $\vec u_1,\dots,\vec u_q$ to a basis of $\ker N$.

Now lengthen each chain by putting $\vec w_i$ in front, and add each $\vec u_j$ as a chain of length one. The number of vectors is $\dim N(W)+\ell+q=\dim N(W)+\dim\ker N=\dim W$, by [rank and nullity](rank-and-nullity.md). It remains to see that they are independent. Take a vanishing combination and apply $N$. The $\vec u_j$ and the last vectors of the chains disappear, and all the others go to different basis vectors of $N(W)$; so their coefficients are zero. What is left is a combination of the last vectors and the $\vec u_j$, a basis of $\ker N$, so these coefficients vanish too. $\square$

Apply the lemma to each $V_i$ and write each chain starting from its last vector. In this basis $T=\lambda_iI+N$ has Jordan blocks on $V_i$, which proves existence.

## Counting the blocks

On a chain of length $k$ the power $N^j$ kills exactly the last $\min(j,k)$ vectors. For $N=T-\lambda I$ on the whole of $V$ (it is invertible on the other generalised eigenspaces, which contribute nothing), it follows that
$$
\dim\ker N^j-\dim\ker N^{j-1}=\text{number of blocks with eigenvalue }\lambda\text{ and size at least }j .
$$
The left-hand side does not mention any basis, so the list of blocks is determined by $T$: this proves uniqueness. For $j=1$ we read that the number of blocks for $\lambda$ is the geometric multiplicity. The sum of their sizes is the algebraic multiplicity, and the size of the largest is the exponent of $x-\lambda$ in the minimal polynomial.

![Chains of a nilpotent operator with blocks of size 3 and 2. Each arrow is one application of N. The first column of dots spans the kernel of N, of dimension 2; the first two columns span the kernel of N squared, of dimension 4; all the dots span the kernel of N cubed, of dimension 5](../../../figures/algebra/linear-algebra/jordan-chains.svg)

## Worked example

Let
$$
A=\begin{pmatrix}3&1&1\\-1&1&-1\\0&0&2\end{pmatrix}.
$$
Expanding along the last row, $\det(xI-A)=(x-2)\big[(x-3)(x-1)+1\big]=(x-2)^3$. The single eigenvalue is $2$, and
$$
N=A-2I=\begin{pmatrix}1&1&1\\-1&-1&-1\\0&0&0\end{pmatrix},\qquad N^2=0 .
$$
The rank of $N$ is $1$, so $\dim\ker N=2$ and $\dim\ker N^2=3$. There are two blocks, and $3-2=1$ of them has size at least $2$: the sizes are $2$ and $1$.

For the long chain choose a vector outside $\ker N$, say $\vec e_2=(1,0,0)$, and compute $\vec e_1=N\vec e_2=(1,-1,0)$. Complete $\vec e_1$ to a basis of $\ker N$, the plane $x+y+z=0$, with $\vec e_3=(1,0,-1)$. With these columns
$$
P=\begin{pmatrix}1&1&1\\-1&0&0\\0&0&-1\end{pmatrix},\qquad P^{-1}AP=\begin{pmatrix}2&1&0\\0&2&0\\0&0&2\end{pmatrix}.
$$
Check of the second column: $A\vec e_2=(3,-1,0)=\vec e_1+2\vec e_2$.

Powers are now easy. Since $2I$ and $N$ commute and $N^2=0$, the binomial formula stops after two terms: $A^k=2^kI+k\,2^{k-1}N$. For $k=2$ the first row is $(4,0,0)+4(1,1,1)=(8,4,4)$, the same as the product $A\cdot A$ gives. In the same way $e^{tA}=e^{2t}(I+tN)$, and this is the origin of the terms $t\,e^{\lambda t}$ in the solutions of [linear systems of differential equations](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md).

## Common mistakes and limits

*Starting a chain from an arbitrary eigenvector.* Not every eigenvector is $N$ of something. In the example the image of $N$ is the line through $(1,-1,0)$, so $N\vec w=(1,0,-1)$ has no solution. Start from the top of the chain and move down.

*Stopping at the multiplicities.* Block sizes $2,2$ and $3,1$ have the same algebraic multiplicity $4$ and geometric multiplicity $2$. The rank of $N^2$ distinguishes them: it is $0$ in the first case and $1$ in the second.

*Working over $\mathbb R$ without looking at the roots.* A rotation of the plane by $90^\circ$ has no real eigenvalue, and no Jordan form with real entries.

*Computing the form from rounded numbers.* The matrix $\begin{pmatrix}0&1\\ \varepsilon&0\end{pmatrix}$ has the two eigenvalues $\pm\sqrt\varepsilon$ for $\varepsilon>0$, so it is [diagonalisable](diagonalization.md), while for $\varepsilon=0$ it is a block of size $2$. An arbitrarily small change of an entry can alter the form. It is a tool for exact matrices and for proofs; for numerical work the [singular value decomposition](singular-value-decomposition.md) is far more stable.
