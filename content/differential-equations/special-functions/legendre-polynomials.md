---
id: differential-equations/special-functions/legendre-polynomials
title: Legendre polynomials
summary: Orthogonal polynomials solving Legendre's equation, central to axially symmetric potentials.
prerequisites: [differential-equations/special-functions/orthogonal-polynomials]
tags: [legendre, potential-theory, multipole-expansion]
aliases: [polinomi di Legendre]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Legendre polynomials $P_n(x)$ are the [orthogonal polynomials](orthogonal-polynomials.md) on $[-1,1]$ with weight $1$. They arise when Laplace's equation is separated in spherical coordinates for a problem with axial symmetry, with $x=\cos\theta$, and they are the basis of the multipole expansion.

## Equation and explicit forms

$P_n$ is the polynomial solution (regular at $x=\pm1$) of Legendre's equation, with $n=0,1,2,\dots$,

$$
(1-x^2)\,y''-2x\,y'+n(n+1)\,y=0 .
$$

Rodrigues' formula gives $P_n(x)=\frac{1}{2^nn!}\frac{\dd^n}{\dd x^n}(x^2-1)^n$, with normalization $P_n(1)=1$ and parity $P_n(-x)=(-1)^nP_n(x)$. The first ones are

$$
P_0=1,\quad P_1=x,\quad P_2=\tfrac12(3x^2-1),\quad P_3=\tfrac12(5x^3-3x),\quad P_4=\tfrac18(35x^4-30x^2+3).
$$

The recurrence $(n+1)P_{n+1}=(2n+1)\,xP_n-n\,P_{n-1}$ generates the rest, and $P_n$ has exactly $n$ zeros in $(-1,1)$.

## Orthogonality and expansion

$$
\int_{-1}^1P_m(x)P_n(x)\,\dd x=\frac{2}{2n+1}\,\delta_{mn}.
$$

Any square-integrable $f$ on $[-1,1]$ expands as $f=\sum_nc_nP_n$ with $c_n=\frac{2n+1}{2}\int_{-1}^1f\,P_n\,\dd x$. For example $x^2=\tfrac13P_0+\tfrac23P_2$: indeed $\tfrac13+\tfrac23\cdot\tfrac12(3x^2-1)=x^2$, and at $x=1$ both sides equal $1$. By parity only even $n$ appear.

## Generating function and multipoles

The generating function is

$$
\frac{1}{\sqrt{1-2xt+t^2}}=\sum_{n=0}^\infty P_n(x)\,t^n\qquad(|t|<1).
$$

With $t=r'/r$ and $x=\cos\gamma$ ($\gamma$ the angle between $\vec r$ and $\vec r'$, with $r>r'$), the law of cosines gives the inverse distance between the two points:

$$
\frac{1}{|\vec r-\vec r'|}=\sum_{n=0}^\infty\frac{r'^{\,n}}{r^{\,n+1}}\,P_n(\cos\gamma).
$$

This is the multipole expansion of the Coulomb potential: $n=0$ monopole, $n=1$ dipole, $n=2$ quadrupole. The term of order $n$ falls off as $r^{-(n+1)}$. The axially symmetric solutions of $\nabla^2V=0$ are $V=\sum_n\left(A_nr^n+B_nr^{-n-1}\right)P_n(\cos\theta)$.

## Worked example

Check the recurrence at $x=0.5$: $P_2(0.5)=\tfrac12(0.75-1)=-0.125$, $P_1=0.5$. For $n=2$: $3P_3=5(0.5)(-0.125)-2(0.5)=-1.3125$, so $P_3(0.5)=-0.4375$. Direct evaluation $\tfrac12(5\cdot0.125-1.5)=\tfrac12(-0.875)=-0.4375$ agrees. For the multipole series, take $r'/r=0.1$ and $\gamma=0$: the sum is $\sum_n0.1^n=1/0.9=1.1111$, matching $1/(1-0.1)$ from $|\vec r-\vec r'|=r-r'$. In the limit $r\gg r'$ only $n=0$ survives and the potential reduces to that of a point charge. The angular parts of the solutions on the full sphere, including azimuth, are the [spherical harmonics](spherical-harmonics.md).
