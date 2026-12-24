---
id: mechanics/lagrangian-mechanics/cyclic-coordinates
title: "Cyclic coordinates"
summary: "Coordinates absent from the Lagrangian and their conserved conjugate momenta."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, conservation-laws]
aliases: [coordinate cicliche, coordinate ignorabili]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Slide a puck across a perfectly uniform sheet of ice and nothing distinguishes one place from another, so nothing can change its momentum along the ice. In Lagrangian mechanics this kind of indifference can be seen on the page: if a coordinate does not appear in the Lagrangian, a momentum is conserved, and one equation of motion is solved before starting. Such a coordinate is called **cyclic**, or **ignorable**. The name comes from angles of rotation, the most common example. This page proves the statement, shows how to use it to remove a variable from a problem, and points out the trap that waits there.

## Generalized momentum

Let $L(q,\dot q,t)$ be the Lagrangian, in joules, of a system with generalized coordinates $q_1,\dots,q_n$. The **generalized momentum** conjugate to $q_j$ is

$$
p_j = \frac{\partial L}{\partial\dot q_j} .
$$

What it is depends on the coordinate. Take a particle of mass $m$ in a potential $U$ that does not depend on velocity.

- For a Cartesian coordinate, $L = \tfrac12m\dot x^2 + \dots$ gives $p_x = m\dot x$, the ordinary momentum.
- For the polar angle, $L = \tfrac12m(\dot r^2 + r^2\dot\theta^2) - U$ gives $p_\theta = mr^2\dot\theta$, the [angular momentum](../angular-momentum/angular-momentum.md) about the origin.

**Units.** $p_j\dot q_j$ is always an energy. So $p_j$ is in $\mathrm{kg\,m/s}$ if $q_j$ is a length, and in $\mathrm{kg\,m^2/s}$ if it is an angle.

## The conservation law

A coordinate $q_j$ is **cyclic** if $L$ does not contain it, that is $\partial L/\partial q_j = 0$. Its velocity $\dot q_j$ may, and normally does, appear.

**Statement.** For a system whose motion follows from $L$ alone, the momentum conjugate to a cyclic coordinate is constant.

**Proof.** [Lagrange's equation](lagranges-equations.md) for $q_j$ is

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j} = 0 \quad\Longrightarrow\quad \dot p_j = \frac{\partial L}{\partial q_j} = 0 . \qquad\blacksquare
$$

If there are also forces that are not contained in $L$, with generalized component $Q_j$, the same line reads $\dot p_j = Q_j$. Friction, for instance, spoils the conservation law even though $q_j$ is missing from $L$.

The gain is real. An equation of second order in time has been replaced by $p_j = \text{const}$, which is of first order, and the constant is known from the initial conditions.

## Worked example: a puck tied to a hanging mass

A puck of mass $m = 0.20\unit{kg}$ slides without friction on a horizontal table. A light string runs from it through a small hole and carries a mass $M = 0.30\unit{kg}$ that hangs below. Let $r$ and $\theta$ be the polar coordinates of the puck about the hole. When $r$ grows by some amount the hanging mass rises by the same amount, so its speed is $|\dot r|$ and its potential energy is $Mgr$ plus a constant. Hence

$$
L = \tfrac12(m + M)\,\dot r^2 + \tfrac12mr^2\dot\theta^2 - Mgr .
$$

The angle does not appear: $\theta$ is cyclic, and

$$
p_\theta = mr^2\dot\theta = \text{const} .
$$

The equation for $r$ is

$$
(m + M)\,\ddot r = mr\dot\theta^2 - Mg = \frac{p_\theta^2}{mr^3} - Mg .
$$

In the last step $\dot\theta = p_\theta/(mr^2)$ was used, and the angle has disappeared: one equation is left for one unknown.

**Numbers.** Start at $r_0 = 0.50\unit{m}$ with a purely tangential velocity of $1.5\unit{m/s}$. Then $p_\theta = 0.20\cdot0.50\cdot1.5 = 0.150\unit{kg\,m^2/s}$. The first term on the right is $0.90\unit{N}$ and the weight is $2.94\unit{N}$, so $\ddot r = -4.1\unit{m/s^2}$ and the puck is drawn inwards. The first term grows as $1/r^3$. It balances the weight at $r = 0.337\unit{m}$, the radius of a possible circular orbit, and beyond that point it slows the fall.

![Left: path of the puck on the table, computed from the equations in the text, over one full in-and-out oscillation. It turns back at 0.24 m, where the dots, equally spaced in time, are farthest apart. Right: the effective potential energy of the radial motion (solid), with the energy 1.70 J and its two turning points. The dashed curve is what one gets by putting the conserved momentum into the Lagrangian itself: it has no inner turning point.](../../../figures/mechanics/lagrangian-mechanics/puck-and-hanging-mass.svg)

