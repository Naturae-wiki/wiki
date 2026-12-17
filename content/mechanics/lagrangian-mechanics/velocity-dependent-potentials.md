---
id: mechanics/lagrangian-mechanics/velocity-dependent-potentials
title: "Velocity-dependent potentials"
summary: "Generalized potentials, with the Lagrangian of a charged particle in an electromagnetic field."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, electromagnetism, lagrangian]
aliases: [potenziali dipendenti dalla velocità, potenziale generalizzato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Some forces depend on velocity yet can still be included in a Lagrangian, through a **generalized potential** $U(q, \dot q, t)$. The most important case is the Lorentz force on a charged particle.

## Generalized potential

A force has a generalized potential if its generalized components can be written

$$
Q_j = -\frac{\partial U}{\partial q_j} + \frac{\dd}{\dd t}\frac{\partial U}{\partial\dot q_j}
$$

Then [Lagrange's equations](lagranges-equations.md) keep their form with $L = T - U$.

## Charged particle in an electromagnetic field

The Lorentz force is $\vec F = q(\vec E + \vec v\times\vec B)$. Writing the fields in terms of the scalar potential $\phi$ and the vector potential $\vec A$,

$$
\vec E = -\nabla\phi - \frac{\partial\vec A}{\partial t}, \qquad \vec B = \nabla\times\vec A
$$

the Lorentz force follows from the generalized potential $U = q\phi - q\,\vec v\cdot\vec A$:

$$
L = \tfrac12 mv^2 - q\phi + q\,\vec v\cdot\vec A
$$

**Check.** $\partial L/\partial\dot x = m\dot x + qA_x$. Its total time derivative is $m\ddot x + q(\partial_tA_x + \vec v\cdot\nabla A_x)$, and $\partial L/\partial x = -q\,\partial_x\phi + q\,\vec v\cdot\partial_x\vec A$. Equating and collecting terms gives $m\ddot x = qE_x + q(\vec v\times\nabla\times\vec A)_x$, the $x$ component of the Lorentz force.

## Canonical momentum

The momentum conjugate to $\vec r$ is

$$
\vec p = m\vec v + q\vec A
$$

not the mechanical momentum $m\vec v$. It is $\vec p$, not $m\vec v$, that is conserved for a coordinate that is cyclic, and it is $\vec p$ that becomes $-i\hbar\nabla$ in quantum mechanics. The minimal-coupling rule $\vec p \to \vec p - q\vec A$ follows.

## Gauge invariance

The potentials are not unique: $\vec A \to \vec A + \nabla\chi$, $\phi \to \phi - \partial_t\chi$ leave $\vec E$ and $\vec B$ unchanged. The Lagrangian changes by $q\,\dd\chi/\dd t$, a total time derivative, which does not change the equations of motion. This is the classical root of gauge symmetry.

## Other examples

The [Coriolis](../kinematics/coriolis-force.md) and centrifugal forces in a rotating frame also follow from a velocity-dependent Lagrangian, $L = \frac12 m|\vec v + \vec\Omega\times\vec r|^2 - U$, which has the same structure with $m\,\vec\Omega\times\vec r$ in place of $q\vec A$. Friction, in contrast, has no generalized potential and needs the [Rayleigh dissipation function](rayleigh-dissipation-function.md).
