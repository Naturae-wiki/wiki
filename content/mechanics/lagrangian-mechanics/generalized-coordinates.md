---
id: mechanics/lagrangian-mechanics/generalized-coordinates
title: Generalized coordinates
summary: Independent variables that describe the configuration of a constrained system.
prerequisites: [mechanics/lagrangian-mechanics/constraints]
tags: [generalized-coordinates, configuration-space, lagrangian]
aliases: [coordinate generalizzate, coordinate lagrangiane]
references:
  - title: "Generalized coordinates"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Generalized_coordinates"
    license: "CC-BY-SA-4.0"
    note: "Definition, number equal to the degrees of freedom, generalized force as coefficient of the virtual work."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
To say where a pendulum is, nobody gives the $x$ and $y$ of the bob and adds that $x^2+y^2$ must equal the length squared. One angle says it all. Generalized coordinates carry this common sense over to every mechanical system: they are any set of independent numbers that together fix the position of every part. They may be lengths, angles, arc lengths or amplitudes of vibration, and they need not all be of the same kind. The picture to keep in mind is that the whole system, however many parts it has, becomes a single point moving in an abstract space with one axis per number. This page shows how velocities, kinetic energy and forces are translated into that language.

## Definition

A system of $N$ particles with $k$ independent [holonomic constraints](constraints.md) has $n=3N-k$ degrees of freedom. A set of **generalized coordinates** $q_1,\dots,q_n$ consists of $n$ independent variables that determine every position vector, possibly with the help of the time $t$:

$$
\vec r_a=\vec r_a(q_1,\dots,q_n,t),\qquad a=1,\dots,N .
$$

Whatever values the $q_i$ take, the constraints are satisfied; that is the point of the choice. The rates $\dot q_i=\dd q_i/\dd t$ are the **generalized velocities**. If $q_i$ is an angle, $\dot q_i$ is in $\mathrm{rad/s}$, not $\mathrm{m/s}$.

A set of coordinates must pass two tests. It must be *complete*: fixing all the $q_i$ leaves nothing free to move. And it must be *independent*: with all the others held still, each $q_i$ can still be changed on its own without breaking a constraint.

The choice is never unique. For a pendulum the angle $\theta$, the arc length $s=l\theta$, or any smooth function $u(\theta)$ with $u'(\theta)\ne0$ will do. A good choice follows the symmetry of the problem.

## Configuration space

The values $(q_1,\dots,q_n)$ are the coordinates of a point in an $n$-dimensional **configuration space**, and a motion is a curve in it. Its overall shape can differ from ordinary flat space. A planar double pendulum has two angles $\theta_1$ and $\theta_2$. Since $180^\circ$ and $-180^\circ$ are the same direction, the opposite edges of the square of angles in the figure must be glued together, which makes a *torus*, the surface of a ring.

![Left: a double pendulum moving from configuration A (solid) to B (dashed), with intermediate positions in grey; both angles are measured from the downward vertical. Right: the same motion as a curve in the space of the two angles. Edges drawn alike are the same set of configurations, so all four corners (squares) are one point, with both rods pointing up.](../../../figures/mechanics/lagrangian-mechanics/double-pendulum-configuration-space.svg)

One point on the right replaces the whole drawing on the left. The four Cartesian coordinates of the two bobs are not needed, and neither are the two rod constraints.

## Velocities and kinetic energy

Both $q_i$ and $t$ change along a motion, so the chain rule gives the velocity of particle $a$,

$$
\dot{\vec r}_a=\sum_{i=1}^{n}\frac{\partial\vec r_a}{\partial q_i}\,\dot q_i+\frac{\partial\vec r_a}{\partial t} .
$$

The last term is the velocity the particle has when all $q_i$ are held fixed; it is present only if the constraints or the coordinates themselves move. Suppose first that it is absent. Insert the sum into $T=\sum_a\tfrac12m_a\,\dot{\vec r}_a\cdot\dot{\vec r}_a$, with $m_a$ the mass of particle $a$, using one index for each factor:

$$
T=\tfrac12\sum_{i,j}M_{ij}(q)\,\dot q_i\dot q_j,\qquad M_{ij}=\sum_a m_a\,\frac{\partial\vec r_a}{\partial q_i}\cdot\frac{\partial\vec r_a}{\partial q_j} .
$$

The symmetric table $M_{ij}$ is the **mass matrix**. It plays the part that the mass plays for a single particle, and an off-diagonal entry means that two coordinates are coupled through the motion: changing one velocity affects how much energy the other carries. It generally depends on the configuration, and its entries have the units that make each term an energy: for two angles, $\mathrm{kg\,m^2}$.

If $\partial\vec r_a/\partial t\ne0$, the square also produces terms linear in $\dot q$ and terms without $\dot q$. For a bead at distance $q$ along a straight horizontal rod turned at a constant rate $\Omega$, $x=q\cos\Omega t$ and $y=q\sin\Omega t$ give $T=\tfrac12m(\dot q^2+\Omega^2q^2)$. The second term is there even when the bead is at rest on the rod.

