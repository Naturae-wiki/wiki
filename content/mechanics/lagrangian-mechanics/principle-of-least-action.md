---
id: mechanics/lagrangian-mechanics/principle-of-least-action
title: Principle of least action
summary: The path of a system makes the action integral stationary, yielding the Euler-Lagrange equations.
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations, analysis/variational-and-asymptotic-methods/euler-lagrange-equation]
tags: [action, lagrangian, variational-principle]
aliases: [principio di minima azione, principio di Hamilton]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Instead of asking what force acts at each instant, the principle of least action (Hamilton's principle) asks which whole path the system follows between two configurations. The answer is the path that makes a single number, the action, stationary. The equations of motion then follow from the [Euler-Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md) of the calculus of variations.

## Action and Lagrangian

For a system with [generalized coordinates](generalized-coordinates.md) $q=(q_1,\dots,q_n)$, the **Lagrangian** is $L(q,\dot q,t)=T-V$, kinetic minus potential energy. The **action** of a path $q(t)$ between times $t_1$ and $t_2$ is

$$
S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,\dd t .
$$

Its dimension is energy times time, $[M][L]^2[T]^{-1}$, the same as angular momentum, measured in $\mathrm{J\,s}$.

## Hamilton's principle

Of all paths with the same end points $q(t_1)$ and $q(t_2)$, the actual motion makes $S$ stationary: $\delta S=0$. Varying the path by $\delta q_i(t)$ with $\delta q_i(t_1)=\delta q_i(t_2)=0$ and integrating by parts,

$$
\delta S=\int_{t_1}^{t_2}\sum_i\left(\frac{\partial L}{\partial q_i}-\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_i}\right)\delta q_i\,\dd t=0 .
$$

Since the $\delta q_i$ are arbitrary and independent, each bracket vanishes, giving the **Euler-Lagrange equations**

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_i}-\frac{\partial L}{\partial q_i}=0 .
$$

These agree with the equations obtained from [d'Alembert's principle](dalemberts-principle.md) when $Q_i=-\partial V/\partial q_i$. The principle is "least" only loosely: the path is a stationary point, usually but not always a minimum. Two Lagrangians differing by a total derivative, $L'=L+\dd F(q,t)/\dd t$, have the same equations of motion.

## Worked examples

**Harmonic oscillator.** With $L=\tfrac12 m\dot x^2-\tfrac12kx^2$: $\partial L/\partial\dot x=m\dot x$ and $\partial L/\partial x=-kx$, so $m\ddot x=-kx$.

**Action of trial paths.** A free particle of mass $m=2\unit{kg}$ must go from $x=0$ at $t=0$ to $x=3\unit m$ at $t=3\unit s$. The true path is uniform, $x=t$, with $L=\tfrac12 m\dot x^2=1\unit J$, so $S=1\cdot3=3\unit{J\,s}$. The trial path $x=t^2/3$ has $\dot x=2t/3$ and

$$
S=\int_0^3\tfrac12(2)\frac{4t^2}{9}\,\dd t=\frac49\cdot\frac{27}{3}=4\unit{J\,s}>3\unit{J\,s}.
$$

The true path has the smaller action, as expected for a free particle.

**Limiting case.** If $V=0$ the equations give $\ddot q_i=0$ in Cartesian coordinates: straight-line uniform motion.
