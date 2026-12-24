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
  - title: "Atwood machine"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atwood_machine"
    license: "CC-BY-SA-4.0"
    note: "History (Atwood, 1784), purpose, and the method of adding the two equations of motion."
aliases: [corpi collegati da funi, macchina di Atwood]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A locomotive pulls ten wagons; a counterweight helps an elevator up; a weight hanging over the edge of a table drags a block along. In each case one body cannot move without the others. The link does two things: it carries a force from one body to the next, and it forces their motions to match. The picture to keep in mind is a single object bent around a corner: the string turns the direction of the pull, but the whole moves as one, with one acceleration. This page shows how to write that down, and solves the two classic arrangements.

## The method: equations and constraints

Suppose that two bodies are joined by a string. There are three unknowns: the two accelerations and the [tension](tension.md) $T$. Newton's second law for each body supplies two equations. The third comes from the string.

1. Draw a [free-body diagram](free-body-diagrams.md) for each body.
2. Choose a positive direction *along the string*: if the string moves one way, forward is positive for every body on it.
3. Write the second law for each body along its direction of motion.
4. Add the **constraints**, the conditions that the links impose.
5. Solve the linear system for the acceleration and the tensions.

**Where the constraint comes from.** Let a string of fixed length $\ell$ run over a pulley of radius $R$, with vertical lengths $x_1$ and $x_2$ hanging on the two sides. It covers half of the circumference, so

$$
x_1 + x_2 + \pi R = \ell .
$$

The length $\ell$ does not change. Differentiating twice with respect to time gives $\ddot x_1 + \ddot x_2 = 0$: when one body goes down, the other goes up with an acceleration of the same magnitude, $a$. This is the constraint of an **inextensible** string.

The tension is the same on both sides if the string and the pulley are massless and the bearing is smooth, as shown on the page about [tension](tension.md). These are separate assumptions: the first one fixes the motions, the second one the forces.

## The Atwood machine

Two masses $m_1$ and $m_2$, in kilograms, hang from the ends of a string over a pulley. Take as positive the direction in which $m_1$ goes down and $m_2$ goes up. On $m_1$ the weight acts forward and the tension backward; on $m_2$ it is the reverse:

$$
m_1 g - T = m_1 a, \qquad T - m_2 g = m_2 a .
$$

Adding the two equations eliminates $T$, and gives $(m_1 - m_2)g = (m_1 + m_2)a$, so

$$
a = \frac{m_1 - m_2}{m_1 + m_2}\,g .
$$

Put this into the second equation, $T = m_2(g + a)$:

$$
T = m_2 g\left(1 + \frac{m_1 - m_2}{m_1 + m_2}\right) = \frac{2m_1m_2}{m_1 + m_2}\,g .
$$

The first result has a direct reading: the *difference* of the weights drives the system, while the *sum* of the masses has to be accelerated. For nearly equal masses the motion is as slow as one likes. George Atwood described the machine in 1784 as a way to test the laws of uniformly accelerated motion, since a slow fall can be timed accurately. Measuring $a$ also gives $g$.

**Worked example.** With $m_1 = 3.0\unit{kg}$ and $m_2 = 2.0\unit{kg}$,

$$
a = \frac{1.0}{5.0}\cdot9.81 = 1.96\unit{m/s^2}, \qquad T = \frac{2\cdot3.0\cdot2.0}{5.0}\cdot9.81 = 23.5\unit{N}.
$$

The tension lies between the two weights, $29.4\unit{N}$ and $19.6\unit{N}$, as it must: it has to lose against the first and win against the second. The net forces are $5.9\unit{N}$ on $3.0\unit{kg}$ and $3.9\unit{N}$ on $2.0\unit{kg}$, both giving $1.96\unit{m/s^2}$.

![Left: an Atwood machine with 3 kg and 2 kg, forces drawn to scale. The same tension pulls both bodies up; it is less than one weight and more than the other. Right: acceleration (dashed) and tension (solid) against the mass ratio. The dots mark the example. For a very heavy first mass the acceleration tends to $g$ and the tension to twice the weight of the lighter body.](../../../figures/mechanics/newtonian-dynamics/atwood-machine-forces.svg)

**Checks.** For $m_1 = m_2$, $a = 0$ and $T = mg$. For $m_2 \to 0$, $a \to g$ and $T \to 0$: free fall. For $m_1 \gg m_2$, $a \to g$ again, but $T \to 2m_2 g$: the light body is pulled up with acceleration $g$, for which it needs its own weight twice.

