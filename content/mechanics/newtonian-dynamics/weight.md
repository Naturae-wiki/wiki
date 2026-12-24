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
  - title: "Gravity of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gravity_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Range of g from equator to poles, contribution of the Earth's rotation, value at 400 km."
aliases: [peso, forza peso]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hold a book at arm's length and your muscles have to work to keep it there: something pulls it down all the time, whether it moves or not. That pull is its **weight**, the gravitational force the Earth exerts on it. The picture to keep in mind is a single arrow, always pointing down, always the same length for a given body at a given place. It does not depend on whether the body rests, falls or flies. What does change, in an elevator or a spacecraft, is how strongly the floor pushes back, and that push is what we feel and what a scale reads. This page separates the two.

## The force and its law

A body of mass $m$ near the surface of the Earth is pulled down with the force

$$
\vec W = m\vec g, \qquad W = mg,
$$

where $W$ is in newtons, $m$ in kilograms and $\vec g$ is the **acceleration due to gravity**, a vector pointing down with magnitude $g \approx 9.81\unit{m/s^2}$. The name of $\vec g$ comes from [free fall](../kinematics/free-fall.md). If the weight is the only force on a body, [Newton's second law](newtons-laws.md) reads $m\vec a = m\vec g$, so $\vec a = \vec g$ for every body, heavy or light. The mass cancels because the mass that gravity pulls on equals the mass that resists acceleration, an experimental fact discussed in [inertial and gravitational mass](inertial-and-gravitational-mass.md).

For a body at rest it is often better to read $g$ as a field strength, $9.81$ newtons for each kilogram, since nothing is accelerating: $1\unit{N/kg} = 1\unit{m/s^2}$.

**Weight is not mass.** Mass is a property of the body, in kilograms, and is the same everywhere. Weight is a force, in newtons, and depends on the place. A $70\unit{kg}$ person weighs $70\cdot9.81 = 687\unit{N}$ on the Earth and, with $g = 1.62\unit{m/s^2}$, only $113\unit{N}$ on the Moon. Everyday language uses "weight" for both.

## Where the value of g comes from

The formula $W = mg$ is [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md) seen from close up. A spherical Earth of mass $M_\oplus = 5.97\times10^{24}\unit{kg}$ and radius $R = 6.371\times10^6\unit{m}$ attracts a body at height $h$ as if all its mass were at the centre:

$$
W = \frac{G M_\oplus m}{(R + h)^2} \quad\Rightarrow\quad g(h) = \frac{GM_\oplus}{(R + h)^2},
$$

with $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$. At the surface this gives $g_0 = GM_\oplus/R^2 = 9.82\unit{m/s^2}$. To see how quickly it changes, take out the factor $R^2$ and use $(1 + \varepsilon)^{-2} \approx 1 - 2\varepsilon$ for small $\varepsilon = h/R$:

$$
g(h) = g_0\left(1 + \frac hR\right)^{-2} \approx g_0\left(1 - \frac{2h}{R}\right).
$$

At $h = 10\unit{km}$, the height of an airliner, $2h/R = 0.0031$: gravity is only $0.3\,\%$ weaker. That is why $g$ can be treated as a constant in ordinary problems.

The measured $g$ also varies with latitude, from $9.780\unit{m/s^2}$ at the equator to $9.832\unit{m/s^2}$ at the poles. Part of the difference is the shape of the Earth, whose surface is further from the centre at the equator. The larger part, up to $0.034\unit{m/s^2}$, is its rotation: in the turning frame of the ground a [centrifugal force](../kinematics/centrifugal-force.md) subtracts from the attraction. The values of $g$ in tables include this effect, so the $mg$ used in practice is the attraction plus a small correction, below $0.4\,\%$.

## Apparent weight

Stand on a scale. It does not sense the Earth's pull on you; it measures the [normal force](normal-force.md) $N$ between your feet and its plate. This is called the **apparent weight**. Two forces act on you, $N$ up and $mg$ down. With the positive direction up and $a$ the acceleration of the floor, which is also yours, the second law gives

$$
N - mg = ma \quad\Rightarrow\quad N = m(g + a).
$$

Only the acceleration appears, not the velocity. Moving steadily at any speed, up or down, $a = 0$ and the scale shows the true weight. The figure shows four cases for the same person.

![A 60 kg person on a scale in an elevator. The weight $mg$ is the same in all four cases, while the normal force $N$, which the scale reads, is larger when the acceleration $a$ points up, smaller when it points down, and zero in free fall, where the feet no longer press on the scale.](../../../figures/mechanics/newtonian-dynamics/apparent-weight-elevator.svg)

In free fall $a = -g$ and $N = 0$. This is the "weightlessness" of astronauts in orbit. At the $400\unit{km}$ height of a space station, $g$ is still $(6371/6771)^2 = 89\,\%$ of its surface value, so gravity has hardly gone. The astronauts float because they and their spacecraft fall together, and nothing has to push on their feet.

## Worked example: a ride in an elevator

A $60\unit{kg}$ person rides up. The elevator speeds up at $1.5\unit{m/s^2}$, travels steadily at $3\unit{m/s}$, then slows down at $1.5\unit{m/s^2}$. The weight is $60\cdot9.81 = 589\unit{N}$ throughout. A bathroom scale divides the force it measures by $9.81\unit{m/s^2}$ to display kilograms.

- **Speeding up**, $a = +1.5\unit{m/s^2}$: $N = 60\,(9.81 + 1.5) = 679\unit{N}$, displayed as $69.2\unit{kg}$.
- **Steady**, $a = 0$: $N = 589\unit{N}$, displayed as $60.0\unit{kg}$.
- **Slowing down**, $a = -1.5\unit{m/s^2}$: $N = 60\,(9.81 - 1.5) = 499\unit{N}$, displayed as $50.8\unit{kg}$.

On the way down the order is reversed: lighter at the start, when the acceleration points down, and heavier at the end. The person's mass and weight never changed.

## Where the weight acts

Gravity pulls on every particle of a body, not on one point. If the field is uniform over the body, the sum of the forces $m_i\vec g$ on particles of mass $m_i$ is $(\sum_i m_i)\,\vec g = M\vec g$, with $M$ the total mass. The turning effect of all these small forces is the same as that of a single force $M\vec g$ applied at one point, the [centre of gravity](../angular-momentum/center-of-gravity.md). In a uniform field this coincides with the [centre of mass](center-of-mass.md), which is why the arrow of the weight is drawn from there.

## Checks and common mistakes

- **Dimensions.** $mg$ has dimensions $[M][L][T]^{-2}$, those of a force.
- **Limit $a \to 0$.** $N = m(g + a)$ becomes $mg$: scale reading and weight agree in equilibrium.
- **Limit $a < -g$.** The formula gives $N < 0$, but a floor cannot pull. The person leaves the floor and the relation no longer applies.
- **"The scale shows my weight."** It shows a contact force. Even at rest, it is slightly less than the weight, because the air gives a small upward buoyant force, about $0.1\,\%$ for a human body.
- **"Going up makes you heavier."** Speeding up while going up, or slowing down while going down, does; the direction of motion alone does nothing.
- **"There is no gravity in orbit."** There is; it is what bends the orbit.
- **"The normal force is the reaction to the weight."** The third-law partner of your weight is your gravitational pull on the Earth.

## Connections

This page builds on [forces in mechanics](forces-in-mechanics.md). The weight is the first arrow on nearly every [free-body diagram](free-body-diagrams.md); split along a slope it drives the motion on an [inclined plane](inclined-plane.md), and balanced by air resistance it sets the [terminal velocity](terminal-velocity.md). Its work gives the [potential energy](../work-and-energy/gravitational-potential-energy-near-the-earth.md) $mgh$.
