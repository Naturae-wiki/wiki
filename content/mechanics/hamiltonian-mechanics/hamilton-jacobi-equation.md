---
id: mechanics/hamiltonian-mechanics/hamilton-jacobi-equation
title: Hamilton-Jacobi equation
summary: A partial differential equation for the action as a function of coordinates, solved by a canonical transformation to constants.
prerequisites: [mechanics/hamiltonian-mechanics/generating-functions]
tags: [hamilton-jacobi, action, canonical-transformation]
aliases: [equazione di Hamilton-Jacobi]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Hamilton-Jacobi approach asks for a [canonical transformation](canonical-transformations.md) to variables $(Q,P)$ that are all constant in time, which would solve the motion completely. The generating function of such a transformation obeys a single first-order partial differential equation.

## The equation

Let $H(q,p,t)$ be the Hamiltonian. We look for a type-$F_2$ [generating function](generating-functions.md) $S(q,P,t)$ such that the new Hamiltonian is $K=0$. Then $\dot Q_i=\dot P_i=0$, so the new variables are constants $\alpha_i$ (momenta) and $\beta_i$ (coordinates). With $p_i=\partial S/\partial q_i$ and $K=H+\partial S/\partial t=0$,

$$
\frac{\partial S}{\partial t}+H\!\left(q_1,\dots,q_n,\frac{\partial S}{\partial q_1},\dots,\frac{\partial S}{\partial q_n},t\right)=0 .
$$

This is the **Hamilton-Jacobi equation**, and $S$ is called Hamilton's principal function. A complete solution $S(q,\alpha,t)$ depends on $n$ constants $\alpha_i$. The motion then follows from $\beta_i=\partial S/\partial\alpha_i$ (constants), which can be solved for $q_i(t)$, and $p_i=\partial S/\partial q_i$.

Along the true motion $\dd S/\dd t=\partial_tS+\sum_ip_i\dot q_i=-H+\sum_ip_i\dot q_i=L$, so $S$ equals the [action](../lagrangian-mechanics/principle-of-least-action.md) $\int L\,\dd t$ evaluated along the actual path, as a function of its end point. Its dimension is energy times time.

## Time-independent Hamiltonians

If $H$ does not depend on $t$, separate $S=W(q,\alpha)-Et$ with $E$ one of the constants. Then Hamilton's characteristic function $W$ satisfies

$$
H\!\left(q,\frac{\partial W}{\partial q}\right)=E .
$$

For one degree of freedom, $p=\partial W/\partial q$ is found by solving $H(q,p)=E$ for $p$, and $W=\int p\,\dd q$. For separable systems with several degrees of freedom, $W$ is a sum of such integrals, one per coordinate.

## Worked example: free particle

For $H=p^2/2m$ in one dimension, try $S(q,\alpha,t)=\alpha q-\dfrac{\alpha^2}{2m}t$. Then $\partial_tS=-\alpha^2/2m$ and $H(q,\partial_qS)=\alpha^2/2m$: the equation is satisfied, with $\alpha=p$. The constant conjugate to $\alpha$ is

$$
\beta=\frac{\partial S}{\partial\alpha}=q-\frac{\alpha}{m}t\quad\Rightarrow\quad q(t)=\beta+\frac{\alpha}{m}t .
$$

For $m=2\unit{kg}$, $\alpha=4\unit{kg\,m/s}$, $\beta=1\unit m$: $q(3\unit s)=1+\tfrac42\cdot3=7\unit m$, a uniform motion with $v=2\unit{m/s}$ starting at $1\unit m$.

**Dimensional check.** $\alpha q$ has dimensions of momentum times length, an action, and so has $\alpha^2t/m$.

**Limiting case.** In geometrical optics the wave fronts $S=\text{const}$ and the rays orthogonal to them play the same role. In quantum mechanics the wave function $\psi\sim e^{iS/\hbar}$ reduces to the Hamilton-Jacobi equation as $\hbar\to0$.
