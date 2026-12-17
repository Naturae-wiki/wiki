---
id: mechanics/work-and-energy/energy-diagrams
title: "Energy diagrams"
summary: "Reading one-dimensional motion from a potential-energy curve: turning points and allowed regions."
prerequisites: [mechanics/work-and-energy/force-and-potential-energy, mechanics/work-and-energy/conservation-of-mechanical-energy]
tags: [dynamics, energy, one-dimensional-motion]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, sections \"Equilibrium and stability\" and \"Predicting the direction of motion\"."
aliases: ["diagrammi dell'energia", "diagrammi dell'energia potenziale"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For motion in one dimension under a conservative force, the graph of the potential energy $U(x)$ together with the value of the total energy $E$ shows at a glance where the body can go and how fast it moves.

## Reading the diagram

From [conservation of mechanical energy](conservation-of-mechanical-energy.md), $\frac12 mv^2 = E - U(x)$. Hence:

- the body can be only where $U(x) \le E$ (**allowed regions**);
- its speed at $x$ is $v = \sqrt{2\,(E - U(x))/m}$, largest where $U$ is lowest;
- at **turning points**, where $U(x) = E$, the speed is zero and the body reverses;
- the force is $F = -\dd U/\dd x$: the body is pushed downhill on the curve.

![A potential-energy curve with two energy levels: at $E_1$ the body is trapped in the well between two turning points; at $E_2$ it can escape to the right.](../../../figures/mechanics/work-and-energy/energy-diagram.svg)

## Bound and unbound motion

- If the allowed region is bounded by two turning points, the motion is **bound**: the body oscillates back and forth. The period follows from separating variables, $\dd t = \dd x/v$:

$$
T = 2\int_{x_1}^{x_2}\frac{\dd x}{\sqrt{2\,(E - U(x))/m}}
$$

- If it extends to infinity on one side, the motion is **unbound**: the body comes in, turns around once, and leaves.

## Example: a molecule

The potential energy of two atoms as a function of their separation has a minimum at the bond length, rises steeply at short distances (repulsion) and approaches a constant at large distances. With energy below that constant the atoms vibrate about the minimum: they are bound in a molecule. With more energy they fly apart: the molecule dissociates. The depth of the well is the bond energy.

## Example: gravitational orbits

For a planet, radial motion is described by the same method using an [effective potential](../gravitation-and-central-forces/effective-potential.md) that includes the angular-momentum term; bound states are ellipses and unbound states hyperbolas.

## Equilibria

Points where $\dd U/\dd x = 0$ are equilibria. Minima of $U$ are stable, maxima unstable: see [stability of equilibrium](stability-of-equilibrium.md).

## Beyond classical mechanics

In quantum mechanics a particle can be found, with small probability, in regions where $U > E$, and can tunnel through barriers. The classical picture of sharp turning points is the limit of large energies and masses.
