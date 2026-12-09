---
id: mechanics/oscillations/torsion-pendulum
title: "Torsion pendulum"
summary: "Angular oscillations under an elastic restoring torque, as in the Cavendish balance."
prerequisites: [mechanics/oscillations/harmonic-oscillator, mechanics/rigid-body/fixed-axis-rotation]
tags: [oscillations, rotation, elasticity]
aliases: [pendolo di torsione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **torsion pendulum** is a body suspended from a wire or fibre that twists. When the body is turned by an angle $\theta$, the twisted wire exerts a restoring torque proportional to the angle, and the body oscillates about the axis of the wire.

## Equation of motion

For small twists the restoring torque obeys an angular Hooke's law,

$$
\tau = -\kappa\,\theta
$$

where $\kappa$ is the **torsion constant** of the wire, in $\mathrm{N\,m/rad}$. With moment of inertia $I$ about the wire axis, [rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md) gives

$$
I\ddot\theta = -\kappa\,\theta, \qquad \omega_0 = \sqrt{\frac{\kappa}{I}}, \qquad T = 2\pi\sqrt{\frac I\kappa}
$$

Unlike the gravity pendulum, the equation is linear even for fairly large angles (as long as the wire is elastic), so the period does not depend on the amplitude.

## Torsion constant of a wire

For a wire of length $\ell$, radius $r$ and shear modulus $G$,

$$
\kappa = \frac{\pi G r^4}{2\ell}
$$

The strong dependence on $r^4$ means that very thin fibres (quartz, tungsten) give tiny $\kappa$ and hence extremely sensitive balances.

## Uses

- **Measuring moments of inertia.** Hang an object on a wire of known $\kappa$ and time the oscillation: $I = \kappa T^2/(4\pi^2)$. Comparing with a reference body of known $I$ eliminates $\kappa$.
- **Cavendish experiment (1798).** A light rod with two small lead spheres hangs from a fibre; two large spheres placed nearby attract the small ones, twisting the fibre by a tiny angle $\theta = \tau/\kappa$. Measuring $\kappa$ from the period of free oscillation (several minutes) and the deflection gives the gravitational constant $G$, and from it the mass of the Earth.
- **Coulomb's torsion balance** measured electric forces in the same way.
- **Mechanical watches.** The balance wheel with its hairspring is a torsion oscillator; its period sets the rate of the watch.

**Example.** A disc with $I = 2.0\times10^{-3}\unit{kg\,m^2}$ on a wire with $\kappa = 5.0\times10^{-3}\unit{N\,m/rad}$: $T = 2\pi\sqrt{0.40} \approx 4.0\unit{s}$.
