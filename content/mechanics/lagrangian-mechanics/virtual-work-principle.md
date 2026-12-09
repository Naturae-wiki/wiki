---
id: mechanics/lagrangian-mechanics/virtual-work-principle
title: "Principle of virtual work"
summary: "Equilibrium as vanishing virtual work of the applied forces for ideal constraints."
prerequisites: [mechanics/lagrangian-mechanics/generalized-coordinates]
tags: [analytical-mechanics, statics, constraints]
aliases: [principio dei lavori virtuali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **principle of virtual work** gives the conditions for equilibrium of a constrained system without having to compute the constraint forces. It is the starting point of analytical mechanics.

## Virtual displacements

A **virtual displacement** $\delta\vec r_i$ is an infinitesimal change in the positions of the particles that is compatible with the [constraints](constraints.md) at a fixed instant of time. It is "virtual" because it is not an actual motion: time does not advance, so moving constraints are frozen.

## Ideal constraints

Constraints are **ideal** (or workless) if their forces $\vec R_i$ do no work in any virtual displacement:

$$
\sum_i\vec R_i\cdot\delta\vec r_i = 0
$$

A smooth surface (normal force perpendicular to the allowed displacements), a rigid rod between two particles, an inextensible string and rolling without slipping are ideal. Friction with sliding is not.

## The principle

A system with ideal constraints is in equilibrium if and only if the total virtual work of the **applied** forces vanishes for every virtual displacement:

$$
\delta W = \sum_i\vec F_i\cdot\delta\vec r_i = 0
$$

**Proof of necessity.** In equilibrium each particle has $\vec F_i + \vec R_i = 0$; summing $(\vec F_i + \vec R_i)\cdot\delta\vec r_i$ and using the ideal-constraint condition gives $\delta W = 0$. Sufficiency (that $\delta W = 0$ for all $\delta\vec r_i$ implies equilibrium) is the content of the principle.

## In generalized coordinates

With [generalized coordinates](generalized-coordinates.md) $q_j$, $\delta\vec r_i = \sum_j(\partial\vec r_i/\partial q_j)\,\delta q_j$, and

$$
\delta W = \sum_j Q_j\,\delta q_j, \qquad Q_j = \sum_i\vec F_i\cdot\frac{\partial\vec r_i}{\partial q_j}
$$

The $Q_j$ are the **generalized forces**. Since the $\delta q_j$ are independent, equilibrium requires $Q_j = 0$ for every $j$. For conservative forces $Q_j = -\partial U/\partial q_j$: equilibrium is a stationary point of the potential energy, as in [stability of equilibrium](../work-and-energy/stability-of-equilibrium.md).

## Example: the lever

A lever with arms $a$ and $b$ and forces $F_a$, $F_b$ at the ends. Turning it by $\delta\theta$ moves the ends by $a\,\delta\theta$ and $b\,\delta\theta$ in opposite senses: $\delta W = (F_a a - F_b b)\,\delta\theta = 0$ gives $F_a a = F_b b$, without ever considering the force at the fulcrum.

## Example: a ladder

For a ladder of weight $W$ leaning on a smooth wall and a smooth floor, held by a horizontal force $F$ at its foot, the only coordinate is the angle $\theta$ with the floor. The height of the center of mass is $\frac{\ell}{2}\sin\theta$, the foot is at $x = \ell\cos\theta$. $\delta W = -W\frac{\ell}{2}\cos\theta\,\delta\theta + F\ell\sin\theta\,\delta\theta = 0$ gives $F = \frac W2\cot\theta$, the same as the [static equilibrium](../angular-momentum/static-equilibrium.md) analysis with friction.

## From statics to dynamics

Adding the inertial terms $-m_i\ddot{\vec r}_i$ to the applied forces turns the principle into [D'Alembert's principle](dalemberts-principle.md), from which [Lagrange's equations](lagranges-equations.md) follow.
