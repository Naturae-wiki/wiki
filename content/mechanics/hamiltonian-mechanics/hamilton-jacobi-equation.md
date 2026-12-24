---
id: mechanics/hamiltonian-mechanics/hamilton-jacobi-equation
title: Hamilton-Jacobi equation
summary: A partial differential equation for the action as a function of coordinates, solved by a canonical transformation to constants.
prerequisites: [mechanics/hamiltonian-mechanics/generating-functions]
tags: [hamilton-jacobi, action, canonical-transformation]
aliases: [equazione di Hamilton-Jacobi]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

To solve a mechanical problem by [canonical transformation](canonical-transformations.md), one looks for new variables in which the motion is simple. The most ambitious choice is to ask for variables that do not move at all. The Hamilton-Jacobi equation is the condition that the [generating function](generating-functions.md) of such a transformation must satisfy. It replaces the $2n$ ordinary differential equations of Hamilton by a single partial differential equation for one function. The picture to keep in mind comes from optics: instead of following one ray at a time, describe the advancing wave fronts, and read off the rays as the lines that cross them at right angles.

## The equation

Let a system with $n$ degrees of freedom have coordinates $q_i$, momenta $p_i$ and Hamiltonian $H(q,p,t)$, in joules. We look for a generating function of the second type, $S(q,P,t)$, for which the new Hamiltonian $K$ is zero. Then $\dot Q_i=\partial K/\partial P_i=0$ and $\dot P_i=-\partial K/\partial Q_i=0$: all new variables are constants. Call them $P_i=\alpha_i$ and $Q_i=\beta_i$.

The rules for this type of function are

$$
p_i=\frac{\partial S}{\partial q_i},\qquad \beta_i=\frac{\partial S}{\partial\alpha_i},\qquad K=H+\frac{\partial S}{\partial t} .
$$

Setting $K=0$ and replacing each $p_i$ inside $H$ by $\partial S/\partial q_i$ gives the **Hamilton-Jacobi equation**:

$$
\frac{\partial S}{\partial t}+H\!\left(q_1,\dots,q_n,\frac{\partial S}{\partial q_1},\dots,\frac{\partial S}{\partial q_n},t\right)=0 .
$$

It is of first order, since only first derivatives of $S$ appear, and generally non-linear, since $H$ usually contains squares of momenta. The unknown $S$, called **Hamilton's principal function**, is an action, in $\mathrm{J\,s}$.

## From a solution to the motion

We do not need the most general solution. A **complete solution** $S(q,\alpha,t)$ is one that contains $n$ independent constants $\alpha_i$, in such a way that $\det(\partial^2S/\partial q_i\partial\alpha_j)\ne0$. A constant merely added to $S$ does not count, because it drops out of every derivative. Given a complete solution, the motion follows by differentiation and algebra:

1. write $\beta_i=\partial S/\partial\alpha_i$, with the $\beta_i$ constant, and solve these $n$ equations for $q_i(t)$;
2. obtain the momenta from $p_i=\partial S/\partial q_i$;
3. fix the $2n$ constants $\alpha_i,\beta_i$ from the initial conditions.

**Free particle.** For $H=p^2/2m$ on a line, $S=\alpha q-\alpha^2t/2m$ works, since $\partial_tS=-\alpha^2/2m$ and $(\partial_qS)^2/2m=\alpha^2/2m$ cancel. Then $\beta=q-\alpha t/m$, so $q=\beta+\alpha t/m$ and $p=\alpha$. With $m=2\unit{kg}$, $\alpha=4\unit{kg\,m/s}$ and $\beta=1\unit m$, the position at $t=3\unit s$ is $1+2\times3=7\unit m$.

## What the function S means

Follow $S$ along an actual motion, with the $\alpha_i$ fixed:

$$
\frac{\dd S}{\dd t}=\frac{\partial S}{\partial t}+\sum_i\frac{\partial S}{\partial q_i}\dot q_i=-H+\sum_ip_i\dot q_i=L .
$$

The change of $S$ between two instants is therefore $\int L\,\dd t$, the quantity in the [principle of least action](../lagrangian-mechanics/principle-of-least-action.md). There the action is a number attached to every trial path between fixed ends. Here it is a function of position and time, evaluated on true motions only.

## Separating the time

If $H$ does not depend on $t$, try $S=W(q,\alpha)-Et$, where the constant $E$ is one of the $\alpha_i$. The time derivative is $-E$, and what remains is an equation for **Hamilton's characteristic function** $W$:

$$
H\!\left(q,\frac{\partial W}{\partial q}\right)=E .
$$

With one degree of freedom, $H(q,p)=E$ is solved for $p(q,E)$, and $W=\int p\,\dd q$. With several, one tries a sum $W=\sum_iW_i(q_i)$, as in the [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md) for other equations. In a plane [central force](../gravitation-and-central-forces/central-forces.md) with potential energy $V(r)$, take $W=\alpha_\varphi\varphi+W_r(r)$. The angle disappears, and

$$
\left(\frac{\dd W_r}{\dd r}\right)^2=2m\big(E-V(r)\big)-\frac{\alpha_\varphi^2}{r^2} ,
$$

