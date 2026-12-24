---
id: mechanics/lagrangian-mechanics/lagranges-equations
title: "Lagrange's equations"
summary: "The Euler-Lagrange equations of motion from D'Alembert's principle, with worked examples."
prerequisites: [mechanics/lagrangian-mechanics/dalemberts-principle]
tags: [analytical-mechanics, lagrangian]
aliases: [equazioni di Lagrange]
references:
  - title: "Lagrangian mechanics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lagrangian_mechanics"
    license: "CC-BY-SA-4.0"
    note: "Route from d'Alembert's principle to Lagrange's equations; pendulum on a movable support as an example with a cyclic coordinate."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Newton's method asks for every force on every body, including the ones that merely hold things together. **Lagrange's equations** ask for something simpler: how much kinetic energy the system has, and how its potential energy depends on position. From these two scalars, written in whatever [generalized coordinates](generalized-coordinates.md) suit the problem, a fixed recipe of derivatives produces the equations of motion. The picture to keep in mind is a machine with one slot for energies and one output per degree of freedom. This page derives the recipe, explains its less familiar term, and uses it on a system where Newton's method would need an unknown rod force.

## The equations

Consider a system with $n$ degrees of freedom, holonomic ideal constraints, and independent coordinates $q_1,\dots,q_n$. Let $T(q,\dot q,t)$ be its kinetic energy, in joules, measured in an inertial frame. Let $Q_j$ be the generalized force for $q_j$, defined so that the applied forces do work $\sum_jQ_j\,\delta q_j$ in a small displacement at fixed time. Then

$$
\frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j}=Q_j,\qquad j=1,\dots,n .
$$

If all applied forces derive from a potential energy $U(q,t)$, then $Q_j=-\partial U/\partial q_j$. Since $U$ does not contain $\dot q_j$, it can be moved under both derivatives. With the **Lagrangian** $L=T-U$,

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j}-\frac{\partial L}{\partial q_j}=0 .
$$

In the partial derivatives $q_j$ and $\dot q_j$ count as separate variables. The derivative $\dd/\dd t$ is taken afterwards, along the motion, and acts on everything that changes.

**Units.** Every term has the units of energy divided by those of $q_j$: newtons for a length, newton metres for an angle.

## Derivation from d'Alembert's principle

For positions $\vec r_i(q,t)$ of particles of mass $m_i$, [d'Alembert's principle](dalemberts-principle.md) gives one equation per coordinate,

$$
\sum_im_i\ddot{\vec r}_i\cdot\frac{\partial\vec r_i}{\partial q_j}=Q_j .
$$

We must express the left side through $T=\sum_i\tfrac12m_i\,\dot{\vec r}_i\cdot\dot{\vec r}_i$. Two identities do it. Start from the chain rule,

$$
\dot{\vec r}_i=\sum_k\frac{\partial\vec r_i}{\partial q_k}\dot q_k+\frac{\partial\vec r_i}{\partial t} .
$$

**First identity.** The coefficients depend on $q$ and $t$ but not on $\dot q$, so differentiating with respect to $\dot q_j$ leaves $\partial\dot{\vec r}_i/\partial\dot q_j=\partial\vec r_i/\partial q_j$.

**Second identity.** Differentiate the same expression with respect to $q_j$, and compare it with the total time derivative of $\partial\vec r_i/\partial q_j$. Because mixed partial derivatives commute, both are

$$
\frac{\dd}{\dd t}\frac{\partial\vec r_i}{\partial q_j}=\sum_k\frac{\partial^2\vec r_i}{\partial q_k\,\partial q_j}\dot q_k+\frac{\partial^2\vec r_i}{\partial t\,\partial q_j}=\frac{\partial\dot{\vec r}_i}{\partial q_j} .
$$

Now use the product rule backwards and insert the identities:

$$
\begin{aligned}
\sum_im_i\ddot{\vec r}_i\cdot\frac{\partial\vec r_i}{\partial q_j}
&=\frac{\dd}{\dd t}\Big(\sum_im_i\dot{\vec r}_i\cdot\frac{\partial\vec r_i}{\partial q_j}\Big)-\sum_im_i\dot{\vec r}_i\cdot\frac{\dd}{\dd t}\frac{\partial\vec r_i}{\partial q_j}\\
&=\frac{\dd}{\dd t}\Big(\sum_im_i\dot{\vec r}_i\cdot\frac{\partial\dot{\vec r}_i}{\partial\dot q_j}\Big)-\sum_im_i\dot{\vec r}_i\cdot\frac{\partial\dot{\vec r}_i}{\partial q_j}\\
&=\frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_j}-\frac{\partial T}{\partial q_j} .
\end{aligned}
$$

Setting this equal to $Q_j$ gives Lagrange's equations.

The derivation used three assumptions: the constraint forces are ideal, the coordinates are independent, and the velocities come from an inertial frame. The coordinates themselves may be moving, since the term $\partial\vec r_i/\partial t$ was kept throughout. A bead on a rotating wire therefore needs no special treatment.

## What the second term means

In Cartesian coordinates $T=\tfrac12m(\dot x^2+\dot y^2)$ does not depend on position, $\partial T/\partial x=0$, and the equations are Newton's: $m\ddot x=-\partial U/\partial x$. In curved coordinates the unit of length per unit of $q$ changes from place to place, and $\partial T/\partial q_j$ accounts for it. In plane polar coordinates $T=\tfrac12m(\dot r^2+r^2\dot\theta^2)$, and the $r$ equation is

