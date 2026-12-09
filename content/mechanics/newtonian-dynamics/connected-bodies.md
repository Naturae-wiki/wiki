---
id: mechanics/newtonian-dynamics/connected-bodies
title: "Connected bodies"
summary: "Systems of blocks joined by strings and pulleys, including the Atwood machine."
prerequisites: [mechanics/newtonian-dynamics/tension, mechanics/newtonian-dynamics/free-body-diagrams]
tags: [dynamics, problem-solving, pulleys]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Simple Machines: The Pulley\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 4.4 \"Newton's Third Law of Motion\": systems of connected objects."
aliases: [corpi collegati da funi, macchina di Atwood]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Many problems involve several bodies linked by strings and pulleys. The method is always the same: one [free-body diagram](free-body-diagrams.md) per body, plus equations expressing the constraints.

## Method

1. Draw a free-body diagram for each body.
2. Write Newton's second law for each, along the direction it can move.
3. Add the **constraints**: an inextensible string makes the bodies it connects move with the same magnitude of acceleration; an ideal string over an ideal pulley has the same [tension](tension.md) on both sides.
4. Solve the linear system for accelerations and tensions.

## Atwood machine

Two masses $m_1 > m_2$ hang from a string over a pulley. Taking the direction in which $m_1$ falls as positive for both bodies:

$$
m_1 g - T = m_1 a, \qquad T - m_2 g = m_2 a
$$

Adding the two equations eliminates $T$:

$$
a = \frac{m_1 - m_2}{m_1 + m_2}\,g, \qquad T = \frac{2m_1m_2}{m_1 + m_2}\,g
$$

**Checks.** For $m_1 = m_2$, $a = 0$ and $T = mg$. For $m_2 \to 0$, $a \to g$ (free fall) and $T \to 0$. The tension lies between the two weights. George Atwood used this machine (1784) to slow down free fall and measure $g$.

![Atwood machine and a block on a table pulled by a hanging mass: one free-body diagram per body, linked by the string tension $T$ and the common acceleration $a$.](../../../figures/mechanics/newtonian-dynamics/connected-bodies.svg)

## Block on a table pulled by a hanging mass

A block $m_1$ on a horizontal table (kinetic friction $\mu_k$) is tied over a pulley at the edge to a hanging mass $m_2$:

$$
T - \mu_k m_1 g = m_1 a, \qquad m_2 g - T = m_2 a \quad\Rightarrow\quad a = \frac{m_2 - \mu_k m_1}{m_1 + m_2}\,g
$$

If $m_2 < \mu_s m_1$ the system does not start moving at all.

## Treating the system as a whole

Internal forces (the tension acting on both bodies) cancel when the equations are added, so the acceleration can often be found directly from the external forces acting on the whole system divided by the total mass. The tension is then obtained from one body alone.

## Limits

A real pulley has mass and friction; a massive pulley needs different tensions on its two sides to give it angular acceleration. This is treated with [rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md).
