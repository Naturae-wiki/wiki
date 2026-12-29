---
id: geology/igneous-rocks-and-volcanism/igneous-intrusions
title: "Igneous intrusions: plutons, dikes and sills"
summary: "Bodies of magma that crystallise underground, from dikes, sills and laccoliths to batholiths, and how magma makes room in the crust."
prerequisites: [geology/igneous-rocks-and-volcanism/classification-of-igneous-rocks]
tags: [intrusions, plutons, dikes, batholiths, contact-metamorphism]
aliases: ["intrusioni magmatiche", "plutoni", "filoni e filoni-strato"]
references:
  - title: "Dike (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Dike_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: thicknesses, chilled margins, opening normal to the least stress, width-to-length formula, dike swarms, Iceland example, stoping."
  - title: "Intrusive rock"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Intrusive_rock
    license: CC-BY-SA-4.0
    note: "Checked: definitions of intrusion shapes, plutonic and hypabyssal rocks, 7 per cent of the land surface."
  - title: "Batholith"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Batholith
    license: CC-BY-SA-4.0
    note: "Checked: 100 square kilometre limit, assembly from many plutons, diapir and dike models, depths of 5 to 30 km, exfoliation, examples."
  - title: "Metamorphism"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphism
    license: CC-BY-SA-4.0
    note: "Checked: contact aureole, one or two thicknesses for dikes and up to several kilometres for batholiths, hornfels."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Much of the magma that rises into the crust never reaches the surface. It stops, cools and crystallises where it is. Such a body is an **intrusion**, and the older rock around it is the **country rock**. We see intrusions only after erosion has stripped off their cover, sometimes many kilometres of it. The granite walls of Yosemite and the straight dark ribs of basalt on a sea cliff are both the insides of vanished volcanic systems. They raise a simple question with several answers. Rock has no empty spaces kilometres wide, so where did the older rock go?

## Shapes and names

Intrusions are named by shape and by their relation to the layering around them. A **discordant** body cuts across the layers; a **concordant** one lies parallel to them.

- **Dike** (British *dyke*): a discordant sheet, often close to vertical. Thickness is typically one to a few tens of metres.
- **Sill**: a concordant sheet, intruded along the bedding.
- **Laccolith**: concordant, with a flat floor and a roof arched upwards. A **lopolith** is saucer-shaped, with its floor sagging downwards.
- **Volcanic neck**: the filled conduit of a volcano.
- **Pluton**: a general word for a body of deep, coarse-grained igneous rock, at least kilometres across.
- **Batholith**: plutonic rock exposed over more than $100\unit{km^2}$; a smaller discordant body is a **stock**.

Batholiths are mostly granitic or intermediate [in composition](classification-of-igneous-rocks.md), and most dikes are basaltic. A batholith is not a single frozen pool. It is assembled from many plutons. The Coast Plutonic Complex, mostly in western Canada, is $1800\unit{km}$ long.

![Left: section through common intrusions, a sketch not to scale. The layers above the laccolith are arched. Right: highest temperature ever reached at each distance from a sheet of magma that enters at 1200 °C into rock at 100 °C, calculated for conduction alone; the shaded band is half of the sheet.](../../../figures/geology/igneous-rocks-and-volcanism/intrusion-shapes-and-contact-heating.svg)

## How magma opens a dike

Deep rock has no open fractures, so magma must make its own. Magma under pressure enters a small crack and pushes the walls apart. The stress is concentrated at the tip, as [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) explains, and the crack runs ahead: this is natural **hydraulic fracturing**. The crack opens in the direction in which it has to push least, so *a dike forms at right angles to the least compressive stress*. Two consequences follow.

- Where the crust is being pulled apart, the least stress is horizontal and dikes are vertical. A swarm of parallel dikes records the direction of ancient extension.
- Where the least stress is vertical, sheets are horizontal. A sill must then carry the weight of its roof: at $2\unit{km}$ depth with $\rho = 2600\unit{kg/m^3}$, $\rho gh = 51\unit{MPa}$. Weak bedding planes help. When a sill at shallow depth has grown wide enough, it can bend its roof upwards, and a laccolith results.

**How long is a dike?** For a crack in an [elastic solid](../../continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law.md) with Young's modulus $E$ and Poisson's ratio $\nu$, an excess magma pressure $P$ gives the ratio of thickness $w$ to length $L$

$$
\frac{w}{L} = \frac{2(1-\nu^2)P}{E} = \frac{2.25\,P}{\rho v_P^2},
$$

