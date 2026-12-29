---
id: planetary-science/surfaces-and-impacts/impact-cratering-mechanics
title: Mechanics of impact crater formation
summary: The contact, excavation and modification stages of a hypervelocity impact, and the energy scaling arguments that link the size of a crater to the kinetic energy of the body that made it.
prerequisites: [mechanics/newtonian-dynamics/collisions]
tags: [planetary-science, impacts, craters, shock-waves, scaling]
aliases: [crateri da impatto, meccanica dei crateri da impatto]
references:
  - title: "Impact Craters"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59833/index.cnxml
    license: CC-BY-4.0
    note: Checked impact speeds (escape speeds 11 and 2.4 km/s plus about 10 km/s), penetration depth, crater 10 to 15 projectile diameters, stages, rebound, terraces, ejecta and rays.
  - title: "Cosmic Influences on the Evolution of Earth"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59829/index.cnxml
    license: CC-BY-4.0
    note: Checked Meteor Crater (40 m iron, about a mile across, 10 megatons, 50,000 years) and Chicxulub (200 km, 5 billion Hiroshima bombs).
  - title: "Reference Tables"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54602/index.cnxml
    license: CC-BY-4.0
    note: Took the kiloton of TNT as 4.2e12 J and the density of iron, 7.86e3 kg/m3.
  - title: "Nuclear Fission and Fusion"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54574/index.cnxml
    license: CC-BY-4.0
    note: Checked that 10 megatons is about 670 times the Hiroshima yield.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

An impact crater is not a dent pushed into the ground by a falling rock. A body that arrives at many kilometres per second carries so much kinetic energy per kilogram that it behaves like an explosive buried at a shallow depth: it is destroyed in a fraction of a second, and the crater is dug by a shock wave and the flow it sets up in the target. That is why craters are round even when the impactor arrives at a slant, why they are many times wider than the impactor, and why their size depends mainly on the energy delivered rather than on the impactor's shape.

## Why impacts are hypervelocity events

A body falling onto a planet from far away gains at least the planet's [escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md), by energy conservation run backwards: about $11\unit{km/s}$ for the Earth and $2.4\unit{km/s}$ for the Moon. To this is added the speed the body already had relative to the planet, commonly $10\unit{km/s}$ or more. The kinetic energy per kilogram at $20\unit{km/s}$ is $\tfrac12 v^2 = 2\times10^{8}\unit{J/kg}$, about 50 times the chemical energy released by a kilogram of TNT (which is roughly $4.2\times10^{6}\unit{J/kg}$, since a kiloton is $4.2\times10^{12}\unit{J}$).

The decisive comparison is with the speed of sound in rock, a few kilometres per second. When the impact speed exceeds it, the target cannot move out of the way smoothly; information that the impactor has arrived travels as a shock front, a jump in pressure, density and particle velocity. In the language of [collisions](../../mechanics/newtonian-dynamics/collisions.md), the event is perfectly inelastic in the extreme: momentum is shared with a growing mass of target, and almost all the kinetic energy ends up as heat, broken rock and the kinetic energy of ejected material.

## Contact and compression

When the impactor touches the surface, two shock waves start at the contact point: one runs forward into the target, the other back into the impactor. Behind each shock the material is squeezed and accelerated almost instantly. The impactor penetrates only two or three of its own diameters before it is stopped. The stage lasts roughly the time a shock takes to cross the impactor, $d/v$, so for a body $40\unit{m}$ across at $18\unit{km/s}$ it is over in a few milliseconds.

The shock in the target spreads out as a roughly hemispherical front. Near the contact point the pressures are high enough to melt and vaporise both impactor and target. Most of the impactor does not survive as solid rock; it becomes vapour and melt mixed into the crater. The expanding vapour and the release of compressed rock drive an explosion much like a large charge detonated at ground level, and this is the deep reason why craters are almost always circular: the explosion forgets the direction of approach, except at very grazing angles.

![Three schematic cross-sections, not to scale. In the first, the projectile touches the ground and a hemispherical shock front spreads into the target. In the second, a bowl-shaped transient cavity grows while target rock flows outward and upward, as the arrows show, and leaves as a cone-shaped ejecta curtain. In the third, the rim has slumped, a breccia lens of broken rock lines the floor, and the final crater is wider and shallower than the transient cavity.](../../../figures/planetary-science/surfaces-and-impacts/impact-crater-stages.svg)

## Excavation

As the shock weakens with distance, it leaves behind rock that is moving. A rarefaction wave, reflected from the free surface, turns this motion upward and outward, and material near the surface is thrown out along steep trajectories. The ejected rock forms an expanding inverted cone, the ejecta curtain, while the hole beneath it grows into a bowl called the transient cavity. Excavation lasts much longer than contact. A rough measure is the free-fall time $\sqrt{D/g}$ of ejecta over a crater of diameter $D$: about $13\unit{s}$ for a $1.6\unit{km}$ crater on the Earth, and a couple of minutes for one $200\unit{km}$ across.

The ejecta fall back around the crater as a hilly ejecta blanket, typically about as wide as the crater itself. Faster fragments travel further and dig secondary craters, and the longest streams appear as bright rays, such as those around the young lunar craters Tycho and Kepler.

## Modification

