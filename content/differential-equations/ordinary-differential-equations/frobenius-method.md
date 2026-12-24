---
id: differential-equations/ordinary-differential-equations/frobenius-method
title: Frobenius method
summary: A series solution about a regular singular point of a linear ODE using indicial exponents.
prerequisites: [differential-equations/ordinary-differential-equations/wronskian]
tags: [ode, series-solutions, singular-points]
aliases: [metodo di Frobenius]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Some linear ODEs of physical interest, such as Bessel's and Legendre's equations, have coefficients that blow up at a point. Near such a point an ordinary power series can fail to give all the solutions, but a generalised series, whose starting power need not be a positive integer or zero, often works. This is the Frobenius method.

## Regular singular points

Consider $y''+p(x)y'+q(x)y=0$. A point $x_0$ is ordinary if $p$ and $q$ are analytic there. It is a regular singular point if $p$ or $q$ is singular but $(x-x_0)p(x)$ and $(x-x_0)^2q(x)$ are analytic. Take $x_0=0$, and write $xp(x)=p_0+p_1x+\dots$ and $x^2q(x)=q_0+q_1x+\dots$.

## The indicial equation

Try the series $y=x^s\sum_{n=0}^\infty a_nx^n$ with $a_0\neq0$. Substituting and collecting the lowest power of $x$ gives the indicial equation

$$
s(s-1)+p_0\,s+q_0=0
$$

with roots $s_1\ge s_2$ (real parts for complex roots). Higher powers give a recurrence that determines $a_n$ in terms of $a_0$.

## The three cases

- $s_1-s_2$ not an integer: two independent solutions $x^{s_1}\sum a_nx^n$ and $x^{s_2}\sum b_nx^n$.
- $s_1=s_2$: the second solution has a logarithm, $y_2=y_1\ln x+x^{s_1}\sum c_nx^n$.
- $s_1-s_2$ a positive integer: the larger root always gives a solution; the smaller may require a logarithmic term, found for instance with reduction of order from the [Wronskian](wronskian.md).

The series converges at least up to the nearest other singular point of the equation.

**Example.** Solve $2xy''+y'+y=0$. In standard form $p=1/(2x)$, $q=1/(2x)$, so $p_0=\tfrac12$ and $q_0=0$ (since $x^2q=x/2\to0$). The indicial equation is $s(s-1)+\tfrac12s=0$, i.e. $s(s-\tfrac12)=0$, with roots $s=\tfrac12$ and $s=0$, which differ by a non-integer. Inserting $y=\sum a_nx^{n+s}$ in the original equation:

$$
\sum a_n\big[2(n+s)(n+s-1)+(n+s)\big]x^{n+s-1}+\sum a_nx^{n+s}=0
$$

gives the recurrence $a_{n+1}=-\dfrac{a_n}{(n+1+s)(2n+2s+1)}$. For $s=0$: $a_1=-a_0$, $a_2=-a_1/(2\cdot3)=a_0/6$, so $y_1=1-x+\tfrac{x^2}6-\dots$. For $s=\tfrac12$: $a_1=-a_0/(\tfrac32\cdot2)=-a_0/3$, so $y_2=\sqrt x\,(1-\tfrac x3+\dots)$. In closed form $y_1=\cos\sqrt{2x}$ and $y_2=\sin\sqrt{2x}$ up to normalisation.

**Limiting case.** If the singularity disappears ($p$ and $q$ analytic at $0$), then $p_0=q_0=0$ and the indicial roots are $s=0$ and $s=1$, matching the ordinary power-series solutions starting at $a_0$ and $a_1x$.

**Dimensional check.** The exponent $s$ is a pure number; the series variable $x$ must be made dimensionless by dividing by a length scale before expanding.
