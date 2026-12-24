---
id: differential-equations/special-functions/laguerre-polynomials
title: Laguerre polynomials
summary: Orthogonal polynomials with exponential weight, appearing in the radial hydrogen atom wave functions.
prerequisites: [differential-equations/special-functions/orthogonal-polynomials]
tags: [laguerre, hydrogen-atom, radial-wave-functions]
aliases: [polinomi di Laguerre]
references:
  - title: "Laguerre polynomials"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Laguerre_polynomials"
    license: "CC-BY-SA-4.0"
    note: "First polynomials, weight of the generalized family, derivation of the closed form by Leibniz's rule, and the convention without the 1/n! factor."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The electron in a hydrogen atom has no fixed orbit, but its distance from the nucleus follows a pattern. Some distances are likely, and at a few exact radii the electron is never found. Those forbidden radii are the zeros of a **Laguerre polynomial**. More generally these polynomials belong to quantities that start at zero and die away exponentially, as distances, energies and waiting times often do. Multiply a decaying exponential by a polynomial, ask that different members of the family be independent of one another, and the Laguerre polynomials are what comes out. This page defines them, derives their orthogonality, and shows how the hydrogen atom selects them.

## Definition

The Laguerre polynomials $L_n(x)$ are the [orthogonal polynomials](orthogonal-polynomials.md) on the half-line $0\le x<\infty$ with weight $e^{-x}$, where $x$ is a pure number. The **Rodrigues formula** gives them all:

$$
L_n(x)=\frac{e^x}{n!}\,\frac{\dd^n}{\dd x^n}\left(x^ne^{-x}\right),\qquad n=0,1,2,\dots
$$

Expand the derivative of the product with Leibniz's rule. Differentiating $x^n$ a number $n-k$ of times gives $\frac{n!}{k!}x^k$, and differentiating $e^{-x}$ the remaining $k$ times gives $(-1)^ke^{-x}$. Hence

$$
L_n(x)=\sum_{k=0}^n\binom nk\frac{(-x)^k}{k!}.
$$

The first few are

$$
L_0=1,\quad L_1=1-x,\quad L_2=1-2x+\tfrac12x^2,\quad L_3=1-3x+\tfrac32x^2-\tfrac16x^3 .
$$

All have $L_n(0)=1$, and $L_n$ has $n$ distinct zeros, all positive. For computation the recurrence is best: $(n+1)L_{n+1}=(2n+1-x)L_n-n\,L_{n-1}$. **Check:** for $n=1$ the right side is $(3-x)(1-x)-1=2-4x+x^2$, which is $2L_2$.

The family is summed up by the generating function, valid for $|t|<1$:

$$
\sum_{n=0}^\infty L_n(x)\,t^n=\frac{1}{1-t}\,\exp\!\left(-\frac{xt}{1-t}\right).
$$

## Orthogonality

Multiply $L_n$ by the weight and by a power $x^m$ with $m\le n$, and use the Rodrigues formula. Integrate by parts $n$ times. The boundary terms vanish, at $0$ because of the powers of $x$ and at infinity because of the exponential:

$$
\int_0^\infty x^mL_n\,e^{-x}\,\dd x=\frac{(-1)^n}{n!}\int_0^\infty\left(\frac{\dd^n}{\dd x^n}x^m\right)x^ne^{-x}\,\dd x .
$$

If $m<n$ the derivative is zero, so $L_n$ is orthogonal to every polynomial of lower degree. If $m=n$ the derivative is $n!$ and the integral equals $(-1)^n\,n!$. The leading term of $L_n$ is $(-1)^nx^n/n!$, so $\int L_n^2\,e^{-x}\,\dd x=1$. Altogether

$$
\int_0^\infty L_m(x)\,L_n(x)\,e^{-x}\,\dd x=\delta_{mn}.
$$

They are already normalized. A direct check with $\int_0^\infty x^ke^{-x}\,\dd x=k!$: since $L_2^2=1-4x+5x^2-2x^3+\tfrac14x^4$, its integral is $1-4+10-12+6=1$.

