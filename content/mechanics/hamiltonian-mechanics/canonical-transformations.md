---
id: mechanics/hamiltonian-mechanics/canonical-transformations
title: Canonical transformations
summary: Changes of phase-space coordinates that preserve the form of Hamilton's equations.
prerequisites: [mechanics/hamiltonian-mechanics/hamiltons-equations]
tags: [canonical-transformation, phase-space, hamiltonian]
aliases: [trasformazioni canoniche]
references:
  - title: "Canonical transformation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Canonical_transformation"
    license: "CC-BY-SA-4.0"
    note: "Preservation of Hamilton's form, the bracket condition, and extended canonical transformations with a scale factor other than 1."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A good choice of variables can turn a hard problem into an easy one. Lagrangian mechanics allows any change of coordinates $q\to Q(q)$. Hamiltonian mechanics allows far more, because positions and momenta may be mixed. Not every mixture will do, though: the equations of motion should keep Hamilton's form. The changes of variables that guarantee this are the **canonical transformations**. The picture to keep in mind, for one degree of freedom, is a rubber sheet, the $(q,p)$ plane, that may be turned, squeezed and sheared at will, provided that no patch changes its area and the sheet is never flipped over.

## Definition

Let $q_i,p_i$ ($i=1,\dots,n$) be canonical variables, and let $Q_i(q,p,t)$, $P_i(q,p,t)$ be an invertible change of variables. It is **canonical** if the new variables satisfy the same fundamental [Poisson brackets](poisson-brackets.md) as the old ones, at every time:

$$
\{Q_i,P_j\}=\delta_{ij},\qquad\{Q_i,Q_j\}=0,\qquad\{P_i,P_j\}=0 .
$$

The brackets are computed in the old variables with the wiki's sign convention, $\{f,g\}=\sum_i\left(\frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i}-\frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q_i}\right)$, so $\{q,p\}=+1$. The products $Q_iP_i$ are then actions, in $\mathrm{J\,s}$, like $q_ip_i$, even if $Q_i$ is not a length and $P_i$ not a mass times a velocity.

For one degree of freedom only $\{Q,P\}=1$ remains, and this bracket is the Jacobian determinant of the map:

$$
\{Q,P\}=\frac{\partial Q}{\partial q}\frac{\partial P}{\partial p}-\frac{\partial Q}{\partial p}\frac{\partial P}{\partial q}=\frac{\partial(Q,P)}{\partial(q,p)}=1 .
$$

A determinant of $1$ means that areas and orientation are preserved, as the first four panels of the figure show.

![A unit cell of phase space marked with the letter F, and five maps of it. The exchange Q = p, P = −q, the squeeze Q = 2q, P = p/2 and the bent shear Q = q, P = p − 0.8q² keep its area and orientation, and are canonical. The exchange without the minus sign flips the letter, and the stretch Q = 2q, P = p doubles the area: these two (dashed outlines) are not canonical.](../../../figures/mechanics/hamiltonian-mechanics/canonical-maps-area.svg)

## Why Hamilton's equations keep their form

Let the transformation not depend on time, and define the new Hamiltonian by rewriting the old one: $K(Q,P)=H(q(Q,P),p(Q,P))$. Along a motion, $\dot Q_i=\{Q_i,H\}$. Now regard $H$ as the function $K$ of the new variables. The bracket is a first-order derivative in its second slot, so the chain rule applies:

$$
\dot Q_i=\{Q_i,K\}=\sum_j\left(\frac{\partial K}{\partial Q_j}\{Q_i,Q_j\}+\frac{\partial K}{\partial P_j}\{Q_i,P_j\}\right)=\frac{\partial K}{\partial P_i} .
$$

In the same way, using $\{P_i,Q_j\}=-\delta_{ij}$,

$$
\dot P_i=\sum_j\left(\frac{\partial K}{\partial Q_j}\{P_i,Q_j\}+\frac{\partial K}{\partial P_j}\{P_i,P_j\}\right)=-\frac{\partial K}{\partial Q_i} .
$$

