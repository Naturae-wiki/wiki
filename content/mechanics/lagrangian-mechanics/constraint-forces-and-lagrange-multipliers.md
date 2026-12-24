---
id: mechanics/lagrangian-mechanics/constraint-forces-and-lagrange-multipliers
title: "Constraint forces and Lagrange multipliers"
summary: "Lagrange's equations of the first kind and how they give the constraint forces."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations, analysis/variational-and-asymptotic-methods/lagrange-multipliers]
tags: [analytical-mechanics, constraints, lagrange-multipliers]
aliases: [reazioni vincolari e moltiplicatori di Lagrange]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Lagrange's equations in independent coordinates are designed to make the constraint forces disappear. Sometimes they are exactly what one needs: will the string break, when does the car leave the crest of the hill, how much grip does the wheel require? The cure is to put back the coordinate that the constraint had removed. One pretends that the string could stretch, writes the equations with this extra freedom, and adds the unknown force needed to stop it from happening. That unknown is a **Lagrange multiplier**. The picture to keep in mind is a guard who allows no step off the path: the multiplier says how hard the guard must push. This page derives the method and uses it to find where a sliding body leaves a sphere.

## Lagrange's equations of the first kind

Use $n$ coordinates $q_1,\dots,q_n$ that are *not* all independent, but tied by $k$ independent holonomic [constraints](constraints.md) $f_a(q,t) = 0$, with $a = 1,\dots,k$. Let $L = T - U$ be the Lagrangian, in joules, written as if the constraints were absent. The equations of motion are

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j} = \sum_{a=1}^{k}\lambda_a\frac{\partial f_a}{\partial q_j}, \qquad j = 1,\dots,n .
$$

The **multipliers** $\lambda_a(t)$ are unknown functions of time. Together with $f_a = 0$ there are $n + k$ equations for $n$ coordinates and $k$ multipliers. The right-hand side is the generalized **constraint force**

$$
Q_j^\text{c} = \sum_a\lambda_a\frac{\partial f_a}{\partial q_j} .
$$

It is in newtons if $q_j$ is a length and in newton metres if it is an angle. The unit of $\lambda_a$ is that of energy divided by that of $f_a$.

## Where the multipliers come from

[D'Alembert's principle](dalemberts-principle.md), before any coordinates are eliminated, says that for ideal constraints

$$
\sum_{j=1}^{n}E_j\,\delta q_j = 0, \qquad E_j = \frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j},
$$

for every virtual displacement allowed by the constraints. We may not conclude $E_j = 0$, because the $\delta q_j$ are tied together. A virtual displacement at fixed time must keep each $f_a$ at zero, so

$$
\sum_j\frac{\partial f_a}{\partial q_j}\,\delta q_j = 0, \qquad a = 1,\dots,k .
$$

Multiply each of these by a number $\lambda_a$, still to be chosen, and subtract:

$$
\sum_j\Big(E_j - \sum_a\lambda_a\frac{\partial f_a}{\partial q_j}\Big)\delta q_j = 0 .
$$

Because the constraints are independent, $k$ of the $\delta q_j$ can be expressed through the other $n - k$. Choose the $k$ numbers $\lambda_a$ so that the brackets of those $k$ dependent coordinates vanish. What remains contains only independent $\delta q_j$, so their brackets must vanish as well. All $n$ brackets are zero, which are the equations above. $\blacksquare$

The argument is the one behind [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md) for constrained extrema. At each instant the list of the $E_j$ is a combination of the gradients of the constraints. For a single surface this says that the constraint force is perpendicular to it, as expected for a smooth one.

## Worked example: sliding off a sphere

A small puck of mass $m$ starts practically from rest at the top of a smooth fixed sphere of radius $R$ and slides down. Where does it lose contact?

Use polar coordinates about the centre of the sphere, with $\theta$ measured from the vertical, and keep $r$ as a variable. The constraint is $f = r - R = 0$, and

$$
L = \tfrac12m(\dot r^2 + r^2\dot\theta^2) - mgr\cos\theta .
$$

Here $\partial f/\partial r = 1$ and $\partial f/\partial\theta = 0$. The two equations are

$$
m\ddot r - mr\dot\theta^2 + mg\cos\theta = \lambda, \qquad \frac{\dd}{\dd t}(mr^2\dot\theta) - mgr\sin\theta = 0 .
$$

Only now impose $r = R$, $\ddot r = 0$. The first equation gives the multiplier, which is the radial constraint force, positive outwards. It is the [normal force](../newtonian-dynamics/normal-force.md):

$$
\lambda = mg\cos\theta - mR\dot\theta^2 .
$$

The second becomes $R\ddot\theta = g\sin\theta$. Multiply it by $\dot\theta$ and integrate from rest at $\theta = 0$: $\tfrac12R\dot\theta^2 = g(1 - \cos\theta)$. Substituting,

$$
\lambda = mg\,(3\cos\theta - 2) .
$$

