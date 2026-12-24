---
id: mechanics/lagrangian-mechanics/dalemberts-principle
title: "D'Alembert's principle"
summary: The statement that constraint forces do no virtual work, leading to equations of motion free of constraint forces.
prerequisites: [mechanics/lagrangian-mechanics/virtual-work-principle]
tags: [virtual-work, constraints, lagrange-equations]
aliases: ["principio di d'Alembert"]
references:
  - title: "D'Alembert's principle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/D%27Alembert%27s_principle"
    license: "CC-BY-SA-4.0"
    note: "Statement, derivation from Newton's law, role of ideal constraints, inertial forces, history (Traité de dynamique, 1743; Lagrange)."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
When a block slides down a smooth wedge, the wedge pushes on it with a force that nobody tells us in advance. D'Alembert's principle is a way of never asking. It tests the motion only with small imagined steps *along* the allowed directions. A smooth surface pushes at right angles to such steps, so its force contributes nothing and drops out. What remains is a balance between the forces we know and the masses times their accelerations. The picture to keep in mind is a projection: Newton's law is projected onto the directions the constraints leave open. This page explains the imagined steps, derives the principle, and applies it to a wedge that is itself accelerating.

## Virtual displacements

A **virtual displacement** $\delta\vec r_a$ is an infinitesimal change of the position of particle $a$ that is compatible with the [constraints](constraints.md) at a *fixed instant* of time, $\delta t=0$. It is a comparison between neighbouring allowed positions, not something that happens.

With [generalized coordinates](generalized-coordinates.md) $q_i$ and positions $\vec r_a(q,t)$, compare it with the real displacement in a time $\dd t$:

$$
\delta\vec r_a=\sum_i\frac{\partial\vec r_a}{\partial q_i}\,\delta q_i,\qquad
\dd\vec r_a=\sum_i\frac{\partial\vec r_a}{\partial q_i}\,\dd q_i+\frac{\partial\vec r_a}{\partial t}\,\dd t .
$$

They differ by the last term, which is there only when the constraints move. The left side of the figure shows why this matters.

![Left: a block on a smooth wedge that moves to the right. The virtual displacement $\delta\vec r$ (solid) is taken with the wedge frozen and is perpendicular to the normal force $\vec N$; the real displacement $\dd\vec r$ (dashed) includes the motion of the wedge and is not. Right: acceleration $\ddot q$ of the block along a $30^\circ$ slope against the acceleration $A$ of the wedge.](../../../figures/mechanics/lagrangian-mechanics/real-and-virtual-displacement.svg)

## Ideal constraints

Split the force on particle $a$ into an applied part $\vec F_a$ and a constraint force $\vec f_a$, both in newtons. The constraints are **ideal** if, for every virtual displacement,

$$
\sum_a\vec f_a\cdot\delta\vec r_a=0 .
$$

This is an assumption about the materials, not a theorem. It holds in the common idealised cases:

- **Smooth surface or wire.** The force is normal to the surface and $\delta\vec r$ lies in it.
- **Rigid rod.** The forces on its two ends are opposite and along the rod. The distance is fixed, so $\delta\vec r_1-\delta\vec r_2$ is perpendicular to the rod, and the two works cancel.
- **Rolling without slipping on a fixed surface.** The contact point has zero virtual displacement, so static friction does no virtual work.

Sliding friction points along the allowed displacement and is not ideal. It must be counted among the applied forces.

Note that ideal constraints may do *real* work. In the figure $\vec N\cdot\dd\vec r>0$: the moving wedge gives energy to the block.

## Derivation of the principle

Newton's second law in an inertial frame, for a particle of mass $m_a$, is $\vec F_a+\vec f_a=m_a\ddot{\vec r}_a$. Move everything to one side, take the scalar product with $\delta\vec r_a$, and add over all particles:

$$
\sum_a\left(\vec F_a-m_a\ddot{\vec r}_a\right)\cdot\delta\vec r_a+\sum_a\vec f_a\cdot\delta\vec r_a=0 .
$$

For ideal constraints the second sum is zero. What is left is **d'Alembert's principle**:

$$
\sum_a\left(\vec F_a-m_a\ddot{\vec r}_a\right)\cdot\delta\vec r_a=0\qquad\text{for every virtual displacement.}
$$

Each term is a force times a length, an energy. The brackets themselves are *not* zero in general, since each equals $-\vec f_a$. Only their projection onto the allowed directions vanishes.

If nothing accelerates, the principle reduces to the [virtual work principle](virtual-work-principle.md) of statics. Reading $-m_a\ddot{\vec r}_a$ as an additional *inertial force*, one can say that a moving system is in balance at each instant. The idea goes back to d'Alembert's *Traité de dynamique* of 1743; Lagrange gave it the form in terms of virtual work.