These are [Hamilton's equations](hamiltons-equations.md) with Hamiltonian $K$. The argument also shows that the bracket of any two functions has the same value in the old and in the new variables.

**Is form alone enough?** Not quite. The stretch $Q=2q$, $P=p$ has $\{Q,P\}=2$, yet $\dot Q=2\,\partial H/\partial p$ and $\dot P=-\partial H/\partial q=-2\,\partial H/\partial Q$, which is Hamilton's form with $K=2H$. In the same way, exchanging $q$ and $p$ without the sign works with $K=-H$. Such maps multiply every bracket by a constant, and are sometimes called *extended* canonical transformations. They amount to changing the unit, or the sign, of action. The word canonical is normally reserved for the constant $1$, and this wiki follows that use.

## A catalogue of examples

**Exchange.** $Q=p$, $P=-q$ has $\{Q,P\}=0\cdot0-(1)(-1)=1$. Position and momentum are labels that can trade places, at the price of a sign.

**Squeeze.** $Q=\lambda q$, $P=p/\lambda$ with $\lambda\neq0$ has $\{Q,P\}=\lambda\cdot\lambda^{-1}=1$.

**Kick.** $Q=q$, $P=p+F(q)$ has $\{Q,P\}=1\cdot1-0=1$ for any function $F$, however non-linear. A brief blow that depends on position acts in this way.

**Change of coordinates.** Any invertible $Q_i(q)$ becomes canonical if the momenta follow it as $P_i=\sum_jp_j\,\partial q_j/\partial Q_i$. Indeed

$$
\{Q_i,P_j\}=\sum_k\frac{\partial Q_i}{\partial q_k}\frac{\partial P_j}{\partial p_k}=\sum_k\frac{\partial Q_i}{\partial q_k}\frac{\partial q_k}{\partial Q_j}=\delta_{ij} .
$$

The brackets $\{Q_i,Q_j\}$ vanish because no $Q_i$ contains a momentum, and $\{P_i,P_j\}=0$ follows from the equality of the mixed derivatives of $q_k(Q)$.

For plane polar coordinates it gives $p_r=(xp_x+yp_y)/r$ and $p_\varphi=xp_y-yp_x$. At $(x,y)=(3,4)\unit m$ with $(p_x,p_y)=(2,1)\unit{kg\,m/s}$, these are $p_r=2\unit{kg\,m/s}$ and $p_\varphi=-5\unit{kg\,m^2/s}$. The kinetic term agrees: $p_x^2+p_y^2=5$ and $p_r^2+p_\varphi^2/r^2=4+25/25=5$, in $\mathrm{(kg\,m/s)^2}$.

**The motion itself.** The map from the state at time $0$ to the state at time $t$ is canonical for any Hamiltonian. For a free particle, $Q=q+pt/m$, $P=p$ has $\{Q,P\}=1$. The general proof uses the small steps built in [generating functions](generating-functions.md).

**Combinations.** Two canonical transformations carried out one after the other give a canonical transformation, since each step leaves every bracket unchanged; the inverse of a canonical transformation is canonical for the same reason. For one degree of freedom this is the product rule for determinants, $1\times1=1$. A complicated map can therefore be built, or checked, in simple pieces. A kick followed by the free motion of the previous paragraph, repeated many times, is the [standard map](../nonlinear-dynamics-and-chaos/standard-map.md), a classic model of chaos.

## Worked example: turning ellipses into circles

An oscillator with $m=1\unit{kg}$ and $\omega=2\unit{rad/s}$ has $H=p^2/2m+\tfrac12m\omega^2q^2$, with elliptical orbits. Use the squeeze with $\lambda=\sqrt{m\omega}$: $Q=\sqrt{m\omega}\,q$, $P=p/\sqrt{m\omega}$. Then

$$
K=\frac{m\omega P^2}{2m}+\frac12m\omega^2\frac{Q^2}{m\omega}=\frac\omega2\left(P^2+Q^2\right).
$$

The orbits are now circles, and the equations are $\dot Q=\omega P$, $\dot P=-\omega Q$, a uniform rotation. Both $Q$ and $P$ are measured in $\sqrt{\mathrm{J\,s}}$. For the state $q=0.1\unit m$, $p=0$: $H=\tfrac12\times4\times0.01=0.02\unit J$, while $Q^2=2\times0.01=0.02\unit{J\,s}$ and $K=\tfrac12\times2\times0.02=0.02\unit J$. The values agree, as they must, since $K$ is only $H$ rewritten.

A further step to polar variables in this plane makes the new coordinate an angle that is absent from $K$, so that the motion becomes trivial. That idea leads to [action-angle variables](action-angle-variables.md).

## When the transformation depends on time

Then $K$ is not just $H$ rewritten. Go to a frame moving at speed $v$: $Q=q-vt$, $P=p-mv$, with $\{Q,P\}=1$. For a free particle $H=p^2/2m$, but $\dot Q=p/m-v=P/m$, so a correct Hamiltonian is $K=P^2/2m$ (up to an added constant). With $m=2\unit{kg}$, $v=3\unit{m/s}$ and $p=10\unit{kg\,m/s}$, $H=25\unit J$, while $P=4\unit{kg\,m/s}$ and $K=4\unit J$. Substituting alone would give $(P+mv)^2/2m$ and the wrong velocity. The general rule for the extra term is derived with [generating functions](generating-functions.md).

## How to test a given map

To decide whether a proposed change of variables is canonical, write $Q_i$ and $P_i$ in terms of the old variables, compute the brackets $\{Q_i,P_j\}$, $\{Q_i,Q_j\}$ and $\{P_i,P_j\}$ for all pairs, and compare them with $\delta_{ij}$, $0$ and $0$. No Hamiltonian is needed: the test concerns the variables alone, and a map that passes it works for every system. As an example, let $Q=\ln q$ and $P=qp$ for $q>0$ (with $q$ measured in some unit of length). Then $\{Q,P\}=\frac1q\cdot q-0\cdot p=1$, so the pair is canonical. With $Q=\ln q$ and $P=p$, on the other hand, $\{Q,P\}=1/q$, which is not even constant, and for most Hamiltonians, already for $H=p^2/2m$, no $K$ gives the right equations.

## Common mistakes and limits

- **Transforming the coordinates and forgetting the momenta.** $Q=2q$ with $P=p$ is not canonical; $P=p/2$ is needed.
- **Checking only the volume.** For $n\geq2$ a unit Jacobian is necessary but not sufficient. $Q_1=2q_1$, $Q_2=q_2/2$ with unchanged momenta preserves volume, yet $\{Q_1,P_1\}=2$.
- **Expecting $K$ to look like $H$.** The form of the *equations* is preserved, not the form of the Hamiltonian.
- **Reading $Q$ as a position.** After a general transformation, $Q$ and $P$ may both mix the original positions and momenta.

## Connections

This page builds on [Hamilton's equations](hamiltons-equations.md) and uses the [Poisson bracket](poisson-brackets.md). Canonical transformations are produced systematically by [generating functions](generating-functions.md); a well-chosen one solves the motion through the [Hamilton-Jacobi equation](hamilton-jacobi-equation.md); and their geometric meaning is the preservation of the [symplectic structure](symplectic-structure.md).
