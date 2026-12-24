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
Does a loaded mechanism stay where it is? The direct way to answer is to write the forces on every part, including the unknown pushes of hinges, rods and floors, and then to eliminate the unknowns one by one. The **principle of virtual work** skips them. Imagine nudging the mechanism by a tiny amount, in a way its joints allow, and add up the work the known forces would do. If the total is zero for every such nudge, the mechanism is in equilibrium. The picture to keep in mind is a seesaw: a small tilt lowers one child and raises the other, and it balances when the work gained on one side equals the work spent on the other. This page states the principle, proves it, and uses it to find the force in the screw of a car jack.

## Virtual displacements and ideal constraints

Let particle $i$ have position $\vec r_i$, in metres. A **virtual displacement** $\delta\vec r_i$ is an infinitesimal change of position that respects the [constraints](constraints.md) at a fixed instant. It is a comparison between two neighbouring positions, not a motion, and no time passes in it.

Split the force on each particle, in newtons, into an *applied* part $\vec F_i$, such as weights, springs or a pushing hand, and a *constraint* part $\vec R_i$, which the rods, surfaces and hinges supply. The constraints are **ideal** if their forces do no total work in any virtual displacement:

$$
\sum_i\vec R_i\cdot\delta\vec r_i = 0 .
$$

A smooth surface pushes at right angles to the displacements it allows. In a rigid rod the works at the two ends cancel. A string that stays taut and rolling without slipping on a fixed surface are ideal too. Sliding friction is not, and must be counted among the applied forces. [D'Alembert's principle](dalemberts-principle.md) looks at surfaces, rods and rolling one by one.

## The principle

**Statement.** Take a system with ideal constraints that are fixed in time and allow every small displacement to be reversed. If it is placed at rest, it stays at rest if and only if the total virtual work of the applied forces, in joules, vanishes for every virtual displacement:

$$
\delta W = \sum_i\vec F_i\cdot\delta\vec r_i = 0 .
$$

**Equilibrium implies zero work.** In equilibrium the total force on each particle is zero, $\vec F_i + \vec R_i = 0$. Take the scalar product with $\delta\vec r_i$ and add over the particles. The constraint forces drop out because they are ideal, and $\delta W = 0$ remains.

**Zero work implies equilibrium.** Suppose that $\delta W = 0$ for every virtual displacement, but the system starts to move. Then some acceleration $\vec a_i$ is not zero. Starting from rest, in a short time $\tau$ each particle moves by $\tfrac12\vec a_i\tau^2$, to lowest order. Because the constraints are fixed, this is an allowed displacement, so we may choose $\delta\vec r_i = \tfrac12\vec a_i\tau^2$. Newton's law $\vec F_i + \vec R_i = m_i\vec a_i$, with $m_i$ the mass, gives

$$
\sum_i(\vec F_i + \vec R_i)\cdot\delta\vec r_i = \tfrac12\tau^2\sum_im_i|\vec a_i|^2 > 0 .
$$

But the left side is $\delta W + 0 = 0$. The contradiction shows that all accelerations vanish. $\blacksquare$

## In generalized coordinates

Describe the system by independent [generalized coordinates](generalized-coordinates.md) $q_1,\dots,q_n$. Then $\delta\vec r_i = \sum_j(\partial\vec r_i/\partial q_j)\,\delta q_j$, and collecting the terms with each $\delta q_j$ gives

$$
\delta W = \sum_jQ_j\,\delta q_j, \qquad Q_j = \sum_i\vec F_i\cdot\frac{\partial\vec r_i}{\partial q_j} .
$$

$Q_j$ is the **generalized force**: in newtons if $q_j$ is a length, in newton metres (a torque) if it is an angle. The $\delta q_j$ are independent, so we may vary one at a time. Equilibrium therefore means

$$
Q_j = 0 \quad\text{for every } j,
$$

one equation per degree of freedom, however many parts the mechanism has. If the forces come from a potential energy $U$, then $Q_j = -\partial U/\partial q_j$, and equilibrium is a stationary point of $U$. Whether it is a minimum, and so stable, is a further question, treated in [stability of equilibrium](../work-and-energy/stability-of-equilibrium.md).

## Worked example: a car jack

A scissor jack is a rhombus of four light bars of length $a$, hinged at the corners. The bottom corner stands on the ground and the top one carries a load $W$. A horizontal screw joins the two side corners and pulls each of them inwards with force $F$. What is $F$ when the bars make an angle $\theta$ with the horizontal?

There is one degree of freedom, $\theta$. The top is at height $y = 2a\sin\theta$ and the right corner at distance $x = a\cos\theta$ from the centre line. For a step $\delta\theta$,

