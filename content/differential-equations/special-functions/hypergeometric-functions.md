---
id: differential-equations/special-functions/hypergeometric-functions
title: Hypergeometric functions
summary: A family of series solving a second-order ODE with three regular singular points, containing many special functions.
prerequisites: [differential-equations/ordinary-differential-equations/frobenius-method, differential-equations/special-functions/gamma-and-beta-functions]
tags: [hypergeometric, series, ode]
aliases: [funzioni ipergeometriche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Gauss hypergeometric function ${}_2F_1$ is a power series with three parameters that solves the most general second-order linear ODE with three regular singular points. A large part of the classical special functions (Legendre, Chebyshev, Jacobi, elementary functions such as the logarithm) are special cases or limits of it.

## Series and equation

Define the Pochhammer symbol $(q)_n=q(q+1)\cdots(q+n-1)=\Gamma(q+n)/\Gamma(q)$ with $(q)_0=1$. For parameters $a,b,c$ with $c$ not a non-positive integer,

$$
{}_2F_1(a,b;c;z)=\sum_{n=0}^\infty\frac{(a)_n(b)_n}{(c)_n}\frac{z^n}{n!},\qquad |z|<1 .
$$

It satisfies the hypergeometric equation

$$
z(1-z)\,y''+\left[c-(a+b+1)z\right]y'-ab\,y=0 ,
$$

whose singular points $z=0,1,\infty$ are regular. The [Frobenius method](../ordinary-differential-equations/frobenius-method.md) at $z=0$ gives the exponents $0$ and $1-c$, producing this series and a second solution $z^{1-c}\,{}_2F_1(a-c+1,b-c+1;2-c;z)$. The series terminates in a polynomial if $a$ or $b$ is a non-positive integer.

## Special cases and Gauss's theorem

Direct comparison of series gives ${}_2F_1(a,b;b;z)=(1-z)^{-a}$ and ${}_2F_1(1,1;2;z)=-\ln(1-z)/z$. The Legendre polynomials are $P_n(x)={}_2F_1\!\left(-n,n+1;1;\frac{1-x}{2}\right)$, and the related [orthogonal polynomials](orthogonal-polynomials.md) (Chebyshev, Gegenbauer, Jacobi) arise likewise. When $\mathrm{Re}(c-a-b)>0$ the series converges at $z=1$ and Gauss's theorem gives its value in terms of [gamma functions](gamma-and-beta-functions.md):

$$
{}_2F_1(a,b;c;1)=\frac{\Gamma(c)\,\Gamma(c-a-b)}{\Gamma(c-a)\,\Gamma(c-b)} .
$$

Confluent limits ($b\to\infty$ with $z\to z/b$) give ${}_1F_1$ (Kummer functions), which contain the Hermite and [Laguerre](laguerre-polynomials.md) polynomials and [Bessel functions](bessel-functions.md).

## Worked examples

**Logarithm.** With $a=b=1$, $c=2$: $\frac{(1)_n(1)_n}{(2)_nn!}=\frac{n!\,n!}{(n+1)!\,n!}=\frac1{n+1}$, so ${}_2F_1(1,1;2;z)=\sum z^n/(n+1)$. At $z=\tfrac12$ this is $1+0.25+0.0833+0.03125+0.0125+0.0052+\dots\to2\ln2\approx1.3863$, which equals $-\ln(1/2)/(1/2)$.

**Gauss's theorem.** For $a=b=1$, $c=3$ the coefficients are $\frac{n!\,n!}{(n+2)!/2\cdot n!}=\frac{2}{(n+1)(n+2)}$, so
$$
{}_2F_1(1,1;3;1)=2\sum_{n\ge0}\left(\frac1{n+1}-\frac1{n+2}\right)=2 ,
$$
the sum telescoping. Gauss's formula gives $\Gamma(3)\Gamma(1)/[\Gamma(2)\Gamma(2)]=2$. The same series gives $P_2(0)$: ${}_2F_1(-2,3;1;\tfrac12)=1-3+\tfrac{(-2)(-1)(3)(4)}{(1)(2)\,2!}\cdot\tfrac14=1-3+1.5=-\tfrac12$, which is indeed $P_2(0)=-\tfrac12$.

## Use in physics

Hypergeometric functions solve the Schrödinger equation for the Pöschl–Teller and Eckart potentials and the radial Coulomb problem (confluent form), the angular parts of wave equations in curved space such as the Schwarzschild perturbations, and scattering amplitudes in conformal field theory. As $c\to\infty$ the series reduces to the exponential-like series $\sum(ab/c)^nz^n/n!$ (the limit $\sum x^n/n!=e^x$ with $x=abz/c$).
