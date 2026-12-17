---
id: thermodynamics/thermodynamic-potentials/stability-conditions
title: "Stability conditions"
summary: "Convexity of the potentials and the positivity of C_V and kappa_T."
prerequisites: [thermodynamics/thermodynamic-potentials/response-functions]
tags: [thermodynamics, stability, convexity]
aliases: [condizioni di stabilità]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Thermodynamic equilibrium must be **stable**: a small spontaneous fluctuation must not grow. Stability imposes sign conditions on the response functions and convexity conditions on the potentials.

## The conditions

For a simple fluid, stable equilibrium requires

$$
C_V > 0, \qquad \kappa_T > 0
$$

and consequently $C_p \ge C_V > 0$ and $\kappa_T \ge \kappa_S > 0$ ([response functions](response-functions.md)).

## Derivation from maximum entropy

Divide an isolated system into two equal halves and let a small amount of energy $\delta U$ pass from one to the other. The total entropy changes by

$$
\delta S = \frac12\left(\frac{\partial^2S}{\partial U^2}\right)_V\left[(\delta U)^2 + (-\delta U)^2\right] = \left(\frac{\partial^2S}{\partial U^2}\right)_V(\delta U)^2
$$

Equilibrium is a maximum of entropy, so this must be negative: $S$ must be **concave** in $U$. Since $\partial S/\partial U = 1/T$, $\partial^2S/\partial U^2 = -1/(T^2C_V)$, giving $C_V > 0$. Transferring volume instead gives $\kappa_T > 0$.

## Meaning

- $C_V > 0$: adding energy raises the temperature. Otherwise a slightly hotter region would heat up further by giving away energy, and temperature differences would grow.
- $\kappa_T > 0$: compressing increases the pressure. Otherwise a slightly compressed region would have lower pressure and collapse further.

These are the thermodynamic form of **Le Chatelier's principle**: a system in stable equilibrium responds to a perturbation in a way that opposes it.

## Convexity of the potentials

Equivalently, $U(S, V)$ is convex, $F(T, V)$ is convex in $V$ and concave in $T$, $G(T, p)$ is concave in both. The Legendre transforms preserve the information but flip convexity in the transformed variable.

## Instability and phase transitions

Where an approximate equation of state violates stability, for example the van der Waals isotherms below the critical temperature, which have a region with $(\partial p/\partial V)_T > 0$, the homogeneous phase is unstable and the system splits into two coexisting phases ([Maxwell construction](../thermodynamic-phase-transitions/maxwell-construction.md)).

## Gravitating systems

Self-gravitating systems such as stars have **negative** heat capacity: losing energy, a star contracts and heats up. They are not described by ordinary thermodynamic stability because gravity is long-range and their energy is not additive.
