---
id: analysis/integral-equations/volterra-equations
title: "Volterra equations"
summary: "Integral equations with a variable upper limit, equivalent to initial value problems."
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes]
tags: [integral-equations, volterra, initial-value-problems]
aliases: [equazioni di Volterra]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Volterra equation is an integral equation in which the upper limit of integration is the variable itself. It describes systems where the present depends on the past only, and it is the integral form of an initial value problem.

## Definition

With a given kernel $K(x,t)$ and function $f(x)$, the Volterra equation of the second kind is

$$
\varphi(x)=f(x)+\lambda\int_0^x K(x,t)\,\varphi(t)\,\dd t ,\qquad x\ge0,
$$

and of the first kind $f(x)=\int_0^xK(x,t)\varphi(t)\,\dd t$. It is the special case of a [Fredholm equation](fredholm-equations.md) with $K(x,t)=0$ for $t>x$. This triangular structure has an important consequence: for the second kind a unique solution exists for every $\lambda$ and every continuous $f$ (with continuous kernel), so there are no eigenvalues. The Neumann series always converges, because the $n$-th iterate contains an $n$-dimensional simplex volume factor of order $x^n/n!$.

## Equivalence with initial value problems

Integrating a differential equation with initial conditions converts it into a Volterra equation. For $y''=g(x)$ with $y(0)=y_0$ and $y'(0)=v_0$, integrating twice gives

$$
y(x)=y_0+v_0x+\int_0^x(x-t)\,g(t)\,\dd t ,
$$

where $\int_0^x\int_0^s g(t)\,\dd t\,\dd s=\int_0^x(x-t)g(t)\,\dd t$ was used by swapping the order of integration. If $g$ depends on $y$, say $g=-q(x)\,y$, then the same formula is a Volterra equation of the second kind for $y$, with kernel $K(x,t)=-(x-t)q(t)$. Conversely, differentiating a Volterra equation of the second kind with a smooth kernel recovers a differential equation (Leibniz rule: $\frac{\dd}{\dd x}\int_0^xF(x,t)\,\dd t=F(x,x)+\int_0^x\partial_xF\,\dd t$).

## Worked example

Solve $\varphi(x)=1+\int_0^x\varphi(t)\,\dd t$. Differentiating, $\varphi'=\varphi$ with $\varphi(0)=1$, so $\varphi=e^x$. The iteration gives the same result: $\varphi_0=1$, $\varphi_1=1+x$, $\varphi_2=1+x+x^2/2$, and so on, the partial sums of the exponential series. At $x=1$, $\varphi_2=2.5$ while $e=2.718$; with five iterates $\varphi_5(1)=1+1+\tfrac12+\tfrac16+\tfrac1{24}+\tfrac1{120}=2.7167$. Check by substituting back: $1+\int_0^xe^t\,\dd t=1+e^x-1=e^x$.

## Convolution and physics

When $K(x,t)=k(x-t)$ the equation is a convolution, and the Laplace transform (which turns convolutions into products) solves it: with $\tilde\varphi$, $\tilde f$, $\tilde k$ the transforms, $\tilde\varphi=\tilde f/(1-\lambda\tilde k)$. In the example above, $\tilde k=1/s$ and $\tilde f=1/s$, so $\tilde\varphi=1/(s-1)$, giving $e^x$ again. Volterra equations describe systems with memory: the response of a viscoelastic material to a strain history, the Duhamel principle, and generalised master equations in statistical mechanics where a kernel weights the past states. First-kind equations such as the Abel equation $f(x)=\int_0^x\varphi(t)(x-t)^{-1/2}\,\dd t$ appear in the tautochrone problem and in the inversion of radial profiles in plasmas and astrophysics.
