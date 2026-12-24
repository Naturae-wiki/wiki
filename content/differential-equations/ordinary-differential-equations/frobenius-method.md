---
id: differential-equations/ordinary-differential-equations/frobenius-method
title: Frobenius method
summary: A series solution about a regular singular point of a linear ODE using indicial exponents.
prerequisites: [differential-equations/ordinary-differential-equations/wronskian]
tags: [ode, series-solutions, singular-points]
aliases: [metodo di Frobenius, soluzioni per serie di Frobenius]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Frobenius method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Frobenius_method"
    license: "CC-BY-SA-4.0"
    note: "Series ansatz, indicial polynomial, the cases of the second solution, Frobenius's 1873 paper and Fuchs's earlier work."
---

Many linear ODEs of physics have coefficients that blow up at a point, usually the origin of a coordinate system: Bessel's equation at the axis of a cylinder, Legendre's equation at the poles of a sphere, the radial Schrödinger equation at the nucleus. At such a point ordinary Taylor series usually cannot represent every solution, because some solutions behave like a negative or fractional power or a logarithm there. The Frobenius method keeps the convenience of power series but lets the series start with a power $x^s$ whose exponent is chosen by the equation itself. The picture to keep in mind: near a mild singular point every solution looks, to leading order, like a power $x^s$, and the method first finds which powers are allowed and then corrects them term by term. Ferdinand Georg Frobenius proved the convergence of these series in an 1873 paper, building on work by Lazarus Fuchs.

## Regular singular points

Write the equation in standard form, $y''+p(x)y'+q(x)y=0$. A point $x_0$ is **ordinary** if $p$ and $q$ are analytic there; then two ordinary power series solve the equation. It is a **regular singular point** if $p$ or $q$ is singular but $(x-x_0)p(x)$ and $(x-x_0)^2q(x)$ are analytic: $p$ blows up at most like $1/(x-x_0)$ and $q$ at most like $1/(x-x_0)^2$. Any worse singularity is **irregular**. Take $x_0=0$ from now on (shift $x$ otherwise) and write

$$
xp(x)=p_0+p_1x+p_2x^2+\dots,\qquad x^2q(x)=q_0+q_1x+q_2x^2+\dots
$$

For Bessel's equation $x^2y''+xy'+(x^2-\nu^2)y=0$ one has $xp=1$ and $x^2q=x^2-\nu^2$, so $p_0=1$, $q_0=-\nu^2$: the origin is a regular singular point.

## The indicial equation and the recurrence

Multiply the equation by $x^2$, so that it reads $x^2y''+(xp)\,xy'+(x^2q)\,y=0$, and try

$$
y=x^s\sum_{n=0}^\infty a_nx^n,\qquad a_0\neq0 .
$$

Each term $a_kx^{k+s}$ gives $x^2y''\to a_k(k+s)(k+s-1)x^{k+s}$ and $xy'\to a_k(k+s)x^{k+s}$. Multiplying by the series of $xp$ and $x^2q$ and collecting the coefficient of $x^{n+s}$ gives, for every $n\ge0$,

$$
F(n+s)\,a_n=-\sum_{k=0}^{n-1}\big[(k+s)\,p_{n-k}+q_{n-k}\big]\,a_k,\qquad F(s)=s(s-1)+p_0\,s+q_0 .
$$

For $n=0$ the right-hand side is empty, and since $a_0\neq0$ we need the **indicial equation**

$$
s(s-1)+p_0\,s+q_0=0 ,
$$

whose roots $s_1,s_2$ are the allowed leading exponents (order them so that $\operatorname{Re}s_1\ge\operatorname{Re}s_2$). For $n\ge1$ the formula is a recurrence that gives each $a_n$ from the earlier ones, provided $F(n+s)\neq0$. For Bessel's equation $F(s)=s^2-\nu^2$, so $s=\pm\nu$.

## The three cases

The recurrence fails only if $F(n+s)=0$ for some $n\ge1$, which happens when the two roots differ by a positive integer. This sorts the possibilities.

- **$s_1-s_2$ not an integer:** both roots give a series, and $x^{s_1}\sum a_nx^n$, $x^{s_2}\sum b_nx^n$ are two independent solutions.
- **$s_1=s_2$:** only one series exists; the second solution always contains a logarithm, $y_2=y_1\ln x+x^{s_1}\sum_{n\ge1} c_nx^n$.
- **$s_1-s_2=N$, a positive integer:** the larger root always gives a series, because $F(n+s_1)\neq0$ for $n\ge1$. For the smaller root, the recurrence at $n=N$ reads $0\cdot a_N=(\text{something})$. If the right side is non-zero, the second solution needs a term $C\,y_1\ln x$; if it happens to vanish, $a_N$ is free and no logarithm appears.

In the last two cases the second solution can always be found by reduction of order from the [Wronskian](wronskian.md), $y_2=y_1\int W/y_1^2\,\dd x$; the logarithm comes from integrating a $1/x$ term. Fuchs's theorem guarantees that each series converges at least in a disc reaching the nearest other singular point of the equation in the complex plane.

## Worked example: roots differing by one half

Solve $2xy''+y'+y=0$. In standard form $p=1/(2x)$, $q=1/(2x)$, so $p_0=\tfrac12$ and $q_0=0$ (since $x^2q=x/2\to0$). The indicial equation is $s(s-1)+\tfrac12s=0$, i.e. $s(s-\tfrac12)=0$, with roots $s=\tfrac12$ and $s=0$, which differ by a non-integer. Inserting $y=\sum a_nx^{n+s}$ in the original equation:

