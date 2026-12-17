---
id: mechanics/lagrangian-mechanics/constraint-forces-and-lagrange-multipliers
title: "Constraint forces and Lagrange multipliers"
summary: "Lagrange's equations of the first kind and how they give the constraint forces."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations, analysis/variational-and-asymptotic-methods/lagrange-multipliers]
tags: [analytical-mechanics, constraints, lagrange-multipliers]
aliases: [reazioni vincolari e moltiplicatori di Lagrange]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Lagrange's equations in independent coordinates eliminate the constraint forces. When those forces are needed, or when the constraints are awkward to eliminate, one keeps more coordinates than degrees of freedom and enforces the constraints with **Lagrange multipliers**.

## Lagrange's equations of the first kind

Let the coordinates $q_1, \dots, q_n$ be subject to $k$ holonomic constraints $f_a(q, t) = 0$. Introduce one multiplier $\lambda_a(t)$ per constraint and write

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j} = \sum_{a=1}^{k}\lambda_a\frac{\partial f_a}{\partial q_j}
$$

Together with the $k$ constraint equations, these are $n + k$ equations for the $n$ coordinates and the $k$ multipliers. The right-hand side is the generalized **constraint force**; the $\lambda_a$ measure its strength. The method is the dynamical counterpart of [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md) in constrained optimization.

## Example: tension in a pendulum

Use polar coordinates $(r, \theta)$ for a bob of mass $m$, with the constraint $f = r - \ell = 0$:

$$
L = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) + mgr\cos\theta
$$

The $r$ equation is $m\ddot r - mr\dot\theta^2 - mg\cos\theta = \lambda$. With $r = \ell$, $\ddot r = 0$:

$$
\lambda = -m\ell\dot\theta^2 - mg\cos\theta
$$

The constraint force is radial with magnitude $|\lambda| = m\ell\dot\theta^2 + mg\cos\theta$: the tension in the string, pointing inward. The $\theta$ equation gives the usual pendulum equation.

## Example: rolling without slipping

A hoop of mass $M$ and radius $R$ rolls down an incline. Coordinates: distance $x$ along the incline and rotation angle $\phi$, with the rolling constraint $x - R\phi = 0$. The multiplier turns out to be the friction force at the contact point, $\lambda = -\frac12 Mg\sin\theta$ (in the $x$ equation), half the component of the weight along the incline, as found in [rolling motion](../rigid-body/rolling-motion.md).

## Non-holonomic constraints

Constraints on velocities that cannot be integrated into constraints on positions, such as a disc rolling on a plane without slipping in any direction, cannot be eliminated by choosing coordinates. If they are linear in the velocities, $\sum_j a_{aj}\dot q_j + a_{a0} = 0$, they can still be handled by multipliers, with $a_{aj}$ in place of $\partial f_a/\partial q_j$.