![Left: a puck slides from the top of a smooth sphere. The arrows show the normal force to scale at 0, 15, 30 and 40 degrees; at 48.2 degrees it vanishes and the puck leaves on a parabola. Right: the multiplier in units of the weight. Beyond 48.2 degrees (dashed) the sphere would have to pull.](../../../figures/mechanics/lagrangian-mechanics/sliding-off-a-sphere.svg)

A sphere can push but not pull. The solution is valid only while $\lambda \ge 0$, that is until $\cos\theta = 2/3$, or $\theta = 48.2^\circ$, whatever the mass and the radius.

**Numbers.** For $m = 0.20\unit{kg}$ and $R = 1.0\unit{m}$, $\lambda$ falls from $1.96\unit{N}$ at the top to $1.17\unit{N}$ at $30^\circ$. The puck leaves with $v^2 = 2gR(1 - \tfrac23)$, so $v = 2.56\unit{m/s}$. **Check:** at that point the weight alone must supply the centripetal force. Its radial component is $mg\cos\theta = 1.31\unit{N}$, and $mv^2/R = 0.20\times6.54 = 1.31\unit{N}$.

A bead threaded on a circular wire obeys the same equations beyond $48.2^\circ$. The wire *can* pull inwards, and the dashed curve is then the true force.

## Two more examples

**Tension in a pendulum.** For a bob of mass $m$ on a string of length $\ell$, measure $\theta$ from the downward vertical, with $f = r - \ell$ and $L = \tfrac12m(\dot r^2 + r^2\dot\theta^2) + mgr\cos\theta$. The $r$ equation with $r = \ell$ gives

$$
\lambda = -(m\ell\dot\theta^2 + mg\cos\theta) .
$$

The minus sign says that the force points inwards; its size is the string tension. For $m = 0.50\unit{kg}$ released from rest at $60^\circ$, energy conservation gives $\ell\dot\theta^2 = 2g(1 - \cos60^\circ) = g$ at the bottom. The tension there is $2mg = 9.8\unit{N}$, twice the weight.

**Friction in rolling.** A hoop of mass $M$ and radius $R$ rolls down a slope of angle $\alpha$. Let $x$ be the distance travelled and $\phi$ the angle turned, with $f = x - R\phi = 0$ and $L = \tfrac12M\dot x^2 + \tfrac12MR^2\dot\phi^2 + Mgx\sin\alpha$. The equations are

$$
M\ddot x - Mg\sin\alpha = \lambda, \qquad MR^2\ddot\phi = -\lambda R .
$$

With $\ddot x = R\ddot\phi$ the second reads $M\ddot x = -\lambda$, and the first then gives $\lambda = -\tfrac12Mg\sin\alpha$. In the $x$ equation it is a force up the slope: static friction, as found in [rolling motion](../rigid-body/rolling-motion.md). In the $\phi$ equation the same multiplier appears as the torque $-\lambda R$. For $M = 2.0\unit{kg}$ and $\alpha = 20^\circ$ the friction is $3.4\unit{N}$.

## Constraints on velocities

A velocity condition that cannot be integrated, such as that of a coin free to roll in any direction, cannot be removed by choosing coordinates. If it is linear in the velocities,

$$
\sum_ja_{aj}(q,t)\,\dot q_j + a_{a0}(q,t) = 0 ,
$$

virtual displacements satisfy $\sum_ja_{aj}\,\delta q_j = 0$, with no $a_{a0}$ because time is frozen. The derivation goes through word for word with $a_{aj}$ in place of $\partial f_a/\partial q_j$. For the coin of the page on [constraints](constraints.md), $\dot x - R\dot\varphi\cos\theta = 0$ gives a force $\lambda_1$ on $x$ and a torque $-\lambda_1R\cos\theta$ on $\varphi$.

For holonomic constraints one may instead add $\sum_a\lambda_af_a$ to $L$ and vary the action. For non-integrable ones, adding the velocity conditions to $L$ in this way gives different equations, which do not describe a rolling body.

## Common mistakes

- **Imposing the constraint too early.** With $r = R$ inserted in $L$, the $r$ equation is lost and with it the force. Differentiate first.
- **Taking $\lambda$ itself for the force.** The force is $\lambda\,\partial f/\partial q_j$. Writing the sphere as $f = r^2 - R^2$ changes $\lambda$ by a factor $1/(2R)$ but leaves the force the same.
- **Ignoring the sign.** For surfaces and strings the sign of $\lambda$ decides whether the constraint is still active.
- **Assuming that constraint forces never do work.** Their power is $\sum_{a,j}\lambda_a(\partial f_a/\partial q_j)\dot q_j = -\sum_a\lambda_a\,\partial f_a/\partial t$, using $\dd f_a/\dd t = 0$. It vanishes for fixed constraints but not for moving ones.

## Connections

This page builds on [Lagrange's equations](lagranges-equations.md), which correspond to eliminating the constraints first. If only equilibrium matters, the same multipliers appear in the [principle of virtual work](virtual-work-principle.md). Friction from sliding is not an ideal constraint force and has to be added separately, or, when it is proportional to velocity, through the [Rayleigh dissipation function](rayleigh-dissipation-function.md).
