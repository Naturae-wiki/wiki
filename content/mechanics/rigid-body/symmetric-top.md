---
id: mechanics/rigid-body/symmetric-top
title: Symmetric top
summary: A rigid body with two equal principal moments spinning under gravity or torque-free.
prerequisites: [mechanics/rigid-body/eulers-equations, mechanics/rigid-body/euler-angles]
tags: [rigid-body, rotation, top]
aliases: [trottola simmetrica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A symmetric top is a rigid body with principal moments $I_1 = I_2 \ne I_3$ about a fixed point, so that it has an axis of symmetry (the figure axis). Using the [Euler angles](euler-angles.md) $\phi,\theta,\psi$, its motion can be reduced to a few conserved quantities.

## Lagrangian and conserved quantities

Let the top be fixed at its tip, with its centre of mass at distance $l$ along the figure axis and total mass $M$. With $\theta$ the angle between the figure axis and the upward vertical, the kinetic energy from the Euler-angle formulas and the potential energy $Mgl\cos\theta$ give

$$
\mathcal L = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 - Mgl\cos\theta .
$$

The angles $\phi$ and $\psi$ do not appear explicitly, so their conjugate momenta are conserved:

$$
p_\psi = I_3\omega_3 = \text{const}, \qquad p_\phi = I_1\dot\phi\sin^2\theta + I_3\omega_3\cos\theta = \text{const},
$$

where $\omega_3 = \dot\psi + \dot\phi\cos\theta$ is the angular velocity component along the figure axis. The total energy is also conserved. Eliminating $\dot\phi$ leaves a one-dimensional problem for $\theta$ in an effective potential, which produces the bobbing motion called nutation (see [precession and nutation](precession-and-nutation.md)).

## Torque-free top

Set $g = 0$. Then the angular momentum $\vec L$ is constant in space; choose the fixed $z$ axis along it. Euler's equations give $\omega_3$ constant, and the angle between $\vec L$ and the figure axis is constant too, so $\theta$ is constant. From $p_\phi = L$ and $\dot\theta = 0$, together with $L\cos\theta = I_3\omega_3$:

$$
\dot\phi = \frac{L}{I_1}, \qquad \dot\psi = L\cos\theta\left(\frac{1}{I_3} - \frac{1}{I_1}\right).
$$

The figure axis precesses around $\vec L$ at rate $\dot\phi = L/I_1$ while the body spins about its axis at rate $\dot\psi$. The three vectors $\vec L$, $\vec\omega$ and the figure axis always lie in one plane.

**Example.** Take $I_1 = 2\unit{kg\,m^2}$, $I_3 = 1\unit{kg\,m^2}$ (an elongated body), $L = 4\unit{kg\,m^2/s}$ and $\theta = 60^\circ$. Then $\dot\phi = 4/2 = 2\unit{rad/s}$ and $\omega_3 = L\cos\theta/I_3 = 2\unit{rad/s}$. The spin rate is $\dot\psi = 4(0.5)(1 - 0.5) = 1\unit{rad/s}$, which agrees with $\dot\psi = \omega_3 - \dot\phi\cos\theta = 2 - 1$. As a check on the kinetic energy: $K = L^2/(2I_1)\,\sin^2\theta + L^2\cos^2\theta/(2I_3) = 3 + 2 = 5\unit{J}$, equal to $\tfrac12(L\cdot\omega)$ with $\vec\omega\cdot\vec L = 10\unit{J}$.

## Top in a gravitational field

With $g\neq0$, the effective potential for $\theta$ is

$$
V_\text{eff}(\theta) = \frac{(p_\phi - p_\psi\cos\theta)^2}{2I_1\sin^2\theta} + Mgl\cos\theta ,
$$

and the energy equation is $E' = \tfrac12 I_1\dot\theta^2 + V_\text{eff}(\theta)$, where $E'= E - p_\psi^2/(2I_3)$ is constant. The tilt $\theta$ oscillates between two turning angles. The azimuthal rate is $\dot\phi = (p_\phi - p_\psi\cos\theta)/(I_1\sin^2\theta)$, so its sign can change between the turning angles if $p_\phi - p_\psi\cos\theta$ vanishes in the range, giving loops in the path of the figure axis. In the special case of steady precession, $\theta$ stays at the minimum of $V_\text{eff}$. In the limit $g\to0$ the gravitational term vanishes and the torque-free results above are recovered.
