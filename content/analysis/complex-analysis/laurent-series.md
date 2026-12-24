---
id: analysis/complex-analysis/laurent-series
title: Laurent series
summary: Expansion of a function about a singularity in positive and negative powers, classifying poles and essential singularities.
prerequisites: [analysis/complex-analysis/cauchy-integral-theorem-and-formula]
tags: [complex-analysis, series, singularities]
aliases: [serie di Laurent, sviluppo di Laurent]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Laurent series"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Laurent_series"
    license: "CC-BY-SA-4.0"
    note: "History (Laurent 1843, Weierstrass 1841), convergence on an annulus and uniqueness of the expansion."
---

A [holomorphic function](holomorphic-functions.md) can be written near any point of its domain as a Taylor series in powers of $(z - z_0)$. At an isolated point where the function blows up, or misbehaves in a worse way, no Taylor series exists. A **Laurent series** is the next best thing: a series in both positive *and negative* powers of $(z - z_0)$, valid on a ring (an annulus) around the bad point. The picture to keep in mind is a target: the function is fine on the ring, and the negative powers carry all the information about what happens in the hole. Reading off those negative powers tells us what kind of singularity sits in the middle, and one coefficient, $a_{-1}$, turns out to control every contour integral around it. The series is named after Pierre Alphonse Laurent, who published it in 1843; Karl Weierstrass had found it in 1841 but did not publish it at the time.

## The expansion

Let $f$ be holomorphic in an annulus $A = \{r_1 < |z - z_0| < r_2\}$, with $0 \le r_1 < r_2 \le \infty$. Then for every $z \in A$

$$
f(z) = \sum_{n=-\infty}^{\infty} a_n\,(z - z_0)^n, \qquad a_n = \frac{1}{2\pi i}\oint_C \frac{f(w)}{(w - z_0)^{n+1}}\,\dd w ,
$$

where $C$ is any counterclockwise circle $|w - z_0| = \rho$ with $r_1 < \rho < r_2$. The coefficients $a_n$ are complex numbers; $z_0$ is the centre and $r_1, r_2$ the inner and outer radii. The series converges absolutely in $A$ and uniformly on every smaller closed annulus inside it. The part with $n \ge 0$ is the **regular part**; the part with $n < 0$ is the **principal part**. If $f$ is holomorphic on the whole disk $|z - z_0| < r_2$, every $a_n$ with $n<0$ vanishes by the [Cauchy integral theorem](cauchy-integral-theorem-and-formula.md) and the series reduces to the Taylor series.

## Where it comes from

Fix $z$ in the annulus and pick two circles centred at $z_0$, an inner one $C_1$ of radius $\rho_1$ and an outer one $C_2$ of radius $\rho_2$, with $r_1 < \rho_1 < |z - z_0| < \rho_2 < r_2$. The region between them is a ring on which $f$ is holomorphic, and the Cauchy integral formula applied to its boundary (outer circle counterclockwise, inner circle clockwise) gives

$$
f(z) = \frac{1}{2\pi i}\oint_{C_2}\frac{f(w)}{w - z}\,\dd w \;-\; \frac{1}{2\pi i}\oint_{C_1}\frac{f(w)}{w - z}\,\dd w .
$$

Each kernel is expanded as a geometric series, but in opposite directions. On the outer circle $|z - z_0| < |w - z_0|$, so

$$
\frac{1}{w - z} = \frac{1}{(w - z_0)\bigl(1 - \frac{z - z_0}{w - z_0}\bigr)} = \sum_{n=0}^{\infty}\frac{(z - z_0)^n}{(w - z_0)^{n+1}} .
$$

On the inner circle $|w - z_0| < |z - z_0|$, so instead

$$
-\frac{1}{w - z} = \frac{1}{(z - z_0)\bigl(1 - \frac{w - z_0}{z - z_0}\bigr)} = \sum_{k=0}^{\infty}\frac{(w - z_0)^k}{(z - z_0)^{k+1}} .
$$

