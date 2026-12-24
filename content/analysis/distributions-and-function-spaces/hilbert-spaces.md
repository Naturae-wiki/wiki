---
id: analysis/distributions-and-function-spaces/hilbert-spaces
title: Hilbert spaces
summary: Complete inner product spaces, infinite-dimensional generalizations of Euclidean space.
prerequisites: [analysis/distributions-and-function-spaces/l2-spaces]
tags: [hilbert-space, completeness, quantum-mechanics]
aliases: [spazi di Hilbert, spazio di Hilbert]
references:
  - title: "Hilbert space"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hilbert_space"
    license: "CC-BY-SA-4.0"
    note: "Definition, completeness, parallelogram law, projection theorem, Riesz representation, bases, separable spaces and l2."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

In ordinary space, the shortest way from a point to a plane is along the perpendicular. A **Hilbert space** is any space of vectors, possibly with infinitely many dimensions, in which statements like this remain true. It has lengths and angles, because it has an inner product. It also has no missing points: a sequence that ought to converge does so inside the space. The vectors may be lists of numbers, functions, or the states of a quantum system. The reward is that geometric intuition from three dimensions, such as dropping a perpendicular or splitting a vector into components, solves problems about functions.

## Definition

A Hilbert space $\mathcal H$ is a complex (or real) vector space with two properties.

1. It has an [inner product](../../algebra/linear-algebra/inner-product.md) $\langle u,v\rangle$: linear in $v$, with $\langle v,u\rangle=\langle u,v\rangle^*$, and with $\langle u,u\rangle>0$ unless $u=0$. This defines the norm $\|u\|=\sqrt{\langle u,u\rangle}$.
2. It is **complete**: if $\|u_n-u_m\|\to0$ as $n,m\to\infty$ (a *Cauchy sequence*), there is a $u$ in $\mathcal H$ with $\|u_n-u\|\to0$.

Three examples cover most uses: $\mathbb C^N$ with $\langle u,v\rangle=\sum_iu_i^*v_i$; the space $\ell^2$ of infinite sequences with $\sum_n|c_n|^2<\infty$; and [$L^2(\Omega)$](l2-spaces.md), the square-integrable functions.

**What completeness excludes.** Consider sequences with only finitely many non-zero entries, and the vectors $u_1=(1,0,0,\dots)$, $u_2=(1,\frac12,0,\dots)$, $u_3=(1,\frac12,\frac14,0,\dots)$. They crowd together, but their limit $(1,\frac12,\frac14,\frac18,\dots)$ has infinitely many non-zero entries. It is missing from that space and present in $\ell^2$, where its squared norm is $\sum_n4^{-n}=\frac43$. Every inner product space can be completed by adding such limits.

**Parallelogram law.** Expanding the inner products and adding gives

$$
\|u+v\|^2+\|u-v\|^2=2\|u\|^2+2\|v\|^2 .
$$

A norm comes from an inner product only if it obeys this law. Measuring functions on $[0,1]$ by their largest value fails: for $u=1$, $v=x$ the left side is $2^2+1^2=5$ and the right side is $4$.

## The projection theorem

Let $\mathcal M$ be a closed subspace, meaning one that contains the limits of its own sequences. **Every $f\in\mathcal H$ splits in exactly one way as $f=f_\parallel+f_\perp$, with $f_\parallel$ in $\mathcal M$ and $f_\perp$ orthogonal to all of $\mathcal M$; and $f_\parallel$ is the point of $\mathcal M$ closest to $f$.**

**A closest point exists.** Let $d$ be the greatest lower bound of the distances from $f$ to points of $\mathcal M$, and choose $u_n\in\mathcal M$ with $\|f-u_n\|\to d$. Apply the parallelogram law to $f-u_n$ and $f-u_m$:

$$
\|u_n-u_m\|^2=2\|f-u_n\|^2+2\|f-u_m\|^2-4\left\|f-\tfrac12(u_n+u_m)\right\|^2 .
$$

The midpoint lies in $\mathcal M$, so the last term is at most $-4d^2$, while the first two tend to $2d^2$ each. Hence $\|u_n-u_m\|\to0$. Completeness supplies a limit $f_\parallel$, and since $\mathcal M$ is closed the limit is in $\mathcal M$. This is the step that would fail in a space with holes.

**The error is perpendicular.** Write $e=f-f_\parallel$ and take any $v\in\mathcal M$ of norm one. With $c=\langle v,e\rangle$, the point $f_\parallel+cv$ is also in $\mathcal M$, and

$$
\|e-cv\|^2=\|e\|^2-|c|^2 .
$$

It cannot be closer to $f$ than the closest point, so $c=0$.

**The splitting is unique.** The difference of two such splittings is a vector that lies in $\mathcal M$ and is orthogonal to $\mathcal M$. It is orthogonal to itself, hence zero.

## Orthonormal bases

