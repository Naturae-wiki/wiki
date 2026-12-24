---
id: analysis/complex-analysis/liouville-and-maximum-modulus-theorems
title: "Liouville's and maximum modulus theorems"
summary: "Bounded entire functions are constant and a modulus peaks on the boundary, with the fundamental theorem of algebra."
prerequisites: [analysis/complex-analysis/cauchy-integral-theorem-and-formula]
tags: [complex-analysis, holomorphic-functions, polynomials]
aliases: ["teorema di Liouville", "principio del massimo modulo", "teorema fondamentale dell'algebra"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "ca.tex, subsections on the maximum modulus principle, on Cauchy estimates, Liouville and the fundamental theorem of algebra, and on Schwarz's lemma: statements and proofs"
---

A holomorphic function cannot do as it likes. Its value at a point is the average of its values on any small circle around that point, and an average cannot exceed the largest of the numbers averaged. So the modulus has no isolated peaks inside a region: to find the largest value, look at the edge. And if the region is the whole plane, there is no edge at all; a function that stays bounded there turns out to have no room to vary, and is constant. This page makes both statements precise and derives from them that every nonconstant polynomial has a complex root.

Throughout, a *domain* is a nonempty open connected subset of $\mathbb{C}$, and an *entire* function is one that is [holomorphic](holomorphic-functions.md) on all of $\mathbb{C}$.

## Cauchy estimates

Let $f$ be holomorphic on an open set containing the closed disc $|z-p|\le r$, and let $M_r$ be the maximum of $|f|$ on the circle $|z-p|=r$. Then, for every $n\ge 0$,

$$
|f^{(n)}(p)| \le \frac{n!\,M_r}{r^n} .
$$

*Proof.* [Cauchy's integral formula](cauchy-integral-theorem-and-formula.md) for derivatives, with $z=p+re^{i\theta}$ and $\dd z = ire^{i\theta}\,\dd\theta$, gives

$$
f^{(n)}(p)=\frac{n!}{2\pi i}\oint_{|z-p|=r}\frac{f(z)}{(z-p)^{n+1}}\,\dd z
=\frac{n!}{2\pi r^n}\int_0^{2\pi} f(p+re^{i\theta})\,e^{-in\theta}\,\dd\theta .
$$

The integrand has modulus at most $M_r$, so the integral has modulus at most $2\pi M_r$. $\square$

The power $r^n$ in the denominator is the important feature: the larger the disc on which $f$ is under control, the smaller its derivatives at the centre must be.

## Liouville's theorem

**Theorem.** If $f$ is entire and there is a constant $M$ with $|f(z)|\le M$ for all $z\in\mathbb{C}$, then $f$ is constant.

*Proof.* Fix any point $p$. Since $f$ is entire, the estimate with $n=1$ holds for every radius $r>0$, and $M_r\le M$. Hence $|f'(p)|\le M/r$ for all $r>0$. Letting $r\to\infty$ gives $f'(p)=0$. As $p$ was arbitrary, $f'$ vanishes everywhere, and $f(z)-f(0)=\int_0^z f'(\zeta)\,\dd\zeta=0$. $\square$

The same argument proves more. Suppose $f$ is entire and $|f(z)|\le A+B|z|^k$ for some constants $A,B\ge 0$ and an integer $k\ge 0$. For $n>k$ and $p=0$ the estimate reads

$$
|f^{(n)}(0)|\le \frac{n!\,(A+Br^k)}{r^n}\longrightarrow 0\qquad (r\to\infty),
$$

so the Taylor coefficients of order above $k$ vanish, and $f$ is a polynomial of degree at most $k$.

Both hypotheses are needed. The function $\sin z$ is bounded by $1$ on the real axis, yet it is not constant; there is no contradiction, because it is not bounded on the plane: $|\sin(10i)|=\sinh 10\approx 11013$. The function $1/(1+|z|^2)$ is bounded on the plane and not constant, but it is not holomorphic.

## The fundamental theorem of algebra

**Theorem.** Every nonconstant polynomial with complex coefficients has at least one root in $\mathbb{C}$.

*Proof.* Let $P(z)=a_nz^n+\dots+a_1z+a_0$ with $n\ge 1$ and $a_n\ne 0$. For $|z|\ge 1$,

$$
|P(z)|\ge |z|^n\left(|a_n|-\frac{|a_{n-1}|+\dots+|a_0|}{|z|}\right).
$$

Choose $R\ge 1$ so large that the bracket is at least $|a_n|/2$ when $|z|\ge R$. Then $|P(z)|\ge |a_n|/2$ outside the disc $|z|<R$.

Suppose $P$ had no root. Then $1/P$ would be entire. Outside the disc its modulus is at most $2/|a_n|$; on the closed disc $|z|\le R$ it is continuous, hence bounded because the disc is compact. So $1/P$ would be a bounded entire function, and by Liouville it would be constant. Then $P$ would be constant, against the hypothesis. $\square$

Dividing by $z-z_1$, where $z_1$ is a root, and repeating, one factorises $P$ into $n$ linear factors. In particular every complex square matrix has an [eigenvalue](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md), a root of its characteristic polynomial. The proof shows that a root exists but does not say where it is; for that, see the [argument principle and Rouché's theorem](argument-principle-and-rouches-theorem.md).

## The maximum modulus principle

**Theorem.** Let $f$ be holomorphic on a domain $D$. If $|f|$ has a local maximum at some $p\in D$, then $f$ is constant on $D$.

*Proof.* Choose $R>0$ such that $|f(z)|\le |f(p)|$ on the disc $|z-p|<R$, contained in $D$. Write $M=|f(p)|$. Multiplying $f$ by a constant of modulus $1$ changes neither hypothesis nor conclusion, so we may assume $f(p)=M$. For $0<r<R$, the integral formula with $n=0$ is the mean value property

$$
M=f(p)=\frac{1}{2\pi}\int_0^{2\pi} f(p+re^{i\theta})\,\dd\theta .
$$

Taking real parts,

$$
\frac{1}{2\pi}\int_0^{2\pi}\bigl(M-\operatorname{Re} f(p+re^{i\theta})\bigr)\,\dd\theta=0 .
$$

The integrand is continuous and nonnegative, since $\operatorname{Re} f\le |f|\le M$. A continuous nonnegative function with zero integral is identically zero, so $\operatorname{Re} f=M$ on the circle. Together with $|f|\le M$ this forces $\operatorname{Im} f=0$, so $f=M$ there. This holds for every $r<R$, so $f$ equals $M$ on a disc, and by the identity theorem (see [analytic continuation](analytic-continuation.md)) $f=M$ on the connected set $D$. $\square$

**Corollary.** Let $D$ be a *bounded* domain and $f$ continuous on its closure $\overline D$ and holomorphic in $D$. Then the maximum of $|f|$ over $\overline D$ is attained on the boundary $\partial D$.

Indeed the maximum exists because $\overline D$ is compact. If it is attained at a point of $D$, then $f$ is constant on $D$, and by continuity on $\overline D$, so it is attained on $\partial D$ as well.

If $f$ has no zeros in $D$, the theorem applied to $1/f$ shows that $|f|$ has no local minimum in $D$ either, unless $f$ is constant. With zeros this fails: a zero is a minimum of the modulus.

## Worked example

Let $f(z)=z^2+2z-1$ on the closed unit disc. By the corollary it is enough to look at $z=e^{i\theta}$, where dividing by $z$ does not change the modulus:

$$
|f(e^{i\theta})|=|z+2-1/z|=|2+2i\sin\theta|=2\sqrt{1+\sin^2\theta} .
$$

The maximum is $2\sqrt2\approx 2.83$, at $z=\pm i$; check: $f(i)=-2+2i$. On the boundary the modulus is at least $2$, while at the centre it is $|f(0)|=1$, and at the interior zero $z=\sqrt2-1\approx 0.414$ it is $0$. The Cauchy estimate at $p=0$, $r=1$ also holds: $|f'(0)|=2\le 2\sqrt2$.

The figure repeats the computation on smaller circles. Their maxima are about $1.44$, $1.77$, $2.21$ and $2.83$ for $r=0.25$, $0.5$, $0.75$ and $1$: they increase with $r$, as the principle requires. The minima do not follow such an order.

![Modulus of $z^2+2z-1$ on circles of radius $r$ about the origin; the dots mark a maximum on each circle, which grows with $r$](../../../figures/analysis/complex-analysis/maximum-modulus-circles.svg)

## Common mistakes

- **Forgetting that the domain is bounded.** On the half-plane $\operatorname{Re} z>0$ the function $e^z$ has modulus $1$ at every boundary point $iy$, but it is unbounded inside. The corollary does not apply.
- **Applying Liouville to a function bounded on a line or a half-plane.** The bound must hold on the whole plane; $e^z$ is bounded for $\operatorname{Re} z\le 0$.
- **Applying it to functions with singularities.** The function $1/z$ is bounded for $|z|\ge1$, but it has a pole at $0$, so it is not entire.
- **Reading the principle as a statement about real functions.** On the interval $[-1,1]$ the function $1-x^2$ peaks in the middle. In the disc $|1-z^2|$ equals $1$ at the centre but $2$ at $z=\pm i$.

## Where it leads

Apply the principle to $f(z)/z$ when $f$ maps the unit disc into itself with $f(0)=0$. The singularity of the quotient at $0$ is removable. On $|z|=r<1$ the quotient has modulus at most $1/r$, hence also inside, and $r\to1$ gives $|f(z)|\le|z|$. This is *Schwarz's lemma*, a tool in the study of [conformal mappings](conformal-mappings.md) of the disc and in the *Riemann mapping theorem*. The mean value argument used above applies equally to real [harmonic functions](harmonic-functions.md), for which it gives uniqueness of the solution of a boundary value problem.