Both series converge uniformly in $w$ on their circles (their ratios are fixed numbers smaller than $1$), so they can be integrated term by term. The outer circle produces the non-negative powers with the coefficients $a_n$ above. The inner circle produces the powers $(z-z_0)^{-(k+1)}$ with coefficient $\frac{1}{2\pi i}\oint_{C_1} f(w)\,(w - z_0)^k\,\dd w$, which is the same formula with $n = -(k+1)$. Finally, the integrand $f(w)/(w - z_0)^{n+1}$ is holomorphic in the annulus, so by Cauchy's theorem both circles can be moved to any common circle $C$. That is the whole proof.

**Uniqueness.** Suppose $f(z) = \sum b_n (z - z_0)^n$ on a circle $C$ in the annulus, uniformly. Multiply by $(z - z_0)^{-m-1}$ and integrate term by term. Because $\oint_C (z - z_0)^{k}\,\dd z = 2\pi i$ for $k = -1$ and $0$ for every other integer $k$, only the term $n = m$ survives and $b_m = a_m$. So *any* method that produces a series of this form valid in the annulus, such as partial fractions and geometric series, gives the Laurent series. The contour integral is rarely the way to compute the coefficients in practice; it is the way to prove things about them.

## Worked example: one function, three series

Take $f(z) = \dfrac{1}{(z-1)(z-2)} = \dfrac{1}{z-2} - \dfrac{1}{z-1}$, centred at $z_0 = 0$. The poles at $1$ and $2$ split the plane into three annuli, and the function has a different Laurent series in each.

- **Disk $|z| < 1$.** Here $\frac{1}{z-2} = -\frac12\cdot\frac{1}{1 - z/2} = -\sum_{n\ge0}\frac{z^n}{2^{n+1}}$ and $-\frac{1}{z-1} = \sum_{n\ge0} z^n$, so $a_n = 1 - 2^{-(n+1)}$ for $n \ge 0$: $a_0 = 0.5$, $a_1 = 0.75$, $a_2 = 0.875$. No negative powers; this is the Taylor series.
- **Ring $1 < |z| < 2$.** The first term is expanded as before, but now $|1/z| < 1$, so $-\frac{1}{z-1} = -\frac1z\cdot\frac{1}{1 - 1/z} = -\sum_{n\ge1} z^{-n}$. Thus $a_n = -2^{-(n+1)}$ for $n\ge0$ and $a_n = -1$ for every $n \le -1$.
- **Outside, $|z| > 2$.** Both terms are expanded in $1/z$: $\frac{1}{z-2} = \sum_{n\ge1}\frac{2^{n-1}}{z^n}$, so $a_{-n} = 2^{n-1} - 1$ for $n \ge 1$, giving $a_{-1} = 0$, $a_{-2} = 1$, $a_{-3} = 3$, $a_{-4} = 7$, and no positive powers.

A numerical check: at $z = 1.5$, in the ring, $f(1.5) = 1/(0.5\times(-0.5)) = -4$. The two geometric series sum to $-\frac{1/2}{1 - 0.75} = -2$ and $-\frac{2/3}{1 - 2/3} = -2$, total $-4$. They converge slowly (ratios $0.75$ and $2/3$): keeping 20 terms of each gives $-3.993$. Evaluating the contour integral for $a_n$ numerically on circles of radius $0.5$, $1.5$ and $3$ reproduces every coefficient listed above.

![The complex plane around the origin split by the circles of radius 1 and 2 into a disk, a ring and an outer region, with the two poles marked on the circles and the coefficient a minus one of the Laurent series of 1/((z−1)(z−2)) in each region](../../../figures/analysis/complex-analysis/laurent-series-annuli.svg)

The figure shows the three regions. The value of $a_{-1}$ in each is a first glimpse of the [residue theorem](residue-theorem.md): $2\pi i\,a_{-1}$ is the integral of $f$ around a circle in that region, and equals $2\pi i$ times the sum of the residues inside. Inside $|z|<1$ there are no poles ($a_{-1}=0$); in the ring only the pole at $1$, with residue $-1$; outside both, with residues $-1$ and $+1$, summing to $0$.

## Classifying isolated singularities

