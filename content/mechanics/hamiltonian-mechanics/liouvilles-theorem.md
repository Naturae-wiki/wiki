---
id: mechanics/hamiltonian-mechanics/liouvilles-theorem
title: "Liouville's theorem"
summary: The phase-space density is constant along trajectories, so phase-space volume is conserved.
prerequisites: [mechanics/hamiltonian-mechanics/hamiltons-equations]
tags: [liouville, phase-space, statistical-mechanics]
aliases: [teorema di Liouville]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Imagine a cloud of identical systems, each with its own initial condition, filling a region of phase space. Liouville's theorem says that as the systems evolve under Hamilton's equations the cloud may change shape drastically, but its volume stays exactly the same.

## Incompressible flow

Phase space has coordinates $(q_1,\dots,q_n,p_1,\dots,p_n)$ and the flow is given by [Hamilton's equations](hamiltons-equations.md), $\dot q_i=\partial H/\partial p_i$ and $\dot p_i=-\partial H/\partial q_i$. The divergence of the flow velocity in phase space is

$$
\sum_i\left(\frac{\partial\dot q_i}{\partial q_i}+\frac{\partial\dot p_i}{\partial p_i}\right)=\sum_i\left(\frac{\partial^2H}{\partial q_i\partial p_i}-\frac{\partial^2H}{\partial p_i\partial q_i}\right)=0 ,
$$

by equality of mixed partial derivatives. A flow with zero divergence preserves volumes, so the volume of any region carried along by the motion is constant. This holds even when $H$ depends on time.

## Density formulation

Let $\rho(q,p,t)$ be the density of systems in phase space. It obeys the continuity equation $\partial_t\rho+\nabla\cdot(\rho\vec u)=0$ with $\vec u=(\dot q,\dot p)$; because $\nabla\cdot\vec u=0$ this becomes

$$
\frac{\dd\rho}{\dd t}=\frac{\partial\rho}{\partial t}+\sum_i\left(\frac{\partial\rho}{\partial q_i}\dot q_i+\frac{\partial\rho}{\partial p_i}\dot p_i\right)=\frac{\partial\rho}{\partial t}+\{\rho,H\}=0 .
$$

The density is constant along each trajectory. A stationary ensemble has $\{\rho,H\}=0$, so $\rho$ may be any function of the conserved quantities, for instance $\rho=\rho(H)$, the form used in equilibrium statistical mechanics. In consequence, trajectories cannot converge to an attractor: a Hamiltonian system has no asymptotically stable fixed points.

## Worked examples

**Free particles.** For $H=p^2/2m$, $q(t)=q_0+p_0t/m$ and $p(t)=p_0$. Start with the rectangle $0\le q_0\le a$, $p_0\le p\le p_0+b$ with $a=1\unit m$ and $b=2\unit{kg\,m/s}$, so the phase area is $ab=2\unit{J\,s}$. After $t=3\unit s$ with $m=1\unit{kg}$, each momentum value $p$ has shifted its segment in $q$ by $pt/m$, so the rectangle shears into a parallelogram, but each horizontal slice still has length $a$. The area remains $ab=2\unit{J\,s}$.

**Dissipation breaks it.** For a damped particle $\dot q=p/m$, $\dot p=-\gamma p$, the divergence is $-\gamma$ and areas shrink as $e^{-\gamma t}$. With $\gamma=0.5\unit{s^{-1}}$ and $t=2\unit s$ the area is multiplied by $e^{-1}\approx0.37$. This system is not Hamiltonian.

**Dimensional check.** The volume element $\dd^nq\,\dd^np$ has the dimension of action to the power $n$, which sets the natural unit of phase-space cell size, $h^n$ in quantum theory.

The geometric reason behind this theorem is explained in [symplectic structure](symplectic-structure.md).
