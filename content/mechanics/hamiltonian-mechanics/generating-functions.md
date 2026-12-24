---
id: mechanics/hamiltonian-mechanics/generating-functions
title: Generating functions
summary: Functions that produce canonical transformations from a choice of old and new variables.
prerequisites: [mechanics/hamiltonian-mechanics/canonical-transformations]
tags: [generating-function, canonical-transformation, hamiltonian]
aliases: [funzioni generatrici]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Checking that a change of phase-space variables is [canonical](canonical-transformations.md) is easy; finding a useful one is harder. For $n$ degrees of freedom, $2n$ new functions must satisfy many bracket conditions at once. A **generating function** removes the difficulty: choose a single function of half the old variables and half the new ones, differentiate it, and the transformation that comes out is canonical automatically. The picture to keep in mind is that of a potential: as one scalar potential yields all the components of a conservative force, one generating function yields all the equations of the transformation.

## Where the function comes from

Hamilton's equations follow from making $\int\left(\sum_ip_i\dot q_i-H\right)\dd t$ stationary, as shown in [Hamilton's equations](hamiltons-equations.md). Let $q_i,p_i$ be the old variables with Hamiltonian $H$, and $Q_i,P_i$ the new ones with Hamiltonian $K$, both in joules. The old and the new principle describe the same motions if the integrands differ only by the total time derivative of some function $F$, since that contributes only end-point terms:

$$
\sum_ip_i\dot q_i-H=\sum_iP_i\dot Q_i-K+\frac{\dd F}{\dd t} .
$$

Suppose $q$ and $Q$ together can serve as the $2n$ independent variables, and take $F=F_1(q,Q,t)$. Its total derivative is

$$
\frac{\dd F_1}{\dd t}=\sum_i\left(\frac{\partial F_1}{\partial q_i}\dot q_i+\frac{\partial F_1}{\partial Q_i}\dot Q_i\right)+\frac{\partial F_1}{\partial t} .
$$

Since the $\dot q_i$ and $\dot Q_i$ can be varied independently, their coefficients must match on the two sides:

$$
p_i=\frac{\partial F_1}{\partial q_i},\qquad P_i=-\frac{\partial F_1}{\partial Q_i},\qquad K=H+\frac{\partial F_1}{\partial t} .
$$

The first set is solved for $Q(q,p,t)$, the second then gives $P(q,p,t)$. Solving is possible locally when the matrix $\partial^2F_1/\partial q_i\partial Q_j$ has non-zero determinant. This is the only condition on $F_1$.

## The four basic types

Sometimes $q$ and $Q$ are not independent. For the identity, $Q=q$, no $F_1$ exists. A [Legendre transform](legendre-transform.md) then exchanges one set of variables for another. Put $F_1=F_2(q,P,t)-\sum_iQ_iP_i$. Its derivative brings $-\sum_i(\dot Q_iP_i+Q_i\dot P_i)$, the terms in $\dot Q_i$ cancel, and

$$
\sum_ip_i\dot q_i-H=-\sum_iQ_i\dot P_i-K+\frac{\dd F_2}{\dd t} .
$$

Matching the coefficients of $\dot q_i$ and $\dot P_i$ gives the second row of the table; the others follow in the same way.

| Type | Variables | Relations | Relation to $F_1$ |
|---|---|---|---|
| $F_1$ | $q,Q$ | $p=\partial F_1/\partial q$, $P=-\partial F_1/\partial Q$ | |
| $F_2$ | $q,P$ | $p=\partial F_2/\partial q$, $Q=\partial F_2/\partial P$ | $F_1=F_2-QP$ |
| $F_3$ | $p,Q$ | $q=-\partial F_3/\partial p$, $P=-\partial F_3/\partial Q$ | $F_1=F_3+qp$ |
| $F_4$ | $p,P$ | $q=-\partial F_4/\partial p$, $Q=\partial F_4/\partial P$ | $F_1=F_4+qp-QP$ |

