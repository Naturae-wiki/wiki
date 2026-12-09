---
id: mechanics/lagrangian-mechanics/noethers-theorem
title: "Noether's theorem"
summary: Every continuous symmetry of the action corresponds to a conserved quantity.
prerequisites: [mechanics/lagrangian-mechanics/principle-of-least-action, mechanics/lagrangian-mechanics/cyclic-coordinates]
tags: [noether, symmetry, conservation-laws]
aliases: [teorema di Noether]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Noether's theorem connects symmetries to conserved quantities: if a continuous transformation of the coordinates leaves the equations of motion unchanged (more precisely, leaves the action unchanged up to end-point terms), there is a function of $q$, $\dot q$ and $t$ that stays constant along every actual motion.

## Statement

Let $L(q,\dot q,t)$ be a Lagrangian for coordinates $q_1,\dots,q_n$ and let $p_i=\partial L/\partial\dot q_i$ be the generalized momenta. Consider the one-parameter family of transformations

$$
q_i\to q_i+\varepsilon K_i(q),
$$

with $\varepsilon$ a small constant and $K_i$ given functions. The transformation is a **symmetry** if the Lagrangian changes at most by a total time derivative,

$$
\delta L=\varepsilon\,\frac{\dd F}{\dd t}
$$

for some function $F(q,t)$ (with $F=0$ if $L$ is strictly invariant). Then the quantity

$$
Q=\sum_i p_i K_i-F
$$

is conserved: $\dot Q=0$ on solutions of the Euler-Lagrange equations.

## Proof

To first order in $\varepsilon$,

$$
\delta L=\varepsilon\sum_i\left(\frac{\partial L}{\partial q_i}K_i+\frac{\partial L}{\partial\dot q_i}\dot K_i\right).
$$

On a solution, $\partial L/\partial q_i=\dot p_i$ by the [Euler-Lagrange equation](principle-of-least-action.md), so

$$
\delta L=\varepsilon\sum_i\left(\dot p_iK_i+p_i\dot K_i\right)=\varepsilon\,\frac{\dd}{\dd t}\sum_i p_iK_i .
$$

Equating this to $\varepsilon\,\dd F/\dd t$ gives $\dd(\sum_i p_iK_i-F)/\dd t=0$.

## Worked examples

**Rotation symmetry.** A particle of mass $m$ in a central potential, in plane polar coordinates, has $L=\tfrac12 m(\dot r^2+r^2\dot\varphi^2)-V(r)$. The shift $\varphi\to\varphi+\varepsilon$ (so $K_\varphi=1$, all other $K=0$) leaves $L$ unchanged, hence $p_\varphi=mr^2\dot\varphi$ is conserved. For $m=2\unit{kg}$, $r=3\unit m$, $\dot\varphi=0.5\unit{rad/s}$ this is $2\cdot9\cdot0.5=9\unit{kg\,m^2/s}$, the angular momentum.

**A symmetry with $F\neq0$.** For free fall, $L=\tfrac12m\dot y^2-mgy$, the shift $y\to y+\varepsilon$ changes $L$ by $-mg\varepsilon=\varepsilon\,\dd(-mgt)/\dd t$, so $F=-mgt$. The conserved quantity is $Q=m\dot y+mgt$. It is constant because $\dot y=\dot y_0-gt$; it is the initial momentum, and expresses that momentum changes only by the impulse of gravity.

**Dimensional check.** In the free-fall case $m\dot y$ and $mgt$ are both momenta, $[M][L][T]^{-1}$, so the sum is consistent. In the rotation case $p_\varphi$ has the dimension of an action, because $\varphi$ is dimensionless.

The most important cases, translations, rotations and time shifts, are collected in [symmetries and conservation laws](symmetries-and-conservation-laws.md).
