---
id: mechanics/newtonian-dynamics/weight
title: "Weight"
summary: "The gravitational force on a body near the Earth, W = mg, and apparent weight in accelerating frames."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, gravity]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 4.3 \"Newton's Second Law of Motion\": weight W = mg."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The acceleration of gravity is different in different locations.\""
aliases: [peso, forza peso]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **weight** of a body is the gravitational force exerted on it by the Earth (or by whatever celestial body it is near). Near the Earth's surface

$$
\vec W = m\vec g, \qquad W = mg
$$

with $g \approx 9.81\unit{m/s^2}$ and $\vec g$ pointing down.

## Weight and mass

Mass is a property of the body, measured in kilograms; weight is a force, measured in newtons, and depends on where the body is. A $70\unit{kg}$ person weighs $70\cdot9.81 \approx 687\unit{N}$ on the Earth and $70\cdot1.62 \approx 113\unit{N}$ on the Moon, with the same mass. In everyday language "weight" often means mass; in physics the two are kept apart.

Weight is proportional to mass because [inertial and gravitational mass](inertial-and-gravitational-mass.md) are equal; that is why all bodies [fall](../kinematics/free-fall.md) with the same acceleration.

## Where it acts

Weight acts on every part of a body. For a rigid body in a uniform field, the total is equivalent to a single force $M\vec g$ applied at the [center of gravity](../angular-momentum/center-of-gravity.md), which coincides with the center of mass.

## Variation of g

$mg$ is an approximation of [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md) for heights $h$ much smaller than the Earth's radius $R$:

$$
g(h) = \frac{GM_\oplus}{(R + h)^2} \approx g_0\left(1 - \frac{2h}{R}\right)
$$

At the height of a passenger plane ($10\unit{km}$) $g$ is about $0.3\,\%$ less than at sea level. $g$ also varies with latitude because of the Earth's rotation and shape.

## Apparent weight

A bathroom scale measures not the weight but the [normal force](normal-force.md) it exerts on you. In an elevator accelerating upward with $a$ (positive up), Newton's second law $N - mg = ma$ gives

$$
N = m(g + a)
$$

You feel heavier while the elevator speeds up going up (or slows down going down), lighter in the opposite cases. In free fall, $a = -g$ and $N = 0$: this is the "weightlessness" of astronauts in orbit, who are not without weight but are falling freely together with their spacecraft.

**Example.** A $60\unit{kg}$ person in an elevator that accelerates upward at $1.5\unit{m/s^2}$ reads $60\cdot(9.81 + 1.5) \approx 679\unit{N}$, i.e. "69 kg" on a scale calibrated in kilograms.
