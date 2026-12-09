---
id: differential-equations/special-functions/orthogonal-polynomials
title: Orthogonal polynomials
summary: Families of polynomials orthogonal under a weight function, with recurrence relations and Rodrigues formulas.
prerequisites: [differential-equations/ordinary-differential-equations/sturm-liouville-problems]
tags: [orthogonal-polynomials, weight-function, recurrence]
aliases: [polinomi ortogonali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

An orthogonal polynomial family $\{p_n(x)\}$, with $p_n$ of degree exactly $n$, is orthogonal with respect to a weight $w(x)\ge0$ on an interval $[a,b]$. Several classical families (Legendre, Hermite, Laguerre, Chebyshev) are eigenfunctions of Sturm–Liouville problems and appear throughout quantum mechanics and electromagnetism.

## Definition and construction

Define the inner product $\langle p,q\rangle=\int_a^bw(x)\,p(x)q(x)\,\dd x$. A family is orthogonal if

$$
\int_a^bw(x)\,p_m(x)\,p_n(x)\,\dd x=h_n\,\delta_{mn},\qquad h_n>0 .
$$

Given $w$ and the interval, the family is unique up to normalization: apply the Gram–Schmidt procedure to $1,x,x^2,\dots$. Since $p_n$ is orthogonal to every polynomial of lower degree, the family is a basis of the [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md) $L^2([a,b],w\,\dd x)$ when the interval is bounded (and for the classical unbounded cases as well), so functions expand as $f=\sum c_np_n$ with $c_n=\langle p_n,f\rangle/h_n$.

## Classical families

| Family | Interval | Weight $w(x)$ |
|---|---|---|
| Legendre $P_n$ | $[-1,1]$ | $1$ |
| Chebyshev (first kind) $T_n$ | $[-1,1]$ | $(1-x^2)^{-1/2}$ |
| Hermite $H_n$ | $(-\infty,\infty)$ | $e^{-x^2}$ |
| Laguerre $L_n$ | $[0,\infty)$ | $e^{-x}$ |

All have a Rodrigues formula $p_n(x)=\frac{1}{K_nw(x)}\frac{\dd^n}{\dd x^n}\left[w(x)\,s(x)^n\right]$ with $s$ a polynomial of degree at most $2$ ($s=1-x^2$, $1$, $x$ respectively for Legendre, Hermite, Laguerre) and satisfy a second-order ODE of Sturm–Liouville form.

## Structural properties

Every orthogonal family obeys a three-term recurrence $x\,p_n=\alpha_np_{n+1}+\beta_np_n+\gamma_np_{n-1}$. The zeros of $p_n$ are real, simple, lie inside $(a,b)$, and those of $p_{n}$ interlace those of $p_{n+1}$. They also yield Gauss quadrature: the $N$ zeros $x_i$ of $p_N$ with suitable weights $\lambda_i$ give $\int_a^bw\,f\,\dd x=\sum_i\lambda_if(x_i)$, exact for all polynomials of degree up to $2N-1$.

## Worked example

Weight $w=1$ on $[-1,1]$. Orthogonalize $1,x,x^2$: $p_0=1$, $p_1=x$ (odd, hence orthogonal to $1$). For degree two set $p_2=x^2+c$; orthogonality to $1$ requires $\int_{-1}^1(x^2+c)\dd x=\tfrac23+2c=0$, so $c=-\tfrac13$, and $p_2=x^2-\tfrac13$, proportional to the Legendre $P_2=\tfrac12(3x^2-1)$. The norm is $\int(x^2-\tfrac13)^2\dd x=\tfrac25-\tfrac49+\tfrac29=\tfrac{8}{45}$. Its zeros $\pm1/\sqrt3\approx\pm0.5774$ give the two-point Gauss rule $\int_{-1}^1f\,\dd x\approx f(-1/\sqrt3)+f(1/\sqrt3)$, with weights $1$. Check with $f=x^2$: $\tfrac13+\tfrac13=\tfrac23=\int_{-1}^1x^2\dd x$; the rule is exact also for $x^3$ ($0=0$), but not for $x^4$ ($\tfrac29$ against $\tfrac25$).

## Use in physics

Orthogonal polynomials supply eigenfunctions of angular momentum ([Legendre](legendre-polynomials.md)), the harmonic oscillator ([Hermite](hermite-polynomials.md)) and the hydrogen atom ([Laguerre](laguerre-polynomials.md)). In the limit of the weight $w=1$ on a periodic interval, the role of the polynomials is played by the Fourier exponentials.
