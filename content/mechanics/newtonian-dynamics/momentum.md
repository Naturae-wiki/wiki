---
id: mechanics/newtonian-dynamics/momentum
title: Linear momentum and its conservation
summary: Momentum is mass times velocity; it changes only through external forces, so for an isolated system the total momentum is conserved, a consequence of the third law.
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, momentum, conservation]
aliases: [quantità di moto e sua conservazione, quantità di moto, momento lineare]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Momentum is the quantity that Newton's second law relates to force. For a single particle the second law, $\vec F = \dd\vec p/\dd t$, says that momentum changes only when a force acts; for several particles, the third law makes the internal contributions cancel.

## Definition and the single particle

The linear momentum of a particle of mass $m$ and velocity $\vec v$ is

$$
\vec p = m\vec v
$$

with dimensions $[M][L][T]^{-1}$ and unit $\mathrm{kg\,m/s}$. By the [second law](newtons-laws.md), $\vec F = \dd\vec p/\dd t$. If $\vec F = 0$, then $\vec p$ is constant, which restates the first law. It is a vector, so each component is conserved separately: if the net force has no $x$ component, $p_x$ is constant even while the other components change.

## Conservation for two interacting particles

Consider two particles interacting only with each other, with forces $\vec F_{12}$ (on $1$ due to $2$) and $\vec F_{21}$ (on $2$ due to $1$). Then

$$
\frac{\dd \vec p_1}{\dd t} = \vec F_{12}, \qquad \frac{\dd \vec p_2}{\dd t} = \vec F_{21} = -\vec F_{12}
$$

Adding the two equations, $\dd(\vec p_1 + \vec p_2)/\dd t = 0$: the total momentum $\vec P = \vec p_1 + \vec p_2$ is constant. The cancellation uses Newton's third law. Generalising to many particles, the total momentum of a system is conserved if the sum of the **external** forces vanishes (see [systems of particles](systems-of-particles.md)). Even when the net external force is not zero, a component of it may vanish, or the forces may act for such a short time that momentum is effectively conserved during a collision.

**Example.** A $60\unit{kg}$ person standing on frictionless ice throws a $2\unit{kg}$ ball horizontally at $5\unit{m/s}$. Initially the total momentum is zero, so $0 = 2\cdot 5 + 60\,v$ and the person recoils at $v = -10/60 \approx -0.167\unit{m/s}$, opposite to the ball. The kinetic energy produced, $\tfrac12\cdot 2\cdot 25 + \tfrac12\cdot 60\cdot 0.0278 \approx 25.8\unit{J}$, comes from the person's muscles: momentum is conserved, mechanical energy is not.

## Why it matters

Conservation of momentum holds even where the details of the forces are unknown, as in explosions and collisions. It is an example of the link between symmetry and conservation: it follows from the fact that the laws of physics do not change when the whole system is shifted in space. In the limit of a very massive partner ($m_2 \to \infty$, for instance a wall or the Earth), the partner absorbs momentum with negligible velocity change. Rockets also rely on the principle: they expel mass backward and gain momentum forward.
