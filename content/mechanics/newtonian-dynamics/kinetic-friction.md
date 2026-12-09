---
id: mechanics/newtonian-dynamics/kinetic-friction
title: "Kinetic friction"
summary: "The force opposing sliding, approximately mu_k N and independent of speed and contact area."
prerequisites: [mechanics/newtonian-dynamics/static-friction]
tags: [dynamics, friction, contact-forces]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Static and kinetic friction\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.2 \"Mechanical Energy and Conservation of Energy\": friction as a non-conservative force."
aliases: [attrito dinamico, attrito radente dinamico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When two surfaces slide over each other, each exerts on the other a force parallel to the surface that opposes the relative sliding. This is **kinetic** (or sliding) **friction**.

## The law of kinetic friction

For dry surfaces, to a good approximation,

$$
f_k = \mu_k N
$$

directed opposite to the velocity of the body **relative to the surface**. The **coefficient of kinetic friction** $\mu_k$ is dimensionless and usually smaller than the static one, $\mu_k < \mu_s$: it is easier to keep a box sliding than to start it. To a first approximation $f_k$ does not depend on the speed or on the area of contact.

In vector form, with $\vec v_\text{rel}$ the sliding velocity,

$$
\vec f_k = -\mu_k N\,\frac{\vec v_\text{rel}}{|\vec v_\text{rel}|}
$$

## Example: a sliding block stops

A block slides on a level floor with initial speed $v_0$. The only horizontal force is friction, so $a = -\mu_k g$ and the block stops after

$$
d = \frac{v_0^2}{2\mu_k g}, \qquad t = \frac{v_0}{\mu_k g}
$$

independent of its mass. With $v_0 = 5.0\unit{m/s}$ and $\mu_k = 0.25$: $d = 25/(2\cdot0.25\cdot9.81) \approx 5.1\unit{m}$.

This is also how a skid length is used to estimate a car's speed before braking.

## Energy dissipation

Kinetic friction always does negative work on the sliding body relative to the surface. The mechanical energy lost, $\mu_k N d$ for a sliding distance $d$, becomes internal energy (heating) of the two surfaces. Kinetic friction is the typical [non-conservative force](../work-and-energy/work-of-non-conservative-forces.md).

## Stick-slip

Because $\mu_s > \mu_k$, a surface pulled through a spring can alternate between sticking and slipping. This produces the squeal of brakes, the sound of a violin string bowed by rosin-coated hair, the creak of a door, and on a large scale the sudden slips of geological faults in earthquakes.

## Limits of the model

The law $f_k = \mu_k N$ is empirical. At high speeds $\mu_k$ typically decreases; with lubrication the friction depends on viscosity and speed and behaves more like [fluid drag](drag-forces.md). For a wheel that rolls without slipping, kinetic friction is absent: the resistance is [rolling resistance](rolling-resistance.md).
