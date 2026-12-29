---
id: planetary-science/magnetospheres-and-tides/roche-limit
title: The Roche limit and tidal disruption
summary: The distance from a planet inside which tides overcome a satellite's own gravity, how it depends on density, rotation and rigidity, and why it marks where rings survive and where comets break up.
prerequisites: [mechanics/gravitation-and-central-forces/tides]
tags: [planetary-science, tides, rings, celestial-mechanics]
aliases: [limite di Roche, distruzione mareale]
references:
  - title: "Planetary Rings (and Enceladus)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m62178/index.cnxml
    license: CC-BY-4.0
    note: Checked the ring radii of Saturn (C, B, A, F edges and widths), the breakup and accretion hypotheses for rings and that only small moons survive inside the limit.
  - title: "The Giant Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59858/index.cnxml
    license: CC-BY-4.0
    note: Checked the diameter of Saturn, 120,540 km, and its mean density, 0.7 g/cm3.
  - title: "The Origin and Fate of Comets and Related Objects"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59869/index.cnxml
    license: CC-BY-4.0
    note: Checked that Shoemaker-Levy 9 broke into about 20 pieces near Jupiter in July 1992 and that the fragments hit Jupiter in July 1994.
  - title: "Roche limit"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Roche_limit
    license: CC-BY-SA-4.0
    note: Checked Roche 1848, the non-rotating rigid factor 2^(1/3), the fluid factor 2.44 (refined 2.423), rubble piles closer to fluid, rings inside the limit and SL9 in 1992.
  - title: "The Long-Haired Comets, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59868/index.cnxml
    license: CC-BY-4.0
    note: Checked the average density of comet 67P, 0.5 g/cm3, and that it is porous.
  - title: "Reference Tables, Physics"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54602/index.cnxml
    license: CC-BY-4.0
    note: Checked the density of iron, 7860 kg/m3.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A moon holds itself together by its own gravity. A planet pulls harder on the moon's near side than on its far side, and this difference, the tide, tries to stretch the moon along the line joining them. Far from the planet the stretching is a small correction. But the tidal acceleration grows as the inverse cube of the distance, while the moon's own surface gravity does not change at all as it moves inwards. So there is a distance at which the two are equal, and inside it a body held together only by gravity is pulled apart. That distance is the **Roche limit**. It explains why the bright rings of the giant planets lie close to their planets while the large moons lie farther out, and why some comets that pass close to a planet arrive as a string of fragments.

## The balance of forces on a rigid moon

The page on [tides](../../mechanics/gravitation-and-central-forces/tides.md) found the simplest version: a loose stone on a moon that does not rotate. Here we add the rotation that real close-in moons have, because tides lock them so that they always show the same face to the planet.

