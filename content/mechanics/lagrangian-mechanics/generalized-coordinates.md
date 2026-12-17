---
id: mechanics/lagrangian-mechanics/generalized-coordinates
title: Generalized coordinates
summary: Independent variables that describe the configuration of a constrained system.
prerequisites: [mechanics/lagrangian-mechanics/constraints]
tags: [generalized-coordinates, configuration-space, lagrangian]
aliases: [coordinate generalizzate, coordinate lagrangiane]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Generalized coordinates are any set of independent variables that fix the configuration of a system. They need not be lengths: angles, arc lengths or amplitudes of oscillation modes are all allowed. Choosing them well makes [holonomic constraints](constraints.md) hold automatically, so that the equations of motion contain no constraint forces.

## Definition

A system of $N$ particles with $k$ independent holonomic constraints has $n=3N-k$ degrees of freedom. A set of **generalized coordinates** $q_1,\dots,q_n$ is chosen so that every position vector is a function of them (and possibly of time $t$):

$$
\vec r_a=\vec r_a(q_1,\dots,q_n,t),\qquad a=1,\dots,N .
$$

The $q_i$ are independent, and they are the coordinates of a point in an $n$-dimensional **configuration space**. Their time derivatives $\dot q_i$ are the generalized velocities.

## Velocities and kinetic energy

By the chain rule, the velocity of particle $a$ is

$$
\dot{\vec r}_a=\sum_{i=1}^{n}\frac{\partial \vec r_a}{\partial q_i}\,\dot q_i+\frac{\partial \vec r_a}{\partial t} .
$$

For a scleronomic system the last term vanishes and the kinetic energy $T=\sum_a \tfrac12 m_a|\dot{\vec r}_a|^2$ becomes a quadratic form in the generalized velocities,

$$
T=\tfrac12\sum_{i,j}M_{ij}(q)\,\dot q_i\dot q_j,\qquad M_{ij}=\sum_a m_a\,\frac{\partial\vec r_a}{\partial q_i}\cdot\frac{\partial\vec r_a}{\partial q_j}.
$$

## Generalized forces

If $\vec F_a$ is the applied force on particle $a$ (not counting constraint forces), the **generalized force** associated with $q_i$ is

$$
Q_i=\sum_a \vec F_a\cdot\frac{\partial\vec r_a}{\partial q_i}.
$$

Its dimension is that of energy divided by the dimension of $q_i$: a force if $q_i$ is a length, a torque if $q_i$ is an angle. If the forces derive from a potential, $\vec F_a=-\nabla_a V$, then $Q_i=-\partial V/\partial q_i$.

## Worked example

A plane pendulum has a bob of mass $m$ on a rigid massless rod of length $l$. One generalized coordinate suffices: the angle $\theta$ from the downward vertical. Then

$$
x=l\sin\theta,\qquad y=-l\cos\theta,
$$

so $\dot x=l\cos\theta\,\dot\theta$, $\dot y=l\sin\theta\,\dot\theta$ and $T=\tfrac12 m l^2\dot\theta^2$. Here $M_{\theta\theta}=ml^2$. The potential $V=-mgl\cos\theta$ gives $Q_\theta=-mgl\sin\theta$, a torque.

For $m=0.5\unit{kg}$, $l=1\unit{m}$ and $\dot\theta=2\unit{rad/s}$ the kinetic energy is $T=\tfrac12(0.5)(1)^2(2)^2=1\unit{J}$, the same as $\tfrac12 m v^2$ with $v=l\dot\theta=2\unit{m/s}$.

**Dimensional check.** $[ml^2\dot\theta^2]=[M][L]^2[T]^{-2}$, an energy, since an angle is dimensionless.

**Limiting case.** For small $\theta$, $Q_\theta\approx -mgl\,\theta$, a linear restoring torque: the pendulum becomes a harmonic oscillator.

These coordinates feed directly into [d'Alembert's principle](dalemberts-principle.md), which gives the equations of motion in terms of $T$ and $Q_i$.