where $\alpha_\varphi=p_\varphi$ is the angular momentum. A single integral over $r$ is left. Whether a problem separates depends on the coordinates as well as on the forces, and most problems separate in no coordinates at all.

## Worked example: a projectile

For $H=(p_x^2+p_y^2)/2m+mgy$, put $W=\alpha x+W_y(y)$. Then $(\dd W_y/\dd y)^2=2mE-\alpha^2-2m^2gy$, and on the rising part, where $p_y>0$,

$$
W=\alpha x-\frac{\left(2mE-\alpha^2-2m^2gy\right)^{3/2}}{3m^2g} .
$$

Write $p_y(y)=\sqrt{2mE-\alpha^2-2m^2gy}$. Differentiating $S=W-Et$ with respect to the two constants,

$$
\beta_E=\frac{\partial S}{\partial E}=-\frac{p_y}{mg}-t,\qquad
\beta_\alpha=\frac{\partial S}{\partial\alpha}=x+\frac{\alpha\,p_y}{m^2g} .
$$

The first says that $p_y$ falls at the rate $mg$. The second, with $p_y$ inserted from the first, says that $x$ grows at the rate $\alpha/m$. Eliminating $t$ gives the parabola.

**Numbers.** Launch $m=1\unit{kg}$ from the origin at $t=0$ with velocity components $3$ and $4\unit{m/s}$, so $\alpha=3\unit{kg\,m/s}$, $E=12.5\unit J$ and $\beta_E=-4/9.81=-0.408\unit s$. At $t=0.2\unit s$, $p_y=9.81\times(0.408-0.2)=2.038\unit{kg\,m/s}$. The energy relation then gives $y=(16-2.038^2)/(2\times9.81)=0.604\unit m$, and $x=0.6\unit m$. The familiar formula $y=4t-\tfrac12gt^2=0.604\unit m$ agrees.

**Check of the meaning of S.** Between the launch and this point $W$ grows by $3.687\unit{J\,s}$, while $Et=2.5\unit{J\,s}$, so $S$ grows by $1.187\unit{J\,s}$. Integrating $L=\tfrac12mv^2-mgy$ numerically along the path gives $1.187\unit{J\,s}$ too.

![Projectiles of equal energy and equal horizontal momentum, launched from different points of the ground, drawn with equal scales on both axes over a horizontal range of 2 m. Their rising trajectories (solid) cross the dashed lines of constant W, labelled in J s, at right angles, because the momentum is the gradient of W. The thick trajectory is the one in the worked example, with its momentum at 0.2 s. At the top the fronts of the rising family end.](../../../figures/mechanics/hamiltonian-mechanics/hamilton-jacobi-fronts.svg)

The figure shows the geometry. In Cartesian coordinates $\vec p=\nabla W$, so each trajectory is perpendicular to the lines of constant $W$. One function describes a whole family of motions at once.

## Waves, optics and quantum mechanics

For one particle, $|\nabla W|=\sqrt{2m(E-V)}$. This has the form of the equation for wave fronts in geometrical optics, with $\sqrt{2m(E-V)}$ in the place of the refractive index, and the trajectories play the part of the rays of [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md).

The analogy became physics with the Schrödinger equation $i\hbar\,\partial_t\psi=-\frac{\hbar^2}{2m}\nabla^2\psi+V\psi$. Insert $\psi=e^{iS/\hbar}$, with $S$ allowed to be complex, and divide by $\psi$:

$$
\frac{\partial S}{\partial t}+\frac{(\nabla S)^2}{2m}+V=\frac{i\hbar}{2m}\nabla^2S .
$$

When the right-hand side is negligible, this is the Hamilton-Jacobi equation. Keeping the next order in $\hbar$ is the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md).

## Common mistakes and limits

- **Looking for the general solution.** A complete solution with $n$ constants is enough.
- **Forgetting the sign of the root.** On the way down $p_y<0$, and the other branch of $W$ is needed. The two branches meet at the turning height, where the fronts of the rising family end.
- **Expecting a smooth $S$ everywhere.** Where neighbouring trajectories of a family cross, $S$ has several values. The equation is a local tool.
- **Holding the wrong variables fixed.** In $\partial S/\partial\alpha$ the coordinates and $t$ are fixed, not the momenta.
- **Expecting a miracle.** If no separation is found, the partial differential equation is usually no easier than the original problem.

**Dimensional check.** $\partial S/\partial t$ is an action per second, an energy, like $H$; $\partial S/\partial q$ is an action per metre, a momentum.

## Connections

The equation is the end point of the theory of [generating functions](generating-functions.md). Choosing the constants $\alpha_i$ cleverly in periodic motion turns $W$ into the generator of [action-angle variables](action-angle-variables.md), and separable problems are the main source of explicit [integrable systems](../integrable-systems-and-perturbations/integrable-systems.md). As a first-order equation it can also be solved by an extension of the [method of characteristics](../../differential-equations/partial-differential-equations/method-of-characteristics.md), whose characteristic curves are the solutions of [Hamilton's equations](hamiltons-equations.md).