In every case $K=H+\partial F/\partial t$, and $F$ is an action, in $\mathrm{J\,s}$. For several degrees of freedom, types may be mixed, one for each pair.

The type is a matter of convenience and of what is possible. If the new coordinates depend only on the old ones, as in a change of coordinates, $q$ and $Q$ are not independent, and $F_2$ is the natural choice. If the transformation exchanges coordinates and momenta, $F_1$ works and $F_2$ fails, because then $P=-q$.

## Simple examples

**Exchange.** $F_1=qQ$ gives $p=Q$ and $P=-q$.

**Identity and rescaling.** $F_2=\lambda qP$ gives $p=\lambda P$ and $Q=\lambda q$; $\lambda=1$ is the identity.

**Change of coordinates.** $F_2=\sum_iQ_i(q)\,P_i$, where the $Q_i(q)$ are any new coordinates, gives $Q_i=Q_i(q)$ and $p_j=\sum_iP_i\,\partial Q_i/\partial q_j$, the correct rule for the momenta.

**Moving frame.** $F_2=(q-vt)(P+mv)$ gives $Q=q-vt$ and $p=P+mv$. For a free particle,

$$
K=\frac{(P+mv)^2}{2m}-v(P+mv)=\frac{P^2}{2m}-\frac12mv^2 .
$$

The constant $-\tfrac12mv^2$ has no effect on the motion, and $\dot Q=P/m$ as it should. With $m=2\unit{kg}$, $v=3\unit{m/s}$, $P=4\unit{kg\,m/s}$: $25-30=-5\unit J$, and $4-9=-5\unit J$.

## From a transformation back to its function

The argument also runs backwards. At fixed time, the relations of the first type say that

$$
\sum_i\left(p_i\,\dd q_i-P_i\,\dd Q_i\right)=\dd F_1 ,
$$

so a time-independent transformation is canonical when the left-hand side is an exact differential. Take the shear $Q=q+ap$, $P=p$, with $a$ a constant, which is the free motion of a particle for a time $t=am$. Here $p=(Q-q)/a$, and therefore

$$
p\,\dd q-P\,\dd Q=\frac{Q-q}{a}\,(\dd q-\dd Q)=\dd\left[-\frac{(Q-q)^2}{2a}\right] .
$$

The generating function is $F_1=-(Q-q)^2/(2a)$. Check: $\partial F_1/\partial q=(Q-q)/a=p$ and $-\partial F_1/\partial Q=(Q-q)/a=P$. Integrating the exact differential around any closed loop in phase space gives zero, so $\oint\sum_ip_i\,\dd q_i=\oint\sum_iP_i\,\dd Q_i$ whenever $F_1$ returns to its starting value. For one degree of freedom, each side is the area enclosed by the loop.

## Small steps and the motion itself

Take a function $G(q,P)$ and a small parameter $\varepsilon$, and add a little to the identity: $F_2=\sum_iq_iP_i+\varepsilon\,G(q,P)$. The relations are $p_i=P_i+\varepsilon\,\partial G/\partial q_i$ and $Q_i=q_i+\varepsilon\,\partial G/\partial P_i$. To first order in $\varepsilon$, $P$ may be replaced by $p$ inside $G$, so the changes are

$$
Q_i-q_i=\varepsilon\,\frac{\partial G}{\partial p_i}=\varepsilon\{q_i,G\},\qquad P_i-p_i=-\varepsilon\,\frac{\partial G}{\partial q_i}=\varepsilon\{p_i,G\},
$$

with the [Poisson bracket](poisson-brackets.md) normalized to $\{q,p\}=+1$. If $G=H$ and $\varepsilon=\dd t$, these are Hamilton's equations: the Hamiltonian generates the motion, one infinitesimal canonical step after another. If $G=p_x$, the step is a translation along $x$; if $G=L_z$, it is a rotation about $z$. A symmetry of $H$ is a step that leaves $H$ unchanged, $\{H,G\}=0$, and this says equally that $G$ is conserved: [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md) in Hamiltonian form.