$$
\delta y = 2a\cos\theta\,\delta\theta, \qquad \delta x = -a\sin\theta\,\delta\theta .
$$

The load pushes down while the top rises, so its work is $-W\,\delta y$. At each side the screw pulls inwards and the corner moves inwards, so the two together do $-2F\,\delta x$. Setting the sum to zero,

$$
\left(-2Wa\cos\theta + 2Fa\sin\theta\right)\delta\theta = 0 \quad\Longrightarrow\quad F = W\cot\theta .
$$

![Left: a scissor jack in two neighbouring positions. When the angle grows, the load rises by δy and each end of the screw moves inwards by δx; the step is drawn large. Right: the screw force in units of the load falls as the jack opens: 1.73 at 30 degrees, 1 at 45 degrees, 0.58 at 60 degrees.](../../../figures/mechanics/lagrangian-mechanics/scissor-jack.svg)

**Numbers.** A car puts $W = 4000\unit{N}$ on the jack. At $\theta = 30^\circ$ the screw carries $F = 6930\unit{N}$; at $60^\circ$, only $2310\unit{N}$. The forces in the bars and at the hinges never appeared.

The same idea gives the torque on the crank. If one turn shortens the screw by $p = 2.0\unit{mm}$, a crank torque $\tau$ does the work $2\pi\tau$ in that turn, and without friction $2\pi\tau = Fp$. At $30^\circ$, $\tau = 2.2\unit{N\,m}$. The car rises by $p\cot\theta = 3.46\unit{mm}$ in that turn, which costs $4000\times0.00346 = 13.9\unit{J}$, equal to $2\pi\tau$. Friction in a real screw thread is large, so a real crank is much harder to turn.

**Limits.** As $\theta\to0$ the force grows without bound: a nearly flat jack cannot start to lift. As $\theta\to90^\circ$ it goes to zero, since the bars alone support the load.

## Two shorter examples

**Lever.** Forces $F_a$ and $F_b$ act at distances $a$ and $b$ on the two sides of a fulcrum. A turn $\delta\theta$ moves the ends by $a\,\delta\theta$ and $b\,\delta\theta$ in opposite senses, so $\delta W = (F_aa - F_bb)\,\delta\theta = 0$ and $F_aa = F_bb$. The force at the fulcrum does no work because its point does not move.

**Ladder.** A ladder of weight $W$ and length $\ell$ leans on a smooth wall at angle $\theta$ to a smooth floor, held by a horizontal force $F$ at its foot, directed towards the wall. Its centre is at height $\tfrac{\ell}{2}\sin\theta$ and its foot at distance $\ell\cos\theta$ from the wall. When $\theta$ grows, the centre rises and the foot moves with $F$:

$$
\delta W = \left(-W\tfrac{\ell}{2}\cos\theta + F\ell\sin\theta\right)\delta\theta = 0 \quad\Longrightarrow\quad F = \tfrac12W\cot\theta .
$$

For $W = 120\unit{N}$ and $\theta = 75^\circ$ this is $16\unit{N}$. Torques and forces give the same result in [static equilibrium](../angular-momentum/static-equilibrium.md), where friction at the floor plays the part of $F$.

## Common mistakes and limits

- **Losing a sign.** The work is the scalar product of force and displacement. Write each position as a function of the coordinate and differentiate, and the signs take care of themselves.
- **Forgetting friction.** If a joint or a floor rubs, its friction does virtual work and belongs in $\delta W$.
- **Setting every $\vec F_i\cdot\delta\vec r_i$ to zero.** Only the sum vanishes. In the jack, load and screw do equal and opposite works.
- **One-sided constraints.** A book on a table can be lifted but not pushed down, so its displacements are not all reversible. Equilibrium then requires $\delta W \le 0$ for the allowed ones: lifting the book does negative work, and the book stays.
- **Wanting the hinge forces.** The principle hides them. To find one, imagine that constraint released, treat its force as applied, and allow the corresponding displacement.

## Connections

The page needs only [generalized coordinates](generalized-coordinates.md). The trade of force against distance in [simple machines](../work-and-energy/simple-machines.md) is the principle in an early form. Adding the terms $-m_i\ddot{\vec r}_i$ to the applied forces extends it from rest to motion: that is [D'Alembert's principle](dalemberts-principle.md), from which [Lagrange's equations](lagranges-equations.md) follow. When the constraint forces themselves are wanted, [Lagrange multipliers](constraint-forces-and-lagrange-multipliers.md) recover them in a systematic way.
