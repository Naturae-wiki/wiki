---
id: algebra/linear-algebra/tensor-product
title: Tensor product
summary: The construction that combines two vector spaces into one, used for composite systems and multi-index objects.
prerequisites: [algebra/linear-algebra/bases-and-dimension]
tags: [linear-algebra, tensor-product, entanglement]
aliases: [prodotto tensoriale]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The tensor product builds a larger [vector space](vector-spaces.md) out of two smaller ones, in such a way that bilinear dependence on two vectors becomes linear dependence on one new object. It is how the state spaces of separate quantum systems are joined.

## Construction

Let $V$ and $W$ be vector spaces with bases $\{\vec e_i\}$ ($i=1..m$) and $\{\vec f_j\}$ ($j=1..n$). The tensor product $V\otimes W$ is the vector space with basis the $mn$ symbols $\vec e_i\otimes\vec f_j$, so
$$
\dim(V\otimes W)=\dim V\cdot\dim W .
$$
For $\vec v\in V$ and $\vec w\in W$ the product $\vec v\otimes\vec w$ is defined by bilinearity: $(a\vec v+b\vec v')\otimes\vec w=a\,\vec v\otimes\vec w+b\,\vec v'\otimes\vec w$, and likewise in the second slot. In components, $\vec v\otimes\vec w$ has coefficients $v^iw^j$ in the basis $\vec e_i\otimes\vec f_j$. A general element is a combination $\sum_{ij}c^{ij}\,\vec e_i\otimes\vec f_j$ and need not be of the form $\vec v\otimes\vec w$.

## Operators and inner products

If $A$ acts on $V$ and $B$ on $W$, then $A\otimes B$ acts by $(A\otimes B)(\vec v\otimes\vec w)=A\vec v\otimes B\vec w$. As a matrix it is the Kronecker product, with each entry $A_{ij}$ replaced by the block $A_{ij}B$. For example, taking $\vec v=(1,2)$ and $\vec w=(3,4)$, the vector $\vec v\otimes\vec w$ has components $(1\cdot3,\,1\cdot4,\,2\cdot3,\,2\cdot4)=(3,4,6,8)$. When $V$ and $W$ carry [inner products](inner-product.md), the product space does too:
$$
\langle\vec v\otimes\vec w,\ \vec v'\otimes\vec w'\rangle=\langle\vec v,\vec v'\rangle\,\langle\vec w,\vec w'\rangle .
$$
Eigenvalues of $A\otimes B$ are the products $\lambda_i\mu_j$ of those of $A$ and $B$.

## Product states and entanglement

A tensor $\sum c^{ij}\vec e_i\otimes\vec f_j$ is a pure product $\vec v\otimes\vec w$ exactly when the coefficient matrix $c^{ij}$ has rank one, for $2\times2$ that is $c^{11}c^{22}=c^{12}c^{21}$.

**Example.** Two spin-$1/2$ particles each live in $\mathbb{C}^2$ with basis $\uparrow,\downarrow$, so the pair lives in a space of dimension $2\cdot2=4$ (not $2+2$). The singlet state
$$
\frac1{\sqrt2}\big(\uparrow\otimes\downarrow-\downarrow\otimes\uparrow\big)
$$
has $c^{12}=1/\sqrt2$, $c^{21}=-1/\sqrt2$, $c^{11}=c^{22}=0$. Then $c^{11}c^{22}=0\ne c^{12}c^{21}=-\tfrac12$, so it is not a product: it is entangled. Its norm is $\tfrac12+\tfrac12=1$.

## Use in physics

The state space of a composite quantum system is the tensor product of the spaces of its parts; entanglement is the existence of states outside the product form. In tensor calculus, an object with components $T^{ij}$ is an element of $V\otimes V$, and indices are the labels of the product basis. In many-body physics the dimension $d^N$ for $N$ particles with $d$ levels each explains why quantum simulation is expensive.
