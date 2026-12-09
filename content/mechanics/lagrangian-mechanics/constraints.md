---
id: mechanics/lagrangian-mechanics/constraints
title: Constraints
summary: Restrictions on the motion of a system, classified as holonomic or non-holonomic.
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [constraints, holonomic, degrees-of-freedom]
aliases: [vincoli]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A constraint is a condition that limits the positions or velocities a system may take, independently of the forces acting on it: a bead threaded on a wire, a pendulum bob held by a rod, a gas kept inside a box. Constraints matter because the forces that enforce them are usually unknown in advance, and the Lagrangian formalism is designed to eliminate them.

## Holonomic constraints

Consider $N$ particles with position vectors $\vec r_1,\dots,\vec r_N$. A constraint is **holonomic** if it can be written as an equation involving only positions and possibly time:

$$
f(\vec r_1,\dots,\vec r_N,t)=0 .
$$

A bead on a circular hoop of radius $R$ in the $xy$ plane obeys $x^2+y^2-R^2=0$ and $z=0$. If the function $f$ does not depend explicitly on $t$ the constraint is **scleronomic** (fixed); if it does, as for a bead on a hoop that is being rotated, it is **rheonomic** (moving).

Each independent holonomic constraint removes one degree of freedom. A system of $N$ particles in three dimensions with $k$ independent holonomic constraints has

$$
n = 3N-k
$$

degrees of freedom, which is the number of independent coordinates needed to fix its configuration.

## Non-holonomic constraints

A constraint that cannot be reduced to a relation among positions alone is **non-holonomic**. There are two common kinds.

- **Inequalities.** A gas molecule in a spherical container of radius $R$ satisfies $|\vec r|\le R$. It moves freely inside and is only constrained when it touches the wall.
- **Non-integrable velocity relations.** A coin rolling without slipping on a table, with its plane kept vertical, satisfies a relation such as $\dot x=R\dot\varphi\cos\theta$ and $\dot y=R\dot\varphi\sin\theta$ between the contact point $(x,y)$, the rolling angle $\varphi$ and the heading $\theta$. Such differential relations cannot be integrated to a relation among $x,y,\varphi,\theta$ alone, because the heading $\theta$ may change independently. All four coordinates are needed, yet only two velocities may be chosen freely.

The distinction matters because $3N-k$ independent coordinates can be found only for holonomic constraints. Non-holonomic velocity constraints require extra tools, such as the multipliers of [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md).

## Worked example

Two point masses are joined by a rigid massless rod of length $l$ and move freely in three dimensions. Their six coordinates obey one holonomic constraint,

$$
|\vec r_1-\vec r_2|^2-l^2=0 ,
$$

so $n=3\cdot 2-1=5$: three coordinates locate the centre of mass and two angles give the orientation of the rod. For a planar double pendulum (two masses, each in the plane, with two rods fixed to a pivot) the count is $2\cdot 2-2=2$ degrees of freedom, the two angles.

**Dimensional check.** The constraint equation $|\vec r_1-\vec r_2|^2-l^2=0$ has dimension $[L]^2$ in every term, as it must for an equation of this type.

**Limiting case.** If the rod is removed ($l$ becomes unconstrained), the constraint disappears and $n$ returns to $6$.

In practice one replaces the $3N$ Cartesian coordinates by $n$ [generalized coordinates](generalized-coordinates.md) that automatically satisfy all holonomic constraints.
