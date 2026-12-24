---
id: mechanics/lagrangian-mechanics/velocity-dependent-potentials
title: "Velocity-dependent potentials"
summary: "Generalized potentials, with the Lagrangian of a charged particle in an electromagnetic field."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, electromagnetism, lagrangian]
aliases: [potenziali dipendenti dalla velocità, potenziale generalizzato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The force on a charge in a magnetic field depends on how fast it moves and always points sideways. It does no work, so it cannot come from an ordinary potential energy. Yet it does have a Lagrangian, provided the "potential" is allowed to contain the velocity. The price is that momentum changes meaning. Besides $m\vec v$, a charge in a field carries an extra piece that depends on where it is, and only the sum obeys simple conservation laws. The picture to keep in mind is an account with two columns: as the charge moves, momentum passes from one column to the other while the total, along any direction in which the potentials do not change, stays fixed. This page defines such potentials, derives the magnetic force from one, and uses the two columns to solve a motion almost without calculation.

## Generalized potentials

Write [Lagrange's equations](lagranges-equations.md) with generalized forces $Q_j$ for coordinates $q_j$, where $T$ is the kinetic energy:

$$
\frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_j} - \frac{\partial T}{\partial q_j} = Q_j .
$$

A **generalized potential** is a function $U(q,\dot q,t)$, in joules, such that

$$
Q_j = -\frac{\partial U}{\partial q_j} + \frac{\dd}{\dd t}\frac{\partial U}{\partial\dot q_j} .
$$

Move both terms to the left. They combine with those of $T$, and with $L = T - U$ the equations keep their usual form,

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j} = 0 .
$$

If $U$ does not contain velocities, the second term vanishes and $U$ is the ordinary [potential energy](../work-and-energy/potential-energy.md).

## A charge in an electromagnetic field

From here on $q$ is the charge, in coulombs, and the coordinates are $x, y, z$. The **Lorentz force** is $\vec F = q(\vec E + \vec v\times\vec B)$, with $\vec E$ in $\mathrm{V/m}$ and $\vec B$ in tesla. The fields can be written through a scalar potential $\phi$, in volts, and a vector potential $\vec A$, in $\mathrm{T\,m}$:

$$
\vec E = -\nabla\phi - \frac{\partial\vec A}{\partial t}, \qquad \vec B = \nabla\times\vec A .
$$

**Claim.** The Lorentz force has the generalized potential and the Lagrangian

$$
U = q\phi - q\,\vec v\cdot\vec A, \qquad L = \tfrac12mv^2 - q\phi + q\,\vec v\cdot\vec A .
$$

**Proof**, for the $x$ component. The first term of $Q_x$ is

$$
-\frac{\partial U}{\partial x} = -q\frac{\partial\phi}{\partial x} + q\left(\dot x\frac{\partial A_x}{\partial x} + \dot y\frac{\partial A_y}{\partial x} + \dot z\frac{\partial A_z}{\partial x}\right).
$$

For the second, $\partial U/\partial\dot x = -qA_x$. Its total derivative follows the particle, so it includes the change of $A_x$ from place to place:

$$
\frac{\dd}{\dd t}\frac{\partial U}{\partial\dot x} = -q\left(\frac{\partial A_x}{\partial t} + \dot x\frac{\partial A_x}{\partial x} + \dot y\frac{\partial A_x}{\partial y} + \dot z\frac{\partial A_x}{\partial z}\right).
$$

Add the two. The terms with $\dot x$ cancel, and the rest groups into fields:

$$
Q_x = q\underbrace{\left(-\frac{\partial\phi}{\partial x} - \frac{\partial A_x}{\partial t}\right)}_{E_x} + q\dot y\underbrace{\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right)}_{B_z} - q\dot z\underbrace{\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right)}_{B_y} .
$$

This is $q\,[E_x + (\vec v\times\vec B)_x]$. The other components follow by renaming the axes in cyclic order. $\blacksquare$

## Canonical momentum and energy

The momentum conjugate to the position is

$$
\vec p = \frac{\partial L}{\partial\vec v} = m\vec v + q\vec A .
$$

This **canonical momentum** is not the mechanical momentum $m\vec v$. If a coordinate is absent from $L$, it is the corresponding component of $\vec p$ that is conserved ([cyclic coordinates](cyclic-coordinates.md)). Both terms are in $\mathrm{kg\,m/s}$, since $1\unit{C\,T\,m} = 1\unit{kg\,m/s}$.

The [energy function](energy-function.md) is

$$
h = \vec p\cdot\vec v - L = \tfrac12mv^2 + q\phi .
$$

The magnetic term has cancelled, because it is linear in the velocity: a magnetic field stores no energy in the motion of the charge. Written with $\vec p$, the same quantity is $|\vec p - q\vec A|^2/(2m) + q\phi$. Replacing $\vec p$ by $\vec p - q\vec A$ in the free expression is called *minimal coupling*, and quantum mechanics uses the same rule with $\vec p\to-i\hbar\nabla$.

## Worked example: a proton in crossed fields

A proton starts from rest at the origin in uniform fields $\vec E = E\,\uI$ and $\vec B = B\,\uK$, with $E = 1000\unit{V/m}$ and $B = 0.10\unit{T}$. How far does it get along $\vec E$?

Choose $\phi = -Ex$ and $\vec A = (0, Bx, 0)$, whose curl is $B\,\uK$. For motion in the plane,

$$
L = \tfrac12m(\dot x^2 + \dot y^2) + qEx + qBx\dot y .
$$

