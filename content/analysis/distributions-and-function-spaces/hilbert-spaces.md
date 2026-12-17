---
id: analysis/distributions-and-function-spaces/hilbert-spaces
title: Hilbert spaces
summary: Complete inner product spaces, infinite-dimensional generalizations of Euclidean space.
prerequisites: [analysis/distributions-and-function-spaces/l2-spaces]
tags: [hilbert-space, completeness, quantum-mechanics]
aliases: [spazi di Hilbert, spazio di Hilbert]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Hilbert space is a vector space with an inner product that is complete, meaning that sequences which "ought to converge" do so inside the space. It keeps the geometry of Euclidean space (lengths, angles, orthogonality, projections) while allowing infinitely many dimensions. The states of a quantum system form a Hilbert space, and [$L^2$ spaces](l2-spaces.md) are the main examples.

## Definition

A Hilbert space $\mathcal H$ is a complex (or real) vector space with an inner product $\langle u,v\rangle$, linear in the second argument, conjugate symmetric, and positive definite, such that the induced norm $\|u\|=\sqrt{\langle u,u\rangle}$ makes $\mathcal H$ complete: every Cauchy sequence $u_n$ (with $\|u_n-u_m\|\to0$) has a limit $u\in\mathcal H$. The standard examples are $\mathbb C^N$, the sequence space $\ell^2$ of $(c_n)$ with $\sum|c_n|^2<\infty$, and $L^2(\Omega)$. The polynomials on $[0,1]$ with the $L^2$ inner product are not complete, because limits of polynomials can be non-polynomial functions; completing that space gives $L^2$.

## Orthonormal bases and projections

A set $\{e_n\}$ with $\langle e_m,e_n\rangle=\delta_{mn}$ is an orthonormal basis if its closed span is all of $\mathcal H$. Then every $u$ expands as

$$
u=\sum_n\langle e_n,u\rangle\,e_n,\qquad \|u\|^2=\sum_n|\langle e_n,u\rangle|^2 ,
$$

the second identity being Parseval's. A Hilbert space with a countable basis is called separable, and all separable infinite-dimensional Hilbert spaces are isomorphic to $\ell^2$; the Fourier coefficients map $L^2$ onto $\ell^2$. For a closed subspace $\mathcal M$ the projection theorem says each $u$ splits uniquely as $u=u_\parallel+u_\perp$ with $u_\parallel\in\mathcal M$ and $u_\perp\perp\mathcal M$, and $u_\parallel$ is the closest point of $\mathcal M$ to $u$. The Riesz representation theorem states that every continuous linear functional has the form $v\mapsto\langle w,v\rangle$ for a unique $w$, which underlies Dirac's bra–ket notation.

## Worked example: best approximation

In $L^2(-\pi,\pi)$ let $f(x)=x$ and let $\mathcal M$ be spanned by the orthogonal functions $\sin x$ and $\sin2x$, each of squared norm $\pi$. The projection coefficients are $b_n=\frac{1}{\pi}\langle\sin nx,f\rangle$, equal to $2$ and $-1$ for $n=1,2$. The projection is $2\sin x-\sin2x$ and the squared error is

$$
\|f-f_\parallel\|^2=\|f\|^2-\pi(b_1^2+b_2^2)=\frac{2\pi^3}{3}-5\pi\approx20.67-15.71=4.96 .
$$

No other combination of $\sin x$ and $\sin2x$ comes closer in the $L^2$ sense. In the limit of including all sines, the error tends to $0$.

## Use in physics

States of a quantum system are rays in a Hilbert space, observables are self-adjoint operators on it ([bounded or unbounded](bounded-and-unbounded-operators.md)), and the probability of an outcome is the squared length of a projection, $|\langle e_n,\psi\rangle|^2$. Normalizable states form $\mathcal H$; objects like position eigenstates lie outside it, which motivates [rigged Hilbert spaces](rigged-hilbert-spaces.md). Spectral methods for linear PDEs expand solutions in eigenfunctions of a Sturm–Liouville operator, an orthonormal basis of a suitable Hilbert space.