The transient cavity is not stable. Its steep walls slump inward, loose material slides to the floor, and broken rock and melt collect as a breccia lens. In small craters this simply widens and shallows the bowl a little. In larger ones gravity makes the floor rebound: the rock beneath it rises, forming a flat floor and a central peak, while the rim fails in a series of terraces. Which happens depends on the size of the crater compared with the strength of the target and the planet's gravity, and is the subject of the page on *simple craters, complex craters and multi-ring basins*.

## Scaling: how big a crater for a given energy

Two limits can be derived from energy alone. Let the impactor deliver kinetic energy $E$, let the crater have diameter $D$, and suppose the excavated volume scales as $D^3$.

If the strength of the rock limits the crater, the energy goes mainly into breaking rock. The energy needed is the volume times a strength $Y$ (an energy per volume, with units of pressure), so $E \propto Y D^3$ and

$$
D \propto \left(\frac{E}{Y}\right)^{1/3}.
$$

If gravity limits the crater, the energy goes mainly into lifting the excavated mass out of the hole. A mass $\rho D^3$ raised through a height of order $D$ against gravity $g$ costs energy $\rho g D^4$, so $E\propto\rho g D^4$ and

$$
D \propto \left(\frac{E}{\rho g}\right)^{1/4}.
$$

Both are dimensionally correct: $Y$ has units $\mathrm{J/m^3}$, so $E/Y$ is a volume, and $\rho g$ has units $\mathrm{J/m^4}$, so $E/(\rho g)$ is a length to the fourth power. Small craters fall nearer the strength limit and large ones nearer the gravity limit. The gravity form also explains why, for the same impact, a crater on the Moon is larger than one on the Earth: the Moon's surface gravity is about a sixth of the Earth's, so $D$ grows by $6^{1/4}\approx1.6$. Full scaling laws, fitted to experiments and explosion data, also depend on impact speed and target porosity, and their exponents lie between these two limits.

## Worked example: Meteor Crater and Chicxulub

Meteor Crater in Arizona, about 50,000 years old and about $1.6\unit{km}$ (a mile) across, was made by a lump of iron about $40\unit{m}$ in diameter, releasing the energy of a 10-megaton explosion. The impact speed implied by these figures and the density of iron is:

```python
import math
kt = 4.2e12                       # J per kiloton of TNT
E = 10e3 * kt                     # 10 megatons
m = 7860 * 4 / 3 * math.pi * 20**3  # iron sphere 40 m across
print(f"E = {E:.2g} J, m = {m:.2g} kg, v = {math.sqrt(2 * E / m) / 1e3:.0f} km/s")
print(f"(E / rho g)^(1/4) = {(E / (2500 * 9.81))**0.25:.0f} m")
```

```output
E = 4.2e+16 J, m = 2.6e+08 kg, v = 18 km/s
(E / rho g)^(1/4) = 1144 m
```

By hand: the sphere's volume is $\tfrac43\pi(20\unit{m})^3 = 3.35\times10^4\unit{m^3}$, its mass $2.6\times10^8\unit{kg}$, and $v=\sqrt{2\times4.2\times10^{16}/2.6\times10^{8}} = 1.8\times10^4\unit{m/s}$, close to the escape speed plus about $10\unit{km/s}$ found above. With an assumed target density of $2500\unit{kg/m^3}$, the gravity length $(E/\rho g)^{1/4}$ is $1.1\unit{km}$, the same order as the observed $1.6\unit{km}$; the constant of proportionality is of order one. On these round figures the crater is 40 times the impactor's diameter, larger than the 10 to 15 times often quoted as typical. The ratio depends on impact speed, impactor density, target and gravity, so the rule of thumb is only a rough guide.

The Chicxulub impact released about 5 billion times the Hiroshima yield. Since 10 megatons is about 670 Hiroshimas, that is $5\times10^9\times(10^4/670)\times4.2\times10^{12}\unit{J}\approx3.1\times10^{23}\unit{J}$, about $7.5\times10^{6}$ times the energy of Meteor Crater.

## Testing the limits

Scaling Meteor Crater up by the energy ratio gives a diameter of $1.6\unit{km}\times(7.5\times10^6)^{1/4} \approx 84\unit{km}$ in the gravity limit, and $1.6\unit{km}\times(7.5\times10^6)^{1/3}\approx 310\unit{km}$ in the strength limit. The observed Chicxulub crater, about $200\unit{km}$ across, lies between them. Two effects push it above the pure gravity prediction: the final diameter of a large complex crater is enlarged by rim collapse and terracing during modification, and the two craters differ in target rock and impact speed. Simple scaling thus gives the right order of magnitude over a factor of ten million in energy, but the exponent and constant must come from experiments and mapped craters.

## Misconceptions

Craters are not shaped like the impactor, and an oblique impact does not, except at very low angles, leave an elongated crater, because the explosion stage erases the direction of approach. The impactor is not usually found at the bottom of a large crater: most of it is vaporised or melted, and only small fragments survive. Finally, "bigger impactor, proportionally bigger crater" is wrong: diameter grows as roughly the quarter to third power of energy, so a thousand times the energy gives a crater only about six to ten times wider.

## Connections

This page uses only momentum and energy conservation from the theory of [collisions](../../mechanics/newtonian-dynamics/collisions.md) and the energy argument behind [escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md). Later pages build on it: *simple craters, complex craters and multi-ring basins* follows the modification stage across sizes and gravities, and *crater counting and the dating of planetary surfaces* uses the number of craters per area, together with their sizes, to estimate the ages of surfaces.
