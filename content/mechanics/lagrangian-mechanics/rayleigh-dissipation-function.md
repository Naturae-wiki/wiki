---
id: mechanics/lagrangian-mechanics/rayleigh-dissipation-function
title: "Rayleigh dissipation function"
summary: "Including linear friction forces in Lagrange's equations."
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [analytical-mechanics, damping]
aliases: [funzione di dissipazione di Rayleigh]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Friction forces proportional to velocity have no potential, but they can be included in the Lagrangian formalism through the **Rayleigh dissipation function**.

## Definition

Suppose each particle feels a linear friction force $\vec F_i^\text{fr} = -\mathsf k_i\,\vec v_i$ (with $\mathsf k_i$ a constant, or a diagonal matrix for anisotropic friction). Define

$$
\mathcal F = \frac12\sum_i\left(k_{ix}v_{ix}^2 + k_{iy}v_{iy}^2 + k_{iz}v_{iz}^2\right)
$$

Then $\vec F_i^\text{fr} = -\nabla_{\vec v_i}\mathcal F$, and in generalized coordinates the friction contributes $Q_j^\text{fr} = -\partial\mathcal F/\partial\dot q_j$.

## Lagrange's equations with dissipation

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_j} - \frac{\partial L}{\partial q_j} + \frac{\partial\mathcal F}{\partial\dot q_j} = 0
$$

Two scalar functions, $L$ and $\mathcal F$, now determine the motion.

## Meaning: rate of energy loss

The power dissipated by friction is $\sum_i\vec F_i^\text{fr}\cdot\vec v_i = -2\mathcal F$. So $2\mathcal F$ is the rate at which mechanical energy is lost, and for a system whose energy function equals the energy,

$$
\frac{\dd E}{\dd t} = -2\mathcal F \le 0
$$

## Example: damped oscillator

For $L = \frac12 m\dot x^2 - \frac12 kx^2$ and $\mathcal F = \frac12 b\dot x^2$:

$$
m\ddot x + b\dot x + kx = 0
$$

the equation of the [damped oscillator](../oscillations/damped-oscillator.md).

## Example: coupled damped systems

For several degrees of freedom, $\mathcal F = \frac12\sum_{jk}b_{jk}\dot q_j\dot q_k$ is a quadratic form in the velocities, just as $T$ is. Together with the quadratic forms of $T$ and $U$ it gives the linear equations of damped coupled oscillators, and of electrical networks, where $\mathcal F$ is half the power dissipated in the resistors.
