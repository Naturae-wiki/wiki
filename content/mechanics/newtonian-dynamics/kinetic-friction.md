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
  - title: "Friction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Friction"
    license: "CC-BY-SA-4.0"
    note: "Amontons' and Coulomb's laws, coefficients of kinetic friction."
aliases: [attrito dinamico, attrito radente dinamico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Give a book a shove along a table and it soon stops. Nothing visible holds it back, yet it loses speed steadily until it is still, and the surfaces end up slightly warmer. The force responsible is **kinetic friction**, or sliding friction: when two surfaces slide over each other, each drags the other in the direction that would reduce the sliding. The picture to keep in mind is a brake pressed with a constant hand. As long as there is sliding the drag is about the same, whether fast or slow, and it disappears the moment the sliding stops.

## The law of kinetic friction

For dry surfaces, to a good approximation, the magnitude of the force is

$$
f_k = \mu_k N ,
$$

where $N$ is the [normal force](normal-force.md) between the surfaces, in newtons, and $\mu_k$ is the **coefficient of kinetic friction**, a pure number that depends on the two materials and their condition. Three statements are contained in it: the force is proportional to the load, it does not depend on the apparent area of contact, and it does not depend on the speed. The first two are known as Amontons' laws and the third as Coulomb's law of friction.

Its direction is opposite to the velocity of the body *relative to the surface it slides on*, $\vec v_\text{rel}$:

$$
\vec f_k = -\mu_k N\,\frac{\vec v_\text{rel}}{|\vec v_\text{rel}|} .
$$

The fraction is a unit vector, so it gives only the direction. The expression has no meaning for $\vec v_\text{rel} = 0$: with no sliding, [static friction](static-friction.md) acts instead, and its value follows from an inequality rather than an equation.

Usually $\mu_k < \mu_s$, so it is easier to keep a box sliding than to start it. Typical dry values are $0.4$ to $0.6$ for steel on steel, against $0.7$ to $0.8$ at rest, and $0.6$ to $0.85$ for rubber on concrete, against about $1.0$.

## Sliding to a stop

A block of mass $m$ slides on a level floor with initial speed $v_0$. Vertically nothing accelerates, so $N = mg$. Horizontally the only force is friction, against the motion:

$$
ma = -\mu_k mg \quad\Rightarrow\quad a = -\mu_k g .
$$

The acceleration is constant and the mass has cancelled: a heavier block is dragged harder, but is also harder to slow down. The speed falls linearly, $v(t) = v_0 - \mu_k g t$, and reaches zero at

$$
t_\text{stop} = \frac{v_0}{\mu_k g} .
$$

The distance is the area under the graph of $v(t)$, a triangle with base $t_\text{stop}$ and height $v_0$:

$$
d = \tfrac12 v_0 t_\text{stop} = \frac{v_0^2}{2\mu_k g} .
$$

![Top: speed against time for a block sliding to rest with $\mu_k = 0.25$, from 5 m/s (dashed) and 10 m/s (solid). The slopes are equal, and the areas are the distances: twice the speed gives four times the distance. Bottom: the friction force is constant while the block slides and drops to zero when it stops.](../../../figures/mechanics/newtonian-dynamics/kinetic-friction-stopping.svg)

**Worked example.** With $\mu_k = 0.25$ the deceleration is $0.25\cdot9.81 = 2.45\unit{m/s^2}$.

- From $v_0 = 5.0\unit{m/s}$: $t_\text{stop} = 2.04\unit{s}$ and $d = 25/(2\cdot2.4525) = 5.1\unit{m}$.
- From $v_0 = 10\unit{m/s}$: $t_\text{stop} = 4.08\unit{s}$ and $d = 100/(2\cdot2.4525) = 20.4\unit{m}$.

Twice the speed takes twice the time but four times the distance. Read backwards, $v_0 = \sqrt{2\mu_k g d}$ gives the speed from the length of a skid mark, a relation used in reconstructing road accidents.

**Checks.** The combination $v_0^2/(\mu_k g)$ has dimensions $[L]^2[T]^{-2}/([L][T]^{-2}) = [L]$, a length. For $\mu_k \to 0$ the distance grows without limit, as the law of inertia requires.

## Friction can also speed things up

Drop a $10\unit{kg}$ suitcase, with no horizontal velocity, on an airport belt that moves at $V = 2.0\unit{m/s}$, with $\mu_k = 0.40$. Relative to the belt it slides *backwards*, so friction pushes it *forwards*, with $a = \mu_k g = 3.92\unit{m/s^2}$. It catches up with the belt after $V/a = 0.51\unit{s}$, having moved $V^2/(2a) = 0.51\unit{m}$ over the ground. The belt has meanwhile advanced $V\cdot V/a = 1.02\unit{m}$, so the suitcase has slid $0.51\unit{m}$ relative to it. From then on both move together and kinetic friction is zero.

## Where the energy goes

In the stopping block, friction does the work $-\mu_k N d$ on the block, which equals the loss of its kinetic energy:

$$
\mu_k mg\,d = \mu_k mg\,\frac{v_0^2}{2\mu_k g} = \tfrac12 m v_0^2 .
$$

The energy reappears as internal energy of the two surfaces, which warm up. In general the heat produced is $\mu_k N$ times the distance slid *of one surface relative to the other*. For the suitcase, friction has done *positive* work, $\tfrac12\cdot10\cdot2.0^2 = 20\unit{J}$, but the relative sliding of $0.51\unit{m}$ under a force of $39.2\unit{N}$ has also produced $20\unit{J}$ of heat. The motor of the belt paid for both. The work done by friction on one body can have either sign, but the total over the two surfaces is always negative. This makes kinetic friction the standard [non-conservative force](../work-and-energy/work-of-non-conservative-forces.md).

## Stick-slip

Pull a block slowly through a spring of constant $k$. The block sticks while the spring force rises to $\mu_s N$, then breaks loose. During the quick slip the drag is only $\mu_k N$, so the block starts with an excess force $(\mu_s - \mu_k)N$ and overshoots. Treating the pulled end as fixed during the slip, the motion is half a [harmonic oscillation](../oscillations/harmonic-oscillator.md) about the point where the spring force equals $\mu_k N$. The amplitude is $(\mu_s - \mu_k)N/k$, so the block jumps by twice this,

$$
\Delta x = \frac{2(\mu_s - \mu_k)N}{k},
$$

and sticks again, and the cycle repeats. For $N = 19.6\unit{N}$, $\mu_s = 0.5$, $\mu_k = 0.4$ and $k = 500\unit{N/m}$ each jump is $7.8\unit{mm}$. A creaking door, squealing brakes and a bowed violin string work this way, and so, on a huge scale, do the sudden slips of geological faults in earthquakes. If $\mu_s = \mu_k$ the jump vanishes and the sliding is smooth.

## Limits and common mistakes

The law is empirical, a summary of measurements rather than a law of nature. The coefficient changes somewhat with speed and temperature. With a film of oil the surfaces no longer touch, and the resistance depends on viscosity and speed, closer to [drag](drag-forces.md) in a fluid.

- **"Friction opposes the motion."** It opposes the *relative* sliding, as the suitcase shows.
- **Using $\mu_k N$ for a body at rest.** Once the block has stopped on level ground, the friction is zero, not $\mu_k N$; it does not push the block backwards.
- **Using it for rolling wheels.** A wheel that rolls without slipping has no sliding at the contact. What slows it is the much smaller [rolling resistance](rolling-resistance.md).
- **"A wider block has more friction."** In this model only $N$ and $\mu_k$ count.

## Connections

This page builds on [static friction](static-friction.md), which explains why friction is proportional to the load. Kinetic friction enters the motion down an [inclined plane](inclined-plane.md) and systems of [connected bodies](connected-bodies.md), and it is the usual reason why [mechanical energy](../work-and-energy/conservation-of-mechanical-energy.md) is not conserved.
