---
id: mechanics/newtonian-dynamics/center-of-mass
title: Center of mass
summary: The mass-weighted average position of a system, which moves as if all the mass and all external forces were concentrated there.
prerequisites: [mechanics/newtonian-dynamics/systems-of-particles]
tags: [dynamics, many-body, center-of-mass]
aliases: [centro di massa, baricentro]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A complicated body can often be replaced, for the purpose of describing its overall motion, by a single point: the center of mass. A thrown spanner tumbles in a complicated way, but one point of it follows a perfect parabola.

## Definition

For particles of masses $m_i$ at positions $\vec r_i$, with total mass $M = \sum_i m_i$, the **center of mass** is at

$$
\vec R = \frac{1}{M}\sum_i m_i\,\vec r_i
$$

For a continuous body with density $\rho(\vec r)$ the sum becomes an integral over the volume: $\vec R = \frac1M\int \vec r\,\rho\,\dd V$, with $M = \int\rho\,\dd V$. The result does not depend on the origin chosen, only on the body; for a uniform body it lies on every symmetry plane, and may lie outside the body (a ring, a boomerang).

**Example 1.** Two masses, $2\unit{kg}$ at $x = 0$ and $3\unit{kg}$ at $x = 5\unit{m}$: $X = (2\cdot 0 + 3\cdot 5)/5 = 3\unit{m}$, closer to the heavier mass. For $m_2 \to 0$ the center of mass tends to the position of $m_1$.

**Example 2.** A thin rod of length $L$ along $x$ with linear density $\lambda(x) = \lambda_0 x/L$: $M = \int_0^L \lambda\,\dd x = \lambda_0 L/2$ and $\int_0^L x\lambda\,\dd x = \lambda_0 L^2/3$, so $X = (\lambda_0 L^2/3)/(\lambda_0 L/2) = 2L/3$, nearer the denser end.

## Motion of the center of mass

Differentiating the definition, $M\vec V = \sum_i m_i\vec v_i = \vec P$, the total momentum, so $\vec V = \dd\vec R/\dd t$. Using the result for [systems of particles](systems-of-particles.md),

$$
M\,\frac{\dd^2\vec R}{\dd t^2} = \vec F^\text{ext}
$$

The center of mass moves as a single particle of mass $M$ acted on by the total external force, whatever the internal forces. In a uniform gravitational field the external force is $M\vec g$, so $\vec R$ follows a parabola. If $\vec F^\text{ext} = 0$, $\vec V$ is constant. In particular, a person standing in a boat on still water who walks towards the shore moves the boat the other way, keeping the center of mass fixed.

## The center-of-mass frame

In the frame moving with velocity $\vec V$ the total momentum is zero, since $\sum_i m_i\vec v_i' = 0$. The kinetic energy then splits into two parts (König's theorem):

$$
K = \tfrac12 M V^2 + K_\text{rel}, \qquad K_\text{rel} = \sum_i \tfrac12 m_i v_i'^2
$$

where $v_i'$ are the velocities in the center-of-mass frame. Only $K_\text{rel}$ can be converted into internal energy in a collision.

**Example (Earth and Moon).** With $M_\text{Moon}/(M_\text{Earth} + M_\text{Moon}) \approx 0.01215$ and a separation of $3.844\times 10^5\unit{km}$, the center of mass of the pair lies $0.01215\cdot 3.844\times 10^5 \approx 4670\unit{km}$ from the center of the Earth, inside the Earth, whose radius is $6371\unit{km}$. Both bodies orbit this point.