A set of vectors with $\langle e_m,e_n\rangle=\delta_{mn}$ is orthonormal. By the theorem just proved, the best approximation to $u$ using the first $N$ of them is $\sum_{n\le N}\langle e_n,u\rangle\,e_n$, and Pythagoras gives the error:

$$
\Big\|u-\sum_{n\le N}\langle e_n,u\rangle\,e_n\Big\|^2=\|u\|^2-\sum_{n\le N}|\langle e_n,u\rangle|^2 .
$$

The set is an **orthonormal basis** if this tends to zero for every $u$. Then $u=\sum_n\langle e_n,u\rangle\,e_n$ and $\|u\|^2=\sum_n|\langle e_n,u\rangle|^2$, which is [Parseval's identity](../fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md).

A space with a countable basis is called *separable*. Listing the components $c_n=\langle e_n,u\rangle$ turns any infinite-dimensional separable Hilbert space into $\ell^2$, with all lengths and angles preserved. That is why Heisenberg's infinite matrices and Schrödinger's wave functions could describe the same physics.

## Worked example: best approximation

In $L^2(-\pi,\pi)$ let $f(x)=x$, and let $\mathcal M$ be spanned by $\sin x$ and $\sin2x$. These are orthogonal, and each has squared norm $\pi$. The components are

$$
b_n=\frac{\langle\sin nx,f\rangle}{\pi}=\frac1\pi\int_{-\pi}^{\pi}x\sin nx\,\dd x=\frac{2(-1)^{n+1}}{n},
$$

so $b_1=2$, $b_2=-1$ and $f_\parallel=2\sin x-\sin2x$. The squared lengths are

$$
\|f\|^2=\frac{2\pi^3}3=20.67,\qquad\|f_\parallel\|^2=\pi(2^2+1^2)=15.71,\qquad\|f-f_\parallel\|^2=4.96 .
$$

The lengths themselves, $4.55$, $3.96$ and $2.23$, are the sides of a right triangle, drawn to scale in the figure. No other combination of $\sin x$ and $\sin2x$ comes closer in the mean-square sense.

![Left: the vector f, its projection onto the subspace M and the error, which is perpendicular to M; the three lengths 4.55, 3.96 and 2.23 obey Pythagoras' theorem. Right: the same three objects as functions, with f = x (solid), its projection $2\sin x-\sin2x$ (dashed) and the error between them (shaded).](../../../figures/analysis/distributions-and-function-spaces/projection-onto-a-subspace.svg)

**Check of the limit.** Keeping $N$ sines leaves the squared error $4\pi\sum_{n>N}1/n^2$, close to $4\pi/N$ for large $N$. It is $1.20$ for $N=10$ and $0.125$ for $N=100$: slow, but it goes to zero, as it must for a basis of the odd functions.

## Linear functionals

A *linear functional* $F$ assigns a number to each vector. The **Riesz representation theorem** says that every continuous one is an inner product with a fixed vector: $F(v)=\langle w,v\rangle$ for exactly one $w$.

The proof is a projection. If $F\neq0$, the vectors with $F=0$ form a closed subspace, and there is a unit vector $w_0$ orthogonal to it. For any $v$, the combination $F(w_0)\,v-F(v)\,w_0$ is sent to zero by $F$, so it is orthogonal to $w_0$. This reads $F(w_0)\langle w_0,v\rangle-F(v)=0$, which is the claim with $w=F(w_0)^*\,w_0$.

This is what lets [Dirac notation](../../quantum-mechanics/postulates-and-formalism/dirac-notation.md) pair each ket with one bra. The word *continuous* is essential. "Take the value at $x_0$" is a perfectly good rule on smooth functions, but it is not continuous in the $L^2$ norm, and no $w\in L^2$ represents it. The [Dirac delta](dirac-delta.md) lives outside the Hilbert space.

## Common mistakes and limits

- **Confusing a Hilbert basis with an algebraic one.** An expansion may need infinitely many terms. Finite combinations only come arbitrarily close.
- **Expecting bounded sequences to have convergent subsequences.** The basis vectors all have length one, but $\|e_m-e_n\|=\sqrt2$ for $m\ne n$, so they never settle down.
- **Assuming every subspace is closed.** Polynomials form a subspace of $L^2(0,1)$ whose closure is the whole space. The perpendicular from a non-polynomial function to it has length zero and no foot.
- **Assuming every operator acts everywhere.** Position and momentum do not; see [bounded and unbounded operators](bounded-and-unbounded-operators.md).

## Connections

This page abstracts the geometry met in [$L^2$ spaces](l2-spaces.md). In quantum mechanics a state is a unit vector $\psi$, defined up to a phase, and the probability of an outcome with a single eigenvector $e_n$ is $|\langle e_n,\psi\rangle|^2$, the squared length of a projection; Parseval's identity says that these probabilities add up to one. The [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) supplies the bases in finite dimension. Plane waves and deltas need the larger setting of [rigged Hilbert spaces](rigged-hilbert-spaces.md).