Neither $y$ nor $t$ appears, so two quantities are conserved. Both are zero at the start:

$$
p_y = m\dot y + qBx = 0, \qquad h = \tfrac12m(\dot x^2 + \dot y^2) - qEx = 0 .
$$

The first gives $\dot y = -\omega x$, with $\omega = qB/m$. At the farthest point $\dot x = 0$, and the second becomes $\tfrac12m\omega^2x^2 = qEx$. Hence

$$
x_\text{max} = \frac{2E}{\omega B} = \frac{2mE}{qB^2} .
$$

![Left: the path of a proton released from rest in crossed fields, a cycloid that never goes beyond x = 2.09 mm and drifts towards negative y; dots at equal time steps. Right: the mechanical momentum along y (solid) and the term qBx (dashed) mirror each other, and their sum, the canonical momentum, stays zero.](../../../figures/mechanics/lagrangian-mechanics/crossed-fields-momentum.svg)

**Numbers.** With $q = 1.602\times10^{-19}\unit{C}$ and $m = 1.673\times10^{-27}\unit{kg}$, $\omega = 9.58\times10^6\unit{rad/s}$ and $x_\text{max} = 2.09\unit{mm}$. The speed there is $\omega x_\text{max} = 2E/B = 2.0\times10^4\unit{m/s}$. **Check:** the kinetic energy $\tfrac12mv^2 = 3.35\times10^{-19}\unit{J}$, or $2.09\unit{eV}$, is the work of the electric field over $2.09\unit{mm}$.

For the full path, the $x$ equation $m\ddot x = qE + qB\dot y$ with $\dot y = -\omega x$ becomes $\ddot x = qE/m - \omega^2x$. Its solution from rest is

$$
x = \frac{E}{\omega B}(1 - \cos\omega t), \qquad y = -\frac{E}{\omega B}(\omega t - \sin\omega t),
$$

a cycloid. On average the proton drifts at $E/B = 10^4\unit{m/s}$ along $-y$, at right angles to both fields. This drift is studied in [single-particle motion in fields](../../plasma-physics/basic-concepts/single-particle-motion-in-fields.md).

**Limits.** As $E\to0$ the proton, released from rest, stays where it is: a constant magnetic field cannot set a charge in motion. As $B\to0$ the distance $x_\text{max}$ grows without bound, and the proton simply falls along $\vec E$. The dependence $1/B^2$ means that doubling the field cuts the reach by four. This is how a strong enough magnetic field stops charges released at one plate from reaching the other, although they are pulled towards it. Notice also what was *not* needed: the path. Two conserved quantities gave the turning point from algebra alone, which is the practical reward for finding the right momentum.

## Gauge freedom

The potentials are not unique. For any function $\chi(\vec r,t)$, the change

$$
\vec A' = \vec A + \nabla\chi, \qquad \phi' = \phi - \frac{\partial\chi}{\partial t}
$$

leaves $\vec E$ and $\vec B$ as they were. The Lagrangian changes by

$$
L' - L = q\frac{\partial\chi}{\partial t} + q\,\vec v\cdot\nabla\chi = q\frac{\dd\chi}{\dd t},
$$

a total time derivative, which does not affect the equations of motion ([principle of least action](principle-of-least-action.md)).

The canonical momentum does change, by $q\nabla\chi$. In the example we could use $\vec A' = \tfrac12B(-y, x, 0)$, obtained with $\chi = -\tfrac12Bxy$. Then $L'$ contains $y$, and $p_y' = m\dot y + \tfrac12qBx$ is not conserved. The motion is the same and the symmetry is still there, but it is hidden. Of the two momenta, only $m\vec v$ is independent of the choice.

## Where the method applies

**Rotating frames.** With $\vec v$ now measured in a frame turning at $\vec\Omega$, the kinetic energy is $\tfrac12m|\vec v + \vec\Omega\times\vec r|^2$. Its cross term $m\vec v\cdot(\vec\Omega\times\vec r)$ has the form $q\,\vec v\cdot\vec A$, and yields the [Coriolis force](../kinematics/coriolis-force.md) just as $q\vec A$ yields the magnetic force. The term $\tfrac12m|\vec\Omega\times\vec r|^2$ gives the [centrifugal force](../kinematics/centrifugal-force.md).

**Not friction.** The force must not contain accelerations, so $U$ can be at most linear in $\vec v$. The derivation above then shows that the velocity enters the force through $\partial A_y/\partial x - \partial A_x/\partial y$ and its companions, which are antisymmetric: the $x$ velocity never contributes to the $x$ force. A drag $-b\dot x$ does exactly that, so it has no generalized potential. It is handled with the [Rayleigh dissipation function](rayleigh-dissipation-function.md).

## Common mistakes

- **Reading $U$ as an energy.** The conserved energy is $\tfrac12mv^2 + q\phi$, without the $\vec v\cdot\vec A$ term.
- **Using $\partial\vec A/\partial t$ for $\dd\vec A/\dd t$.** Even in a constant field the particle meets a changing $\vec A$ as it moves.
- **Treating $\vec p$ as measurable.** It depends on the gauge, while $m\vec v$ does not.
- **High speeds.** The kinetic term is valid for $v\ll c$. In relativity it is replaced, while the terms with $\phi$ and $\vec A$ stay the same.

## Connections

The page extends [Lagrange's equations](lagranges-equations.md) to a force that does no work. The Lagrangian leads directly to the Hamiltonian treatment in [Hamilton's equations](../hamiltonian-mechanics/hamiltons-equations.md), where $\vec p$ rather than $\vec v$ is the natural variable.
