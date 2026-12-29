---
id: functional-analysis/operators/banach-algebras
title: "Banach algebras"
summary: "Algebras with a complete norm, the spectrum of an element, and Gelfand's picture of commutative ones as functions."
prerequisites: [functional-analysis/banach-spaces/dual-spaces-and-weak-convergence, abstract-algebra/rings/ideals-and-quotient-rings, analysis/complex-analysis/laurent-series]
tags: [functional-analysis, spectrum, algebras]
aliases: [Algebra di Banach, Trasformata di Gelfand, Raggio spettrale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: 'Background only, ch-several-vars-ders.tex: operators near an invertible one are invertible, in finite dimension. Gelfand theory is not covered.'
  - title: "Guide to Cultivating Complex Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: 'Liouville''s theorem, used in the proof that the spectrum is nonempty.'
  - title: "Banach algebra"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Banach_algebra"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: spectrum compact and nonempty, open set of invertibles, Gelfand-Mazur, continuity of characters, compact character space. The spectral radius formula was not compared."
---

Square matrices, bounded operators and continuous functions have something in common: they can be added, multiplied and measured by a norm, and limits stay inside the collection. A Banach algebra is the abstract form of this situation. The surprise is how much follows from so little. Each element has a *spectrum*, a set of complex numbers that plays the role of the eigenvalues of a matrix or of the values of a function, and the size of the spectrum can be read from the norms of the powers. When multiplication is commutative, each element gives a continuous function on a compact space, although different elements may give the same function.

## Definition and first examples

A (unital, complex) **Banach algebra** is a complex Banach space $A$ with an associative bilinear product, a unit $1$ with $\|1\|=1$, and
$$
\|ab\|\le\|a\|\,\|b\|\qquad\text{for all }a,b\in A .
$$
This inequality makes multiplication continuous. Three examples to keep in mind:

- $C(K)$, the continuous functions on a nonempty compact Hausdorff space $K$, with pointwise product and the maximum norm;
- the bounded operators on a nonzero Banach space $X$, with composition and the operator norm; for $X=\mathbb{C}^n$ these are matrices;
- $\ell^1(\mathbb{Z})$, the absolutely summable two-sided sequences, with convolution $(a*b)_n=\sum_k a_kb_{n-k}$.

An element $a$ is **invertible** if some $b\in A$ satisfies $ab=ba=1$. The **spectrum** of $a$ is
$$
\sigma(a)=\{\lambda\in\mathbb{C}:\ \lambda 1-a\ \text{is not invertible}\},
$$
and the **spectral radius** is $r(a)=\max\{|\lambda|:\lambda\in\sigma(a)\}$. For a matrix $\sigma(a)$ is the set of eigenvalues; for $f\in C(K)$ it is the set of values $f(K)$.

## The spectrum is compact and nonempty

**Lemma (Neumann series).** If $\|a\|<1$, then $1-a$ is invertible, with inverse $\sum_{n\ge0}a^n$.

*Proof.* Since $\|a^n\|\le\|a\|^n$, the series converges absolutely, hence converges because $A$ is complete. Its partial sums $s_N$ satisfy $(1-a)s_N=s_N(1-a)=1-a^{N+1}\to1$. $\blacksquare$

**Theorem.** For every $a\in A$ the spectrum is compact, nonempty, and contained in the disk $|\lambda|\le\|a\|$.

*Proof.* If $|\lambda|>\|a\|$, then $\lambda1-a=\lambda(1-a/\lambda)$ is invertible by the lemma, so $\sigma(a)$ lies in the disk. If $b$ is invertible and $\|h\|<1/\|b^{-1}\|$, then $b-h=b(1-b^{-1}h)$ is invertible too; so the invertible elements form an open set, the complement of $\sigma(a)$ is open, and $\sigma(a)$ is closed.

Suppose $\sigma(a)$ were empty. The resolvent $R(\lambda)=(\lambda1-a)^{-1}$ would be defined on all of $\mathbb{C}$. The expansion above with $b=\mu1-a$ shows that near each point $\mu$ it is a norm-convergent power series in $\lambda-\mu$. So for each continuous functional $f\in A^*$ the function $\lambda\mapsto f(R(\lambda))$ is entire. For $|\lambda|>\|a\|$ the Neumann series gives $\|R(\lambda)\|\le 1/(|\lambda|-\|a\|)$, which tends to $0$ at infinity. By [Liouville's theorem](../../analysis/complex-analysis/liouville-and-maximum-modulus-theorems.md) $f(R(\lambda))=0$ for all $\lambda$ and all $f$. Functionals [separate points](../banach-spaces/dual-spaces-and-weak-convergence.md), so $R(\lambda)=0$, which is absurd for an invertible element. $\blacksquare$

**Corollary (Gelfand-Mazur).** If every nonzero element of $A$ is invertible, then $A=\mathbb{C}1$. Indeed, pick $\lambda\in\sigma(a)$: the element $\lambda1-a$ is not invertible, so it is zero and $a=\lambda1$.

## Gelfand's formula, with numbers

**Theorem.** $r(a)=\lim_{n\to\infty}\|a^n\|^{1/n}$.

*Proof.* If $\lambda\in\sigma(a)$ then $\lambda^n\in\sigma(a^n)$, because $\lambda1-a$ is a factor of $\lambda^n1-a^n$ and commutes with the other factor. So $|\lambda|^n\le\|a^n\|$, and $r(a)\le\liminf\|a^n\|^{1/n}$. For the other direction fix $f\in A^*$. The function $f(R(\lambda))$ is holomorphic for $|\lambda|>r(a)$, and for $|\lambda|>\|a\|$ it equals $\sum_n f(a^n)\lambda^{-n-1}$. By uniqueness of the [Laurent series](../../analysis/complex-analysis/laurent-series.md) this expansion holds for all $|\lambda|>r(a)$. Fix such a $\lambda$. The terms $f(a^n)\lambda^{-n}$ are bounded for every $f$, so by the [uniform boundedness principle](../banach-spaces/uniform-boundedness-principle.md) $\|a^n\|\le C|\lambda|^n$ for some $C$, and $\limsup\|a^n\|^{1/n}\le|\lambda|$. Let $|\lambda|$ decrease to $r(a)$. $\blacksquare$

**Example.** Take the matrix
$$
a=\begin{pmatrix}1/2&10\\0&1/2\end{pmatrix},\qquad
a^n=\begin{pmatrix}2^{-n}&10\,n\,2^{-(n-1)}\\0&2^{-n}\end{pmatrix}.
$$
Its one eigenvalue is $1/2$, so $r(a)=1/2$, while its operator norm is about $10.02$. The Neumann lemma does not apply directly, yet $\sum a^n$ converges, because the powers eventually decay like $n\,2^{-n}$. The roots are $\|a^{10}\|^{1/10}\approx0.85$ and $\|a^{100}\|^{1/100}\approx0.54$: the limit is right but slow.

![The roots $\|a^n\|^{1/n}$ for the matrix of the example (dots) fall from about 10 toward the spectral radius $1/2$ (line). Both axes are logarithmic.](../../../figures/functional-analysis/operators/gelfand-formula-convergence.svg)

## Commutative algebras as functions

Let $A$ be commutative. A **character** is a nonzero multiplicative linear map $\varphi:A\to\mathbb{C}$. Then $\varphi(1)=1$, and $\varphi(a)\in\sigma(a)$ because $\varphi(a)1-a$ lies in the kernel, which contains no invertible elements. Hence $|\varphi(a)|\le\|a\|$: characters are automatically continuous.

**Theorem.** In a commutative Banach algebra, $\sigma(a)=\{\varphi(a):\varphi\text{ a character}\}$.

*Proof.* One inclusion was just shown. Let $\lambda\in\sigma(a)$. The [ideal](../../abstract-algebra/rings/ideals-and-quotient-rings.md) generated by $\lambda1-a$ is proper, so by Zorn's lemma it lies in a maximal ideal $M$. The closure of $M$ is an ideal and is still proper, since $M$ avoids the open unit ball around $1$, which consists of invertible elements. So $M$ is closed by maximality. The quotient $A/M$ is then a Banach algebra and a field, hence equal to $\mathbb{C}$ by Gelfand-Mazur. The quotient map is a character with $\varphi(a)=\lambda$. $\blacksquare$

The set $\Delta$ of characters is weak-star closed in the unit ball of $A^*$, hence compact by the Banach-Alaoglu theorem. The **Gelfand transform** sends $a$ to the continuous function $\hat a(\varphi)=\varphi(a)$ on $\Delta$. It is an algebra homomorphism with $\max|\hat a|=r(a)$.

**Example.** In $\ell^1(\mathbb{Z})$ let $u$ be the sequence with a single $1$ at position $1$. A character is determined by $z=\varphi(u)$, and $|z|\le1$, $|z^{-1}|\le1$ force $|z|=1$. Conversely, for each $z$ with $|z|=1$ the map $a\mapsto\sum_na_nz^n$ is a character. So $\Delta$ is the unit circle and $\hat a(z)=\sum_n a_nz^n$ is a Fourier series. For $a=1-\tfrac12u$ the function $1-z/2$ has no zeros on the circle, so $a$ is invertible. Its inverse is $\sum_{n\ge0}2^{-n}u^n$, of norm $2$. The theorem says the same in general: an absolutely convergent Fourier series without zeros has a reciprocal of the same kind.

## Common mistakes

- Forgetting the role of complex scalars. The real matrix of a rotation by a right angle has no real eigenvalue, so its spectrum over $\mathbb{R}$ is empty.
- Taking $r(a)=\|a\|$ for granted. A nonzero nilpotent matrix has $r(a)=0$. The equality does hold for self-adjoint elements of a [C*-algebra](c-star-algebras.md).
- Believing that the Gelfand transform is always injective. In the commutative algebra of matrices $\alpha1+\beta n$ with $n^2=0$, $n\neq 0$, it sends $n$ to zero.
- Using the spectrum without naming the algebra. In a smaller closed algebra fewer inverses are available, and the spectrum may grow.

## Where it leads

Adding an adjoint operation leads to [C*-algebras](c-star-algebras.md), where the Gelfand transform becomes an isometric isomorphism in the commutative case. The spectrum of a single operator is studied in the [spectral theorem for bounded operators](spectral-theorem-for-bounded-operators.md), and the convergent series used here also define the exponential of a bounded operator, the starting point of [semigroups of operators](semigroups-of-operators.md).