The puck turns back at $r = 0.237\unit{m}$. There $\dot\theta = p_\theta/(mr^2) = 13.3\unit{rad/s}$, against $3.0\unit{rad/s}$ at the start, and the speed is $3.16\unit{m/s}$.

**Check with energy.** The kinetic energy of the puck has grown from $0.225$ to $0.998\unit{J}$, by $0.773\unit{J}$. The hanging mass has come down by $0.263\unit{m}$ and has released $0.30\cdot9.81\cdot0.263 = 0.773\unit{J}$.

## Removing the coordinate: the Routhian

It is tempting to put $\dot\theta = p_\theta/(mr^2)$ straight into $L$. The rotational term becomes $+p_\theta^2/(2mr^2)$, and Lagrange's equation for $r$ then gives $-p_\theta^2/(mr^3)$: the wrong sign. The puck would be drawn into the hole, as the dashed curve in the figure shows. The reason is that $\partial L/\partial r$ means "vary $r$ with $\dot\theta$ fixed", and after the substitution it is $p_\theta$ that is held fixed.

The correct function to use is the **Routhian**. For one cyclic coordinate $\theta$,

$$
R(r,\dot r) = L - p_\theta\dot\theta, \qquad\text{with } \dot\theta \text{ expressed through } p_\theta .
$$

To see that it works, differentiate with respect to $r$ at fixed $p_\theta$, remembering that $\dot\theta$ now depends on $r$:

$$
\frac{\partial R}{\partial r} = \frac{\partial L}{\partial r} + \frac{\partial L}{\partial\dot\theta}\,\frac{\partial\dot\theta}{\partial r} - p_\theta\,\frac{\partial\dot\theta}{\partial r} = \frac{\partial L}{\partial r} ,
$$

because $\partial L/\partial\dot\theta = p_\theta$. The same cancellation gives $\partial R/\partial\dot r = \partial L/\partial\dot r$. So $R$ obeys Lagrange's equation for $r$ and acts as the Lagrangian of a problem with one degree of freedom fewer. For the puck,

$$
R = \tfrac12(m + M)\,\dot r^2 - \left(\frac{p_\theta^2}{2mr^2} + Mgr\right) .
$$

The bracket is an [effective potential](../gravitation-and-central-forces/effective-potential.md), the solid curve in the figure, and the motion of $r$ can be read from it as from any [energy diagram](../work-and-energy/energy-diagrams.md). Once $r(t)$ is known, the angle follows from one more integration, $\theta(t) = \theta_0 + \int p_\theta/(mr^2)\,\dd t$.

## It depends on the choice of coordinates

Whether a coordinate is cyclic is a property of the description, not only of the system. A free particle in the plane has two cyclic coordinates in Cartesian form, $x$ and $y$. In polar form only $\theta$ is cyclic, and the conservation of $m\dot x$ is still true but hidden. The practical rule is to choose coordinates that follow the symmetry of the problem: an angle about the axis of a rotationally symmetric system, or a position along the direction in which nothing changes.

One cyclic angle also gives only one component of a vector. In spherical coordinates with a central force, only the azimuth $\varphi$ is cyclic and gives $L_z$. The other two components of the angular momentum are conserved as well, but no missing coordinate announces it.

Some useful cases are:

| System | cyclic | conserved |
|---|---|---|
| free particle | $x, y, z$ | all of $m\vec v$ |
| central force in a plane | $\theta$ | angular momentum |
| [pendulum on a sliding block](lagranges-equations.md) | block position | total horizontal momentum |
| [symmetric top](../rigid-body/symmetric-top.md) | $\phi$, $\psi$ | two components of the angular momentum |

## Common mistakes

- **"Cyclic means that the coordinate is constant."** The *momentum* is constant. For the puck, $\theta$ keeps growing, and even $\dot\theta$ changes, because $r$ does.
- **"The conserved momentum is always $m\dot q$."** For a charge $q$ in a uniform magnetic field $B$ along $z$, with vector potential $A_y = Bx$, the coordinate $y$ is cyclic and what is conserved is $m\dot y + qBx$, not $m\dot y$: see [velocity-dependent potentials](velocity-dependent-potentials.md).
- **Overlooking the coordinate in $T$.** In polar coordinates $r$ is not cyclic even for a free particle, because $T$ contains $r^2\dot\theta^2$.
- **Substituting into $L$.** Use the conserved momentum in the equations of motion, or go through the Routhian.

## Connections

This page needs only [Lagrange's equations](lagranges-equations.md). A cyclic coordinate is the simplest case of a symmetry, since shifting $q_j$ leaves $L$ unchanged, and [Noether's theorem](noethers-theorem.md) extends the result to symmetries that no single coordinate displays. When it is the time that is missing from $L$, the conserved quantity is the [energy function](energy-function.md). The search for coordinates in which *everything* is cyclic leads to [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md).
