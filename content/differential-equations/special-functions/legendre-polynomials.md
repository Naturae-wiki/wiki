---
id: differential-equations/special-functions/legendre-polynomials
title: Legendre polynomials
summary: Orthogonal polynomials solving Legendre's equation, central to axially symmetric potentials.
prerequisites: [differential-equations/special-functions/orthogonal-polynomials]
tags: [legendre, potential-theory, multipole-expansion]
aliases: [polinomi di Legendre]
references:
  - title: "Legendre polynomials"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Legendre_polynomials"
    license: "CC-BY-SA-4.0"
    note: "Regularity at both ends for integer n, normalization other than 1, origin in the expansion of the Newtonian potential."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Seen from far away, any lump of charge looks like a point. Come closer and you notice that one end is more positive than the other, then that the middle differs from the ends, and so on. The **Legendre polynomials** $P_n$ are the angular patterns in this list of finer and finer details, for anything with an axis of symmetry. $P_0$ is the same in all directions, $P_1=\cos\theta$ separates north from south, $P_2$ separates the poles from the equator, and each further one has one more change of sign between the poles. They turn problems on a sphere into sums of simple terms, each with its own dependence on distance.

## Where the equation comes from

Look for solutions of the [Laplace equation](../partial-differential-equations/laplace-and-poisson-equations.md) $\nabla^2V=0$ that do not depend on the angle around the axis. In spherical coordinates, with $r$ the distance from the origin and $\theta$ the angle from the axis, set $V=R(r)\,y(\theta)$ and [separate the variables](../partial-differential-equations/separation-of-variables.md):

$$
\frac1R\frac{\dd}{\dd r}\!\left(r^2\frac{\dd R}{\dd r}\right)=\lambda=-\frac{1}{y\sin\theta}\frac{\dd}{\dd\theta}\!\left(\sin\theta\,\frac{\dd y}{\dd\theta}\right).
$$

Use $x=\cos\theta$ in the angular part. Since $\frac{\dd}{\dd\theta}=-\sin\theta\,\frac{\dd}{\dd x}$ and $\sin^2\theta=1-x^2$, it becomes **Legendre's equation**

$$
\frac{\dd}{\dd x}\!\left[(1-x^2)\,\frac{\dd y}{\dd x}\right]+\lambda\,y=0,\qquad -1\le x\le1 .
$$

**Why $\lambda=n(n+1)$.** Insert a power series $y=\sum a_kx^k$ and collect the terms in $x^k$:

$$
a_{k+2}=\frac{k(k+1)-\lambda}{(k+1)(k+2)}\,a_k .
$$

For large $k$ the ratio $a_{k+2}/a_k$ approaches $k/(k+2)$, so the coefficients fall only as $1/k$ and the series diverges logarithmically at an end of the interval, on the axis of the problem. A potential must be finite there. The way out is that the series stops, which needs $\lambda=n(n+1)$ for an integer $n=0,1,2,\dots$ The solution is then a polynomial of degree $n$. Scaled so that $P_n(1)=1$, it is the Legendre polynomial. With the same $\lambda$ the radial equation is solved by $r^n$ and $r^{-n-1}$, so the general axially symmetric solution is

$$
V(r,\theta)=\sum_{n=0}^\infty\left(A_n\,r^n+\frac{B_n}{r^{n+1}}\right)P_n(\cos\theta).
$$

## The first polynomials

$$
P_0=1,\quad P_1=x,\quad P_2=\tfrac12(3x^2-1),\quad P_3=\tfrac12(5x^3-3x),\quad P_4=\tfrac18(35x^4-30x^2+3).
$$

All of them come from *Rodrigues' formula* $P_n(x)=\frac{1}{2^nn!}\frac{\dd^n}{\dd x^n}(x^2-1)^n$. They have the parity of $n$, $P_n(-x)=(-1)^nP_n(x)$, and $P_n$ has $n$ zeros between $-1$ and $1$, as every family of [orthogonal polynomials](orthogonal-polynomials.md) does. Between $-1$ and $1$ their size never exceeds $1$, a value reached only at the ends for $n\ge1$. In terms of the angle, the zeros of $P_n$ are cones around the axis: $P_1$ vanishes on the equatorial plane, and $P_2$ at $\theta=54.7^\circ$ and at $125.3^\circ$, the so-called magic angles at which the field of a dipole has no component along the axis. The left panel of the figure shows four of the polynomials.

![Left: the Legendre polynomials of degree 1 to 4 against the cosine of the polar angle; all equal 1 at the right end, and degree n has n zeros. Right: potential on the axis outside two hemispheres held at opposite voltages; the first term of the Legendre series (dashed) is good far away, and adding the next term (dotted) brings it close to the exact curve (solid) at smaller distances.](../../../figures/differential-equations/special-functions/legendre-polynomials-and-hemispheres.svg)

## Generating function

Put a unit point source on the axis at distance $r'$ from the origin. At a point $(r,\theta)$ with $r<r'$ the inverse distance $1/|\vec r-\vec r'|$ satisfies Laplace's equation, is finite at the origin and has axial symmetry, so it must be a sum $\sum A_nr^nP_n(\cos\theta)$. On the axis, at $\theta=0$, the distance is $r'-r$ and every $P_n(1)=1$, so

$$
\sum_nA_nr^n=\frac1{r'-r}=\sum_n\frac{r^n}{r'^{\,n+1}} .
$$

This fixes $A_n=1/r'^{\,n+1}$. Off the axis the distance follows from the law of cosines. With $t=r/r'$ and $x=\cos\theta$, multiplying by $r'$ gives

$$
\frac{1}{\sqrt{1-2xt+t^2}}=\sum_{n=0}^\infty P_n(x)\,t^n,\qquad |t|<1 .
$$

