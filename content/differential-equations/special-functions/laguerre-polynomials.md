---
id: differential-equations/special-functions/laguerre-polynomials
title: Laguerre polynomials
summary: Orthogonal polynomials with exponential weight, appearing in the radial hydrogen atom wave functions.
prerequisites: [differential-equations/special-functions/orthogonal-polynomials]
tags: [laguerre, hydrogen-atom, radial-wave-functions]
aliases: [polinomi di Laguerre]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Laguerre polynomials $L_n(x)$ are the [orthogonal polynomials](orthogonal-polynomials.md) on the half-line $[0,\infty)$ with weight $e^{-x}$. Their generalization, the associated Laguerre polynomials, describes the radial part of the hydrogen atom.

## Definition and basic properties

The Rodrigues formula is

$$
L_n(x)=\frac{e^x}{n!}\frac{\dd^n}{\dd x^n}\left(x^ne^{-x}\right),
$$

and the first polynomials are

$$
L_0=1,\quad L_1=1-x,\quad L_2=1-2x+\tfrac12x^2,\quad L_3=1-3x+\tfrac32x^2-\tfrac16x^3 .
$$

They solve $x\,y''+(1-x)\,y'+n\,y=0$, satisfy $L_n(0)=1$, obey the recurrence $(n+1)L_{n+1}=(2n+1-x)L_n-nL_{n-1}$ and have the generating function $\frac{e^{-xt/(1-t)}}{1-t}=\sum_nL_n(x)t^n$. $L_n$ has $n$ simple positive zeros. Orthogonality reads

$$
\int_0^\infty e^{-x}L_m(x)L_n(x)\,\dd x=\delta_{mn},
$$

so the $L_n$ are already normalized.

## Associated Laguerre polynomials

For $\alpha>-1$ the generalized polynomials $L_n^{(\alpha)}(x)$ are orthogonal on $[0,\infty)$ with weight $x^\alpha e^{-x}$:

$$
\int_0^\infty x^\alpha e^{-x}L_m^{(\alpha)}L_n^{(\alpha)}\dd x=\frac{\Gamma(n+\alpha+1)}{n!}\delta_{mn},
$$

with $L_n^{(0)}=L_n$ and $L_1^{(\alpha)}=1+\alpha-x$. The integral and the factor $x^\alpha$ connect them to the [gamma function](gamma-and-beta-functions.md). Different books attach different conventions to the "associated" label, so check the normalization used.

## Worked examples

**Normalization of $L_2$.** Expanding $L_2^2=1-4x+5x^2-2x^3+\tfrac14x^4$, with $\int_0^\infty x^ke^{-x}\dd x=k!$:

$$
\int_0^\infty e^{-x}L_2^2\,\dd x=1-4(1)+5(2)-2(6)+\tfrac14(24)=1-4+10-12+6=1 .
$$

**Hydrogen.** Let $a_0$ be the Bohr radius and $n,\ell$ the principal and orbital quantum numbers. With $\rho=2r/(na_0)$ the bound radial functions are

$$
R_{n\ell}(r)\propto\rho^{\ell}\,e^{-\rho/2}\,L_{n-\ell-1}^{(2\ell+1)}(\rho),
$$

where the weight $\rho^{2\ell+2}e^{-\rho}$ combines with the volume element $r^2\,\dd r$ to give orthogonality of states with the same $\ell$. For $n=2$, $\ell=0$, we need $L_1^{(1)}(\rho)=2-\rho$, with $\rho=r/a_0$, so $R_{20}\propto(2-r/a_0)e^{-r/2a_0}$, which has one radial node at $r=2a_0$ ($\approx0.106\unit{nm}$). In general the number of radial nodes is $n-\ell-1$, the degree of the polynomial.

## Use in physics

Laguerre polynomials also give the eigenfunctions of the two-dimensional harmonic oscillator and of a charged particle in a magnetic field (Landau levels), and they enter Gauss quadrature for integrals on $[0,\infty)$ with an exponential weight. In the limit $\alpha=0$ they reduce to the simple $L_n$ of the first section.
