---
id: algebra/linear-algebra/dual-spaces
title: Dual spaces
summary: The space of linear functionals on a vector space, underlying bras, covectors and one-forms.
prerequisites: [algebra/linear-algebra/linear-operators]
tags: [linear-algebra, dual-space, covectors]
aliases: [spazi duali, spazio duale, funzionali lineari]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Dual space"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dual_space"
    license: "CC-BY-SA-4.0"
    note: "Dual basis, transpose map, natural injection into the double dual, annihilators, algebraic dual of an infinite-dimensional space being larger."
---

Every vector space $V$ comes with a companion: the space of all linear maps from $V$ to its scalars. These maps, the covectors, behave differently from vectors under a change of basis, and the distinction is essential in tensor calculus and in the bra-ket notation.

## The idea

A vector is something you measure; a covector is a way of measuring. The rate at which temperature changes along a direction, the work a fixed force does on a displacement, the $x$-coordinate of a point: each takes a vector and returns a number, and does so linearly (twice the displacement, twice the work). These measuring devices can themselves be added and scaled, so they form a vector space of their own, the dual space.

A helpful picture in the plane: a covector is a family of equally spaced parallel lines, its level lines, and its value on a vector is the number of lines the arrow crosses. Doubling the covector packs the lines twice as densely. Note that this picture needs no lengths or angles: counting crossings works without any inner product, which is why vectors and covectors are genuinely different objects until a metric is chosen.

## Definition

A linear functional on a vector space $V$ over the field $\mathbb{F}$ (real or complex numbers) is a [linear map](linear-operators.md) $\varphi:V\to\mathbb{F}$. Functionals can be added and scaled pointwise, $(a\varphi+b\psi)(\vec v)=a\varphi(\vec v)+b\psi(\vec v)$, and the result is again linear, so they form a vector space $V^*$, the dual space. If $V$ has finite dimension $n$, then $\dim V^*=n$, as the dual basis below shows. Elements of $V^*$ are called covectors, linear forms or one-forms; in quantum mechanics, bras.

## The dual basis

Given a basis $\{\vec e_j\}$ of $V$, the dual basis $\{\varepsilon^i\}$ of $V^*$ is defined by
$$
\varepsilon^i(\vec e_j)=\delta^i_j ,
$$
so that $\varepsilon^i$ extracts the $i$-th component: $\varepsilon^i(\vec v)=v^i$. Any functional is $\varphi=\sum_i\varphi_i\varepsilon^i$ with components $\varphi_i=\varphi(\vec e_i)$, and $\varphi(\vec v)=\sum_i\varphi_iv^i$.

*Why this is a basis.* A linear map is fixed by its values on a basis, so $\varphi$ is fixed by the $n$ numbers $\varphi(\vec e_i)$; the functional $\sum_i\varphi(\vec e_i)\,\varepsilon^i$ takes the same values on every $\vec e_j$, hence equals $\varphi$, so the $\varepsilon^i$ span. If $\sum_ic_i\varepsilon^i=0$, applying it to $\vec e_j$ gives $c_j=0$, so they are independent. Thus $\dim V^*=n$.

