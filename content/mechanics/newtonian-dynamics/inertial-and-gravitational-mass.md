---
id: mechanics/newtonian-dynamics/inertial-and-gravitational-mass
title: "Inertial and gravitational mass"
summary: "The two meanings of mass and the experimental evidence that they are proportional."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, mass, gravity]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 1, sections \"Mass\" and \"Equivalence of Gravitational and Inertial Mass\"."
aliases: [massa inerziale e massa gravitazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
"Mass" enters mechanics in two different roles. **Inertial mass** measures how hard it is to change a body's velocity. **Gravitational mass** measures how strongly a body is pulled by gravity. Experiment shows that the two are proportional, and with a suitable choice of units equal.

## Inertial mass

In [Newton's second law](newtons-laws.md), $\vec F = m_\text{i}\vec a$, the inertial mass $m_\text{i}$ is the ratio between the force applied and the acceleration produced. It can be measured without gravity: push two bodies apart with a compressed spring on a frictionless track, and by conservation of momentum the ratio of their speeds gives the inverse ratio of their inertial masses,

$$
\frac{m_1}{m_2} = \frac{v_2}{v_1}
$$

An inertia balance (a mass on a spring oscillating horizontally) is another gravity-free method: its period grows as $\sqrt{m_\text{i}}$.

## Gravitational mass

In Newton's law of [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md), the force on a body near the Earth is $W = m_\text{g}\,g_0$, where $m_\text{g}$ is its gravitational mass. An ordinary balance compares gravitational masses.

## Equivalence

Combining the two laws, a body in free fall has acceleration

$$
a = \frac{m_\text{g}}{m_\text{i}}\,g_0
$$

Galileo's observation that all bodies fall with the same acceleration means $m_\text{g}/m_\text{i}$ is the same for all bodies. Choosing units so that the ratio is 1, we simply write $m$.

The equality has been tested with increasing precision: by Newton with pendulums of different materials (the period of a pendulum depends on $m_\text{i}/m_\text{g}$), by Eötvös with torsion balances around 1900 (about $10^{-9}$), and by the MICROSCOPE satellite (about $10^{-15}$). No violation has ever been found.

## Meaning

In Newtonian mechanics the equality is a coincidence with no explanation. Einstein made it the starting point of general relativity: if all bodies fall in the same way, a uniform gravitational field cannot be told apart, locally, from an accelerated frame (the **equivalence principle**). Gravity is then described as the geometry of spacetime rather than as a force.
