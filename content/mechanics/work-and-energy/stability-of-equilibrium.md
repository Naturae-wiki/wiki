---
id: mechanics/work-and-energy/stability-of-equilibrium
title: "Stability of equilibrium"
summary: "Stable, unstable and neutral equilibrium from the curvature of the potential energy."
prerequisites: [mechanics/work-and-energy/energy-diagrams]
tags: [dynamics, energy, equilibrium]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Equilibrium and stability\": stable, unstable and neutral equilibria from U(x)."
aliases: ["stabilità dell'equilibrio"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A body is in **equilibrium** where the net force on it vanishes. Whether a small disturbance makes it return or run away is decided by the shape of the potential energy around that point.

## Equilibrium points

In one dimension, with $F = -\dd U/\dd x$, equilibrium points satisfy

$$
\frac{\dd U}{\dd x}(x_0) = 0
$$

## Three kinds of equilibrium

Expanding $U$ about $x_0$ to second order,

$$
U(x) \approx U(x_0) + \tfrac12 U''(x_0)\,(x - x_0)^2, \qquad F \approx -U''(x_0)\,(x - x_0)
$$

- **Stable**, $U''(x_0) > 0$ (minimum of $U$): the force pushes the body back. It oscillates about $x_0$ with angular frequency $\omega = \sqrt{U''(x_0)/m}$. Example: a ball at the bottom of a bowl, a pendulum hanging down.
- **Unstable**, $U''(x_0) < 0$ (maximum of $U$): the force pushes the body further away and the displacement grows exponentially, as $e^{\lambda t}$ with $\lambda = \sqrt{-U''/m}$. Example: a pencil balanced on its tip, a pendulum pointing straight up.
- **Neutral**, $U$ constant nearby: the body stays wherever it is put. Example: a ball on a flat table, a balanced seesaw.

If $U''(x_0) = 0$ higher derivatives decide: $U = x^4$ is stable, $U = x^3$ is unstable on one side.

![Stable, unstable and neutral equilibrium: a minimum, a maximum and a flat stretch of the potential energy.](../../../figures/mechanics/work-and-energy/equilibrium-types.svg)

**Example.** A particle has $U(x) = U_0\,(x^4/a^4 - 2x^2/a^2)$. $U'(x) = 0$ at $x = 0$ and $x = \pm a$. $U''(0) = -4U_0/a^2 < 0$ (unstable), $U''(\pm a) = 8U_0/a^2 > 0$ (stable). This double well models systems with two stable states, such as some molecules and bistable switches.

## More dimensions

In several dimensions an equilibrium is stable if $U$ has a local minimum there, i.e. if the matrix of second derivatives (the Hessian) is positive definite. If it has eigenvalues of both signs the point is a **saddle**, unstable along some directions. The stable case leads to [small oscillations](../oscillations/small-oscillations.md) with normal modes.

## Beyond energy

Energy arguments apply to conservative systems. With friction, a minimum of $U$ is still stable and the oscillations decay. For general dynamical systems, stability is analysed through the linearised equations of motion near [fixed points](../nonlinear-dynamics-and-chaos/fixed-points.md).
