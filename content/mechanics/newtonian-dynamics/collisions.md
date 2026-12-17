---
id: mechanics/newtonian-dynamics/collisions
title: Collisions
summary: Interactions between bodies that are brief compared with the observation time; momentum is conserved, and kinetic energy is conserved only in elastic collisions.
prerequisites: [mechanics/newtonian-dynamics/conservation-of-momentum]
tags: [dynamics, momentum, collisions]
aliases: [urti, collisioni]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

In a collision two bodies interact strongly for a short time. By the [impulse approximation](impulse.md), the external forces during the collision are negligible compared with the mutual forces, so the total [momentum](momentum.md) is conserved. Collisions are classified by what happens to the kinetic energy.

## Types of collision

For two bodies with masses $m_1, m_2$ and velocities before and after $\vec v_1, \vec v_2$ and $\vec v_1', \vec v_2'$,

$$
m_1\vec v_1 + m_2\vec v_2 = m_1\vec v_1' + m_2\vec v_2'
$$

always holds. In an **elastic** collision the total kinetic energy $K = \tfrac12 m_1 v_1^2 + \tfrac12 m_2 v_2^2$ is also unchanged; in an **inelastic** collision $K$ decreases (part goes into heat, deformation, sound); in a **perfectly inelastic** collision the bodies move together afterwards, which gives the maximum loss of kinetic energy compatible with momentum conservation.

## One-dimensional elastic collision

Along a line, with the notation above, the two conservation laws can be solved together. Subtracting the equations $m_1(v_1 - v_1') = m_2(v_2' - v_2)$ and $m_1(v_1^2 - v_1'^2) = m_2(v_2'^2 - v_2^2)$ and dividing gives $v_1 + v_1' = v_2 + v_2'$, i.e. the relative velocity reverses: $v_2' - v_1' = -(v_2 - v_1)$. The final velocities are then

$$
v_1' = \frac{m_1 - m_2}{m_1 + m_2}\,v_1 + \frac{2m_2}{m_1 + m_2}\,v_2, \qquad v_2' = \frac{2m_1}{m_1 + m_2}\,v_1 + \frac{m_2 - m_1}{m_1 + m_2}\,v_2
$$

Limiting cases with $v_2 = 0$: for $m_1 = m_2$ the bodies exchange velocities ($v_1' = 0$, $v_2' = v_1$); for $m_2 \gg m_1$ the light body bounces back, $v_1' \to -v_1$, while the heavy body hardly moves; for $m_1 \gg m_2$, $v_2' \to 2v_1$.

**Example.** A $2\unit{kg}$ body moving at $3\unit{m/s}$ hits a $1\unit{kg}$ body at rest. Then $v_1' = \tfrac{1}{3}\cdot 3 = 1\unit{m/s}$ and $v_2' = \tfrac{4}{3}\cdot 3 = 4\unit{m/s}$. Momentum: $2\cdot 3 = 6 = 2\cdot 1 + 1\cdot 4$. Kinetic energy: $\tfrac12\cdot 2\cdot 9 = 9\unit{J}$ before and $\tfrac12\cdot 2\cdot 1 + \tfrac12\cdot 1\cdot 16 = 9\unit{J}$ after.

## Inelastic collisions

The **coefficient of restitution** $e$ is defined in one dimension by $v_2' - v_1' = -e\,(v_2 - v_1)$, with $e = 1$ for elastic and $e = 0$ for perfectly inelastic collisions. In the perfectly inelastic case both bodies end with the common velocity $v' = (m_1 v_1 + m_2 v_2)/(m_1 + m_2)$.

**Example.** The same bodies as above stick together: $v' = 6/3 = 2\unit{m/s}$. Kinetic energy afterwards is $\tfrac12\cdot 3\cdot 4 = 6\unit{J}$, so $3\unit{J}$ are lost.

In two or three dimensions the momentum equation is vectorial, but momentum and energy alone do not fix the result: one further quantity (the scattering angle, or the impact parameter) is needed, see [classical scattering](../gravitation-and-central-forces/rutherford-scattering.md).