## A block pulled across a table

A block $m_1$ on a horizontal table is tied, over a pulley at the edge, to a hanging mass $m_2$. The block has a normal force $N = m_1 g$ and friction $\mu_k m_1 g$. Along the string,

$$
T - \mu_k m_1 g = m_1 a, \qquad m_2 g - T = m_2 a .
$$

Adding, and then using the second equation for $T$,

$$
a = \frac{m_2 - \mu_k m_1}{m_1 + m_2}\,g, \qquad T = m_2(g - a) = \frac{(1 + \mu_k)\,m_1m_2}{m_1 + m_2}\,g .
$$

These hold for a system that is sliding forward. Released from rest, it starts only if the hanging weight beats the largest [static friction](static-friction.md), $m_2 > \mu_s m_1$; otherwise $a = 0$ and $T = m_2 g$.

![Two systems joined by a string of tension $T$ and sharing the magnitude $a$ of the acceleration: the Atwood machine, and a block on a table pulled by a hanging mass.](../../../figures/mechanics/newtonian-dynamics/connected-bodies.svg)

**Worked example.** Let $m_1 = 4.0\unit{kg}$, $m_2 = 2.0\unit{kg}$, $\mu_s = 0.35$ and $\mu_k = 0.25$. Since $\mu_s m_1 = 1.4\unit{kg} < m_2$, the system starts. Then $a = (2.0 - 1.0)/6.0\cdot9.81 = 1.64\unit{m/s^2}$ and $T = 2.0\,(9.81 - 1.635) = 16.4\unit{N}$. On the block, $16.35 - 9.81 = 6.54\unit{N}$, equal to $4.0\cdot1.635\unit{N}$.

The tension is *less* than the hanging weight of $19.6\unit{N}$. If it were equal, the hanging mass would have no net force and could not accelerate.

## The system as a whole

In both cases the tension disappeared on adding the equations. This is general: links inside the system pull equally on their two ends, so along the string

$$
a = \frac{\text{net external force along the string}}{\text{total mass}} .
$$

For a train of three wagons of mass $m$ each, on smooth rails and pulled with force $F$, this gives $a = F/(3m)$ at once. To find an internal force, cut the train at a coupling and look at what is behind it: the first coupling between wagons pulls two of them, $T_1 = 2ma = \tfrac23F$, and the last one a single wagon, $T_2 = \tfrac13F$. The coupling nearest to the locomotive is the most heavily loaded.

## Limits and common mistakes

**Pulleys with mass.** If the pulley is a uniform disc of mass $M$ that the string turns without slipping, the two tensions must differ to give it an angular acceleration $a/R$. With [moment of inertia](../rigid-body/moment-of-inertia.md) $\tfrac12MR^2$, the [equation of rotation](../rigid-body/fixed-axis-rotation.md) is $(T_1 - T_2)R = \tfrac12MR^2\cdot a/R$, so $T_1 - T_2 = \tfrac12Ma$. Added to the equations of the two masses, it gives

$$
a = \frac{m_1 - m_2}{m_1 + m_2 + \tfrac12M}\,g .
$$

In the Atwood example with $M = 1.0\unit{kg}$, $a$ falls from $1.96$ to $1.78\unit{m/s^2}$, with $T_1 = 24.1\unit{N}$ and $T_2 = 23.2\unit{N}$. For $M \to 0$ the ideal case returns.

- **Taking the tension equal to the hanging weight.** True only without acceleration.
- **Mixing signs.** "Up is positive" for both bodies requires accelerations of opposite sign. Following the string avoids the problem.
- **Assuming equal accelerations always.** With a moving pulley, the end of the string travels twice as far as the pulley, so its acceleration is twice as large. Derive the constraint from the length of the string.
- **Forgetting that a string cannot push.** A result $T < 0$ means a slack string and two independent bodies.

## Connections

This page builds on [tension](tension.md) and [free-body diagrams](free-body-diagrams.md). Replacing the table by a slope adds the components of the [inclined plane](inclined-plane.md). The cancellation of internal forces is developed for [systems of particles](systems-of-particles.md), and [Lagrange's equations](../lagrangian-mechanics/lagranges-equations.md) solve the same problems without ever introducing the tension.