Let the planet have mass $M$, radius $R$ and mean density $\rho_M$; let the moon have mass $m$, radius $r$ and density $\rho_m$, with its centre at distance $d \gg r$ from the planet's centre, and take $m \ll M$. Consider a loose grain on the moon's surface at the point nearest the planet. Work in the frame that rotates with the moon's orbit, at angular speed $\Omega$ with $\Omega^2 = GM/d^3$ (Kepler's third law for $m \ll M$). In this frame the moon is at rest, and three accelerations act on the grain, measured along the line to the planet with outward (away from the moon's centre, towards the planet) as positive.

The moon's own gravity is $-Gm/r^2$. The planet's gravity at the grain, minus the planet's gravity at the moon's centre, is the tidal term. Expanding $GM/(d-r)^2$ to first order in $r/d$:

$$
\frac{GM}{(d-r)^2} - \frac{GM}{d^2} \approx \frac{GM}{d^2}\left(1 + \frac{2r}{d}\right) - \frac{GM}{d^2} = \frac{2GMr}{d^3}.
$$

The centrifugal acceleration in the rotating frame is $\Omega^2$ times the distance from the rotation axis, which passes through the planet's centre when $m \ll M$. At the moon's centre it exactly cancels the planet's pull, since that is what an orbit means. At the grain, which is nearer the axis by $r$, the centrifugal acceleration is smaller by $\Omega^2 r$; relative to the centre this is an extra $\Omega^2 r = GMr/d^3$ pointing away from the planet. On the far side of the moon the same algebra applies with the signs reversed, so both sides feel the same stretching. Adding the tidal and centrifugal parts, the net stretching acceleration at either end of the moon is

$$
a_\text{stretch} = \frac{3GMr}{d^3}.
$$

The grain lifts off when this equals the moon's gravity, $Gm/r^2$:

$$
\frac{3GMr}{d^3} = \frac{Gm}{r^2} \quad\Longrightarrow\quad d^3 = 3r^3\frac{M}{m}.
$$

With $M = \tfrac43\pi R^3\rho_M$ and $m = \tfrac43\pi r^3\rho_m$, the radii of the moon cancel:

$$
d_\text{rigid} = R\left(\frac{3\rho_M}{\rho_m}\right)^{1/3} \approx 1.44\,R\left(\frac{\rho_M}{\rho_m}\right)^{1/3}.
$$

The result depends on the moon's density and not on its size. A big moon has more gravity, but it is also longer, so it feels a larger tide in exactly the same proportion.

## A fluid moon breaks up farther out

A rigid sphere keeps its shape until the last moment. A body with no strength, a liquid drop or a pile of rubble held together only by gravity, does not. As it approaches the planet the tide stretches it into an elongated ellipsoid. Its ends then lie farther from its centre, where its own gravity is weaker and the tide stronger, so it stretches more. Solving for the shape of such a self-gravitating fluid in equilibrium, as Édouard Roche first did in 1848, shows that no equilibrium shape exists inside

$$
d_\text{fluid} \approx 2.44\,R\left(\frac{\rho_M}{\rho_m}\right)^{1/3}.
$$

This calculation is longer than the one above, and its result has no exact algebraic form, so we quote Roche's approximate factor rather than derive it; later calculations that include the planet's oblateness and the moon's mass give a factor close to 2.42. The real limit for a given moon lies between the rigid and the fluid values, depending on how much the body deforms before it fails. A rubble pile, with little strength between its pieces, behaves much more like the fluid case than a solid rocky body does, and an icy body that is stiff at first can become more fluid if tidal heating warms it.

## Worked example: Saturn and its rings

Saturn has a diameter of $120\,540\unit{km}$, so $R = 60\,270\unit{km}$, and a mean density of $\rho_M = 700\unit{kg/m^3}$. Its rings are mostly water ice. Take $\rho_m = 1000\unit{kg/m^3}$ for solid ice particles, and also a porous aggregate of $500\unit{kg/m^3}$ as an illustrative lower value.

```python
R = 60270.0                     # Saturn radius, km
rho_M = 700.0                   # Saturn mean density, kg/m^3
for rho_m in (1000.0, 500.0):
    f = (rho_M / rho_m) ** (1 / 3)
    print(f"rho_m = {rho_m:.0f}: rigid {1.44*f:.2f} R = {1.44*f*R:,.0f} km, "
          f"fluid {2.44*f:.2f} R = {2.44*f*R:,.0f} km")
```

```output
rho_m = 1000: rigid 1.28 R = 77,060 km, fluid 2.17 R = 130,574 km
rho_m = 500: rigid 1.61 R = 97,090 km, fluid 2.73 R = 164,513 km
```

By hand: $(0.7)^{1/3} = 0.888$, and $2.44 \times 0.888 = 2.17$, so a fluid icy moon would be torn apart inside about $131\,000\unit{km}$. Saturn's main rings run from the inner edge of the C ring at about $74\,500\unit{km}$ ($1.24\,R$) to the outer edge of the A ring at $136\,780\unit{km}$ ($2.27\,R$). The rings therefore sit almost entirely inside the fluid Roche limit for ice, and the edge of the A ring lies within the range spanned by plausible particle densities.

![The Roche distance around Saturn in units of Saturn's radius, against the density of the satellite. The solid upper curve is the limit for a fluid satellite and the dashed lower curve for a rigid, synchronously rotating one; both fall as the satellite becomes denser. The shaded band is Saturn's main ring system, which lies inside the fluid limit for icy material of density near 1000 kg per cubic metre.](../../../figures/planetary-science/magnetospheres-and-tides/roche-distance-saturn.svg)

## Checks and limiting cases

The units work: $R$ is a length and $(\rho_M/\rho_m)^{1/3}$ is a pure number. If the moon is as dense as the planet, the rigid limit is $1.44\,R$, just above the planet's surface, so a moon of the planet's own density could almost graze it. A moon much denser than the planet has a limit inside the planet itself and can never be disrupted this way. That needs a density ratio above $1.44^3 \approx 3$ for the rigid factor but above $2.44^3 \approx 15$ for the fluid one: a solid iron body (about $7900\unit{kg/m^3}$) near Saturn has its rigid limit at $0.64\,R$, inside the planet, yet its fluid limit at $1.09\,R$ still lies just outside. Conversely, a fluffy comet near a dense planet is disrupted well outside it.

Leaving out the rotation recovers the $1.26\,R\,(\rho_M/\rho_m)^{1/3}$ of the tides page, since $2^{1/3} = 1.26$. The rotating moon is less stable, because the centrifugal term adds to the stretching, and the fluid moon less stable still. The ordering $1.26 < 1.44 < 2.44$ is what the physics leads us to expect.

For the Earth and the Moon, the Earth's density is about $5500\unit{kg/m^3}$ and the Moon's about $3300\unit{kg/m^3}$ (values assumed here for illustration). The fluid limit is then $2.44 \times (5500/3300)^{1/3} \approx 2.9$ Earth radii, about $18\,500\unit{km}$, some twenty times closer than the Moon is today. The Moon is in no danger.

## Comets torn apart

The same physics acts on a body passing a planet only once, although the time it spends near closest approach is then short and the body may not fully separate. Comet nuclei are loose, porous aggregates of ice and dust; the nucleus of comet 67P, visited by the Rosetta spacecraft, has an average density of only about $500\unit{kg/m^3}$, half that of water, which puts the limit for such a body far outside the planet. Comet Shoemaker-Levy 9 passed close to Jupiter in July 1992 and broke into about twenty pieces. The fragments were left on a long, two-year orbit around Jupiter, strung out along it like beads, and all of them struck the planet in July 1994. The chain itself was evidence of a tidal origin: pieces released at slightly different distances from Jupiter had slightly different orbital periods, and so drifted apart along their orbit. On a far larger scale, the same reasoning applied to a star passing close to a massive black hole describes a *tidal disruption event*.

## Common misconceptions

**"Nothing can exist inside the Roche limit."** The limit applies to bodies held together by their own gravity alone. A rock, a spacecraft or a small moon is held together by chemical bonds, which for small bodies are much stronger than self-gravity. Small moons do orbit inside Saturn's limit; only large ones are excluded.

**"The limit is a sharp line."** It depends on density, rotation, internal strength and shape, and the numerical factor ranges from about 1.26 to 2.44. It marks a zone where gravitational aggregates fail, not a wall.

**"Rings must come from a moon that was torn apart."** Inside the limit particles cannot gather into a moon, so a ring could equally be material that never accreted. Which explanation applies to a given ring is still debated.

## Connections

The calculation builds on the tidal acceleration of the [tides](../../mechanics/gravitation-and-central-forces/tides.md) page, and the frame rotating with the orbit is the same one used to find the [Lagrange points](../../mechanics/gravitation-and-central-forces/lagrange-points.md); the factor of 3 in the stretching term is the one that sets the size of the Hill sphere. Later pages build on it: *planetary ring systems* and *ring dynamics* use it to explain where rings sit, *tidal deformation and Love numbers* describes how much a body deforms well outside the limit, and *tidal locking* explains why close moons rotate synchronously, as assumed here.
