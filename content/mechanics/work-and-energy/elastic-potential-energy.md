---
id: mechanics/work-and-energy/elastic-potential-energy
title: "Elastic potential energy"
summary: "The energy stored in a stretched spring, (1/2) k x^2."
prerequisites: [mechanics/work-and-energy/potential-energy, mechanics/newtonian-dynamics/spring-force]
tags: [dynamics, energy, springs]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\": energy in a spring."
aliases: [energia potenziale elastica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Draw a bow, wind a toy car, press down a mattress: in each case you do work, nothing seems to move for a while, and then the energy comes back, often much faster than it went in. What stored it was a change of shape. **Elastic potential energy** is the energy held by a body that is stretched, compressed or bent and is able to spring back. The picture to keep in mind is a ramp of force: each further centimetre is harder than the one before, so each one costs, and stores, more energy. For an ideal spring this gives the simplest and most common energy law after $mgh$: a parabola.

## The formula

Take an ideal [spring](../newtonian-dynamics/spring-force.md) of constant $k$, in $\mathrm{N/m}$, and let $x$, in metres, be its deformation: its length minus its natural length, positive when stretched and negative when compressed. With the zero of energy at the natural length, the stored energy in joules is

$$
U = \tfrac12kx^2 .
$$

- $U$ is never negative, and it is the same for a stretch and for a compression of equal size.
- Doubling the deformation makes the energy four times as large.
- $U$ belongs to the spring. It does not matter which end moved, or what is attached to it.

**Dimensions.** $[k][L]^2 = [M][T]^{-2}[L]^2$, an energy, since $\mathrm{N/m}\cdot\mathrm{m^2} = \mathrm{N\,m} = \mathrm{J}$.

## Where it comes from

The spring pulls on the body attached to it with the force $F_x = -kx$. By definition the change of [potential energy](potential-energy.md) is minus the work of the force. Starting from the natural length, where we put $U = 0$,

$$
U(x) = -\int_0^x(-kx')\,\dd x' = k\left[\tfrac12x'^2\right]_0^x = \tfrac12kx^2 .
$$

A potential energy is legitimate only if the work does not depend on the route. Along a line, any force that depends only on position passes this test. In three dimensions, with one end of the spring fixed, the force points along the spring and depends only on its length, so it is a central force and therefore [conservative](conservative-forces.md) too. With $r$ the length and $\ell_0$ the natural length, the energy is $U = \tfrac12k(r - \ell_0)^2$.

**Check.** Differentiating gives back the force: $-\dd U/\dd x = -kx$.

**Why the one half?** The force you need is not $kx$ all the way. It starts at zero and ends at $kx$, and since it grows in proportion to the distance its average is $\tfrac12kx$. Average force times distance is $\tfrac12kx\cdot x$.

## Worked example: a spring gun

A spring gun has $k = 400\unit{N/m}$ and is loaded by a compression of $5.0\unit{cm}$. The energy stored is $\tfrac12\cdot400\cdot0.050^2 = 0.50\unit{J}$, and the force at the end is $400\cdot0.050 = 20\unit{N}$.

![Left: the force needed to compress a spring of 400 N/m, with the work of each successive centimetre shown as a strip. The strips are in the ratio 1 : 3 : 5 : 7 : 9 and add up to 0.50 J. Right: the energy stored for each deformation, a parabola that is the same for compression and stretching; at half the deformation it is a quarter, 0.125 J.](../../../figures/mechanics/work-and-energy/elastic-energy-strips.svg)

The left panel shows how the energy builds up. The first centimetre stores $0.02\unit{J}$, the last one $0.18\unit{J}$, nine times as much. Half of the compression stores only a quarter of the energy, as the right panel shows.

**The shot.** Fired horizontally without friction, the spring gives all its energy to a ball of mass $m = 10\unit{g}$. From $\tfrac12mv^2 = \tfrac12kx^2$,

$$
v = x\sqrt{\frac km} = 0.050\cdot\sqrt{\frac{400}{0.010}} = 10\unit{m/s} .
$$

The launch speed is proportional to the compression. If the gun points straight up, the ball rises until all the energy is gravitational: $h = 0.50/(0.010\cdot9.81) = 5.1\unit{m}$ above the loaded position. In that case it leaves the spring at $9.95\unit{m/s}$, slightly less than $10$, because it has already climbed $5\unit{cm}$.

**What has been neglected.** The spring itself has mass and is moving too when the ball leaves, so a real gun gives the ball less. The estimate is good when the ball is much heavier than the spring.

## Springs and gravity together

Hang a mass $m$ from a vertical spring. It can rest at the extension $x_0$ where the forces balance, $kx_0 = mg$. Let $s$ be the further displacement downwards from there. Gravity contributes $-mgs$, and the sum of the two energies is

$$
\tfrac12k(x_0 + s)^2 - mgs = \tfrac12kx_0^2 + kx_0s + \tfrac12ks^2 - mgs = \tfrac12ks^2 + \text{const} ,
$$

because $kx_0 = mg$ cancels the two terms in $s$. Measured from equilibrium, the hanging mass behaves like one on a horizontal spring with the same $k$: gravity shifts the equilibrium and does nothing else.

**Numbers.** A mass of $0.50\unit{kg}$ on a spring with $k = 123\unit{N/m}$ has $x_0 = 4.0\unit{cm}$. Lower it gently from the natural length to equilibrium. Gravity gives $mgx_0 = 0.196\unit{J}$, but the spring stores only $\tfrac12kx_0^2 = 0.098\unit{J}$. The other half went into your hand, which held the mass back on the way down.

Now let it go instead of lowering it. It arrives at $x_0$ with that missing half as kinetic energy, passes it at $v = \sqrt{gx_0} = 0.63\unit{m/s}$, and stops momentarily where $mgx = \tfrac12kx^2$, that is at $x = 2x_0 = 8.0\unit{cm}$. At that lowest point the spring pulls with $2mg$. A load applied suddenly stretches a spring, or a cable, twice as far as the same load applied slowly.

## Stiff or soft: which stores more?

The answer depends on what is held fixed. For the same *deformation* the stiffer spring stores more, $U = \tfrac12kx^2$. For the same *force* $F = kx$, substitute $x = F/k$:

$$
U = \frac{F^2}{2k} ,
$$

and the softer spring stores more. With a pull of $20\unit{N}$, a spring of $400\unit{N/m}$ stores $0.50\unit{J}$ and one of $800\unit{N/m}$ only $0.25\unit{J}$. In the limit $k \to \infty$, a rigid rod, any finite force stores no energy at all.

## Solid materials and other small deformations

A straight bar of length $L$ and cross-section $A$ is a spring with $k = EA/L$, where $E$ is Young's modulus in pascals. Call $\varepsilon = x/L$ the strain. Then

$$
U = \tfrac12\,\frac{EA}{L}\,(\varepsilon L)^2 = \tfrac12E\varepsilon^2\cdot AL .
$$

The energy is spread through the volume $AL$ with density $\tfrac12E\varepsilon^2 = \tfrac12\sigma\varepsilon$, where $\sigma = E\varepsilon$ is the stress. For steel, with $E = 2.0\times10^{11}\unit{Pa}$ and a strain of $0.1\,\%$, this is $1.0\times10^5\unit{J/m^3}$, or about $13\unit{J}$ per kilogram: enough to lift the steel itself by only $1.3\unit{m}$.

The parabola reaches even further. Near a minimum of a smooth potential energy the graph is, to a first approximation, a parabola, except in the special case where the second derivative vanishes there. That is why $\tfrac12kx^2$ describes the bond of a molecule or a swaying bridge, and why almost every stable system has [small oscillations](../oscillations/small-oscillations.md).

## Common mistakes and limits

- **Using $kx^2$.** The final force times the distance is twice the energy stored.
- **Taking differences wrongly.** Going from $x_1$ to $x_2$ stores $\tfrac12k(x_2^2 - x_1^2)$, not $\tfrac12k(x_2 - x_1)^2$. In the example, the step from $4$ to $5\unit{cm}$ costs $0.18\unit{J}$, not $0.02\unit{J}$.
- **Using the length of the spring for $x$.** Only the change from the natural length counts.
- **Counting gravity twice.** For a hanging mass, use either $\tfrac12kx^2$ from the natural length together with gravity, or $\tfrac12ks^2$ from equilibrium alone.
- **Going beyond the elastic limit.** The formula needs Hooke's law. A metal bent permanently has turned part of the work into heat, and rubber gives back less than it received.

## Connections

This page combines [potential energy](potential-energy.md) with the [spring force](../newtonian-dynamics/spring-force.md). Exchanged back and forth with kinetic energy, $\tfrac12kx^2$ gives the [energy of the harmonic oscillator](../oscillations/energy-of-the-harmonic-oscillator.md). Its parabola is the simplest well in an [energy diagram](energy-diagrams.md), and in [elastic collisions](../newtonian-dynamics/elastic-collisions.md) the bodies store energy in this form for a moment and give it back.
