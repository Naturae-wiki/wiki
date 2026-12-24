---
id: mechanics/work-and-energy/kinetic-energy
title: "Kinetic energy"
summary: "The energy of motion, (1/2) m v^2, and its dependence on the reference frame."
prerequisites: [mechanics/work-and-energy/work]
tags: [dynamics, energy]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Kinetic energy\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 9.1 \"Work, Power, and the Work–Energy Theorem\": kinetic energy."
aliases: [energia cinetica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A bowling ball rolling down the lane can knock over pins; the same ball at rest cannot. A moving body can do work on whatever it hits, simply because it moves, and **kinetic energy** is the measure of how much. It answers two questions with one number: how much work was needed to bring the body from rest to its present speed, and how much work the body can do before it stops. The feature to remember is that it grows with the *square* of the speed, so that twice the speed means four times the energy.

## Definition

The kinetic energy of a particle of mass $m$, in kilograms, moving at speed $v$, in metres per second, is

$$
K = \tfrac12 mv^2 = \tfrac12 m\,\vec v\cdot\vec v .
$$

It is a scalar, measured in joules like [work](work.md), and it is never negative. It depends on the speed and not on the direction of motion: a ball thrown up and one thrown down at the same speed have the same kinetic energy. For several particles the energies simply add, $K = \sum_i\tfrac12m_iv_i^2$. Unlike momenta, they cannot cancel.

## Where the formula comes from

Kinetic energy is built so that the net work done on a particle equals the change of this quantity. Take a particle that already moves at speed $v_0$ along a line and push it with a constant net force $F$ over a distance $d$. In [uniformly accelerated motion](../kinematics/uniformly-accelerated-motion.md),

$$
v^2 = v_0^2 + 2ad .
$$

Solve for $ad$ and multiply by $m$, with $F = ma$:

$$
Fd = mad = \tfrac12mv^2 - \tfrac12mv_0^2 .
$$

The work on the left equals the change of one quantity, $\tfrac12mv^2$. The factor $\tfrac12$ is therefore not a convention added by hand: it comes from the average speed, $(v_0 + v)/2$, at which the distance is covered. Neither the force nor the distance appears on the right, so a gentle push over a long distance and a hard push over a short one give the same energy if their products are the same. The [work-energy theorem](work-energy-theorem.md) proves the result for any force and any path.

**Dimensions.** $[M]\cdot([L][T]^{-1})^2 = [M][L]^2[T]^{-2}$, the same as force times distance.

## Why the square of the speed matters

Doubling the mass doubles $K$, but doubling the speed multiplies it by four. The left side of the figure shows what this means for a $1500\unit{kg}$ car. Going from $0$ to $25\unit{km/h}$ takes $36\unit{kJ}$; each further step of $25\unit{km/h}$ costs $3$, $5$, then $7$ times as much, because the same gain in speed is made while covering more and more ground.

![Left: the kinetic energy of a 1500 kg car against speed. Each step of 25 km/h adds more energy than the one before, in the ratios 1 : 3 : 5 : 7. Right: the distance needed to stop with a friction coefficient of 0.7, which grows in the same way: twice the speed, four times the distance.](../../../figures/mechanics/work-and-energy/kinetic-energy-and-speed.svg)

**Worked example: braking.** On a level road the car brakes with a friction force $\mu mg$, where $\mu = 0.7$ is the friction coefficient. To stop, friction must remove all the kinetic energy, so $\mu mg\,d = \tfrac12mv^2$ and

$$
d = \frac{v^2}{2\mu g} .
$$

At $50\unit{km/h} = 13.9\unit{m/s}$ this gives $d = 13.9^2/(2\cdot0.7\cdot9.81) = 14\unit{m}$. At $100\unit{km/h}$ it gives $56\unit{m}$, four times as much. The mass cancels: a heavier car has more energy to lose but also more friction to lose it with. The distance covered during the driver's reaction time comes on top, and grows only in proportion to $v$.

Some sizes for comparison:

| Moving body | Kinetic energy |
|---|---|
| nitrogen molecule at $500\unit{m/s}$ | $5.8\times10^{-21}\unit{J}$ |
| person of $70\unit{kg}$ walking at $1.4\unit{m/s}$ | $69\unit{J}$ |
| baseball of $0.145\unit{kg}$ at $40\unit{m/s}$ | $116\unit{J}$ |
| car of $1500\unit{kg}$ at $100\unit{km/h}$ | $5.8\times10^{5}\unit{J}$ |

## Kinetic energy and momentum

With the [momentum](../newtonian-dynamics/momentum.md) $\vec p = m\vec v$, substitute $v = p/m$:

$$
K = \tfrac12m\left(\frac pm\right)^2 = \frac{p^2}{2m} .
$$

For the same momentum, the lighter body has more kinetic energy. When a $4.0\unit{kg}$ rifle fires a $10\unit{g}$ bullet at $400\unit{m/s}$, bullet and rifle receive equal and opposite momenta of $4.0\unit{kg\,m/s}$ (ignoring the powder gas). The bullet carries $4.0^2/(2\cdot0.010) = 800\unit{J}$, the recoiling rifle only $4.0^2/(2\cdot4.0) = 2\unit{J}$.

The two quantities answer different questions. Momentum tells you how long a given force needs to stop the body; kinetic energy tells you over what distance.

## It depends on the frame

Speed depends on who measures it, and so does kinetic energy. Let a second inertial frame move with constant velocity $\vec V$. By a [Galilean transformation](../kinematics/galilean-transformations.md) the velocity seen there is $\vec v\,' = \vec v - \vec V$, so

$$
K' = \tfrac12m(\vec v - \vec V)\cdot(\vec v - \vec V) = K - \vec p\cdot\vec V + \tfrac12mV^2 .
$$

This looks alarming until you check that the energy balance still closes. A $70\unit{kg}$ passenger on a train running at $50\unit{m/s}$ gets up and walks forward at $1.5\unit{m/s}$. In the train the gain is $\tfrac12\cdot70\cdot1.5^2 = 79\unit{J}$. Seen from the ground it is $\tfrac12\cdot70\cdot(51.5^2 - 50^2) = 5329\unit{J}$. The extra $5250\unit{J}$ is the work done by the forward push of the floor on the shoes, a force whose point of application moves with the train in the ground frame and is at rest in the train frame. Both accounts are correct; mixing them is not.

For a system of particles, the formula for $K'$ summed over all of them is smallest when $\vec V$ equals the velocity of the centre of mass. The kinetic energy left in that [center-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md) is the part that internal processes, such as a collision, can turn into something else.

## Limits and common mistakes

- **High speeds.** Near the speed of light $c$ the correct expression is $K = (\gamma - 1)mc^2$ with $\gamma = 1/\sqrt{1 - v^2/c^2}$. For $v \ll c$ it expands to $\tfrac12mv^2 + \tfrac38mv^4/c^2 + \dots$, so the Newtonian formula is the first term. At a tenth of the speed of light it is too low by about $0.75\,\%$.
- **Rotation.** $\tfrac12mv^2$ with the speed of the centre of mass is the whole story only for a particle or a body moving without rotating. A rolling wheel also has kinetic energy of rotation: see [Koenig's theorems](../angular-momentum/koenigs-theorems.md).
- **Units.** Speeds must be in metres per second. Using $\mathrm{km/h}$ gives an answer $3.6^2 \approx 13$ times too large.
- **Adding speeds, not energies.** The energy needed to go from $50$ to $100\unit{km/h}$ is not $\tfrac12m(\Delta v)^2$. It is the difference of the two energies, three times larger here.
- **"Kinetic energy is always conserved in collisions."** Momentum is, for an isolated system; kinetic energy is conserved only in [elastic collisions](../newtonian-dynamics/elastic-collisions.md).

## Connections

This page builds on [work](work.md). Together with [potential energy](potential-energy.md), kinetic energy makes up the [mechanical energy](conservation-of-mechanical-energy.md) of a system. In a gas, the average kinetic energy of the molecules is what [temperature measures](../../thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md).