When $f$ is holomorphic on a punctured disk $0 < |z - z_0| < R$, the point $z_0$ is an **isolated singularity**, and the Laurent series on that punctured disk (the case $r_1 = 0$) classifies it:

- **Removable**: no negative powers. Setting $f(z_0) = a_0$ makes $f$ holomorphic. Example: $\sin z / z = 1 - z^2/6 + \cdots$ at $0$. Equivalently, $f$ stays bounded near $z_0$ (Riemann's theorem on removable singularities).
- **Pole of order $m$**: the lowest power present is $(z - z_0)^{-m}$ with $1 \le m < \infty$. Then $|f(z)| \to \infty$ as $z \to z_0$, and $(z - z_0)^m f(z)$ has a removable singularity with a non-zero value. A pole of order $1$ is called simple.
- **Essential singularity**: infinitely many negative powers. Near such a point $f$ has no limit, finite or infinite. In every neighbourhood it takes every complex value infinitely often, with at most one exception (the great Picard theorem).

The coefficient $a_{-1}$ of the punctured-disk series is the **residue** $\mathrm{Res}(f, z_0)$.

**Examples.** $\dfrac{\sin z}{z^3} = \dfrac{1}{z^2} - \dfrac16 + \dfrac{z^2}{120} - \cdots$ has a pole of order $2$ (not $3$: the numerator vanishes at $0$) with residue $0$. And $e^{1/z} = \sum_{n\ge0}\frac{1}{n!\,z^n}$ has infinitely many negative powers: $z=0$ is an essential singularity, with residue $1/1! = 1$. Along the positive real axis $e^{1/x}\to\infty$ as $x \to 0^+$, along the negative axis it tends to $0$, and along the imaginary axis it stays on the unit circle, which shows concretely that there is no limit.

## Checks and common mistakes

**Check.** In the worked example the outer series behaves like $a_{-2}/z^2 = 1/z^2$ at large $|z|$, which matches $f \approx 1/z^2$ for $|z|\to\infty$. Near $z=0$ the Taylor series gives $f(0) = a_0 = 1/2$, which matches $1/((-1)(-2))$. Each regime agrees with the function where we can see it directly.

**"The Laurent series of $f$ at $z_0$" is ambiguous** unless the annulus is named. Only the series on a punctured disk around $z_0$ classifies the singularity and gives the residue.

**Infinitely many negative powers do not always mean an essential singularity.** In the ring $1<|z|<2$ above every $a_n$ with $n<0$ equals $-1$, yet $f$ is perfectly holomorphic at $z = 0$. The negative powers there describe the pole at $z=1$ inside the inner circle, not the centre. The classification only applies to the punctured disk.

**The $a_{-1}$ of an outer annulus is not a residue at the centre.** In the region $|z|>2$, $a_{-1} = 0$ is the *sum* of all residues inside, not $\mathrm{Res}(f,0)$.

**Reading the order from the denominator alone** fails when the numerator also vanishes, as $\sin z/z^3$ shows.

**Branch points have no Laurent series.** $\sqrt z$ or $\log z$ is not single-valued on any punctured disk around $0$, so the origin is not an isolated singularity at all; see [branch cuts and Riemann surfaces](branch-cuts-and-riemann-surfaces.md).

## Connections and uses

The Laurent series is built from the [Cauchy integral formula](cauchy-integral-theorem-and-formula.md) and is the foundation of the [residue theorem](residue-theorem.md), which in turn evaluates [real integrals by contour methods](real-integrals-by-contour-methods.md). The fact that the Taylor disk ends at the nearest singularity is the starting point of [analytic continuation](analytic-continuation.md).

In physics, poles of a Green's function or propagator give the energies of particles and, when they move off the real axis, the lifetimes of resonances; the residue at the pole is the strength of the corresponding contribution. In two-dimensional electrostatics the complex field outside a bounded set of charges has a Laurent series in $1/z$: the $1/z$ term gives the net line charge, the $1/z^2$ term the dipole, and so on. Essential singularities appear in non-perturbative effects such as $e^{-1/g}$ in a coupling $g$: every term of its Taylor series at $g = 0^+$ vanishes, so no perturbative expansion can see it.
