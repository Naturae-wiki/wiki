---
id: analysis/complex-analysis/analytic-continuation
title: Analytic continuation
summary: Extending a holomorphic function beyond its original domain in a unique way.
prerequisites: [analysis/complex-analysis/cauchy-integral-theorem-and-formula]
tags: [complex-analysis, analytic-continuation, uniqueness]
aliases: [prolungamento analitico, continuazione analitica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Analytic continuation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Analytic_continuation"
    license: "CC-BY-SA-4.0"
    note: "Identity theorem and uniqueness, monodromy theorem, natural boundaries of lacunary series."
---

A function is often first given by a formula that works only in part of the plane: a power series that converges in a disk, or an integral that converges in a half plane. Yet the function it defines frequently makes sense far beyond that region. **Analytic continuation** is the process of extending a [holomorphic function](holomorphic-functions.md) to a larger domain, and its central surprise is rigidity: if an extension exists, it is unique. Knowing a holomorphic function on any small disk, or even on a short segment of a curve, fixes it everywhere it can be extended. The picture to keep in mind is a chain of overlapping disks, each one carrying a power series that agrees with its neighbour on the overlap, crawling across the plane until it meets a singularity.

## Definitions

A **function element** is a pair $(f, D)$: an open connected set $D$ and a holomorphic $f$ on it. Another element $(g, E)$ is a **direct continuation** of $(f, D)$ if $D \cap E$ is non-empty and $f = g$ on $D\cap E$; then the function equal to $f$ on $D$ and $g$ on $E$ is holomorphic on $D\cup E$. A **continuation along a path** is a chain of elements $(f_0, D_0), (f_1, D_1), \dots, (f_n, D_n)$, each a direct continuation of the previous one, whose domains cover the path in order. In practice the $D_j$ are disks of convergence of Taylor series.

## Uniqueness: the identity theorem

**Theorem.** Let $f$ and $g$ be holomorphic on a connected open set $\Omega$. If $f = g$ on a set $S \subset \Omega$ that has an accumulation point $a \in \Omega$, then $f = g$ on all of $\Omega$.

*Proof.* Put $h = f - g$ and let $Z$ be the set of points of $\Omega$ where $h$ and all its derivatives vanish.

1. $Z$ is non-empty: $a \in Z$. Otherwise the Taylor series of $h$ at $a$, which converges near $a$ by the [Cauchy integral formula](cauchy-integral-theorem-and-formula.md), has a first non-zero coefficient $c_k$, so $h(z) = (z - a)^k\,u(z)$ with $u$ holomorphic and $u(a) = c_k \ne 0$. By continuity $u \ne 0$ on a small disk around $a$, so $h$ has no zeros there other than $a$. That contradicts $a$ being an accumulation point of zeros of $h$ (note $h(a)=0$ by continuity).
2. $Z$ is open: at a point of $Z$ every Taylor coefficient is zero, so $h = 0$ on a whole disk around it, and all derivatives vanish on that disk.
3. $Z$ is closed in $\Omega$: each $h^{(n)}$ is continuous, so the set where all of them vanish is an intersection of closed sets.

A connected set has no non-empty subsets that are both open and closed other than itself, so $Z = \Omega$ and $h \equiv 0$. $\square$

Two consequences matter most. First, **continuations are unique**: two continuations of the same element along the same chain of disks agree. Second, **identities persist**: an identity between holomorphic functions that holds on a segment of the real axis holds on every connected open set that contains the segment and on which both sides are holomorphic. For instance $\sin z$ is the only holomorphic function equal to $\sin x$ on the real line, and $\sin^2 z + \cos^2 z = 1$ holds for all complex $z$ because $\sin^2 z + \cos^2 z - 1$ is entire and vanishes on $\mathbb R$.

## Continuation by re-expansion

The Taylor series of $f$ about $z_0$ converges in the largest disk around $z_0$ on which $f$ is holomorphic, so its radius is the distance to the nearest singularity. Picking a new centre $z_1$ inside that disk and re-expanding gives a new disk, which reaches as far as the nearest singularity from $z_1$ and may extend outside the old one.

**Worked example.** $f(z) = \sum_{n\ge0} z^n$ converges only for $|z| < 1$, where it equals $1/(1 - z)$. Re-expand about $z_1 = -1$:

$$
\frac{1}{1-z} = \frac{1}{2 - (z+1)} = \sum_{n\ge0}\frac{(z+1)^n}{2^{n+1}}, \qquad |z + 1| < 2 .
$$

The new disk has radius $2$, the distance from $-1$ to the singularity at $1$. At $z = -2$, outside the original disk, the new series is $\sum (-1)^n/2^{n+1}$; its partial sums with 5, 10 and 20 terms are $0.34375$, $0.33301$ and $0.3333330$, approaching $1/3 = 1/(1-(-2))$. A third centre at $z_2 = 2i$ gives a disk of radius $|2i - 1| = \sqrt5 \approx 2.236$, which covers points such as $1 + 2i$, directly above the singularity. Neither $-1$ nor $2i$ lies inside the original disk, so here the closed form supplied the new series; from the power series alone one gets there through intermediate centres, each inside the previous disk. Chaining such disks around $z=1$ reaches every point of $\mathbb C\setminus\{1\}$, and the result is the closed form $1/(1-z)$. At $z = 2$ the original series $\sum 2^n$ diverges, but the continued function has the value $1/(1 - 2) = -1$.

![The disk of convergence of the geometric series about 0 and two re-expansion disks, about −1 and about 2i, each reaching exactly to the singularity at z = 1, together covering points well outside the unit disk](../../../figures/analysis/complex-analysis/analytic-continuation-disks.svg)

The figure shows these three disks: each circle passes through the singularity at $z = 1$, because that point alone limits every radius.

**Real functions hide complex singularities.** $1/(1+x^2)$ is smooth on the whole real line, yet its Taylor series $\sum(-1)^n x^{2n}$ about $0$ converges only for $|x| < 1$. The obstruction is the pair of poles at $\pm i$, at distance $1$ from the origin. Numerically, at $x = 0.9$ the partial sums with 40 terms reach $0.55237$ against the exact $0.55249$; at $x = 1.1$ they run off to $-926$. About a real centre $x_0$ the radius is $\sqrt{1 + x_0^2}$, the distance to $\pm i$.

## Special functions defined by continuation

**The Gamma function.** $\Gamma(z) = \int_0^\infty t^{z-1}e^{-t}\,\dd t$ converges only for $\mathrm{Re}\,z > 0$. Integrating by parts gives $\Gamma(z + 1) = z\,\Gamma(z)$ there, so

$$
\Gamma(z) = \frac{\Gamma(z + n)}{z(z+1)\cdots(z+n-1)}
$$

for any positive integer $n$. The right side is holomorphic for $\mathrm{Re}\,z > -n$ except at $0, -1, \dots, -(n-1)$, and agrees with $\Gamma$ on $\mathrm{Re}\,z > 0$; by the identity theorem it *is* the continuation. With $\Gamma(1/2) = \sqrt\pi$, this gives $\Gamma(-1/2) = \Gamma(1/2)/(-1/2) = -2\sqrt\pi \approx -3.545$ and $\Gamma(-3/2) = \Gamma(-1/2)/(-3/2) = \tfrac43\sqrt\pi \approx 2.363$. Near $z = -n$ only the factor $(z + n)$ vanishes, so $\Gamma$ has a simple pole there with residue $\Gamma(1)/[(-n)(-n+1)\cdots(-1)] = (-1)^n/n!$: $1, -1, \tfrac12, -\tfrac16$ for $n = 0,1,2,3$, which a numerical contour integral confirms.

**The Riemann zeta function.** $\zeta(s) = \sum_{n\ge1} n^{-s}$ converges for $\mathrm{Re}\,s > 1$. It continues to the whole plane except for a simple pole at $s = 1$, and the continuation takes values such as $\zeta(0) = -\tfrac12$ and $\zeta(-1) = -\tfrac1{12}$. These are values of the continued function, not sums of the divergent series $1 + 1 + \cdots$ or $1 + 2 + 3 + \cdots$.

## When continuation stops or branches

**Natural boundaries.** Some functions cannot be continued at all past a curve. The lacunary series $\sum_{n\ge0} z^{2^n}$ converges for $|z| < 1$, but it blows up along radii approaching every $2^m$-th root of unity, and these points are dense on the unit circle; no disk centred inside can poke through, and $|z| = 1$ is a natural boundary.

**Path dependence.** If continuation along two paths with the same endpoints gives different results, the paths must enclose a singularity. The *monodromy theorem* rules this out on simply connected domains: if an element can be continued along every path in a simply connected region, all the continuations fit together into one single-valued holomorphic function there. Around a branch point, such as the origin for $\log z$ or $\sqrt z$, continuation does depend on the path; that is the subject of [branch cuts and Riemann surfaces](branch-cuts-and-riemann-surfaces.md).

## Common mistakes

- **Forgetting that the accumulation point must lie inside the domain.** $\sin(1/z)$ is holomorphic on $\mathbb C\setminus\{0\}$ and vanishes at $z = 1/(n\pi)$ for all $n$; these zeros accumulate at $0$, which is not in the domain, and the function is not identically zero.
- **Expecting the same rigidity of smooth real functions.** The function equal to $e^{-1/x^2}$ for $x > 0$ and $0$ for $x \le 0$ is infinitely differentiable and vanishes on a whole interval without vanishing everywhere. It is not analytic at $0$, which is exactly why the identity theorem does not apply.
- **Saying the series "converges further".** Continuation does not extend the convergence of the original series; it produces a new representation that agrees with the old one on the overlap.
- **Reading continued values as sums of divergent series**, as in the zeta example above.
- **Assuming the continuation is single-valued** when the region of continuation surrounds a singularity.

## Connections and uses

Analytic continuation builds on the Taylor expansion from the [Cauchy integral formula](cauchy-integral-theorem-and-formula.md); the singularities, which here limit the radius of convergence, also limit the inner and outer radii of a [Laurent series](laurent-series.md). It leads directly to [branch cuts and Riemann surfaces](branch-cuts-and-riemann-surfaces.md), and the analyticity of causal response functions in a half plane is the structure behind the [Kramers-Kronig relations](kramers-kronig-relations.md).

In physics, response functions computed at imaginary (Matsubara) frequencies are continued to real frequencies; correlation functions computed in Euclidean (imaginary) time are continued to real time; scattering amplitudes are continued to complex energies, where resonances appear as poles off the real axis on a second sheet; and dimensional regularisation continues loop integrals in the number of dimensions.