For a point outside the source, $r>r'$, exchange the two distances. The result is the **multipole expansion**

$$
\frac1{|\vec r-\vec r'|}=\sum_{n=0}^\infty\frac{r'^{\,n}}{r^{n+1}}\,P_n(\cos\gamma),
$$

with $\gamma$ the angle between $\vec r$ and $\vec r'$: monopole, dipole, quadrupole for $n=0,1,2$. Each term falls off one power of $r$ faster than the one before, which is why a distant observer sees only the first that does not vanish. Both sides are inverse lengths. As a check, take $r'/r=0.1$ and $\gamma=0$: the sum $1+0.1+0.01+\dots=1.111$ equals $r/(r-r')=1/0.9$.

**The recurrence.** Call the generating function $G$. Differentiating with respect to $t$ gives $(1-2xt+t^2)\,\partial_tG=(x-t)\,G$. Equating the coefficients of $t^n$,

$$
(n+1)\,P_{n+1}=(2n+1)\,x\,P_n-n\,P_{n-1}.
$$

At $x=0.5$, from $P_1=0.5$ and $P_2=-0.125$, this gives $3P_3=5(0.5)(-0.125)-2(0.5)=-1.3125$. So $P_3=-0.4375$, in agreement with $\tfrac12(5\cdot0.125-1.5)$.

## Orthogonality and expansion

Legendre's equation is a [Sturm–Liouville problem](../ordinary-differential-equations/sturm-liouville-problems.md) with weight $1$. Its factor $1-x^2$ vanishes at both ends, so no boundary terms arise and polynomials of different degree are orthogonal. For the norm, square the generating function and integrate; only the products $P_n^2$ survive:

$$
\sum_nt^{2n}\int_{-1}^1P_n^2\,\dd x=\int_{-1}^1\frac{\dd x}{1-2xt+t^2}=\frac1t\ln\frac{1+t}{1-t}=\sum_n\frac{2\,t^{2n}}{2n+1}.
$$

Comparing powers of $t$,

$$
\int_{-1}^1P_m(x)\,P_n(x)\,\dd x=\frac{2}{2n+1}\,\delta_{mn}.
$$

A square-integrable function on $[-1,1]$ is therefore $f=\sum c_nP_n$ with $c_n=\frac{2n+1}2\int_{-1}^1f\,P_n\,\dd x$. For example $x^2=\tfrac13P_0+\tfrac23P_2$.

## Worked example: two hemispheres

A metal sphere of radius $a=10\unit{cm}$ is cut along the equator. The upper half is held at $+V_0$ and the lower half at $-V_0$, with $V_0=100\unit{V}$. What is the potential outside?

The potential vanishes at infinity, so all $A_n=0$. At $r=a$ it must equal the step function $\pm V_0$. Writing $B_n=V_0\,c_n\,a^{n+1}$, the $c_n$ are the coefficients of the unit step. The step is odd, so only odd $n$ appear, and $c_n=(2n+1)\int_0^1P_n\,\dd x$:

$$
c_1=3\cdot\tfrac12=\tfrac32,\qquad c_3=7\cdot\left(-\tfrac18\right)=-\tfrac78,\qquad c_5=11\cdot\tfrac1{16}=\tfrac{11}{16}.
$$

$$
V=V_0\left[\frac32\left(\frac ar\right)^2P_1(\cos\theta)-\frac78\left(\frac ar\right)^4P_3(\cos\theta)+\frac{11}{16}\left(\frac ar\right)^6P_5(\cos\theta)-\dots\right].
$$

On the axis at $r=20\unit{cm}$, where every $P_n=1$ and $a/r=\tfrac12$, the terms are $37.50-5.47+1.07=33.1\unit{V}$, and the next one is $-0.23\unit{V}$.

**Check.** On the axis the potential can also be found in closed form, by integrating over the sphere with the [Green's function](../../electromagnetism/boundary-value-problems/greens-functions-in-electrostatics.md) of its exterior:

$$
V=V_0\left[1-\frac{r^2-a^2}{r\sqrt{r^2+a^2}}\right].
$$

At $r=2a$ this is $100\,(1-3/(2\sqrt5))=32.9\unit{V}$, so three terms are within $0.6\%$. At $r=a$ it gives $V_0$, and for $r\gg a$ it tends to $\tfrac32V_0a^2/r^2$, the dipole term. The right panel of the figure compares them. Near the sphere many terms are needed, because a step is a sharp feature. Inside the sphere the same $c_n$ apply, with $(a/r)^{n+1}$ replaced by $(r/a)^n$, the factor that stays finite at the centre and matches the outer solution at $r=a$.

## Common mistakes

- **Dropping $\sin\theta$.** In terms of the angle, orthogonality reads $\int_0^\pi P_mP_n\sin\theta\,\dd\theta=0$. Without $\sin\theta$ it is false.
- **Assuming unit norm.** The $P_n$ are normalized by $P_n(1)=1$, not by $\int P_n^2\,\dd x=1$.
- **Using the expansion on the wrong side.** The series in $r'/r$ converges for $r>r'$. Inside the source distribution the roles of the two distances swap.
- **Using $P_n$ without axial symmetry.** If the problem depends on the azimuth, the [spherical harmonics](spherical-harmonics.md) are needed.

## Connections

The Legendre polynomials are the case of weight $1$ among the [orthogonal polynomials](orthogonal-polynomials.md), and their zeros are the nodes of Gaussian [quadrature](../../numerical-analysis/core-algorithms/numerical-quadrature.md). [Spherical harmonics](spherical-harmonics.md) extend them to all directions. They also appear as the terminating case of a [hypergeometric series](hypergeometric-functions.md), and in the partial waves of quantum scattering.