$$
m\ddot r-mr\dot\theta^2=-\frac{\partial U}{\partial r} .
$$

The term $mr\dot\theta^2$ came out without any analysis of accelerations in [polar coordinates](../kinematics/kinematics-in-polar-coordinates.md). For $m=0.5\unit{kg}$, $r=2\unit{m}$ and $\dot\theta=3\unit{rad/s}$ it is $9\unit{N}$, the inward force needed for a circle.

## The recipe

1. Choose independent coordinates that satisfy the constraints automatically.
2. Write the positions, differentiate them, and form $T$ in an inertial frame.
3. Write $U$ in the same coordinates and form $L=T-U$.
4. Apply the equation to each coordinate, and solve.

## Worked example: a pendulum on a sliding block

A block of mass $M$ slides without friction on a horizontal rail, at position $x$. A bob of mass $m$ hangs from it on a light rod of length $\ell$, at angle $\theta$ from the vertical. The bob is at $(x+\ell\sin\theta,\,-\ell\cos\theta)$, so its velocity is $(\dot x+\ell\dot\theta\cos\theta,\;\ell\dot\theta\sin\theta)$. Squaring and adding the block,

$$
L=\tfrac12(M+m)\dot x^2+m\ell\,\dot x\dot\theta\cos\theta+\tfrac12m\ell^2\dot\theta^2+mg\ell\cos\theta .
$$

**The $x$ equation.** $L$ does not contain $x$, so it is a [cyclic coordinate](cyclic-coordinates.md) and $\partial L/\partial\dot x$ is constant. It is the total horizontal momentum:

$$
(M+m)\dot x+m\ell\dot\theta\cos\theta=\text{const}.
$$

**The $\theta$ equation.** Here $\partial L/\partial\dot\theta=m\ell\dot x\cos\theta+m\ell^2\dot\theta$, whose time derivative contains $-m\ell\dot x\dot\theta\sin\theta$. The same term appears in $\partial L/\partial\theta$ and cancels, leaving

$$
m\ell^2\ddot\theta+m\ell\ddot x\cos\theta+mg\ell\sin\theta=0 .
$$

**Small swings.** Put $\cos\theta\approx1$, $\sin\theta\approx\theta$ and drop products of small quantities. The first equation gives $\ddot x=-m\ell\ddot\theta/(M+m)$. In the second, $\ddot\theta$ is then multiplied by $m\ell^2\big(1-\tfrac{m}{M+m}\big)=m\ell^2\tfrac{M}{M+m}$, so $\ddot\theta=-\omega^2\theta$ with

$$
\omega^2=\frac g\ell\left(1+\frac mM\right).
$$

**Numbers.** For $\ell=1\unit{m}$, $M=1\unit{kg}$, $m=0.5\unit{kg}$ and $g=9.81\unit{m/s^2}$: $\omega=3.836\unit{rad/s}$ and the period is $1.638\unit{s}$, against $2.006\unit{s}$ with the block clamped.

![Left: a block of mass $M$ on a rail at position $x$ carries a pendulum of mass $m$ and length $\ell$ at angle $\theta$. Right: $\theta$ against time after release from rest at 20 degrees, for the numbers in the text, from the full equations. With the block free (solid) the pendulum swings faster than with the block clamped (dashed).](../../../figures/mechanics/lagrangian-mechanics/pendulum-on-sliding-block.svg)

**Reading the result.** While the bob swings one way the block slides the other way, so the light rod turns about a point between them that stays nearly still. The pendulum behaves as if it were shorter, with length $\ell M/(M+m)=0.667\unit{m}$. The rod force, which Newton's method would introduce for both bodies and then eliminate, was never mentioned.

The curves in the figure solve the full equations for a $20^\circ$ release. Their periods, $1.675$ and $2.021\unit{s}$, are slightly longer than the small-swing values, as for any [large-amplitude pendulum](../oscillations/large-amplitude-pendulum.md). Released from rest, the centre of mass cannot move horizontally, so the block recoils by $\tfrac{m}{M+m}\,2\ell\sin20^\circ=0.228\unit{m}$ in each half swing.

**Limits.** For $M\to\infty$ the block does not move and $\omega^2\to g/\ell$, the [simple pendulum](../oscillations/simple-pendulum.md). For $M\ll m$ the light block shuttles quickly over an almost motionless bob and $\omega$ grows without bound.

## Common mistakes and limits

- **Forgetting that $\dd/\dd t$ is total.** In the example, $\cos\theta$ in $\partial L/\partial\dot\theta$ must also be differentiated.
- **Using velocities relative to a moving support.** Taking $\tfrac12m\ell^2\dot\theta^2$ as the bob's kinetic energy loses the coupling to the block.
- **Substituting a conservation law into $L$.** Use it in the equations of motion, not before the derivatives are taken.
- **Friction.** It has no potential $U(q,t)$. Keep it as a $Q_j$ on the right-hand side, or use the [Rayleigh dissipation function](rayleigh-dissipation-function.md). Magnetic forces fit with a [velocity-dependent potential](velocity-dependent-potentials.md).

## Connections

The equations are the [Euler-Lagrange equations](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md) of the action, which is the content of the [principle of least action](principle-of-least-action.md). They lead to the [energy function](energy-function.md), to [Noether's theorem](noethers-theorem.md), and, after a Legendre transform, to [Hamilton's equations](../hamiltonian-mechanics/hamiltons-equations.md). Constraint forces, absent here, are recovered with [Lagrange multipliers](constraint-forces-and-lagrange-multipliers.md).
