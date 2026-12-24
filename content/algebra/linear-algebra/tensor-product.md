---
id: algebra/linear-algebra/tensor-product
title: Tensor product
summary: The construction that combines two vector spaces into one, used for composite systems and multi-index objects.
prerequisites: [algebra/linear-algebra/bases-and-dimension]
tags: [linear-algebra, tensor-product, entanglement]
aliases: [prodotto tensoriale, prodotto tensoriale di spazi vettoriali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Tensor product"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tensor_product"
    license: "CC-BY-SA-4.0"
    note: "Universal property, dimension as the product of dimensions, Kronecker product as the matrix of A ⊗ B, outer product of coordinate vectors."
---

The tensor product builds a larger [vector space](vector-spaces.md) out of two smaller ones, in such a way that bilinear dependence on two vectors becomes linear dependence on one new object. It is how the state spaces of separate quantum systems are joined, and it is where the indices of tensors come from.

## The idea

Suppose a quantity depends on two vectors at once and is linear in each of them separately: the dot product $\vec v\cdot\vec w$, the work done by a force along a displacement, the amplitude for particle 1 to be in one state and particle 2 in another. Such a quantity is *bilinear*, not linear, so the tools of linear algebra (matrices, eigenvalues, bases) do not apply to it directly. The tensor product repairs this. It manufactures a new space $V\otimes W$ whose elements stand for "a vector of $V$ paired with a vector of $W$", with exactly the rules that bilinearity demands, and no more. A bilinear function of $(\vec v,\vec w)$ then becomes an ordinary linear function of the single object $\vec v\otimes\vec w$.

The picture to keep in mind is a grid. A vector of $V$ is a column of $m$ numbers, a vector of $W$ a column of $n$ numbers, and an element of $V\otimes W$ is an $m\times n$ array of numbers. The arrays that come from a single pair, $\vec v\otimes\vec w$, are very special: their rows are all proportional. Most arrays are not of that form, and in quantum mechanics those extra arrays are the entangled states.

## Construction

Let $V$ and $W$ be vector spaces over the same field, with bases $\{\vec e_i\}$ ($i=1,\dots,m$) and $\{\vec f_j\}$ ($j=1,\dots,n$). The tensor product $V\otimes W$ is the vector space with basis the $mn$ symbols $\vec e_i\otimes\vec f_j$, so
$$
\dim(V\otimes W)=\dim V\cdot\dim W .
$$
For $\vec v\in V$ and $\vec w\in W$ the product $\vec v\otimes\vec w$ is defined by bilinearity: $(a\vec v+b\vec v')\otimes\vec w=a\,\vec v\otimes\vec w+b\,\vec v'\otimes\vec w$, and likewise in the second slot. In components, writing $\vec v=\sum_iv^i\vec e_i$ and $\vec w=\sum_jw^j\vec f_j$ and expanding both sums,
$$
\vec v\otimes\vec w=\sum_{i,j}v^iw^j\,\vec e_i\otimes\vec f_j ,
$$
so $\vec v\otimes\vec w$ has coefficients $c^{ij}=v^iw^j$: the outer product of the two columns. A general element is a combination $\sum_{ij}c^{ij}\,\vec e_i\otimes\vec f_j$ with an arbitrary array $c^{ij}$, and need not be of the form $\vec v\otimes\vec w$. Elements of the special form are called pure (or simple) tensors.

The definition seems to depend on the bases, but it does not. The basis-free statement is the universal property: there is a bilinear map $(\vec v,\vec w)\mapsto\vec v\otimes\vec w$ from $V\times W$ to $V\otimes W$, and for every bilinear map $\beta:V\times W\to U$ into any space $U$ there is exactly one linear map $L:V\otimes W\to U$ with $\beta(\vec v,\vec w)=L(\vec v\otimes\vec w)$. In bases the proof is one line: a bilinear $\beta$ is fixed by the $mn$ values $\beta(\vec e_i,\vec f_j)$, and $L$ must send $\vec e_i\otimes\vec f_j$ to exactly these values. For example, the dot product on $\mathbb R^2$ has $\beta(\vec e_i,\vec e_j)=\delta_{ij}$, so it becomes the linear functional that reads off $c^{11}+c^{22}$, the trace of the coefficient array.

## Operators and inner products

If $A$ acts on $V$ and $B$ on $W$, then $A\otimes B$ acts by $(A\otimes B)(\vec v\otimes\vec w)=A\vec v\otimes B\vec w$, extended linearly. As a matrix, with the basis ordered $\vec e_1\otimes\vec f_1,\vec e_1\otimes\vec f_2,\dots$, it is the Kronecker product, with each entry $A_{ij}$ replaced by the block $A_{ij}B$. In the same ordering, the vector $\vec v\otimes\vec w$ for $\vec v=(1,2)$ and $\vec w=(3,4)$ has components $(1\cdot3,\,1\cdot4,\,2\cdot3,\,2\cdot4)=(3,4,6,8)$.

If $A\vec a=\lambda\vec a$ and $B\vec b=\mu\vec b$, then $(A\otimes B)(\vec a\otimes\vec b)=\lambda\mu\,\vec a\otimes\vec b$, so the eigenvalues of $A\otimes B$ are the products $\lambda_i\mu_j$ (for diagonalizable $A$ and $B$ these $mn$ eigenvectors form a basis). It follows that $\operatorname{tr}(A\otimes B)=\operatorname{tr}A\,\operatorname{tr}B$ and $\det(A\otimes B)=(\det A)^n(\det B)^m$, with $m=\dim V$, $n=\dim W$. Operators of the form $A\otimes\mathbb 1+\mathbb 1\otimes B$, such as the total energy of two non-interacting systems or a total angular momentum, have eigenvalues $\lambda_i+\mu_j$ instead.

When $V$ and $W$ carry [inner products](inner-product.md), the product space gets one too, fixed on pure tensors by
$$
\langle\vec v\otimes\vec w,\ \vec v'\otimes\vec w'\rangle=\langle\vec v,\vec v'\rangle\,\langle\vec w,\vec w'\rangle
$$
and extended by linearity (antilinearly in the first slot when the scalars are complex). The basis $\vec e_i\otimes\vec f_j$ is orthonormal when both factor bases are, and the norm of a general element is $\big(\sum_{ij}|c^{ij}|^2\big)^{1/2}$.

## Worked example

Take $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, with eigenvalues $3$ and $1$, and $B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, with eigenvalues $1$ and $-1$. The Kronecker rule gives
$$
A\otimes B=\begin{pmatrix}0&2&0&1\\2&0&1&0\\0&1&0&2\\1&0&2&0\end{pmatrix}.
$$
Its eigenvalues, computed numerically, are $3,-3,1,-1$, exactly the four products $\lambda_i\mu_j$. Checks: the trace is $0=\operatorname{tr}A\cdot\operatorname{tr}B=4\cdot0$, and the determinant is $9=(\det A)^2(\det B)^2=3^2\cdot(-1)^2$.

Now a test of product form. The vector $\tfrac15(1,2,2,4)$ of $\mathbb R^2\otimes\mathbb R^2$ has coefficient array $\tfrac15\begin{pmatrix}1&2\\2&4\end{pmatrix}$, whose second row is twice the first: it is the pure tensor $\tfrac1{\sqrt5}(1,2)\otimes\tfrac1{\sqrt5}(1,2)$, of norm $\tfrac{1+4+4+16}{25}=1$. By contrast $\tfrac12(1,1,1,-1)$ has array $\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ with determinant $-\tfrac12\ne0$, so no choice of $\vec v,\vec w$ produces it.

## Product states and entanglement

A non-zero tensor $\sum c^{ij}\vec e_i\otimes\vec f_j$ is a pure product $\vec v\otimes\vec w$ exactly when the coefficient matrix $c^{ij}$ has rank one; for $2\times2$ that is $c^{11}c^{22}=c^{12}c^{21}$. The reason: $c^{ij}=v^iw^j$ means every row of the array is a multiple $v^i$ of the same row $w^j$, which is the definition of rank one.

![Two coefficient grids: the product of (1, 2) and (3, 4, 5) gives the 2 by 3 array with rows 3, 4, 5 and 6, 8, 10, whose rows are proportional; the singlet gives a 2 by 2 array with off-diagonal entries 1/√2 and −1/√2, of rank two](../../../figures/algebra/linear-algebra/tensor-product-coefficients.svg)

The figure shows the two cases side by side. On the left the product of $\vec v=(1,2)$ and $\vec w=(3,4,5)$ fills a $2\times3$ grid whose second row is twice the first; on the right the singlet below has a grid of rank two, which no single pair of vectors can produce.

**Example.** Two spin-$1/2$ particles each live in $\mathbb{C}^2$ with basis $\uparrow,\downarrow$, so the pair lives in a space of dimension $2\cdot2=4$ (not $2+2$). The singlet state
$$
\frac1{\sqrt2}\big(\uparrow\otimes\downarrow-\downarrow\otimes\uparrow\big)
$$
has $c^{12}=1/\sqrt2$, $c^{21}=-1/\sqrt2$, $c^{11}=c^{22}=0$. Then $c^{11}c^{22}=0\ne c^{12}c^{21}=-\tfrac12$, so it is not a product: it is entangled. Its norm is $\tfrac12+\tfrac12=1$.

A count shows how rare products are. A pure tensor is fixed by $m+n$ numbers, minus one because $(a\vec v)\otimes\vec w=\vec v\otimes(a\vec w)$, so products form an $(m+n-1)$-dimensional family inside the $mn$-dimensional space. For two qubits that is $3$ out of $4$; for ten qubits, $2^{10}=1024$ complex amplitudes against only $11$ for a product of ten single-qubit states (each qubit adds one, after the overall scale).

## Checks and common mistakes

- **Dimension check.** $\dim(V\otimes W)=mn$ reduces correctly when $W=\mathbb F$ is one-dimensional: $V\otimes\mathbb F$ is just $V$, with $\vec v\otimes a=a\vec v$.
- **Tensor product is not direct sum.** The direct sum $V\oplus W$ has dimension $m+n$ and describes "a vector of $V$ *and* a vector of $W$ side by side"; the tensor product, dimension $mn$, describes joint amplitudes. Two qubits need $4$ amplitudes, not $2+2$.
- **Not every element is a pure tensor.** Bilinearity is not linearity: $\vec v\otimes\vec w+\vec v'\otimes\vec w'$ is generally not $(\vec v+\vec v')\otimes(\vec w+\vec w')$, which contains two cross terms.
- **Order matters.** For $V=W$, $\vec v\otimes\vec w\ne\vec w\otimes\vec v$ in general; the swap map exchanges them and splits $V\otimes V$ into symmetric and antisymmetric parts, of dimensions $n(n+1)/2$ and $n(n-1)/2$.
- **Kronecker ordering is a convention.** Some texts order the product basis with the second index slow; $A\otimes B$ and $B\otimes A$ then trade places. They are related by a permutation of the basis, so eigenvalues agree but matrices do not.
- **Scalars move freely.** $(a\vec v)\otimes\vec w=\vec v\otimes(a\vec w)$, so the factors of a pure tensor are fixed only up to such rescalings.

## Use in physics

The state space of a composite quantum system is the tensor product of the spaces of its parts; entanglement is the existence of states outside the product form. In many-body physics the dimension $d^N$ for $N$ particles with $d$ levels each explains why quantum simulation is expensive: $50$ qubits already need $2^{50}\approx1.1\times10^{15}$ amplitudes, about $18$ petabytes at $16$ bytes per complex number.

In tensor calculus, an object with components $T^{ij}$ is an element of $V\otimes V$, and indices are the labels of the product basis; a lower index comes from a factor of the [dual space](dual-spaces.md) $V^*$, and the [index notation](../../geometry/vector-and-tensor-calculus/index-notation.md) and [Cartesian tensors](../../geometry/vector-and-tensor-calculus/cartesian-tensors.md) pages use exactly this structure. The [inertia tensor](../../mechanics/rigid-body/inertia-tensor.md) is an example. In group theory, the product of two [representations](../group-theory/group-representations.md) acts on the tensor product of their spaces, and splitting it into irreducible pieces is the content of the [Clebsch-Gordan coefficients](../lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md), as in the addition of angular momenta.
