---
id: mechanics/lagrangian-mechanics/constraints
title: Constraints
summary: Restrictions on the motion of a system, classified as holonomic or non-holonomic.
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [constraints, holonomic, degrees-of-freedom]
aliases: [vincoli]
references:
  - title: "Holonomic constraints"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Holonomic_constraints"
    license: "CC-BY-SA-4.0"
    note: "Definition as an equation among positions and time, reduction of the degrees of freedom, integrability of velocity relations."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A bead threaded on a wire cannot leave the wire, however hard it is pushed. A constraint is a condition of this kind: it limits the positions or velocities a system may take, whatever other forces act. The picture to keep in mind is a set of rails: some rails restrict *where* a system can be, others only restrict *which way it can move next*. The difference decides how a problem is solved. In the first case we can describe the system with fewer variables and forget the rails; in the second we cannot. This page classifies constraints, counts the freedom they leave, and proves that rolling belongs to the second kind.

## Holonomic constraints

Take $N$ particles with position vectors $\vec r_1,\dots,\vec r_N$, measured in metres in an inertial frame. A constraint is **holonomic** if it can be written as an equation among positions and possibly the time $t$:

$$
f(\vec r_1,\dots,\vec r_N,t)=0 .
$$

A bead on a circular hoop of radius $R$ in the $xy$ plane obeys two of them, $x^2+y^2-R^2=0$ and $z=0$. A rigid rod of length $l$ between two particles gives $|\vec r_1-\vec r_2|^2-l^2=0$.

If $f$ does not contain $t$ explicitly, the constraint is **scleronomic** (fixed). If it does, it is **rheonomic** (moving): a hoop turned by a motor, or a string that is slowly pulled in.

## Counting degrees of freedom

Without constraints, $N$ particles in space need $3N$ numbers to fix their positions. Each independent holonomic equation lets us express one of these numbers in terms of the others. With $k$ independent equations,

$$
n=3N-k
$$

numbers remain. This $n$ is the number of **degrees of freedom**.

- **Dumbbell.** Two masses joined by a rigid rod: $n=3\cdot2-1=5$. Three coordinates locate the centre of mass and two angles give the direction of the rod. Remove the rod and $n$ returns to $6$.
- **Planar double pendulum.** Two masses in a plane, two rods, one fixed pivot: $n=2\cdot2-2=2$, the angles of the rods.
- **Rigid body.** Three particles in a triangle have $9-3=6$. Every further particle adds three coordinates and three independent distances to the first three particles, so $n$ stays $6$ however many particles there are.

The word *independent* matters. Five particles held rigidly have ten mutual distances, but $15-10=5$ is wrong: once nine suitable distances are fixed, the tenth can take only one of two values, one for each side of the plane of three particles on which the last one may sit. It removes no further freedom, and $n=15-9=6$.

## What a constraint does to velocities

If $f=0$ holds at all times, its time derivative along the motion is zero too. By the chain rule,

$$
\sum_{a=1}^{N}\frac{\partial f}{\partial\vec r_a}\cdot\dot{\vec r}_a+\frac{\partial f}{\partial t}=0 .
$$

So every holonomic constraint also restricts velocities. **Example.** A smooth ramp at angle $\alpha=30^\circ$ is pushed horizontally at $u=2\unit{m/s}$, and a ball stays on it. If the ramp rises in the direction of its motion, the ball obeys $f=y-(x-ut)\tan\alpha=0$, which is rheonomic. Differentiating,

$$
\dot y=(\dot x-u)\tan\alpha .
$$

A ball with $\dot x=3\unit{m/s}$ therefore climbs at $\dot y=(3-2)(0.577)=0.577\unit{m/s}$. Both sides are velocities, since $\tan\alpha$ is a pure number. For $\dot x=u$ the ball rides along at constant height, as it should.

A relation among velocities is thus not enough to call a constraint non-holonomic. Here it can be integrated back to the original equation. The question is whether that is always possible.

## Non-holonomic constraints

A constraint that cannot be written as $f(\text{positions},t)=0$ is **non-holonomic**. There are two common kinds.

