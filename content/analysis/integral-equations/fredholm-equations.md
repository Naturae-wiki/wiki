---
id: analysis/integral-equations/fredholm-equations
title: "Fredholm equations"
summary: "Integral equations with fixed limits of integration, of the first and second kind."
prerequisites: [analysis/distributions-and-function-spaces/hilbert-spaces]
tags: [integral-equations, fredholm, kernels]
aliases: [equazioni di Fredholm]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Fredholm equation is an equation for an unknown function $\varphi$ that appears inside an integral with fixed limits. It is the continuous analogue of a system of linear equations, and its theory follows that of matrices closely.

## The two kinds

Let $K(x,t)$ be a given function, the kernel, and $f(x)$ a given function, with $a\le x,t\le b$. The Fredholm equation of the first kind is

$$
f(x)=\int_a^b K(x,t)\,\varphi(t)\,\dd t ,
$$

and of the second kind

$$
\varphi(x)=f(x)+\lambda\int_a^b K(x,t)\,\varphi(t)\,\dd t ,
$$

where $\lambda$ is a constant parameter. If $f=0$ the equation is homogeneous, and it becomes an eigenvalue problem for the integral operator $(\mathcal K\varphi)(x)=\int K(x,t)\varphi(t)\,\dd t$, acting on the [Hilbert space](../distributions-and-function-spaces/hilbert-spaces.md) $L^2[a,b]$. Equations of the first kind are often ill-posed: a small change in $f$ can change $\varphi$ a lot, because integration smooths. Equations of the second kind are well behaved in general.

## Solution by iteration

For the second kind, write $\varphi=f+\lambda\mathcal K\varphi$ and iterate starting from $\varphi_0=f$. The result is the Neumann series

$$
\varphi=f+\lambda\mathcal Kf+\lambda^2\mathcal K^2f+\cdots,
$$

which converges when $|\lambda|\,\|\mathcal K\|<1$, with $\|\mathcal K\|$ the operator norm (it is bounded by $\big(\iint|K|^2\,\dd x\,\dd t\big)^{1/2}$). Beyond that radius the solution is found by other means, and it exists for all $\lambda$ other than the eigenvalues. The Fredholm alternative states: either the homogeneous equation has only the solution $\varphi=0$, and then the inhomogeneous equation has a unique solution for every $f$; or the homogeneous equation has non-trivial solutions, and then the inhomogeneous equation has solutions only if $f$ is orthogonal to the solutions of the adjoint homogeneous equation.

## Worked example

Take $K(x,t)=1$ on $[0,1]$ and $f(x)=x$, so $\varphi(x)=x+\lambda\int_0^1\varphi(t)\,\dd t$. The integral is a constant, $c=\int_0^1\varphi\,\dd t$, so $\varphi=x+\lambda c$ and integrating gives $c=\tfrac12+\lambda c$, hence $c=1/\big(2(1-\lambda)\big)$. For $\lambda=\tfrac12$: $c=1$ and $\varphi(x)=x+\tfrac12$. Check: $\int_0^1(t+\tfrac12)\,\dd t=1$, and $x+\tfrac12\cdot1=x+\tfrac12$. The Neumann series agrees: $\mathcal K^nf=\tfrac12$ for $n\ge1$ and $\varphi=x+\tfrac12\sum_{n\ge1}\lambda^n=x+\tfrac12\,\lambda/(1-\lambda)$, which equals $x+\tfrac12$ at $\lambda=\tfrac12$. The solution is singular at $\lambda=1$, the eigenvalue of this kernel (the constant function solves $\varphi=\lambda\mathcal K\varphi$ only if $\lambda=1$), in agreement with $c\to\infty$.

## Use in physics

Fredholm equations arise when a differential equation with boundary conditions is rewritten using a [Green's function](../../differential-equations/greens-functions/greens-functions-for-boundary-value-problems.md), when the kernel is the Green's function itself. The Lippmann-Schwinger equation of scattering theory is of the second kind, with the free Green's function as the kernel and the interaction as the coupling. The Fredholm equation also describes radiative transfer, the response of linear systems and, in the first kind, the inversion problems of tomography and deconvolution.
