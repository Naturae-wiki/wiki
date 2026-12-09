---
id: mechanics/newtonian-dynamics/systems-of-particles
title: Systems of particles
summary: For a collection of interacting particles, internal forces cancel in pairs so the total momentum changes only because of external forces.
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, many-body, momentum]
aliases: [sistemi di punti materiali, sistemi di particelle]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Real bodies are made of many particles that push and pull on each other. The question is how much of the many-body detail matters for the motion of the whole. The answer, from the third law, is that the interior forces drop out of the equation for the total momentum.

## Internal and external forces

Consider $N$ particles with masses $m_i$, positions $\vec r_i$ and momenta $\vec p_i$. The force on particle $i$ is split into the **external** force $\vec F_i^\text{ext}$ (from bodies outside the system) and the sum of the **internal** forces $\vec F_{ij}$ exerted on $i$ by each other particle $j$. Newton's second law for particle $i$ is

$$
\frac{\dd\vec p_i}{\dd t} = \vec F_i^\text{ext} + \sum_{j\neq i}\vec F_{ij}
$$

## Total momentum

Summing over all particles, the internal forces appear in pairs, $\vec F_{ij} + \vec F_{ji}$, which vanish by the [third law](newtons-laws.md). Hence, defining the total momentum $\vec P = \sum_i \vec p_i$ and the net external force $\vec F^\text{ext} = \sum_i \vec F_i^\text{ext}$,

$$
\frac{\dd\vec P}{\dd t} = \vec F^\text{ext}
$$

The system as a whole obeys a second law with only external forces. If $\vec F^\text{ext} = 0$, the total [momentum](momentum.md) is conserved however complicated the internal forces are.

**Example (exploding shell).** A shell of mass $10\unit{kg}$ at the top of its trajectory moves horizontally at $20\unit{m/s}$ and explodes into pieces of $4\unit{kg}$ and $6\unit{kg}$. The explosion forces are internal and gravity is negligible over the brief burst, so momentum is conserved. If the $4\unit{kg}$ piece is left at rest, the $6\unit{kg}$ piece must carry the whole momentum: $10\cdot 20 = 6\,v$, giving $v \approx 33.3\unit{m/s}$. The kinetic energy rises from $2000\unit{J}$ to $\tfrac12\cdot 6\cdot 33.3^2 \approx 3333\unit{J}$, supplied by the explosive.

## Energy and angular momentum

The kinetic energy of the system is $K = \sum_i \tfrac12 m_i v_i^2$, and unlike momentum, internal forces can change it (an explosion), since they do work. Likewise, the total angular momentum $\vec L = \sum_i \vec r_i\times\vec p_i$ changes only by the external torque, provided the internal forces are central, i.e. directed along the line joining each pair, so that their torques cancel.

## Variable mass

A system that gains or loses mass is treated by choosing a system that contains all the mass involved, then applying $\dd\vec P/\dd t = \vec F^\text{ext}$ to it. For a rocket of mass $m$ that ejects exhaust at speed $u$ relative to itself, with no external force, $m\,\dd v = -u\,\dd m$ and so $v_f - v_i = u\ln(m_i/m_f)$; if $m_i/m_f = e$ the velocity gain equals $u$.
