---
id: mechanics/hamiltonian-mechanics/action-angle-variables
title: Action-angle variables
summary: Canonical coordinates in which integrable motion is uniform rotation on tori.
prerequisites: [mechanics/hamiltonian-mechanics/hamilton-jacobi-equation]
tags: [action-angle, integrable-systems, hamiltonian]
aliases: [variabili azione-angolo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For a system with periodic motion, one can choose canonical variables $(\theta,J)$ in which the Hamiltonian depends on the action $J$ alone and the angle $\theta$ grows uniformly in time. The frequency of the motion is then read off from $H(J)$ without solving the equations of motion.

## One degree of freedom

Consider a time-independent $H(q,p)$ with bounded motion on the closed curve $H(q,p)=E$ in phase space. The **action variable** is the area enclosed by the curve divided by $2\pi$:

$$
J=\frac1{2\pi}\oint p\,\dd q .
$$

It has dimensions of action. Write $p=p(q,E)$ from $H=E$ and use the characteristic function $W(q,J)=\int p\,\dd q$ of the [Hamilton-Jacobi equation](hamilton-jacobi-equation.md) as a type-$F_2$ [generating function](generating-functions.md). Then the new momentum is $J$ and the conjugate coordinate is the **angle**

$$
\theta=\frac{\partial W}{\partial J}.
$$

In the new variables $K=H(J)$, so $\dot J=0$ and $\dot\theta=\omega(J)=\dd H/\dd J$. Over one cycle $W$ increases by $2\pi J$, hence $\theta$ increases by $2\pi$ and the period is $2\pi/\omega$.

## Several degrees of freedom

A system with $n$ degrees of freedom is **integrable** (Liouville-Arnold) if it has $n$ independent constants of motion in involution, that is, with vanishing mutual Poisson brackets. If the level sets are compact and connected, each is an $n$-dimensional torus. Action variables $J_k=\frac1{2\pi}\oint_{C_k}\sum_ip_i\,\dd q_i$ are integrals over the $n$ independent closed paths $C_k$ on the torus, and

$$
\dot\theta_k=\omega_k(J)=\frac{\partial H}{\partial J_k},\qquad \theta_k(t)=\theta_k(0)+\omega_kt .
$$

The motion is a straight line on the torus. It is periodic if all frequency ratios $\omega_j/\omega_k$ are rational, and otherwise it fills the torus densely.

## Worked examples

**Harmonic oscillator.** The curve $p^2/2m+\tfrac12m\omega_0^2q^2=E$ is an ellipse with semi-axes $\sqrt{2mE}$ and $\sqrt{2E/(m\omega_0^2)}$, so its area is $\pi\cdot2E/\omega_0$ and

$$
J=\frac{E}{\omega_0},\qquad H=\omega_0J,\qquad \omega=\frac{\dd H}{\dd J}=\omega_0 .
$$

For $E=0.1\unit J$ and $\omega_0=2\unit{rad/s}$, $J=0.05\unit{J\,s}$, the value used in the generating-function example. The frequency does not depend on $J$.

**Particle in a box.** A particle of mass $m$ bounces elastically between walls separated by $a$. Over one cycle $\oint p\,\dd q=2pa$, so $J=pa/\pi$ and $H=p^2/2m=\pi^2J^2/(2ma^2)$. Then $\omega=\dd H/\dd J=\pi^2J/(ma^2)=\pi p/(ma)=\pi v/a$ with $v=p/m$. For $m=1\unit{kg}$, $a=1\unit m$, $v=2\unit{m/s}$: $\omega=2\pi\unit{rad/s}$ and the period is $1\unit s$, as expected from $2a/v$.

**Dimensional check.** $\omega=\dd H/\dd J$ has dimension energy over action, $[T]^{-1}$.

Action variables play the central role in [adiabatic invariants](adiabatic-invariants.md) and in perturbation theory.
