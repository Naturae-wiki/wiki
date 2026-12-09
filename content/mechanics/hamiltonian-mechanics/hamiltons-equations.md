---
id: mechanics/hamiltonian-mechanics/hamiltons-equations
title: "Hamilton's equations"
summary: First-order equations for coordinates and momenta derived from the Hamiltonian.
prerequisites: [mechanics/hamiltonian-mechanics/legendre-transform]
tags: [hamiltonian, phase-space, canonical-equations]
aliases: [equazioni di Hamilton, equazioni canoniche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Hamilton's equations replace the $n$ second-order Lagrange equations by $2n$ first-order equations for the coordinates $q_i$ and the momenta $p_i$. The pair $(q,p)$ is a point in phase space, and the equations say how that point moves.

## The equations

Let $H(q,p,t)=\sum_ip_i\dot q_i-L$ be the Hamiltonian obtained by the [Legendre transform](legendre-transform.md) of the Lagrangian $L$, with $p_i=\partial L/\partial\dot q_i$. Hamilton's equations are

$$
\dot q_i=\frac{\partial H}{\partial p_i},\qquad \dot p_i=-\frac{\partial H}{\partial q_i},\qquad i=1,\dots,n .
$$

Derivation: the total differential of $H$ is $\dd H=\sum_i(\dot q_i\,\dd p_i-\dot p_i\,\dd q_i)-\partial_tL\,\dd t$, using $p_i=\partial L/\partial\dot q_i$ and the Euler-Lagrange equation $\dot p_i=\partial L/\partial q_i$ to cancel the $\dd\dot q_i$ terms. Comparing with $\dd H=\sum_i(\partial_{q_i}H\,\dd q_i+\partial_{p_i}H\,\dd p_i)+\partial_tH\,\dd t$ reads off the equations and $\partial_tH=-\partial_tL$.

## Properties

Along a solution the Hamiltonian changes only through explicit time dependence:

$$
\frac{\dd H}{\dd t}=\sum_i\left(\frac{\partial H}{\partial q_i}\dot q_i+\frac{\partial H}{\partial p_i}\dot p_i\right)+\frac{\partial H}{\partial t}=\frac{\partial H}{\partial t},
$$

because the first two terms cancel in pairs. If $H$ has no explicit time dependence it is conserved. If $H$ does not depend on $q_k$ ($q_k$ is cyclic), then $\dot p_k=0$ and $p_k$ is conserved.

A Hamiltonian system is not a gradient flow: the vector field $(\partial_pH,-\partial_qH)$ is tangent to the level sets of $H$. Trajectories in a system with one degree of freedom are therefore the curves $H(q,p)=E$.

## Worked example

A mass $m=1\unit{kg}$ on a spring of constant $k=4\unit{N/m}$ has

$$
H=\frac{p^2}{2m}+\frac12kq^2 .
$$

Hamilton's equations are $\dot q=p/m$ and $\dot p=-kq$, which combine to $\ddot q=-(k/m)q$, so $\omega=\sqrt{k/m}=2\unit{rad/s}$ and the period is $2\pi/\omega=\pi\unit s\approx3.14\unit s$.

Start at $q_0=0.1\unit m$, $p_0=0$. Then $E=\tfrac12(4)(0.1)^2=0.02\unit J$. The trajectory in phase space is the ellipse $p^2/2m+\tfrac12kq^2=E$, with semi-axes $q_\text{max}=0.1\unit m$ and $p_\text{max}=\sqrt{2mE}=0.2\unit{kg\,m/s}$. Check: $p_\text{max}=m\omega q_\text{max}=1\cdot2\cdot0.1=0.2$.

**Dimensional check.** $[q\,p]$ is an action, so $[H]=[p][q]/[T]$ is an energy, and $\partial H/\partial p$ has dimension $[L]/[T]$, a velocity.

**Limiting case.** For $k\to0$, $\dot p=0$ and $\dot q=p/m$: free motion with constant momentum.
