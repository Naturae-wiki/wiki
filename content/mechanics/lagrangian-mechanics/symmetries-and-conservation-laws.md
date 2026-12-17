---
id: mechanics/lagrangian-mechanics/symmetries-and-conservation-laws
title: Symmetries and conservation laws
summary: How translation, rotation and time invariance give conservation of momentum, angular momentum and energy.
prerequisites: [mechanics/lagrangian-mechanics/noethers-theorem]
tags: [symmetry, momentum, angular-momentum, energy]
aliases: [simmetrie e leggi di conservazione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The three most useful conservation laws of mechanics follow from the symmetries of space and time through [Noether's theorem](noethers-theorem.md): homogeneity of space gives momentum, isotropy of space gives angular momentum, and homogeneity of time gives energy. Below, $L(q,\dot q,t)$ is a Lagrangian and $p_i=\partial L/\partial\dot q_i$ are its generalized momenta.

## Translations: momentum

If $L$ does not depend on a coordinate $q_k$ (a **cyclic** coordinate), the shift $q_k\to q_k+\varepsilon$ is a symmetry and the Euler-Lagrange equation gives $\dot p_k=0$. For a system of particles with positions $\vec r_a$ and interaction potential depending only on differences $\vec r_a-\vec r_b$, a common shift $\vec r_a\to\vec r_a+\varepsilon\,\vec n$ leaves $L$ unchanged, and the conserved quantity is the component along $\vec n$ of the total momentum $\vec P=\sum_a m_a\dot{\vec r}_a$.

## Rotations: angular momentum

A rotation by a small angle $\varepsilon$ about a unit vector $\vec n$ moves each position by $\delta\vec r_a=\varepsilon\,\vec n\times\vec r_a$. If $L$ is invariant, the conserved quantity is

$$
\sum_a \vec p_a\cdot(\vec n\times\vec r_a)=\vec n\cdot\sum_a\vec r_a\times\vec p_a=\vec n\cdot\vec J,
$$

the component of the total angular momentum $\vec J$ along $\vec n$. A potential symmetric only about the $z$ axis conserves $J_z$ but not the other components.

## Time translation: energy

If $L$ does not depend explicitly on $t$, the function

$$
h=\sum_i p_i\dot q_i-L
$$

is conserved. To see this, differentiate: $\dot h=\sum_i(\dot p_i\dot q_i+p_i\ddot q_i)-\sum_i\left(\frac{\partial L}{\partial q_i}\dot q_i+p_i\ddot q_i\right)-\frac{\partial L}{\partial t}$. Using $\dot p_i=\partial L/\partial q_i$ the sum cancels, leaving

$$
\frac{\dd h}{\dd t}=-\frac{\partial L}{\partial t}.
$$

For scleronomic constraints and $L=T-V$ with $T$ quadratic in the velocities, $\sum_i p_i\dot q_i=2T$ and $h=T+V=E$, the energy. When the constraints move, $h$ is conserved but is generally not the energy.

## Worked example

A bead of mass $m=0.1\unit{kg}$ slides on a smooth vertical hoop of radius $R=0.5\unit m$ that rotates about its vertical diameter at constant $\omega=4\unit{rad/s}$. With $\theta$ measured from the downward vertical, the bead is at distance $R\sin\theta$ from the axis and height $-R\cos\theta$, so

$$
L=\tfrac12mR^2\left(\dot\theta^2+\omega^2\sin^2\theta\right)+mgR\cos\theta .
$$

$L$ has no explicit time dependence, so $h=\tfrac12mR^2\dot\theta^2-\tfrac12mR^2\omega^2\sin^2\theta-mgR\cos\theta$ is conserved. At $\theta=90^\circ$, $\dot\theta=0$ (taking $V=0$ at the hoop's centre height):

$$
h=-\tfrac12(0.1)(0.25)(16)=-0.2\unit J,\qquad E=T+V=+0.2\unit J.
$$

So $h\neq E$: the rotating hoop does work on the bead, and the true energy is not conserved, though $h$ is.

**Limiting case.** For $\omega\to0$ the hoop is fixed, $h$ reduces to $T+V$, and both coincide.