## Associated Laguerre polynomials

In space, volume elements bring extra powers of $x$. For $\alpha>-1$ the **associated** (or generalized) polynomials $L_n^{(\alpha)}$ are orthogonal with weight $x^\alpha e^{-x}$:

$$
\int_0^\infty x^\alpha e^{-x}\,L_m^{(\alpha)}L_n^{(\alpha)}\,\dd x=\frac{\Gamma(n+\alpha+1)}{n!}\,\delta_{mn},
$$

where $\Gamma$ is the [gamma function](gamma-and-beta-functions.md). They have $L_n^{(0)}=L_n$, and the first three are

$$
L_0^{(\alpha)}=1,\qquad L_1^{(\alpha)}=1+\alpha-x,\qquad L_2^{(\alpha)}=\tfrac12(\alpha+1)(\alpha+2)-(\alpha+2)\,x+\tfrac12x^2 .
$$

For a whole number $\alpha$ they are derivatives of the ordinary ones, $L_n^{(\alpha)}=(-1)^\alpha\,\frac{\dd^\alpha}{\dd x^\alpha}L_{n+\alpha}$. They satisfy the **Laguerre equation**

$$
x\,y''+(\alpha+1-x)\,y'+n\,y=0 .
$$

To see why $n$ must be a whole number, insert $y=\sum a_kx^k$ and collect the terms in $x^k$:

$$
a_{k+1}=\frac{k-n}{(k+1)(k+\alpha+1)}\,a_k .
$$

The series stops only if $n=0,1,2,\dots$ Otherwise the ratio tends to $1/k$, as in the series of $e^x$, and $y$ grows like $e^x$.

## The hydrogen atom

For an electron of mass $m_\text{e}$ bound to a fixed proton, separating the angles leaves an equation for $u(r)=r\,R(r)$, where $R$ is the radial wave function and $\ell=0,1,2,\dots$ the orbital quantum number:

$$
-\frac{\hbar^2}{2m_\text{e}}\,u''+\left[\frac{\hbar^2\,\ell(\ell+1)}{2m_\text{e}r^2}-\frac{e^2}{4\pi\varepsilon_0r}\right]u=E\,u .
$$

**Scale the distance.** For a bound state set $E=-\hbar^2\kappa^2/(2m_\text{e})$ and $\rho=2\kappa r$, a pure number. With the Bohr radius $a_0=4\pi\varepsilon_0\hbar^2/(m_\text{e}e^2)=52.9\unit{pm}$ and $\lambda=1/(\kappa a_0)$,

$$
\frac{\dd^2u}{\dd\rho^2}=\left[\frac14-\frac\lambda\rho+\frac{\ell(\ell+1)}{\rho^2}\right]u .
$$

**Take out the two ends.** For large $\rho$ the decaying solution is $e^{-\rho/2}$; near zero the acceptable one is $\rho^{\ell+1}$. Put $u=\rho^{\ell+1}e^{-\rho/2}\,v(\rho)$. Then

$$
\rho\,v''+(2\ell+2-\rho)\,v'+(\lambda-\ell-1)\,v=0 ,
$$

which is the Laguerre equation with $\alpha=2\ell+1$. A normalizable state needs the series to stop, so $\lambda-\ell-1$ is one of $0,1,2,\dots$ and $\lambda=n$ is a whole number greater than $\ell$. The energy levels follow:

$$
E_n=-\frac{\hbar^2}{2m_\text{e}a_0^2n^2}=-\frac{13.6\unit{eV}}{n^2},\qquad R_{n\ell}=N\,\rho^\ell e^{-\rho/2}\,L_{n-\ell-1}^{(2\ell+1)}(\rho),\quad\rho=\frac{2r}{na_0}.
$$

The normalization uses $\int_0^\infty\rho^{2\ell+2}e^{-\rho}\,\big[L_{n-\ell-1}^{(2\ell+1)}\big]^2\,\dd\rho=\frac{2n\,(n+\ell)!}{(n-\ell-1)!}$, so

