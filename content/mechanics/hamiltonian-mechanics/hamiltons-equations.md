---
id: mechanics/hamiltonian-mechanics/hamiltons-equations
title: "Hamilton's equations"
summary: First-order equations for coordinates and momenta derived from the Hamiltonian.
prerequisites: [mechanics/hamiltonian-mechanics/legendre-transform]
tags: [hamiltonian, phase-space, canonical-equations]
aliases: [equazioni di Hamilton, equazioni canoniche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Newton's and Lagrange's equations are second order in time: positions alone do not fix the future, because the velocities must be given too. Hamilton's idea was to treat position and momentum as equal partners. The state of a system is then one point $(q,p)$ in [phase space](../nonlinear-dynamics-and-chaos/phase-space.md), and the equations of motion say in which direction, and how fast, that point moves. The picture to keep in mind is a steady current whose streamlines are drawn by a single function, the Hamiltonian $H$: the state is carried along the level curves of $H$ like a cork on water. For $n$ degrees of freedom, $n$ second-order equations become $2n$ first-order ones.

## Statement

Let a system have generalized coordinates $q_1,\dots,q_n$ and Lagrangian $L(q,\dot q,t)$, in joules. The momenta are $p_i=\partial L/\partial\dot q_i$, and the [Legendre transform](legendre-transform.md) of $L$ in the velocities is the **Hamiltonian** $H(q,p,t)=\sum_ip_i\dot q_i-L$, also in joules. The motion obeys **Hamilton's equations**

$$
\dot q_i=\frac{\partial H}{\partial p_i},\qquad \dot p_i=-\frac{\partial H}{\partial q_i},\qquad i=1,\dots,n .
$$

In each partial derivative all the other $q$'s and $p$'s, and $t$, are held fixed. The units of $p_i$ depend on those of $q_i$: a length goes with $\mathrm{kg\,m/s}$, an angle with $\mathrm{kg\,m^2/s}$. The product $q_ip_i$ is always an action, in $\mathrm{J\,s}$. Given $q$ and $p$ at one instant, the equations determine both at later times, as long as $H$ is smooth and the solution stays finite.

## Derivation

**From Lagrange's equations.** Take the differential of $H=\sum_ip_i\dot q_i-L(q,\dot q,t)$:

$$
\dd H=\sum_i\left(\dot q_i\,\dd p_i+p_i\,\dd\dot q_i-\frac{\partial L}{\partial q_i}\,\dd q_i-\frac{\partial L}{\partial\dot q_i}\,\dd\dot q_i\right)-\frac{\partial L}{\partial t}\,\dd t .
$$

The two $\dd\dot q_i$ terms cancel because $p_i=\partial L/\partial\dot q_i$. [Lagrange's equations](../lagrangian-mechanics/lagranges-equations.md) say that $\partial L/\partial q_i=\dot p_i$ along a motion, which leaves

$$
\dd H=\sum_i\left(\dot q_i\,\dd p_i-\dot p_i\,\dd q_i\right)-\frac{\partial L}{\partial t}\,\dd t .
$$

But $H$ is a function of $q$, $p$ and $t$, so also $\dd H=\sum_i\left(\frac{\partial H}{\partial q_i}\dd q_i+\frac{\partial H}{\partial p_i}\dd p_i\right)+\frac{\partial H}{\partial t}\dd t$. Since $\dd q_i$, $\dd p_i$ and $\dd t$ are independent, the coefficients must agree. This gives Hamilton's equations, and $\partial H/\partial t=-\partial L/\partial t$ as a bonus.

**From a variational principle.** The same equations make the action $S=\int_{t_1}^{t_2}\left(\sum_ip_i\dot q_i-H\right)\dd t$ stationary when $q(t)$ and $p(t)$ are varied independently, with $\delta q_i=0$ at both ends. Integrating the term $p_i\,\delta\dot q_i$ by parts,

$$
\delta S=\int_{t_1}^{t_2}\sum_i\left[\left(\dot q_i-\frac{\partial H}{\partial p_i}\right)\delta p_i-\left(\dot p_i+\frac{\partial H}{\partial q_i}\right)\delta q_i\right]\dd t ,
$$

and $\delta S=0$ for all variations forces both brackets to vanish. This form is the starting point for [generating functions](generating-functions.md).

## How to use them

The route from a physical system to its equations of motion is always the same:

1. choose generalized coordinates and write $L(q,\dot q,t)$;
2. compute each momentum $p_i=\partial L/\partial\dot q_i$;
3. solve these relations for the velocities $\dot q_i(q,p,t)$;
4. form $H=\sum_ip_i\dot q_i-L$ and eliminate every velocity;
5. differentiate $H$, and solve the $2n$ first-order equations with the $2n$ initial values of $q$ and $p$.

The first of each pair of equations only repeats step 3, that is the definition of the momentum turned around. The dynamics, that is the effect of the forces, sits in the second. Equilibria can be found before solving anything: they are the points where all the derivatives of $H$ vanish, so that the state does not move.

## The flow and its conserved quantities

For one degree of freedom the velocity of the state point is $(\partial H/\partial p,\,-\partial H/\partial q)$. This is the gradient of $H$ turned by a right angle, so the point moves along a level curve of $H$, never across it. In general,

$$
\frac{\dd H}{\dd t}=\sum_i\left(\frac{\partial H}{\partial q_i}\frac{\partial H}{\partial p_i}-\frac{\partial H}{\partial p_i}\frac{\partial H}{\partial q_i}\right)+\frac{\partial H}{\partial t}=\frac{\partial H}{\partial t} .
$$

If $H$ does not contain $t$ explicitly, it is conserved. Likewise, if $H$ does not contain a coordinate $q_k$, then $\dot p_k=0$ and $p_k$ is conserved: $q_k$ is a [cyclic coordinate](../lagrangian-mechanics/cyclic-coordinates.md). The conserved $p_k$ can be replaced by its constant value, and the problem loses a whole degree of freedom.

![Hamilton's equations for a mass on a spring. Left: level curves of H in scaled position and momentum; the flow (solid arrows) runs clockwise along the curves, at a right angle to the gradient of H (dashed arrow). Right: position (solid) and momentum (dashed) against time along the outer curve, starting from rest at maximum displacement.](../../../figures/mechanics/hamiltonian-mechanics/hamiltonian-flow-oscillator.svg)

## Worked example: a mass on a spring

A mass $m=1\unit{kg}$ on a spring of constant $k=4\unit{N/m}$ has $H=p^2/2m+\tfrac12kq^2$. Hamilton's equations are

$$
\dot q=\frac pm,\qquad \dot p=-kq .
$$

The first recovers the definition of momentum, the second is Newton's second law. Together they give $\ddot q=-(k/m)\,q$, the [harmonic oscillator](../oscillations/harmonic-oscillator.md) with $\omega=\sqrt{k/m}=2\unit{rad/s}$ and period $T=2\pi/\omega=3.14\unit s$.

Start at $q_0=0.1\unit m$ with $p_0=0$. The solution is $q=q_0\cos\omega t$, $p=-m\omega q_0\sin\omega t$, and the energy is $E=\tfrac12\times4\times0.1^2=0.02\unit J$. The orbit is the ellipse $p^2/2m+\tfrac12kq^2=E$ with semi-axes $A=0.1\unit m$ and $\sqrt{2mE}=m\omega A=0.2\unit{kg\,m/s}$, which becomes a circle in the scaled variables of the figure. At $t=1\unit s$, $q=-0.0416\unit m$ and $p=-0.182\unit{kg\,m/s}$, so $H=0.0165+0.0035=0.0200\unit J$, as it must be.

## Worked example: a central force

Let a puck of mass $m=0.5\unit{kg}$ slide on a frictionless table, pulled to the origin by a spring of constant $k=8\unit{N/m}$ and negligible natural length. In polar coordinates $L=\tfrac12m(\dot r^2+r^2\dot\varphi^2)-\tfrac12kr^2$, so $p_r=m\dot r$, $p_\varphi=mr^2\dot\varphi$ and

$$
H=\frac{p_r^2}{2m}+\frac{p_\varphi^2}{2mr^2}+\frac12kr^2 .
$$

The four equations are

$$
\dot r=\frac{p_r}m,\qquad \dot p_r=\frac{p_\varphi^2}{mr^3}-kr,\qquad \dot\varphi=\frac{p_\varphi}{mr^2},\qquad \dot p_\varphi=0 .
$$

The angular momentum $p_\varphi$ is conserved because $\varphi$ is absent from $H$, and the term $p_\varphi^2/mr^3$ is the centrifugal push. For $p_\varphi=0.5\unit{kg\,m^2/s}$ a circular orbit needs $\dot p_r=0$, so $r^4=p_\varphi^2/(mk)=0.0625\unit{m^4}$ and $r=0.5\unit m$. Then $\dot\varphi=0.5/(0.5\times0.25)=4\unit{rad/s}$, which equals $\sqrt{k/m}$, as expected for a circle in this force.

Now start the same puck at $r=0.6\unit m$ with $p_r=0$ and the same $p_\varphi$. The centrifugal term is $0.25/(0.5\times0.216)=2.31\unit N$ and the spring pulls with $4.80\unit N$, so $\dot p_r=-2.49\unit N$: the puck starts to move inwards, while $\dot\varphi$, now $2.78\unit{rad/s}$, increases as $r$ falls. The equations give the direction of the motion without being solved.

## Checks

- **Dimensions.** $\partial H/\partial p$ is $\mathrm J/(\mathrm{kg\,m/s})=\mathrm{m/s}$, a velocity; $\partial H/\partial q$ is $\mathrm{J/m}=\mathrm N$, a force.
- **No force.** If $k\to0$ in the first example, $\dot p=0$ and $\dot q=p/m$: uniform motion.

## Common mistakes and limits

- **Dropping the minus sign.** With $\dot p=+\partial H/\partial q$ the spring would push outwards and $H$ would not be conserved.
- **Substituting too early.** Inserting the solution, or $p=m\dot q$, into $H$ before differentiating destroys the partial derivatives. Differentiate $H(q,p,t)$ first.
- **Taking $p$ to be $mv$.** In a magnetic field the canonical momentum is $\vec p=m\vec v+q\vec A$, with $q$ here the charge and $\vec A$ the vector potential (see [velocity-dependent potentials](../lagrangian-mechanics/velocity-dependent-potentials.md)).
- **Confusing "conserved" with "equal to the energy".** These are separate questions, discussed for the [energy function](../lagrangian-mechanics/energy-function.md).
- **Expecting easier algebra.** The equations carry the same content as Lagrange's. The gain is in structure, not in shorter calculations.
- **Friction.** A drag force $-\gamma p$ has no place in these equations for ordinary $q$ and $p$: it would have to be added by hand, and the flow would lose the properties described here.

## Connections

This page builds on the [Legendre transform](legendre-transform.md). [Poisson brackets](poisson-brackets.md) turn the equations into a rule for any observable, [canonical transformations](canonical-transformations.md) are the changes of variables that respect them, and [Liouville's theorem](liouvilles-theorem.md) describes how the flow carries volumes. [Symplectic integrators](../../numerical-analysis/differential-equations/symplectic-integrators.md) solve the equations numerically while keeping that structure.