*Change of basis.* Let the new basis be $\vec e'_j=\sum_iS_{ij}\vec e_i$, with $S$ invertible. A fixed vector satisfies $\vec v=\sum_jv'^j\vec e'_j=\sum_i\big(\sum_jS_{ij}v'^j\big)\vec e_i$, so $v=Sv'$ and the new components are $v'=S^{-1}v$. A covector's new components are $\varphi'_j=\varphi(\vec e'_j)=\sum_iS_{ij}\varphi_i$, that is $\varphi'=S^{\mathsf T}\varphi$. Vector components transform with $S^{-1}$ (contravariantly), covector components with $S^{\mathsf T}$ (covariantly), and the pairing is invariant: $\varphi'^{\mathsf T}v'=\varphi^{\mathsf T}S\,S^{-1}v=\varphi^{\mathsf T}v$. In the same way the rows of $S^{-1}$ are the components of the new dual basis.

## Worked example

In $\mathbb{R}^2$ take the basis $\vec e_1=(1,1)$, $\vec e_2=(1,-1)$, so $S=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ and $S^{-1}=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$. The rows of $S^{-1}$ give the dual basis $\varepsilon^1(x,y)=(x+y)/2$ and $\varepsilon^2(x,y)=(x-y)/2$: indeed $\varepsilon^1(\vec e_1)=1$, $\varepsilon^1(\vec e_2)=0$, $\varepsilon^2(\vec e_1)=0$, $\varepsilon^2(\vec e_2)=1$. The functional $\varphi(x,y)=3x+y$ has $\varphi(\vec e_1)=4$ and $\varphi(\vec e_2)=2$, so $\varphi=4\varepsilon^1+2\varepsilon^2$; this agrees with $S^{\mathsf T}(3,1)=(4,2)$. Check: $\tfrac{4(x+y)+2(x-y)}{2}=3x+y$.

Now evaluate on $\vec v=(3,1)$. In the standard basis $\varphi(\vec v)=3\cdot3+1\cdot1=10$. In the new basis $v'=S^{-1}(3,1)=(2,1)$, i.e. $\vec v=2\vec e_1+\vec e_2$, and $\varphi(\vec v)=4\cdot2+2\cdot1=10$. The components changed in opposite ways and the number did not.

![Level lines of φ(x, y) = 3x + y drawn as parallel lines labelled 0 to 7; the arrow e₁ = (1, 1) crosses four of them and the dashed arrow e₂ = (1, −1) crosses two](../../../figures/algebra/linear-algebra/dual-space-level-lines.svg)

The figure draws $\varphi$ as its level lines $3x+y=k$. The arrow $\vec e_1$ runs from the line $k=0$ to the line $k=4$, and $\vec e_2$ to the line $k=2$: the components $\varphi_1=4$, $\varphi_2=2$ are just these crossing counts.

## Transpose, annihilator and double dual

A linear map $T:V\to W$ induces a map the other way, the transpose $T^{\mathsf T}:W^*\to V^*$, $(T^{\mathsf T}\psi)(\vec v)=\psi(T\vec v)$. In dual bases its matrix is the transpose of the matrix of $T$, which is where the matrix transpose comes from, and it reverses products: $(ST)^{\mathsf T}=T^{\mathsf T}S^{\mathsf T}$.

The annihilator of a subspace $U\subseteq V$ is the set $U^0\subseteq V^*$ of functionals that vanish on all of $U$. Extending a basis of $U$ (dimension $k$) to one of $V$, the functionals vanishing on $U$ are combinations of the last $n-k$ dual basis vectors, so $\dim U^0=n-\dim U$. For instance, the functionals on $\mathbb R^3$ that vanish on the $xy$-plane are the multiples of $\varepsilon^3(x,y,z)=z$.

Finally, each $\vec v\in V$ defines a functional on $V^*$, namely $\varphi\mapsto\varphi(\vec v)$. This map $V\to V^{**}$ uses no basis and no inner product, is injective, and for finite $n$ is an isomorphism because both sides have dimension $n$. So the dual of the dual is canonically the original space, while $V\cong V^*$ needs a choice (a basis or an inner product).

## Inner products and bras

An [inner product](inner-product.md) identifies $V$ with $V^*$: to each $\vec u\in V$ corresponds the functional $\varphi_{\vec u}(\vec v)=\langle\vec u,\vec v\rangle$, and in finite dimension every functional arises from exactly one $\vec u$ (the Riesz representation theorem). The identification depends on the inner product. With the ordinary dot product on $\mathbb R^2$, $\varphi(x,y)=3x+y$ corresponds to $\vec u=(3,1)$; with $\langle\vec u,\vec v\rangle=u_xv_x+4u_yv_y$ the same $\varphi$ corresponds to $\vec u=(3,\tfrac14)$, since $3x+4\cdot\tfrac14y=3x+y$. In components the metric $g_{ij}$ lowers an index, $\varphi_i=\sum_jg_{ij}u^j$.

In Dirac notation a ket $|\psi\rangle$ is a vector, the bra $\langle\phi|$ is the functional $|\psi\rangle\mapsto\langle\phi|\psi\rangle$, and $\langle\phi|\psi\rangle$ is a number. On a complex space the bra of $c\,|\phi\rangle$ is $c^*\langle\phi|$, because the inner product is antilinear in its first slot. Without an inner product there is no canonical identification of $V$ with $V^*$, only the pairing given by the evaluation $\varphi(\vec v)$.

## Common mistakes

- **A dual basis vector depends on the whole basis.** With $\vec e_1=(1,0)$, $\vec e_2=(0,1)$, $\varepsilon^1(x,y)=x$. Change only $\vec e_2$ to $(1,1)$: now $\varepsilon^1(x,y)=x-y$, although $\vec e_1$ did not move.
- **Covector components are not vector components.** Treating the gradient as a vector with the same transformation law gives wrong answers in non-orthonormal or curvilinear coordinates.
- **The transpose is not the inverse.** Covectors transform with $S^{\mathsf T}$ acting on old components, vectors with $S^{-1}$; the two coincide only for orthogonal $S$, which is why the distinction is invisible in Cartesian coordinates.
- **Infinite dimension is different.** The algebraic dual of an infinite-dimensional space is strictly larger than the space, and $V\to V^{**}$ is no longer onto.

## Use in physics

Vector components carry upper indices and covector components lower indices, as worked out in [covariance and contravariance](../../geometry/vector-and-tensor-calculus/covariance-and-contravariance.md). The [gradient](../../geometry/vector-and-tensor-calculus/gradient.md) of a scalar function $f$ is naturally a covector, since $\dd f(\vec v)$ gives the change of $f$ along $\vec v$; on curved spaces this becomes the one-form of [differential forms](../../geometry/differential-geometry/differential-forms.md). In special and general relativity, the metric, which is not positive definite, plays the role of the inner product and converts between the two kinds. Tensors with lower indices are elements of [tensor products](tensor-product.md) with factors $V^*$.

Bras in quantum mechanics are elements of the dual space of the state space. In infinite dimensions one uses the continuous dual: in a [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md) it is again identified with the space by the Riesz theorem, but on smaller spaces of test functions it is larger. The Dirac delta, $f\mapsto f(0)$, is a continuous linear functional on continuous functions that is not the inner product with any square-integrable function; [rigged Hilbert spaces](../../analysis/distributions-and-function-spaces/rigged-hilbert-spaces.md) give such bras a home.
