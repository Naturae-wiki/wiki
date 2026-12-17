---
id: mechanics/work-and-energy/gravitational-potential-energy-near-the-earth
title: "Gravitational potential energy near the Earth"
summary: "U = mgh for a uniform gravitational field, with its range of validity."
prerequisites: [mechanics/work-and-energy/potential-energy, mechanics/newtonian-dynamics/weight]
tags: [dynamics, energy, gravity]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"An equation for gravitational potential energy\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Gravitational energy\"."
aliases: [energia potenziale gravitazionale, energia potenziale della forza peso]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Near the Earth's surface, where the gravitational field can be treated as uniform, the gravitational potential energy of a body of mass $m$ at height $y$ is

$$
U = mgy
$$

with $y$ measured upward from an arbitrary reference level where $U = 0$.

## Derivation

The weight $-mg\,\uJ$ does work $W = -mg\,(y_B - y_A)$ on a body moving from height $y_A$ to $y_B$ along any path, since only vertical displacements count. By the definition of [potential energy](potential-energy.md), $\Delta U = -W = mg\,\Delta y$.

## Independence of path

A skier descending a hill by any route, steep or gentle, straight or winding, loses the same gravitational energy $mgh$, where $h$ is the drop in height. What the route changes is how much of that energy is lost to friction.

**Example.** A $60\unit{kg}$ hiker climbs from $800\unit{m}$ to $1500\unit{m}$ above sea level: $\Delta U = 60\cdot9.81\cdot700 \approx 412\unit{kJ}$. At a muscle efficiency of $25\,\%$ this costs about $1.6\unit{MJ}$ of food energy, roughly $400\unit{kcal}$.

## Extended bodies

For an extended body, the gravitational potential energy is $\sum_i m_i g y_i = M g\,y_\text{cm}$: only the height of the [center of mass](../newtonian-dynamics/center-of-mass.md) matters. A high jumper using the Fosbury flop can clear the bar while the center of mass passes below it.

## Range of validity

The formula assumes constant $g$, valid for heights much smaller than the Earth's radius $R \approx 6371\unit{km}$. More generally the [gravitational potential](../gravitation-and-central-forces/gravitational-potential.md) energy is $-GMm/r$. Expanding it for $r = R + y$ with $y \ll R$:

$$
-\frac{GMm}{R + y} \approx -\frac{GMm}{R} + \frac{GMm}{R^2}\,y = \text{const} + mgy
$$

with $g = GM/R^2$. The relative error of $mgy$ is of order $y/R$: $0.16\,\%$ at $10\unit{km}$ altitude, $6\,\%$ at the height of the International Space Station.