## One equation per degree of freedom

The $\delta\vec r_a$ are tied together by the constraints, so we may not set each bracket to zero. The $\delta q_i$, however, are independent for holonomic constraints. Substituting,

$$
\sum_i\left[\sum_a\left(\vec F_a-m_a\ddot{\vec r}_a\right)\cdot\frac{\partial\vec r_a}{\partial q_i}\right]\delta q_i=0 .
$$

Choose $\delta q_1\ne0$ and all others zero: the first bracket must vanish. Repeat for each $i$:

$$
\sum_am_a\ddot{\vec r}_a\cdot\frac{\partial\vec r_a}{\partial q_i}=Q_i,\qquad Q_i=\sum_a\vec F_a\cdot\frac{\partial\vec r_a}{\partial q_i},\qquad i=1,\dots,n .
$$

There are $n$ equations for $n$ unknown functions, and no constraint forces. The left side can be written entirely in terms of the kinetic energy; that step gives [Lagrange's equations](lagranges-equations.md) and is carried out there.

## Worked example: an accelerating wedge

A block of mass $m$ rests on a smooth wedge of angle $\alpha$. A machine moves the wedge horizontally with a prescribed position $X(t)$ and acceleration $\ddot X=A$, positive towards the low end of the slope, as in the figure. Let $q$ be the distance of the block down the slope from its top, at height $h$:

$$
\vec r=\big(X(t)+q\cos\alpha,\;h-q\sin\alpha\big),\qquad \frac{\partial\vec r}{\partial q}=(\cos\alpha,\,-\sin\alpha).
$$

The acceleration is $\ddot{\vec r}=(A+\ddot q\cos\alpha,\,-\ddot q\sin\alpha)$ and the applied force is $\vec F=(0,-mg)$. The principle gives

$$
mg\sin\alpha-m\left(A\cos\alpha+\ddot q\cos^2\alpha+\ddot q\sin^2\alpha\right)=0
\quad\Longrightarrow\quad \ddot q=g\sin\alpha-A\cos\alpha .
$$

For $\alpha=30^\circ$, $g=9.81\unit{m/s^2}$ and $A=2\unit{m/s^2}$, $\ddot q=4.905-1.732=3.173\unit{m/s^2}$, the marked point in the figure.

**Limits.** With $A=0$ we recover the [inclined plane](../newtonian-dynamics/inclined-plane.md), $\ddot q=g\sin\alpha$. For $A=g\tan\alpha=5.66\unit{m/s^2}$ the block can stay at rest on the wedge, and for larger $A$ it accelerates up the slope.

**The force, afterwards.** If $\vec N$ is wanted, Newton's law gives it: projecting on the normal $(\sin\alpha,\cos\alpha)$, $N=m(g\cos\alpha+A\sin\alpha)$. For $m=1\unit{kg}$ this is $9.50\unit{N}$.

## A second example: the Atwood machine

Masses $m_1$ and $m_2$ hang from a light string over a frictionless pulley of negligible mass. If $q$ is the distance of $m_1$ below the pulley, $m_2$ hangs at $\ell-q$, with $\ell$ constant. A virtual step moves them by $\delta q$ and $-\delta q$, so the two equal tensions do opposite works and cancel. The principle reads

$$
m_1(g-\ddot q)\,\delta q-m_2(g+\ddot q)\,\delta q=0\quad\Longrightarrow\quad\ddot q=\frac{m_1-m_2}{m_1+m_2}\,g .
$$

For $m_1=3\unit{kg}$ and $m_2=1\unit{kg}$, $\ddot q=4.905\unit{m/s^2}$. Equal masses do not accelerate, and for $m_2\to0$ the first mass falls freely.

## Common mistakes

- **Letting time run in $\delta\vec r$.** With a moving wedge this would bring $\vec N$ back in.
- **Using relative accelerations.** $\ddot{\vec r}_a$ is measured in an inertial frame. Writing $m\ddot q$ alone would lose the $A\cos\alpha$ term.
- **Counting the inertial force twice.** Either write $-m\ddot{\vec r}$ with the full inertial acceleration, or work in the frame of the wedge with a [fictitious force](../kinematics/fictitious-forces.md), not both.
- **Setting each particle's bracket to zero.** That is allowed only for a free particle.

## Connections

The principle extends [virtual work](virtual-work-principle.md) from statics to dynamics and leads to [Lagrange's equations](lagranges-equations.md). The [principle of least action](principle-of-least-action.md) reaches the same equations from whole paths instead of instants. When friction or the constraint forces themselves matter, see the [Rayleigh dissipation function](rayleigh-dissipation-function.md) and [Lagrange multipliers](constraint-forces-and-lagrange-multipliers.md).
