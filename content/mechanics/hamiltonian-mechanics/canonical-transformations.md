---
id: mechanics/hamiltonian-mechanics/canonical-transformations
title: Canonical transformations
summary: Changes of phase-space coordinates that preserve the form of Hamilton's equations.
prerequisites: [mechanics/hamiltonian-mechanics/hamiltons-equations]
tags: [canonical-transformation, phase-space, hamiltonian]
aliases: [trasformazioni canoniche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Hamilton's equations are not tied to one choice of variables. A canonical transformation is a change of phase-space coordinates $(q,p)\to(Q,P)$ after which the equations of motion still have Hamilton's form, with a new Hamiltonian $K(Q,P,t)$. It is far wider than the point transformations of the Lagrangian formalism, since it may mix coordinates and momenta.

## Definition and criterion

A transformation $Q_i=Q_i(q,p,t)$, $P_i=P_i(q,p,t)$ is **canonical** if there is a function $K(Q,P,t)$ such that

$$
\dot Q_i=\frac{\partial K}{\partial P_i},\qquad \dot P_i=-\frac{\partial K}{\partial Q_i}
$$

whenever $(q,p)$ obey [Hamilton's equations](hamiltons-equations.md) with Hamiltonian $H$. Equivalently, the transformation preserves the fundamental [Poisson brackets](poisson-brackets.md):

$$
\{Q_i,Q_j\}=0,\qquad\{P_i,P_j\}=0,\qquad\{Q_i,P_j\}=\delta_{ij}.
$$

Because of this, the Poisson bracket of any two functions has the same value whichever canonical variables are used to compute it. For one degree of freedom the criterion reads $\partial(Q,P)/\partial(q,p)=1$: the transformation preserves area in the $(q,p)$ plane.

## Examples

**Exchange of roles.** $Q=p$, $P=-q$. Then $\{Q,P\}=\frac{\partial Q}{\partial q}\frac{\partial P}{\partial p}-\frac{\partial Q}{\partial p}\frac{\partial P}{\partial q}=0-(1)(-1)=1$, so it is canonical. The sign matters: $Q=p$, $P=q$ gives $\{Q,P\}=-1$, which fails.

**Rescaling.** $Q=\lambda q$, $P=p/\lambda$ has $\{Q,P\}=\lambda\cdot\lambda^{-1}=1$. By contrast $Q=2q$, $P=p$ has $\{Q,P\}=2$, so it is not canonical; it stretches areas by a factor 2.

**Point transformation.** Any change of coordinates $Q=Q(q)$ extended by $P_i=\sum_j(\partial q_j/\partial Q_i)\,p_j$ is canonical. Polar coordinates in the plane, with $p_\varphi=xp_y-yp_x$, are an instance.

## Transformed Hamiltonian

If the transformation does not depend on time, $K(Q,P)=H(q(Q,P),p(Q,P))$: one simply rewrites $H$ in the new variables. The usefulness lies in finding variables for which $K$ is simple. A transformation to coordinates $Q_i$ that are all cyclic makes $P_i$ constants and $Q_i$ linear in time.

**Worked check.** For the oscillator $H=\tfrac12(p^2+q^2)$ with $m=k=1$, the rotation $Q=(q+p)/\sqrt2$, $P=(p-q)/\sqrt2$ has

$$
\{Q,P\}=\frac1{\sqrt2}\cdot\frac1{\sqrt2}-\frac1{\sqrt2}\cdot\left(-\frac1{\sqrt2}\right)=\frac12+\frac12=1,
$$

so it is canonical, and $K=\tfrac12(P^2+Q^2)$: the form of the Hamiltonian is unchanged, as a rotation of the phase plane should leave circles invariant. Generating such transformations systematically is the subject of [generating functions](generating-functions.md).