$$
\sum a_n\big[2(n+s)(n+s-1)+(n+s)\big]x^{n+s-1}+\sum a_nx^{n+s}=0
$$

gives the recurrence $a_{n+1}=-\dfrac{a_n}{(n+1+s)(2n+2s+1)}$. For $s=0$: $a_1=-a_0$, $a_2=-a_1/(2\cdot3)=a_0/6$, so $y_1=1-x+\tfrac{x^2}6-\dots$. For $s=\tfrac12$: $a_1=-a_0/(\tfrac32\cdot2)=-a_0/3$, $a_2=-a_1/(\tfrac52\cdot4)=a_0/30$, so $y_2=\sqrt x\,(1-\tfrac x3+\tfrac{x^2}{30}-\dots)$. In closed form $y_1=\cos\sqrt{2x}$ and $y_2=\sin\sqrt{2x}/\sqrt2$, which one can check by substitution. The two behave very differently at the origin: $y_1$ has a finite slope, while $y_2\approx\sqrt x$ has an infinite one, which no Taylor series could reproduce.

The figure compares $y_1$ with its partial sums. The sum with 3 terms stays within $0.05$ of the exact curve only up to $x\approx1.7$, with 6 terms up to $x\approx8.6$, with 9 terms up to $x\approx20.7$. Since the equation has no other singular point, the series converges for every $x$, but more terms are needed the further out one goes.

![Exact solution cos of the square root of 2x and its Frobenius partial sums with 3, 6 and 9 terms; each follows the exact curve further before breaking away](../../../figures/differential-equations/ordinary-differential-equations/frobenius-partial-sums.svg)

## Worked example: a double root and its logarithm

Solve $xy''+y'+y=0$. Here $p=q=1/x$, so $p_0=1$, $q_0=0$ and $F(s)=s^2$: a double root $s=0$. The recurrence is $(n+1)^2a_{n+1}=-a_n$, so $a_n=(-1)^n/(n!)^2$ with $a_0=1$:

$$
y_1=\sum_{n=0}^\infty\frac{(-x)^n}{(n!)^2}=1-x+\frac{x^2}{4}-\frac{x^3}{36}+\dots=J_0(2\sqrt x).
$$

At $x=1$ the partial sums are $1,\ 0,\ 0.25,\ 0.2222,\ 0.22396,\ 0.223889,\ 0.2238908$, converging to $J_0(2)=0.2238908$. For the second solution put $y_2=y_1\ln x+v$. The logarithmic terms cancel because $y_1$ solves the equation, and what remains is $xv''+v'+v=-2y_1'$. With $v=\sum_{n\ge1}c_nx^n$ this gives $(n+1)^2c_{n+1}+c_n=-2(n+1)a_{n+1}$, hence $c_1=2$, $c_2=-\tfrac34$, $c_3=\tfrac{11}{108}$. So $y_2=y_1\ln x+2x-\tfrac34x^2+\dots$, which diverges logarithmically at the origin, like the Neumann function $Y_0$ of *[Bessel functions](../special-functions/bessel-functions.md)*.

## Checks

**Limiting case.** If $p_0=q_0=0$ and the higher coefficients make $p,q$ analytic, the origin is an ordinary point. The indicial roots are $s=0$ and $s=1$, differing by an integer with no logarithm, matching the two ordinary power series that start with $a_0$ and $a_1x$.

**Dimensional check.** The exponent $s$ is a pure number, so $x$ must be dimensionless before expanding. In Bessel's equation this is why the variable is $x=k\rho$ rather than the radius $\rho$ itself.

## Common mistakes

- **Using the coefficients of the unnormalised equation.** $p_0$ and $q_0$ are the limits of $xp$ and $x^2q$ after dividing by the coefficient of $y''$. For $2xy''+y'+y=0$ it is $p_0=\tfrac12$, not $1$.
- **Expecting a logarithm whenever the roots differ by an integer.** For Bessel's equation of order $\tfrac12$ the roots $\pm\tfrac12$ differ by $1$, yet both solutions, $\cos x/\sqrt x$ and $\sin x/\sqrt x$, are pure Frobenius series. For order $1$, with roots $\pm1$ differing by $2$, the logarithm does appear.
- **Applying the method at an irregular singular point.** For $x^2y''+y'=0$ the coefficient $p=1/x^2$ makes $xp=1/x$ singular. The solutions $y=A+B\int e^{1/x}\,\dd x$ have an essential singularity at $0$ that no series in $x^s$ can capture.
- **Trusting a truncated series far out.** Convergence can be slow, as the figure shows; a truncated series is good near the expansion point and should be checked against the next term.

## Connections

The method builds on the theory of [second-order linear ODEs](second-order-linear-odes.md) and uses the [Wronskian](wronskian.md) for the second solution. It produces the *[Bessel functions](../special-functions/bessel-functions.md)*, the *[Legendre polynomials](../special-functions/legendre-polynomials.md)* (around the regular singular points $x=\pm1$ of Legendre's equation), the *[hypergeometric functions](../special-functions/hypergeometric-functions.md)*, and the *[Laguerre polynomials](../special-functions/laguerre-polynomials.md)* of the hydrogen atom. The indicial exponents fix which solutions are regular at a boundary, the condition that turns these equations into *[Sturm-Liouville problems](sturm-liouville-problems.md)*.
