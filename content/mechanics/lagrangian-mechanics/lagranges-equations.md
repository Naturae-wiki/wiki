---
id: mechanics/lagrangian-mechanics/lagranges-equations
title: "Lagrange's equations"
summary: "The Euler-Lagrange equations of motion from D'Alembert's principle, with worked examples."
prerequisites: [mechanics/lagrangian-mechanics/dalemberts-principle]
tags: [analytical-mechanics, lagrangian]
aliases: [equazioni di Lagrange]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Lagrange's equations** are the equations of motion of a mechanical system written in [generalized coordinates](generalized-coordinates.md). They contain no constraint forces and have the same form in every coordinate system.

## The equations

For a system with $n$ degrees of freedom, generalized coordinates $q_1, \dots, q_n$, kinetic energy $T(q, \dot q, t)$ and generalized forces $Q_j$:

$$
\frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_j} - \frac{\partial T}{\partial q_j} = Q_j, \qquad j = 1, \dots, n
$$

If all applied forces derive from a potential $U(q, t)$, so that $Q_j = -\partial U/\partial q_j$, define the **Lagrangian** $L = T - U$. Then

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j} = 0
$$

## Derivation sketch

Start from [D'Alembert's principle](dalemberts-principle.md), $\sum_i(\vec F_i - m_i\ddot{\vec r}_i)\cdot\delta\vec r_i = 0$. With $\vec r_i(q, t)$ and $\delta\vec r_i = \sum_j(\partial\vec r_i/\partial q_j)\delta q_j$, the applied forces give $\sum_j Q_j\delta q_j$. For the inertial term use the two identities

$$
\frac{\partial\dot{\vec r}_i}{\partial\dot q_j} = \frac{\partial\vec r_i}{\partial q_j}, \qquad \frac{\dd}{\dd t}\frac{\partial\vec r_i}{\partial q_j} = \frac{\partial\dot{\vec r}_i}{\partial q_j}
$$

which give $\sum_i m_i\ddot{\vec r}_i\cdot\partial\vec r_i/\partial q_j = \frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_j} - \frac{\partial T}{\partial q_j}$. Since the $\delta q_j$ are independent, the coefficient of each must vanish. The same equations follow from the [principle of least action](principle-of-least-action.md).

## Method

1. Choose generalized coordinates that satisfy the constraints automatically.
2. Write $T$ and $U$ in terms of $q$ and $\dot q$.
3. Form $L = T - U$ and apply the equations.

## Example: pendulum on a sliding support

A block of mass $M$ slides without friction on a horizontal rail; a pendulum of length $\ell$ and mass $m$ hangs from it. Coordinates: position $x$ of the block, angle $\theta$ of the pendulum. The bob is at $(x + \ell\sin\theta, -\ell\cos\theta)$, so

$$
L = \tfrac12(M + m)\dot x^2 + m\ell\dot x\dot\theta\cos\theta + \tfrac12 m\ell^2\dot\theta^2 + mg\ell\cos\theta
$$

$x$ does not appear: $p_x = (M + m)\dot x + m\ell\dot\theta\cos\theta$ is conserved ([cyclic coordinates](cyclic-coordinates.md)), the horizontal momentum. The $\theta$ equation is

$$
m\ell^2\ddot\theta + m\ell\ddot x\cos\theta + mg\ell\sin\theta = 0
$$

For small oscillations, eliminating $\ddot x$ gives $\omega^2 = \frac g\ell\left(1 + \frac mM\right)$: the pendulum swings faster than on a fixed support.

## Why they are useful

- Only scalars, $T$ and $U$, need to be written, not vector forces.
- Constraint forces never appear; if they are needed, they can be found with [Lagrange multipliers](constraint-forces-and-lagrange-multipliers.md).
- The form is the same in any coordinates, Cartesian, polar or anything adapted to the problem.
- Symmetries and conservation laws become transparent ([Noether's theorem](noethers-theorem.md)).
