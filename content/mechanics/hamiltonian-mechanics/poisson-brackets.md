---
id: mechanics/hamiltonian-mechanics/poisson-brackets
title: Poisson brackets
summary: An antisymmetric bilinear operation on phase-space functions that gives the time evolution of any observable.
prerequisites: [mechanics/hamiltonian-mechanics/hamiltons-equations]
tags: [poisson-bracket, observables, hamiltonian]
aliases: [parentesi di Poisson]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Poisson bracket is a rule that combines two functions on phase space into a third. It packages Hamilton's equations into a single formula for the evolution of any quantity, and it is the classical counterpart of the quantum commutator.

## Definition

For two functions $f(q,p,t)$ and $g(q,p,t)$ of the coordinates $q_i$ and momenta $p_i$ ($i=1,\dots,n$), the **Poisson bracket** is

$$
\{f,g\}=\sum_{i=1}^n\left(\frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i}-\frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q_i}\right).
$$

The fundamental brackets are $\{q_i,p_j\}=\delta_{ij}$ and $\{q_i,q_j\}=\{p_i,p_j\}=0$. The bracket is bilinear and antisymmetric, $\{f,g\}=-\{g,f\}$ (so $\{f,f\}=0$), it obeys the Leibniz rule $\{f,gh\}=\{f,g\}h+g\{f,h\}$, and it satisfies the Jacobi identity

$$
\{f,\{g,h\}\}+\{g,\{h,f\}\}+\{h,\{f,g\}\}=0 .
$$

## Time evolution

Let $H(q,p,t)$ be the Hamiltonian. For any function $f(q,p,t)$, the chain rule and [Hamilton's equations](hamiltons-equations.md) give

$$
\frac{\dd f}{\dd t}=\{f,H\}+\frac{\partial f}{\partial t}.
$$

Hamilton's equations themselves are the special cases $\dot q_i=\{q_i,H\}$ and $\dot p_i=\{p_i,H\}$. A function with no explicit time dependence is a constant of the motion exactly when $\{f,H\}=0$. Since $\{H,H\}=0$, the Hamiltonian with no explicit time dependence is conserved.

By the Jacobi identity, if $f$ and $g$ are constants of the motion then $\{f,g\}$ is as well (Poisson's theorem), so conserved quantities may generate new ones.

## Worked example: angular momentum

For one particle, $L_x=yp_z-zp_y$, $L_y=zp_x-xp_z$, $L_z=xp_y-yp_x$. Computing $\{L_x,L_y\}$ term by term, only two products have non-vanishing brackets:

$$
\{yp_z,\,zp_x\}=-yp_x,\qquad \{-zp_y,\,-xp_z\}=+xp_y,
$$

and the other two combinations vanish. Hence

$$
\{L_x,L_y\}=xp_y-yp_x=L_z ,
$$

and cyclically $\{L_y,L_z\}=L_x$, $\{L_z,L_x\}=L_y$. For $x=1$, $y=2$, $p_x=3$, $p_y=4$ (arbitrary units): $L_z=1\cdot4-2\cdot3=-2$, and the formula returns $-2$.

Two components of angular momentum cannot both be constants of a general motion without the third being conserved too, because their bracket is $L_z$. If $L_x$ and $L_y$ are conserved, then so is $L_z$.

**Dimensional check.** $\{f,g\}$ has the dimension of $[f][g]/([q][p])$, i.e. of $fg$ divided by an action. Therefore $\{f,H\}$ has the dimension of $f$ per time, matching $\dd f/\dd t$.

**Limiting case.** Replacing $\{\cdot,\cdot\}\to[\cdot,\cdot]/(i\hbar)$ gives the Heisenberg equation of motion in quantum mechanics.
