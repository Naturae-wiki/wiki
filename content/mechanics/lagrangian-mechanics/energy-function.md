---
id: mechanics/lagrangian-mechanics/energy-function
title: "Energy function"
summary: "The Jacobi integral h = sum q' dL/dq' - L and when it equals the total energy."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, energy, conservation-laws]
aliases: [funzione energia, integrale di Jacobi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When the Lagrangian does not depend explicitly on time, a combination of the generalized velocities and momenta is conserved. This **energy function**, or Jacobi integral, often but not always coincides with the total energy.

## Definition and conservation

$$
h = \sum_j\dot q_j\frac{\partial L}{\partial\dot q_j} - L = \sum_j p_j\dot q_j - L
$$

Its time derivative, using [Lagrange's equations](lagranges-equations.md), is

$$
\frac{\dd h}{\dd t} = -\frac{\partial L}{\partial t}
$$

so if $L$ has no explicit time dependence, $h$ is conserved.

## When h is the energy

If the kinetic energy is a homogeneous quadratic function of the velocities, $T = \frac12\sum_{jk}a_{jk}(q)\dot q_j\dot q_k$, and the potential does not depend on the velocities, Euler's theorem on homogeneous functions gives $\sum_j\dot q_j\,\partial T/\partial\dot q_j = 2T$, hence

$$
h = 2T - (T - U) = T + U = E
$$

This holds when the constraints do not depend on time and the coordinates are fixed in an inertial frame.

## When h is not the energy

If the coordinates are attached to a moving frame, $T$ contains terms linear in $\dot q$ and terms without $\dot q$, and $h \neq E$. $h$ may be conserved while $E$ is not, or vice versa.

**Example: bead on a rotating hoop.** A bead slides without friction on a circular hoop of radius $R$ rotating about a vertical diameter at constant $\Omega$. With $\theta$ the angle from the bottom,

$$
L = \tfrac12 mR^2\left(\dot\theta^2 + \Omega^2\sin^2\theta\right) + mgR\cos\theta
$$

$L$ does not depend on $t$, so

$$
h = \tfrac12 mR^2\dot\theta^2 - \tfrac12 mR^2\Omega^2\sin^2\theta - mgR\cos\theta
$$

is conserved. The energy $E = T + U$, with the $+\frac12 mR^2\Omega^2\sin^2\theta$ term, is not: the motor driving the hoop does work on the bead. $h$ is the energy in the rotating frame, with $-\frac12 mR^2\Omega^2\sin^2\theta$ playing the role of the [centrifugal](../kinematics/centrifugal-force.md) potential energy.

## Connection to the Hamiltonian

Expressed in terms of the coordinates and momenta instead of the velocities, $h$ becomes the Hamiltonian $H(q, p, t)$ ([Legendre transform](../hamiltonian-mechanics/legendre-transform.md)). Its conservation for time-independent Lagrangians is the case of [Noether's theorem](noethers-theorem.md) for time translations.
