---
id: mechanics/hamiltonian-mechanics/liouvilles-theorem
title: "Liouville's theorem"
summary: The phase-space density is constant along trajectories, so phase-space volume is conserved.
prerequisites: [mechanics/hamiltonian-mechanics/hamiltons-equations]
tags: [liouville, phase-space, statistical-mechanics]
aliases: [teorema di Liouville]
references:
  - title: "Liouville's theorem (Hamiltonian)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Liouville%27s_theorem_(Hamiltonian)"
    license: "CC-BY-SA-4.0"
    note: "Constancy of the density along trajectories, failure with friction, and restrictions beyond volume conservation."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

We rarely know the state of a system exactly. A better description of our knowledge is a cloud of points in phase space, one for each state the system might be in. Liouville's theorem says what happens to such a cloud under [Hamilton's equations](hamiltons-equations.md): it may be sheared, stretched and folded beyond recognition, but its volume never changes. The picture to keep in mind is a drop of ink in water that cannot be compressed. The drop may become a long thin thread, yet the thread always holds the same amount of ink at the same concentration. This is why phase-space volume is the natural way of counting states in statistical mechanics.

## Statement

Let a system with $n$ degrees of freedom have coordinates $q_i$, momenta $p_i$ and a smooth Hamiltonian $H(q,p,t)$. The volume of a region $\Omega$ of phase space is

$$
\Gamma(\Omega)=\int_\Omega\dd q_1\cdots\dd q_n\,\dd p_1\cdots\dd p_n ,
$$

in units of action to the power $n$, $(\mathrm{J\,s})^n$. Let $\Omega_t$ be the region occupied at time $t$ by the states that filled $\Omega$ at time $0$.

**Liouville's theorem.** $\Gamma(\Omega_t)=\Gamma(\Omega)$ at all times for which the motion exists. Equivalently, the density $\rho(q,p,t)$ of a cloud of independent systems is constant along each trajectory.

The Hamiltonian may depend on time, so that energy is not conserved, and the theorem still holds.

## Proof: the flow has no divergence

Collect the variables in $z=(q_1,\dots,q_n,p_1,\dots,p_n)$, and let $u=\dot z$ be the velocity of the flow. During a short time $\dd t$ the points move from $z$ to $z'=z+u\,\dd t$. The factor by which a small volume changes is the Jacobian determinant of this map,

$$
\det\left(\delta_{ab}+\frac{\partial u_a}{\partial z_b}\,\dd t\right)=1+\dd t\sum_a\frac{\partial u_a}{\partial z_a}+O(\dd t^2) ,
$$

because to first order only the product of the diagonal entries contributes: any other product contains at least two off-diagonal factors, each proportional to $\dd t$. Therefore

$$
\frac{\dd\Gamma}{\dd t}=\int_{\Omega_t}\nabla\cdot u\;\dd^{2n}z ,
$$

where $\nabla\cdot u$ is the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) in phase space. For Hamilton's equations, $\dot q_i=\partial H/\partial p_i$ and $\dot p_i=-\partial H/\partial q_i$, it is

$$
\nabla\cdot u=\sum_i\left(\frac{\partial\dot q_i}{\partial q_i}+\frac{\partial\dot p_i}{\partial p_i}\right)=\sum_i\left(\frac{\partial^2H}{\partial q_i\partial p_i}-\frac{\partial^2H}{\partial p_i\partial q_i}\right)=0
$$

by the equality of mixed partial derivatives. The volume is constant. The cancellation happens separately for each pair $(q_i,p_i)$: what spreads along $q_i$ is compensated along $p_i$.

Nothing in the argument refers to the size or the shape of $\Omega$. It holds for every part of a cloud as well as for the whole, which is why the number of systems per unit volume around a moving point cannot change either: the systems in a small region stay in it, and its volume is fixed.

## The density and Liouville's equation

Systems in the cloud are neither created nor destroyed, so $\rho$ obeys the continuity equation $\partial\rho/\partial t+\nabla\cdot(\rho u)=0$. Expanding, $\nabla\cdot(\rho u)=u\cdot\nabla\rho+\rho\,\nabla\cdot u$, and the last term is zero. What remains is **Liouville's equation**:

$$
\frac{\dd\rho}{\dd t}=\frac{\partial\rho}{\partial t}+\sum_i\left(\frac{\partial\rho}{\partial q_i}\frac{\partial H}{\partial p_i}-\frac{\partial\rho}{\partial p_i}\frac{\partial H}{\partial q_i}\right)=\frac{\partial\rho}{\partial t}+\{\rho,H\}=0 ,
$$