**Inequalities.** A gas molecule in a spherical container of radius $R$ satisfies $|\vec r|\le R$. It moves freely inside and is constrained only while it touches the wall.

**Velocity relations that cannot be integrated.** The standard example is a coin of radius $R$ rolling without slipping on a table, with its plane kept vertical. Four numbers describe it: the contact point $(x,y)$, the heading $\theta$ and the rolling angle $\varphi$. When the coin turns by $\dd\varphi$, the contact point advances by $R\,\dd\varphi$ along the heading:

$$
\dot x=R\dot\varphi\cos\theta,\qquad \dot y=R\dot\varphi\sin\theta .
$$

Only two velocities, $\dot\varphi$ and $\dot\theta$, can be chosen freely. Yet all four coordinates are needed, because all their values can be reached.

![Left: a bead on a hoop is described by one angle. Centre: seen from above, a coin of radius $R$ starts at $P$, rolls once round loop A (solid) or loop B (dashed), and returns to $P$ with the same heading. Right: the mark on the coin's face, initially at the top, ends a quarter turn away after A and half a turn away after B.](../../../figures/mechanics/lagrangian-mechanics/holonomic-and-rolling-constraints.svg)

## Worked example: rolling round two loops

The figure shows the test. Let the coin have $R=1.00\unit{cm}$ and roll once round a circle of radius $\rho$, traced by its contact point. The path has length $2\pi\rho$, so the coin turns through $\Delta\varphi=2\pi\rho/R$.

- Loop A, $\rho=1.25\unit{cm}$: the path is $7.85\unit{cm}$ long and the coin makes $1.25$ turns.
- Loop B, $\rho=1.50\unit{cm}$: the path is $9.42\unit{cm}$ long and the coin makes $1.50$ turns.

Both times $x$, $y$ and $\theta$ (up to a full turn) come back to their initial values, but the mark on the face does not, and it ends in a different place each time. If $x$, $y$ and $\theta$ fixed $\varphi$, this could not happen.

**A full proof.** Suppose that $f(x,y,\varphi,\theta)$ kept a constant value in every allowed motion. Turning on the spot changes only $\theta$, so $\partial f/\partial\theta=0$ and $f$ does not depend on $\theta$. Rolling then requires

$$
R\cos\theta\,\frac{\partial f}{\partial x}+R\sin\theta\,\frac{\partial f}{\partial y}+\frac{\partial f}{\partial\varphi}=0
$$

for *every* heading $\theta$ at the same point. Adding the cases $\theta=0$ and $\theta=\pi$ gives $\partial f/\partial\varphi=0$. The case $\theta=0$ then gives $\partial f/\partial x=0$, and $\theta=\pi/2$ gives $\partial f/\partial y=0$. So $f$ is a constant and restricts nothing: no such relation exists. Letting $f$ depend on $t$ as well does not help, because the coin may also stand still, which gives $\partial f/\partial t=0$.

## Common mistakes and limits

- **"Rolling is always non-holonomic."** On a straight track the heading is fixed, and $\dot x=R\dot\varphi$ integrates to $x=R\varphi+\text{const}$, a holonomic constraint.
- **Counting coordinates and velocities as one number.** The coin needs four coordinates but has two free velocities. For holonomic systems the two counts agree.
- **Confusing the constraint with its force.** The equation says what is allowed. The force that enforces it, such as a [normal force](../newtonian-dynamics/normal-force.md) or a [tension](../newtonian-dynamics/tension.md), adjusts itself to the motion and is unknown at the start.
- **Taking rigidity literally.** Real rods bend and strings stretch. A constraint is an idealisation, good when the deformation is small compared with the motion of interest.

## Connections

This page starts from [Newton's laws](../newtonian-dynamics/newtons-laws.md), where constraint forces are extra unknowns. Holonomic constraints are removed by choosing $n$ [generalized coordinates](generalized-coordinates.md) that satisfy them automatically. The [virtual work principle](virtual-work-principle.md) and [d'Alembert's principle](dalemberts-principle.md) then eliminate the forces. When the forces are wanted, or the constraint is a non-holonomic relation linear in the velocities, use [constraint forces and Lagrange multipliers](constraint-forces-and-lagrange-multipliers.md).
