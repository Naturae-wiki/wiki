---
id: mechanics/rigid-body/rotational-kinetic-energy
title: "Rotational kinetic energy"
summary: "The kinetic energy of a rotating body, (1/2) I omega^2, and work done by torques."
prerequisites: [mechanics/rigid-body/moment-of-inertia, mechanics/work-and-energy/kinetic-energy]
tags: [rigid-body, energy, rotation]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 6.3 \"Rotational Motion\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Dynamics\" (rigid-body rotation)."
aliases: [energia cinetica di rotazione, energia cinetica rotazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A rotating body has kinetic energy even if its center of mass is at rest: every particle moves on a circle.

## Rotation about a fixed axis

A particle at distance $R_i$ from the axis has speed $\omega R_i$, so

$$
K = \sum_i\tfrac12 m_i\omega^2R_i^2 = \tfrac12 I\omega^2
$$

with $I$ the [moment of inertia](moment-of-inertia.md) about the axis. In terms of angular momentum, $K = L^2/(2I)$.

## General motion

For a rigid body moving and rotating, the first of [Koenig's theorems](../angular-momentum/koenigs-theorems.md) gives

$$
K = \tfrac12 Mv_\text{cm}^2 + \tfrac12 I_\text{cm}\,\omega^2
$$

(for rotation about an axis of fixed direction through the center of mass; in general, $\frac12\vec\omega\cdot\mathsf{I}\,\vec\omega$ with the [inertia tensor](inertia-tensor.md)).

## Work and power of a torque

When a torque $\tau$ about the axis turns the body by $\dd\theta$, it does work $\dd W = \tau\,\dd\theta$, and the power is $P = \tau\omega$. The rotational form of the [work-energy theorem](../work-and-energy/work-energy-theorem.md) is

$$
\int_{\theta_1}^{\theta_2}\tau\,\dd\theta = \tfrac12 I\omega_2^2 - \tfrac12 I\omega_1^2
$$

**Example.** A car engine delivering $200\unit{N\,m}$ at $3000\unit{rpm}$ ($314\unit{rad/s}$) produces $P = 62.8\unit{kW}$.

## Flywheels

A flywheel stores energy as rotation. A steel disc of mass $100\unit{kg}$ and radius $0.5\unit{m}$ ($I = 12.5\unit{kg\,m^2}$) spinning at $3000\unit{rpm}$ stores $\frac12\cdot12.5\cdot314^2 \approx 0.62\unit{MJ}$, about $0.17\unit{kWh}$. Flywheels smooth out the irregular power of engines, and some buses and racing cars use them to recover braking energy.

## Energy method for rolling and pulleys

Energy conservation including rotational energy gives speeds quickly. **Example.** A mass $m$ hanging from a rope wound on a disc pulley ($I = \frac12 MR^2$) falls a height $h$ from rest. With $v = \omega R$:

$$
mgh = \tfrac12 mv^2 + \tfrac12\cdot\tfrac12 MR^2\left(\frac vR\right)^2 \quad\Rightarrow\quad v = \sqrt{\frac{2gh}{1 + M/(2m)}}
$$

in agreement with the acceleration found in [rotation about a fixed axis](fixed-axis-rotation.md).