with the [Poisson bracket](poisson-brackets.md) in the convention $\{q,p\}=+1$. Two different rates appear. $\dd\rho/\dd t$ follows a moving system and is always zero; $\partial\rho/\partial t=-\{\rho,H\}$ is measured at a fixed point of phase space and is generally not. Both vanish when $\{\rho,H\}=0$, for example when $\rho$ is a function of a time-independent $H$ only. Such densities do not change in time, and describe equilibrium in [phase-space statistics](../../statistical-mechanics/foundations/phase-space-statistics.md).

## Worked example: free particles

For $H=p^2/2m$ the motion is $q=q_0+p_0t/m$, $p=p_0$. Take $m=1\unit{kg}$ and start with the rectangle $0\le q\le1\unit m$, $1\le p\le3\unit{kg\,m/s}$, of area $1\times2=2\unit{J\,s}$. After $t=3\unit s$ the bottom edge has moved by $3\unit m$ and the top edge by $9\unit m$. The rectangle has become a parallelogram that extends from $q=3\unit m$ to $q=10\unit m$, seven times wider than before. But each horizontal slice still has length $1\unit m$ and the height is still $2\unit{kg\,m/s}$, so the area is $2\unit{J\,s}$. The determinant agrees:

$$
\frac{\partial(q,p)}{\partial(q_0,p_0)}=\begin{vmatrix}1&t/m\\0&1\end{vmatrix}=1 .
$$

The spread in position has grown, but position and momentum have become correlated: at a given $q$, only a narrow band of momenta is present.

## Worked example: pendulums, with and without friction

The left side of the figure shows a cloud of pendulums, $H=\tfrac12p^2-\cos q$ in units where mass, length and $g$ are $1$. It starts as a disc of radius $0.45$, with area $\pi\times0.45^2=0.636$. Larger swings are slower, so the outer part of the cloud lags behind and the disc is drawn out into a curved streak. Computed numerically, its area is $0.636$ at every time shown.

![Clouds of pendulums in phase space at four times, starting from the same disc. Left: without friction the cloud is drawn out into a curved streak, but its area stays 0.64. Right: with friction the area falls from 0.64 to 0.09 as the cloud spirals towards the origin. Dots mark the state that started at the centre of the disc.](../../../figures/mechanics/hamiltonian-mechanics/liouville-cloud-pendulum.svg)

On the right a friction term is added: $\dot q=p$, $\dot p=-\sin q-\gamma p$. The divergence is now $-\gamma$, so $\dd\Gamma/\dd t=-\gamma\Gamma$ and

$$
\Gamma(t)=\Gamma(0)\,e^{-\gamma t} .
$$

For $\gamma=0.3$ and $t=4$ this gives $0.636\times e^{-1.2}=0.192$, the area found numerically. The density along a trajectory grows as $e^{+\gamma t}$, and this cloud shrinks onto the point of rest. This is how the theorem fails when forces are dissipative.

## Consequences

- **No attractors.** An asymptotically stable fixed point, or a [limit cycle](../nonlinear-dynamics-and-chaos/limit-cycles.md) attracting its neighbours, would shrink a small volume around it to zero. A Hamiltonian system can have neither.
- **Beams cannot be focused at will.** For an upright rectangular cloud in $(x,p_x)$, with the motion along $x$ independent of the other directions, squeezing the width from $1\unit{mm}$ to $0.1\unit{mm}$ must raise the spread in transverse momentum tenfold. Lenses and magnets trade one for the other.
- **Return.** Volume conservation in a bounded region leads to the [Poincaré recurrence theorem](poincare-recurrence-theorem.md).

## Common mistakes and limits

- **"The cloud keeps its shape."** Only its volume is fixed. Fine threads can fill a region so thoroughly that, at any limited resolution, the cloud looks spread out. The exact $\rho$ along a trajectory is still constant.
- **"Volume in position space is conserved."** The projection on the $q$ axes can grow or shrink, as the free particles show.
- **Using velocities for momenta.** The theorem concerns canonical variables. In polar coordinates, $p_\varphi=mr^2\dot\varphi$, so the volume in $(r,\varphi,\dot r,\dot\varphi)$ is not constant when $r$ changes.
- **"Volume conservation is all there is."** For $n\ge2$, Hamiltonian flows obey stronger restrictions, described by the [symplectic structure](symplectic-structure.md).

**Dimensional check.** $\nabla\cdot u$ is a rate, in $\mathrm{s^{-1}}$, like $\gamma$, so $\gamma t$ is a pure number.

## Connections

The theorem rests on [Hamilton's equations](hamiltons-equations.md). It gives [statistical mechanics](../../statistical-mechanics/foundations/phase-space-statistics.md) its measure on phase space, where quantum theory later fixes the size of a cell as $h^n$, with $h$ Planck's constant. Applied to charged particles in their own averaged field, the same conservation of density is the [Vlasov equation](../../plasma-physics/kinetic-theory-of-plasmas/vlasov-equation.md).