## Worked example: the harmonic oscillator

For $H=p^2/2m+\tfrac12m\omega^2q^2$ take

$$
F_1(q,Q)=\tfrac12m\omega\,q^2\cot Q .
$$

The relations are

$$
p=\frac{\partial F_1}{\partial q}=m\omega q\cot Q,\qquad P=-\frac{\partial F_1}{\partial Q}=\frac{m\omega q^2}{2\sin^2Q} .
$$

The second gives $q$, and inserting it in the first gives $p$:

$$
q=\sqrt{\frac{2P}{m\omega}}\,\sin Q,\qquad p=\sqrt{2m\omega P}\,\cos Q .
$$

Substituting, with no extra term since $F_1$ does not contain $t$,

$$
K=\omega P\cos^2Q+\omega P\sin^2Q=\omega P .
$$

The new coordinate is absent from $K$, so $\dot P=0$ and $\dot Q=\partial K/\partial P=\omega$. The motion is solved: $P=E/\omega$ is constant and $Q=\omega t+Q_0$.

![The transformation generated for the harmonic oscillator. Left: an orbit in the (q, p) plane is an ellipse, and Q is the angle-like variable measured clockwise from the p axis. Right: in the (Q, P) plane the same orbit is a horizontal line. The shaded sector and the shaded strip, both from Q = 0 to π/3, have equal areas, and so do the whole ellipse and the whole rectangle.](../../../figures/mechanics/hamiltonian-mechanics/oscillator-generating-function.svg)

**Numbers.** Let $m=1\unit{kg}$, $\omega=2\unit{rad/s}$ and $P=0.05\unit{J\,s}$, as in the figure. The energy is $\omega P=0.1\unit J$. The semi-axes are $\sqrt{2P/(m\omega)}=0.224\unit m$ and $\sqrt{2m\omega P}=0.447\unit{kg\,m/s}$, and $\tfrac12m\omega^2q_\text{max}^2=\tfrac12\times4\times0.05=0.1\unit J$ agrees. The area of the ellipse is $\pi\times0.2236\times0.4472=0.314\unit{J\,s}$, the same as the rectangle $2\pi P=0.314\unit{J\,s}$: the map preserves area, as a canonical transformation must.

**Dimensional check.** $m\omega q^2$ has units $\mathrm{kg\,s^{-1}\,m^2}=\mathrm{J\,s}$, an action. Since $Q$ is a pure number, $P$ is an action too.

## Common mistakes and limits

- **Mixing up the variables held fixed.** In $\partial F_1/\partial q$, $Q$ is fixed; in $\partial F_2/\partial q$, $P$ is. The function must be written in its own pair of variables before it is differentiated.
- **Forgetting $\partial F/\partial t$.** For time-dependent transformations $K$ is not $H$ rewritten.
- **Taking any function at all.** $F_1=a(q)+b(Q)$ has zero mixed derivative and defines no transformation.
- **Looking for a physical meaning in $F$.** It is a tool for building the map. Adding a constant to it, or any function of time alone, leaves the transformation unchanged; the latter only adds a term without effect to $K$.
- **Expecting one formula everywhere.** The relations hold locally. In the oscillator, $\cot Q$ is singular at $Q=0$ and $\pi$, where $q=0$; the final map is smooth across those points, but at $P=0$ the angle $Q$ is undefined.

## Connections

Generating functions build on [canonical transformations](canonical-transformations.md). Asking for the $F_2$ that makes $K$ vanish gives the [Hamilton-Jacobi equation](hamilton-jacobi-equation.md), and the oscillator example is the first case of [action-angle variables](action-angle-variables.md). Generators close to the identity are the tool of [canonical perturbation theory](../integrable-systems-and-perturbations/canonical-perturbation-theory.md).
