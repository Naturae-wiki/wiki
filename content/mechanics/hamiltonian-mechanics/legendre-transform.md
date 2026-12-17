---
id: mechanics/hamiltonian-mechanics/legendre-transform
title: Legendre transform
summary: A transformation that swaps a function's variable for its slope, taking the Lagrangian to the Hamiltonian.
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [legendre-transform, hamiltonian, convexity]
aliases: [trasformata di Legendre]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Legendre transform replaces the independent variable of a function by the derivative of that function, without losing information. In mechanics it trades the generalized velocities $\dot q_i$ of the [Lagrangian](../lagrangian-mechanics/principle-of-least-action.md) for the generalized momenta $p_i$, and produces the Hamiltonian.

## One variable

Let $f(x)$ be strictly convex, $f''(x)>0$. Its slope $p=f'(x)$ is then a monotonic function of $x$, so it can be inverted to give $x(p)$. The **Legendre transform** is

$$
g(p)=p\,x(p)-f\big(x(p)\big).
$$

Differentiating, $g'(p)=x+p\,x'-f'(x)\,x'=x$. So $g$ has $x$ as its slope and the transform of $g$ gives back $f$: the transform is its own inverse. Geometrically, $g(p)$ is minus the intercept of the tangent to $f$ with slope $p$.

**Example.** For $f(x)=x^2$, $p=2x$, $x=p/2$ and $g(p)=p\cdot\tfrac p2-\tfrac{p^2}{4}=\tfrac{p^2}{4}$. Checking at $x=3$: $p=6$, $px-f=18-9=9$ and $p^2/4=36/4=9$.

## Several variables and parameters

For $f(x_1,\dots,x_n;\lambda)$, with $p_i=\partial f/\partial x_i$ invertible (the Hessian $\partial^2f/\partial x_i\partial x_j$ is non-singular), define $g(p;\lambda)=\sum_ip_ix_i-f$. Then

$$
\frac{\partial g}{\partial p_i}=x_i,\qquad \frac{\partial g}{\partial\lambda}=-\frac{\partial f}{\partial\lambda}.
$$

Variables that are not transformed ($\lambda$) are carried along, with the derivative changing sign. In thermodynamics the same operation turns internal energy $U(S,V)$ into the free energy $F(T,V)=U-TS$.

## From Lagrangian to Hamiltonian

Take $f=L(q,\dot q,t)$, transform in $\dot q$ and keep $q$ and $t$ as parameters. With $p_i=\partial L/\partial\dot q_i$, the **Hamiltonian** is

$$
H(q,p,t)=\sum_ip_i\dot q_i-L .
$$

The condition that $\partial^2L/\partial\dot q_i\partial\dot q_j$ be non-singular guarantees that $\dot q(q,p,t)$ exists. From the parameter rule, $\partial H/\partial q_i=-\partial L/\partial q_i=-\dot p_i$ on solutions, and $\partial H/\partial p_i=\dot q_i$; these are [Hamilton's equations](hamiltons-equations.md).

**Worked example.** For $L=\tfrac12m\dot q^2-V(q)$, $p=m\dot q$ and $\dot q=p/m$, so

$$
H=p\cdot\frac pm-\frac{p^2}{2m}+V=\frac{p^2}{2m}+V(q).
$$

With $m=2\unit{kg}$ and $\dot q=3\unit{m/s}$, $p=6\unit{kg\,m/s}$ and $p^2/2m=9\unit J=\tfrac12m\dot q^2$, as expected.

**Dimensional check.** $[p\,\dot q]=[M][L]^2[T]^{-2}$, an energy, matching $[L]$.