where the second form uses $\nu = 0.25$, for which $E = 0.83\,\rho v_P^2$, with $\rho$ the density and $v_P$ the P-wave speed of the rock. In deep, stiff rock with $\rho = 2800\unit{kg/m^3}$ and $v_P = 6\unit{km/s}$, $P = 5\unit{MPa}$ gives $w/L = 1.1\times10^{-4}$: a dike $10\unit{m}$ thick is about $90\unit{km}$ long. Near the surface, in cracked rock with $\rho = 2300\unit{kg/m^3}$ and $v_P = 2\unit{km/s}$, the ratio is $1.2\times10^{-3}$ and the length only $8\unit{km}$. For a given thickness, dikes should thus be shorter near the surface. This is one proposed reason why some long dikes appear there as rows of short, offset segments.

## How larger bodies make room

For sheets, the answer to the room problem is simple: the walls move apart. In Iceland a $53\unit{km}$ stretch of coast contains about 1000 dikes with a total thickness of $3\unit{km}$. They average $3\unit{m}$, and they have stretched the crust from $50$ to $53\unit{km}$, by $6\%$.

For plutons several mechanisms are proposed, and they probably act together:

1. **Diapirism.** A large hot mass, less dense than its surroundings, rises slowly and shoulders softened rock aside, like a blob in a lava lamp. This needs hot, ductile country rock.
2. **Stoping.** Blocks of the roof break off and sink into the magma. Pieces frozen in place are **xenoliths**.
3. **Lifting the roof or lowering the floor**, as in laccoliths and lopoliths.
4. **Stepwise growth.** Many small batches arrive through dikes and stack up, while tectonic stretching provides part of the space.

Diapirs were once the standard picture for granite. Growth from many small batches is now an important alternative, and it is not settled how much each contributes.

## Cooling and the heated rim

Heat leaves an intrusion by [conduction](../../energy-engineering/engineering-heat-transfer/transient-heat-conduction.md) into the country rock. Take a sheet of thickness $w$ at temperature $T_m$, surrounded by rock at $T_0$, with the same thermal diffusivity $\kappa \approx 10^{-6}\unit{m^2/s}$ everywhere. The [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) gives, at distance $x$ from the mid-plane,

$$
T = T_0 + \frac{T_m - T_0}{2}\left[\operatorname{erf}\frac{w/2 - x}{2\sqrt{\kappa t}} + \operatorname{erf}\frac{w/2 + x}{2\sqrt{\kappa t}}\right].
$$

At the centre the excess temperature falls to one half when $\operatorname{erf}\left(w/(4\sqrt{\kappa t})\right) = \frac12$, that is, after

$$
t_{1/2} = 0.275\,\frac{w^2}{\kappa}.
$$

| Thickness | $t_{1/2}$ |
|---|---|
| $1\unit{m}$ | 3 days |
| $10\unit{m}$ | 0.9 years |
| $100\unit{m}$ | 90 years |
| $10\unit{km}$ | 0.9 million years |

Time grows with the *square* of thickness. That is why a dike is fine-grained, with a glassy or very fine **chilled margin** a few centimetres wide at shallow depth, while a pluton is [coarse-grained](igneous-textures.md). Latent heat, neglected here, makes cooling slower. Circulating water makes it faster.

The country rock is baked in a **contact aureole**, often to tough, fine-grained *hornfels*. At the moment of contact the wall jumps to the mean of the two temperatures, here $(1200 + 100)/2 = 650\unit{^\circ C}$. One thickness away the rock never exceeds $277\unit{^\circ C}$, and two thicknesses away $206\unit{^\circ C}$. Aureoles of dikes are indeed limited to one or two thicknesses, whereas those of batholiths can be kilometres wide. See [types of metamorphism](../metamorphism/types-of-metamorphism.md).

## Field evidence and common mistakes

- **Relative age.** An intrusion is younger than the rocks it cuts: the principle of cross-cutting relations in [stratigraphy](../stratigraphy-and-dating/principles-of-stratigraphy.md).
- **Sill or buried lava flow?** A sill bakes the rock *above* as well as below and may send veins upwards. A flow bakes only what lies beneath, and its top is often full of bubbles or weathered.
- **"Sills are horizontal, dikes vertical."** The definition refers to the layering. After folding, a sill may stand upright.
- **"A batholith is a frozen lake of magma."** Its plutons can differ in age by millions of years, and at any moment perhaps only a small part was liquid.
- **"Granite domes were pushed up in that shape."** The rounded form of Half Dome comes from sheets of rock splitting off after erosion removed the load, a kind of [mechanical weathering](../weathering-and-sedimentary-rocks/mechanical-weathering.md).
- **Limits of the formulas.** The crack formula assumes uniform elastic rock and even pressure along the whole crack. It gives orders of magnitude.

## Connections

Slow cooling gives crystals time to separate, so large intrusions are where [magmatic differentiation](magmatic-differentiation.md) can be read in layers of rock. Hot intrusions also drive water through the crust and create [hydrothermal systems](../resources/hydrothermal-systems.md) and ores. Dikes feed many of the eruptions described under [volcanic eruption styles](volcanic-eruption-styles.md).
