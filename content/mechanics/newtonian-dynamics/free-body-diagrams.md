---
id: mechanics/newtonian-dynamics/free-body-diagrams
title: "Free-body diagrams"
summary: "How to isolate a body, list the forces on it and turn Newton's second law into equations."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, problem-solving]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 4.1 \"Force\": free-body diagrams."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Analysis of Forces\": listing forces by type, object and partner."
aliases: [diagramma di corpo libero, diagramma delle forze]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **free-body diagram** isolates one body and shows every force that acts **on** it. It is the step that turns a physical situation into the equations of [Newton's second law](newtons-laws.md).

## How to draw one

1. **Choose the body.** Draw it alone, as a dot or a simple shape, separated from everything around it.
2. **List the forces.** For each force, name its type and its source: the force is exerted on our body *by* something. Forces come from:
   - long-range interactions, in mechanics practically only [weight](weight.md);
   - **contacts**: every surface, string or spring that touches the body gives a [normal force](normal-force.md), [friction](static-friction.md), [tension](tension.md) or an elastic force.
3. **Draw each force as an arrow** starting on the body, in its direction.
4. **Do not include** forces the body exerts on other bodies, "the force of motion", or the result $m\vec a$: $m\vec a$ is not a force.
5. **Choose axes**, ideally with one axis along the expected acceleration.

![Free-body diagram of a block pulled by a rope on a rough horizontal floor: weight $m\vec g$, normal force $\vec N$, tension $\vec T$ and kinetic friction $\vec f_k$.](../../../figures/mechanics/newtonian-dynamics/free-body-diagram.svg)

## From diagram to equations

Write $\sum\vec F = m\vec a$ in components:

$$
\sum F_x = m a_x, \qquad \sum F_y = m a_y
$$

**Example.** A block of mass $m$ is pulled along a horizontal floor by a rope at angle $\theta$ above the horizontal with tension $T$; the coefficient of kinetic friction is $\mu_k$. With $x$ along the floor and $y$ up, and $a_y = 0$:

$$
y:\; N + T\sin\theta - mg = 0 \;\Rightarrow\; N = mg - T\sin\theta
$$

$$
x:\; T\cos\theta - \mu_k N = m a_x \;\Rightarrow\; a_x = \frac{T(\cos\theta + \mu_k\sin\theta)}{m} - \mu_k g
$$

Pulling slightly upwards reduces the normal force and thus the friction.

## Systems of bodies

For several bodies, draw one diagram per body. Forces between two bodies appear on both diagrams as a third-law pair: equal magnitude, opposite direction, same type. Constraints such as an inextensible string link the accelerations; see [connected bodies](connected-bodies.md).

## Common mistakes

- Adding a "centripetal force" as an extra force in circular motion: it is the net radial force, made of the forces already listed (see [dynamics of circular motion](dynamics-of-circular-motion.md)).
- Assuming $N = mg$ always: the normal force is whatever the constraint requires.
- Drawing both members of a third-law pair on the same body: they act on different bodies and never cancel each other.
