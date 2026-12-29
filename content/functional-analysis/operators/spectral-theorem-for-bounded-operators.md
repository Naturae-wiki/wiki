---
id: functional-analysis/operators/spectral-theorem-for-bounded-operators
title: "Spectral theorem for bounded self-adjoint operators"
summary: "Diagonalising an operator without eigenvectors, by functional calculus, projection-valued measures or multiplication."
prerequisites: [functional-analysis/operators/compact-operators, algebra/linear-algebra/spectral-theorem, real-analysis/measure-theory/lp-spaces]
tags: [functional-analysis, spectral-theory, operators]
aliases: ["Teorema spettrale per operatori autoaggiunti limitati", "Calcolo funzionale", "Misura spettrale"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "linalg/transpose.tex: only the finite-dimensional case (self-adjoint maps have an orthonormal eigenbasis and real eigenvalues). It does not cover the infinite-dimensional theorem."
  - title: "Spectral theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spectral_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: bounded self-adjoint operators as real multiplication operators, projection-valued measures, role of cyclic vectors, multiplication by t without eigenvectors."
---

A symmetric matrix becomes diagonal in the right orthonormal basis: it stretches each axis by a number. In infinite dimension the axes can disappear. Multiplying functions on the interval $[0,1]$ by the variable $x$ is as symmetric as an operator can be, yet it has no eigenvector: if $xf(x)=\lambda f(x)$, then $f$ vanishes at every $x\neq\lambda$, so it is zero in $L^2(0,1)$. Still, this operator is already "diagonal", since it multiplies the value at each point by a number. The spectral theorem says that every bounded self-adjoint operator looks like this one, after a change of coordinates that preserves lengths and angles.

## Spectrum

Let $H\neq\{0\}$ be a complex Hilbert space and $T$ a bounded operator on it with $T=T^*$. The **spectrum** $\sigma(T)$ is the set of $\lambda\in\mathbb C$ for which $T-\lambda$ has no bounded inverse. Eigenvalues belong to it, but other points may too. Two facts are needed.

**The spectrum is real.** Let $\lambda=a+ib$ with $b\ne0$. The cross terms cancel because $T-a$ is self-adjoint, and

$$
\|(T-\lambda)x\|^2=\|(T-a)x\|^2+b^2\|x\|^2\ge b^2\|x\|^2 .
$$

So $T-\lambda$ is injective with closed range. A vector orthogonal to the range is in the kernel of $T-\bar\lambda$, which is zero by the same inequality. Hence $T-\lambda$ is a bijection, with inverse of norm at most $1/|b|$.

**The norm is reached on the spectrum.** At least one of $\pm\|T\|$ is in $\sigma(T)$. Put $m=\|T\|$ and take unit vectors with $\|Tx_n\|\to m$. As in the page on [compact operators](compact-operators.md),

$$
\|(T^2-m^2)x_n\|^2\le m^4-m^2\|Tx_n\|^2\to0 .
$$

So $T^2-m^2=(T-m)(T+m)$ has no bounded inverse, and at least one factor has none. For $|\lambda|>m$ a geometric series inverts $T-\lambda$, so $\sigma(T)\subset[-m,m]$. The same series shows that operators close to an invertible one are invertible, so $\sigma(T)$ is closed. Hence it is compact and not empty.

## Functional calculus

For a polynomial $p$, the operator $p(T)$ is obtained by substitution. The key estimate is

$$
\|p(T)\|=\max_{\lambda\in\sigma(T)}|p(\lambda)| .
$$

*Proof.* First, $\sigma(p(T))=p(\sigma(T))$. For non-constant $p$ and given $\mu$, factor $p(z)-\mu=c\prod_i(z-z_i)$. The operators $T-z_i$ commute, so the product $p(T)-\mu$ is invertible if and only if each factor is; that is, $\mu\in\sigma(p(T))$ exactly when some root $z_i$ is in $\sigma(T)$, which means $\mu\in p(\sigma(T))$. If $p$ has real coefficients, $p(T)$ is self-adjoint, and the second fact above gives the estimate. If $p$ is complex, let $q=\bar pp$ on the real line, a real polynomial; then $\|p(T)\|^2=\|p(T)^*p(T)\|=\|q(T)\|=\max|p|^2$. $\blacksquare$

By the [Weierstrass approximation theorem](../../real-analysis/metric-spaces/weierstrass-approximation-theorem.md), a continuous $f$ on $\sigma(T)$, first extended to a continuous function on $[-m,m]$, is a uniform limit of polynomials $p_n$. The estimate makes $p_n(T)$ a Cauchy sequence, and its limit, called $f(T)$, does not depend on the sequence chosen. Sums, products and conjugates pass to the limit: $(fg)(T)=f(T)g(T)$, $\bar f(T)=f(T)^*$, $\|f(T)\|=\max_{\sigma(T)}|f|$. This is the **continuous functional calculus**. In particular, if $\sigma(T)\subset[0,\infty)$ then $T$ has a self-adjoint square root, $f(T)$ with $f(\lambda)=\sqrt\lambda$.

## Multiplication form

Fix $x\in H$. The map $f\mapsto\langle x,f(T)x\rangle$ is linear, and it is non-negative for $f\ge0$, because then $f(T)=g(T)^2$ with $g=\sqrt f$ and the value is $\|g(T)x\|^2$. The representation theorem for positive functionals on continuous functions, which we use without proof, provides a unique finite Borel measure $\mu_x$ on $\sigma(T)$ with

$$
\langle x,f(T)x\rangle=\int_{\sigma(T)}f\,\dd\mu_x .
$$

It is the **spectral measure** of $x$; its total mass is $\|x\|^2$.

**Theorem.** Suppose the vectors $p(T)x$, with $p$ a polynomial, are dense in $H$ (then $x$ is called cyclic). There is a unitary $U:H\to L^2(\sigma(T),\mu_x)$ such that $(UTU^{-1}g)(\lambda)=\lambda\,g(\lambda)$.

*Proof.* Set $U\big(p(T)x\big)=p$. Then

$$
\|p(T)x\|^2=\langle x,p(T)^*p(T)x\rangle=\int|p|^2\,\dd\mu_x ,
$$

so $U$ is well defined (if $p(T)x=q(T)x$ then $p=q$ almost everywhere) and preserves the norm. It is defined on a dense subspace and extends to $H$. Its range is closed and contains the polynomials, which are dense in the continuous functions and so in the [space $L^2$](../../real-analysis/measure-theory/lp-spaces.md) of a finite measure; hence $U$ is onto. Finally $T$ sends $p(T)x$ to $(\lambda p)(T)x$, so $U$ turns $T$ into multiplication by $\lambda$ on polynomials, and by continuity everywhere. $\blacksquare$

Without a cyclic vector, $H$ splits into orthogonal pieces, each with its own; when $H$ is separable the pieces are at most countable. The operator becomes multiplication by a bounded real function on a larger measure space. We omit the maximality argument that produces the splitting.

## Projection-valued measures

In the multiplication picture we may also multiply by the indicator function of a Borel set $B$. The result is an orthogonal projection $E(B)$, and the family satisfies $E(\sigma(T))=I$, $E(A\cap B)=E(A)E(B)$, and countable additivity on every vector. The theorem then reads

$$
T=\int_{\sigma(T)}\lambda\,\dd E(\lambda),\qquad \mu_x(B)=\langle x,E(B)x\rangle .
$$

For a matrix, $E(B)$ projects onto the span of the eigenvectors with eigenvalue in $B$, and the integral is the sum in the [finite-dimensional spectral theorem](../../algebra/linear-algebra/spectral-theorem.md). For multiplication by $x$ on $L^2(0,1)$, $E([0,\tfrac12])$ keeps the left half of a function and erases the right half.

## Worked example: hopping on a line

On $\ell^2(\mathbb Z)$ let $(Tu)_n=u_{n+1}+u_{n-1}$. Associate to $u$ the function $\hat u(\theta)=\sum_nu_n\,e^{in\theta}$ on $[-\pi,\pi]$, a unitary map up to the factor $1/2\pi$ in the measure. A shift multiplies $\hat u$ by $e^{\pm i\theta}$, so $T$ becomes multiplication by $2\cos\theta$. Its spectrum is $[-2,2]$, and it has no eigenvectors, since $2\cos\theta$ takes each value on a set of measure zero.

For the vector $e_0$, with a one in position zero, $\hat u=1$. Changing variable to $\lambda=2\cos\theta$, reached twice, its spectral measure has density

$$
\rho(\lambda)=\frac{1}{\pi\sqrt{4-\lambda^2}},\qquad|\lambda|<2 .
$$

Check with moments. $\langle e_0,T^ke_0\rangle$ counts the walks of $k$ unit steps that return to the start: 2 for $k=2$ and 6 for $k=4$. The integrals agree: the mean of $4\cos^2\theta$ is 2, and the mean of $16\cos^4\theta$ is $16\cdot3/8=6$.

![Cumulative spectral measure of the central vector: steps for the line cut to 21 sites, where the operator is a matrix with eigenvalues, and the smooth curve for the infinite line, where there are none.](../../../figures/functional-analysis/operators/cumulative-spectral-measure.svg)

Cutting the line to 21 sites gives a matrix. The central vector then sees eleven eigenvalues, each with weight $1/11$: the steps in the figure. As the length grows the steps get finer and approach the continuous curve.

## Common mistakes and where it leads

- **Spectrum is not the set of eigenvalues.** Both examples have an interval as spectrum and no eigenvalue.
- **Self-adjointness matters.** The matrix with rows $(0,1)$ and $(0,0)$ has spectrum $\{0\}$ and norm 1, so the norm formula fails.
- **The measure is not unique.** It depends on the cyclic vector; what is intrinsic is which sets have measure zero.

Unbounded operators, such as those of quantum mechanics, need care with domains: see [bounded and unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md) and [continuous spectrum](../../analysis/distributions-and-function-spaces/continuous-spectrum.md). The algebra behind the functional calculus is developed in [C*-algebras](c-star-algebras.md).
