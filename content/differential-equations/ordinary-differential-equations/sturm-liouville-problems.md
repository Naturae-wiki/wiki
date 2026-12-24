---
id: differential-equations/ordinary-differential-equations/sturm-liouville-problems
title: Sturm-Liouville problems
summary: Eigenvalue boundary problems for self-adjoint second-order operators with orthogonal eigenfunctions.
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes, algebra/linear-algebra/inner-product]
tags: [ode, eigenvalue-problems, orthogonality]
aliases: [problemi di Sturm-Liouville]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Sturm-Liouville problem is a second-order linear differential equation with a free parameter $\lambda$ and boundary conditions, which has non-trivial solutions only for special values of $\lambda$. The vibrating string, the quantum particle in a box and the hydrogen atom all reduce to problems of this kind, and their eigenfunctions form orthogonal families. The equations are those of [second-order linear ODEs](second-order-linear-odes.md) with boundary data.

## The standard form

On an interval $a\le x\le b$ the equation is

$$
-\frac{\dd}{\dd x}\!\left(p(x)\frac{\dd y}{\dd x}\right)+q(x)\,y=\lambda\,w(x)\,y
$$

with $p>0$ and $w>0$ on the interval, together with boundary conditions such as $y(a)=y(b)=0$ (Dirichlet), $y'(a)=y'(b)=0$ (Neumann), or periodic conditions. The function $w$ is the weight. Any equation $y''+Py'+Qy=-\lambda R\,y$ with $R>0$ can be put in this form by the factor $p=\exp\int P\,\dd x$.

## Self-adjointness and orthogonality

Define the operator $L y=-(py')'+qy$. For two functions $u,v$ satisfying the boundary conditions, integrating by parts twice gives

$$
\int_a^b(u\,Lv-v\,Lu)\,\dd x=-\Big[p\,(uv'-vu')\Big]_a^b=0
$$

because Dirichlet, Neumann and periodic conditions (the last with $p(a)=p(b)$) all make the bracket vanish. Hence $L$ is self-adjoint. Consequently:

- the eigenvalues $\lambda_n$ are real;
- eigenfunctions with different eigenvalues are orthogonal with respect to the weight: $\int_a^by_m\,y_n\,w\,\dd x=0$ for $m\neq n$, using the weighted [inner product](../../algebra/linear-algebra/inner-product.md);
- the eigenvalues form a sequence tending to $+\infty$; for conditions imposed separately at each end (Dirichlet, Neumann) they are all distinct, $\lambda_1<\lambda_2<\dots$, and the eigenfunction $y_n$ has $n-1$ zeros inside the interval, while periodic conditions allow two independent eigenfunctions with the same eigenvalue;
- the eigenfunctions are complete: any reasonable function $f$ can be expanded as $f=\sum c_ny_n$ with $c_n=\int f\,y_n\,w\,\dd x\big/\int y_n^2\,w\,\dd x$.

## Example: the string

Take $-y''=\lambda y$ on $[0,L]$ with $y(0)=y(L)=0$, so $p=w=1$ and $q=0$. For $\lambda=k^2>0$ the solution is $y=A\sin kx+B\cos kx$; $y(0)=0$ forces $B=0$ and $y(L)=0$ requires $\sin kL=0$, so

$$
k_n=\frac{n\pi}{L},\qquad \lambda_n=\frac{n^2\pi^2}{L^2},\qquad y_n=\sin\frac{n\pi x}{L},\quad n=1,2,3,\dots
$$

For $L=2\unit{m}$: $\lambda_1=\pi^2/4\approx2.47\unit{m^{-2}}$ and $\lambda_2=\pi^2\approx9.87\unit{m^{-2}}$. Orthogonality check: $\int_0^2\sin\frac{\pi x}2\sin\pi x\,\dd x=\tfrac12\int_0^2\big[\cos\tfrac{\pi x}2-\cos\tfrac{3\pi x}2\big]\dd x=\tfrac12\big[\tfrac2\pi\sin\tfrac{\pi x}2-\tfrac{2}{3\pi}\sin\tfrac{3\pi x}2\big]_0^2=0$.

**Dimensional check.** $\lambda$ has dimensions $[L]^{-2}$, as a second derivative divided by the function.

**Limiting case.** Choosing $y(0)=0$, $y'(L)=0$ instead (fixed and free end) gives $k_n=(n-\tfrac12)\pi/L$, so $\lambda_1=\pi^2/(4L^2)$, lower than the Dirichlet case at $\pi^2/L^2$. For this problem there is no zero mode, since $\lambda=0$ gives $y=Ax$, which cannot satisfy $y(0)=0$ and $y'(L)=0$ unless $A=0$.