$$
N^2=\left(\frac{2}{na_0}\right)^3\frac{(n-\ell-1)!}{2n\,(n+\ell)!}.
$$

$N$ is in $\mathrm{m^{-3/2}}$, so $R^2r^2\,\dd r$ is a pure number, as a probability must be.

![Left: the Laguerre polynomials multiplied by the square root of their weight, for n = 0 to 3; dots mark the zeros, n of them for each curve. Right: probability per unit distance for the electron in the 1s, 2s and 3s states of hydrogen. The densities touch zero at the dots, the nodes given by the associated Laguerre polynomials: none for 1s, one for 2s, two for 3s.](../../../figures/differential-equations/special-functions/laguerre-polynomials-and-hydrogen.svg)

## Worked example: the nodes of the 3s state

For $n=3$ and $\ell=0$ the polynomial is $L_2^{(1)}(\rho)=3-3\rho+\tfrac12\rho^2$, with $\rho=2r/(3a_0)$. Its zeros are $\rho=3\pm\sqrt3$, that is

$$
r=\tfrac32\left(3\pm\sqrt3\right)a_0=1.90\,a_0\ \text{and}\ 7.10\,a_0 ,
$$

or $0.101\unit{nm}$ and $0.376\unit{nm}$. These are spherical shells where the electron is never found, the two dots on the axis of the figure. Integrating $R_{30}^2\,r^2$ numerically between them, the probabilities are $1.4\%$ inside the first node, $10.0\%$ between the two and $88.5\%$ outside. The $3s$ electron is mostly far out, yet it has a small chance of being close to the nucleus. Its mean distance, from the general formula $\langle r\rangle=\tfrac12\left[3n^2-\ell(\ell+1)\right]a_0$, is $13.5\,a_0$, against $1.5\,a_0$ for the $1s$ state. Roughly, atoms grow as $n^2$: one factor $n$ comes from the scale of $\rho$, the other from the polynomial, whose outermost zero moves outwards as its degree increases.

**Checks.** The norm integral with $n=3$, $\ell=0$ should be $2\cdot3\cdot3!/2!=18$, and expanding the polynomial and integrating term by term gives $18$. In general there are $n-\ell-1$ radial nodes, the degree of the polynomial. With $\ell=n-1$ the polynomial is $1$ and there is no node: the closest thing to a circular orbit.

## Common mistakes

- **Mixing conventions.** Some books define $L_n$ without the $1/n!$, and older quantum texts label the hydrogen polynomial $L_{n+\ell}^{2\ell+1}$. Before copying a normalization, evaluate one low case.
- **Forgetting that $\rho$ depends on $n$.** The states $2s$ and $1s$ are orthogonal, but not because of the orthogonality relation above, which needs the same variable and the weight $\rho^{2\ell+1}$. Here the scale of $\rho$ differs between the two states and the weight is $\rho^{2\ell+2}$. Their orthogonality comes from the self-adjoint radial equation.
- **Reading $R^2$ as the probability per unit distance.** That is $r^2R^2$. For the $1s$ state $R^2$ is largest at the nucleus, while $r^2R^2$ peaks at $r=a_0$.
- **Taking the model as exact.** Letting the proton move changes $m_\text{e}$ to the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md), and relativity adds the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md).

## Connections

This page applies the theory of [orthogonal polynomials](orthogonal-polynomials.md). The angular factor of the hydrogen states is a [spherical harmonic](spherical-harmonics.md). Laguerre polynomials in the variable $r^2$ also describe the two-dimensional oscillator and an electron in a uniform magnetic field, where they are the radial counterpart of the [Hermite polynomials](hermite-polynomials.md). In [numerical quadrature](../../numerical-analysis/core-algorithms/numerical-quadrature.md), their zeros are the best points for integrals of the form $\int_0^\infty e^{-x}f(x)\,\dd x$. Both the Laguerre and the Hermite polynomials are special cases of *confluent* functions of the family of [hypergeometric functions](hypergeometric-functions.md).
