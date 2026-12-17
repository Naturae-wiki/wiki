---
id: mechanics/work-and-energy/conservation-of-mechanical-energy
title: "Conservation of mechanical energy"
summary: "With only conservative forces doing work, kinetic plus potential energy is constant."
prerequisites: [mechanics/work-and-energy/potential-energy, mechanics/work-and-energy/work-energy-theorem]
tags: [dynamics, energy, conservation-laws]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.2 \"Mechanical Energy and Conservation of Energy\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Work and Potential Energy\"."
aliases: ["conservazione dell'energia meccanica"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
If the only forces that do work on a body are [conservative](conservative-forces.md), the sum of its kinetic and potential energy, the **mechanical energy**, stays constant:

$$
E = K + U = \tfrac12 mv^2 + U(\vec r) = \text{const}
$$

## Proof

By the [work-energy theorem](work-energy-theorem.md), the total work done on the body equals $\Delta K$. By the definition of [potential energy](potential-energy.md), the work of conservative forces equals $-\Delta U$. If no other force does work, $\Delta K = -\Delta U$, i.e. $\Delta(K + U) = 0$.

Forces that do no work, such as a normal force on a fixed surface or the tension of a pendulum string, may act without spoiling the conservation.

## Using the law

Energy conservation relates speeds and positions without needing the time or the details of the path.

**Example 1: roller coaster.** A car starts from rest at height $h_0 = 30\unit{m}$. Ignoring friction, at height $h$ its speed is $v = \sqrt{2g(h_0 - h)}$: at the bottom, $v \approx 24.3\unit{m/s}$, whatever the shape of the track.

**Example 2: loop-the-loop.** A ball slides without friction down a ramp and around a vertical loop of radius $R$. At the top of the loop it needs $v^2 \ge gR$ (so that the [normal force](../newtonian-dynamics/normal-force.md) does not become negative). Energy conservation from release height $h$ gives $v^2 = 2g(h - 2R)$, so

$$
h \ge \tfrac52 R
$$

**Example 3: pendulum.** A bob released from angle $\theta_0$ has at the lowest point $v = \sqrt{2gL(1 - \cos\theta_0)}$.

![Energy of a body moving in a potential well: the total energy $E$ is constant, kinetic energy is the gap between $E$ and $U(x)$.](../../../figures/mechanics/work-and-energy/energy-exchange.svg)

## Systems

For a system of particles interacting through conservative internal forces and subject to conservative external forces, $K_\text{tot} + U_\text{tot}$ is conserved, where $U_\text{tot}$ includes the interaction energy of every pair.

## When it fails

Friction, drag, and inelastic deformations convert mechanical energy into internal energy: the change in mechanical energy then equals the work of the [non-conservative forces](work-of-non-conservative-forces.md). Total energy, including internal energy, is still conserved: that is the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md).