## Generalized forces

Move the coordinates by small amounts $\delta q_i$ at fixed time. The particles move by $\delta\vec r_a=\sum_i(\partial\vec r_a/\partial q_i)\,\delta q_i$, and the applied forces $\vec F_a$ do the work

$$
\delta W=\sum_a\vec F_a\cdot\delta\vec r_a=\sum_iQ_i\,\delta q_i,\qquad Q_i=\sum_a\vec F_a\cdot\frac{\partial\vec r_a}{\partial q_i} .
$$

The coefficient $Q_i$ is the **generalized force** belonging to $q_i$. Only the product $Q_i\,\delta q_i$ has to be an energy: $Q_i$ is a force in newtons if $q_i$ is a length and a torque in newton metres if $q_i$ is an angle. If the forces come from a potential energy $V(\vec r_1,\dots,\vec r_N)$, then $\vec F_a=-\nabla_aV$, and the chain rule gives

$$
Q_i=-\sum_a\nabla_aV\cdot\frac{\partial\vec r_a}{\partial q_i}=-\frac{\partial V}{\partial q_i} .
$$

**Example.** A pendulum bob of mass $m$ on a rod of length $l$ has $V=-mgl\cos\theta$, so $Q_\theta=-mgl\sin\theta$, the torque of the weight about the pivot. For small $\theta$ it is $-mgl\,\theta$, the linear restoring torque of a [simple pendulum](../oscillations/simple-pendulum.md).

## Worked example: the double pendulum

Let the rods have lengths $l_1,l_2$ and the bobs masses $m_1,m_2$, with $y$ pointing up from the pivot. Then

$$
\begin{aligned}
x_1&=l_1\sin\theta_1, & y_1&=-l_1\cos\theta_1,\\
x_2&=x_1+l_2\sin\theta_2, & y_2&=y_1-l_2\cos\theta_2 .
\end{aligned}
$$

Differentiating, squaring and adding, the first bob has $v_1^2=l_1^2\dot\theta_1^2$. For the second, the cross terms contain $\cos\theta_1\cos\theta_2+\sin\theta_1\sin\theta_2=\cos(\theta_1-\theta_2)$, so

$$
T=\tfrac12(m_1+m_2)l_1^2\dot\theta_1^2+m_2l_1l_2\cos(\theta_1-\theta_2)\,\dot\theta_1\dot\theta_2+\tfrac12m_2l_2^2\dot\theta_2^2 .
$$

Take $m_1=1.0\unit{kg}$, $m_2=0.5\unit{kg}$, $l_1=0.4\unit{m}$, $l_2=0.3\unit{m}$, and configuration A of the figure, $\theta_1=30^\circ$, $\theta_2=60^\circ$, with $\dot\theta_1=2\unit{rad/s}$ and $\dot\theta_2=-1\unit{rad/s}$. The mass matrix is

$$
M=\begin{pmatrix}0.2400&0.0520\\0.0520&0.0450\end{pmatrix}\unit{kg\,m^2},
$$

and $T=0.4800-0.1039+0.0225=0.3986\unit{J}$.

**Check with Cartesian velocities.** Directly, $v_1=0.8\unit{m/s}$, and the second bob has components $0.5428$ and $0.1402\unit{m/s}$, so $v_2=0.5606\unit{m/s}$. Then $\tfrac12m_1v_1^2+\tfrac12m_2v_2^2=0.3200+0.0786=0.3986\unit{J}$, the same number.

**Limit.** For $m_2\to0$ only $\tfrac12m_1l_1^2\dot\theta_1^2$ remains, the kinetic energy of a single pendulum.

## Common mistakes and limits

- **Forgetting the cross terms.** In the example, adding only the $\dot\theta_1^2$ and $\dot\theta_2^2$ terms gives $0.5025\unit{J}$, a quarter too much.
- **Using too many coordinates.** Keeping $x$, $y$ and $\theta$ for one pendulum gives three variables that are not independent. Methods that vary each $q_i$ alone then fail.
- **Treating $Q_i$ as a force in newtons.** Its units depend on $q_i$.
- **Expecting one set to work everywhere.** Polar coordinates fail at $r=0$, where the angle has no meaning, and no single pair of angles covers a sphere without such points. There one changes coordinates.
- **Non-holonomic systems.** For a rolling coin the coordinates exist, but their velocities are not independent.

## Connections

Generalized coordinates put the counting of [constraints](constraints.md) to work. They let [d'Alembert's principle](dalemberts-principle.md) and [Lagrange's equations](lagranges-equations.md) use only $T$ and $Q_i$. A coordinate missing from the Lagrangian is [cyclic](cyclic-coordinates.md) and gives a conserved momentum. Near an equilibrium, the best coordinates are often the [normal modes](../oscillations/normal-modes.md), which make both the mass matrix and the potential energy diagonal.
