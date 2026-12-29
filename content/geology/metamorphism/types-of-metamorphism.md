---
id: geology/metamorphism/types-of-metamorphism
title: "Agents and types of metamorphism"
summary: "Temperature, pressure and fluids as agents of change, and contact, regional, burial, hydrothermal and shock metamorphism."
prerequisites: [geology/igneous-rocks-and-volcanism/rock-cycle, thermodynamics/thermodynamic-phase-transitions/phase-diagrams]
tags: [metamorphism, contact-metamorphism, regional-metamorphism, metamorphic-aureole, petrology]
aliases: ["metamorfismo", "tipi di metamorfismo", "aureola di contatto"]
references:
  - title: "Metamorphism"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphism
    license: CC-BY-SA-4.0
    note: "Checked: temperature limits, solidus values, Hutton 1795 and Hall's experiment, reactions, types and their settings, aureole of dykes and batholiths, cataclasite and mylonite, coesite and lightning."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Heat a lump of clay in a kiln and it becomes brick: harder, with new crystals inside, although only a small part of it melts. Something similar happens to rocks that are buried under a mountain range, baked by nearby magma or soaked in hot water. **Metamorphism** is the change of a rock's minerals or texture while it stays essentially solid. The starting rock is the **protolith**. The picture to keep in mind is that a mineral is at home only in a certain range of temperature and pressure. Move the rock elsewhere, give it time and a little fluid, and its atoms rearrange into minerals that suit the new conditions.

In 1795 the Scottish naturalist James Hutton wrote that some rock beds of the Highlands had been sediments, transformed by great heat. His friend James Hall tested the role of pressure. He sealed chalk in a piece of cannon barrel and heated it in a furnace. In the open air chalk turns into quicklime; under pressure it became something much like marble.

## Where metamorphism begins and ends

In the [rock cycle](../igneous-rocks-and-volcanism/rock-cycle.md) metamorphism lies between sedimentary and igneous processes. Neither border is sharp.

- **Lower limit:** about $100$ to $200\unit{^\circ C}$; many texts say $150\unit{^\circ C}$. Changes in sediments at lower temperatures, such as compaction and cementation, are called diagenesis.
- **Upper limit:** the *solidus*, the temperature at which the rock begins to melt. It is about $650\unit{^\circ C}$ for wet granite at a few hundred megapascals, and about $1080\unit{^\circ C}$ for wet basalt at atmospheric pressure. Rocks that have started to melt without losing all the liquid are **migmatites**.

Pressure has no such limits. Metamorphism occurs close to the surface around intrusions and at more than $1.6\unit{GPa}$ in deeply buried rocks. The weight of the overlying rock gives $p = \rho g z$, so with a density $\rho = 2800\unit{kg/m^3}$ a pressure of $1.6\unit{GPa}$ corresponds to a depth of about $58\unit{km}$.

Changes made during heating and burial are called **prograde**; those made while temperature and pressure fall are **retrograde**.

## The three agents

**Temperature** acts in two ways. It decides which minerals are stable, as on any [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md), and it makes reactions fast enough to matter, because atoms must break bonds and diffuse. An example of the first effect is the group of minerals with formula $\mathrm{Al_2SiO_5}$: at high temperature sillimanite replaces andalusite or kyanite.

**Pressure** favours dense minerals. Aragonite replaces the less dense calcite at high pressure and relatively low temperature. One must separate the *confining* part of the stress, equal in all directions, from the *directed* part. The first shifts mineral stability. The second deforms the rock and aligns its grains, as described in [metamorphic textures](metamorphic-textures-and-foliation.md).

**Fluids**, mostly water and carbon dioxide between the grains, carry atoms from one crystal to another and take part in reactions. Two examples release a fluid:

$$
\mathrm{KAl_2(AlSi_3O_{10})(OH)_2 + SiO_2 \rightarrow Al_2SiO_5 + KAlSi_3O_8 + H_2O}
$$

$$
\mathrm{CaCO_3 + SiO_2 \rightarrow CaSiO_3 + CO_2}
$$

In the first, muscovite and quartz give sillimanite, potassium feldspar and water. In the second, calcite and quartz give wollastonite. If the fluid also brings in or removes material, so that the bulk composition changes, the process is **metasomatism**. Without that, apart from lost volatiles, the metamorphism is called isochemical.

## The main types

**Contact metamorphism** surrounds igneous intrusions. The heated shell is the **aureole**. Heat is the main agent, pressure can be low, and there is often little deformation, so the product is typically a tough, fine-grained *hornfels* without layering. If hot fluids from the magma invade a carbonate rock, the result is a *skarn*.

**Regional metamorphism** affects whole regions. It usually means *dynamothermal* metamorphism, in which crust is thickened, heated and deformed together at [convergent boundaries](../tectonics-and-mountain-building/continental-collision.md). Slates, schists and gneisses form here. In a [subduction zone](../tectonics-and-mountain-building/subduction-zones.md) cold oceanic crust goes down faster than it can warm, which gives high pressure at modest temperature.

**Burial metamorphism** needs only a subsiding basin. The grade stays low and the rock is not folded or sheared. With $25\unit{^\circ C}$ per kilometre and $15\unit{^\circ C}$ at the surface, $200\unit{^\circ C}$ is reached at $7.4\unit{km}$.

**Hydrothermal metamorphism** is reaction with hot water. It is extensive in the basalts of [mid-ocean ridges](../tectonics-and-mountain-building/mid-ocean-ridges-and-seafloor-spreading.md), where sea water circulates and leaves through hot vents.

**Dynamic metamorphism** is confined to fault zones, where deformation matters more than reaction. Crushed *cataclasite* appears below about $5\unit{km}$. Where the temperature exceeds about $300\unit{^\circ C}$, plastic flow takes over and gives fine-grained, foliated *mylonite*.

**Shock metamorphism** comes from meteorite impacts. Pressure is extreme and lasts for an instant. For a vertical impact at $20\unit{km/s}$ between similar rocks, the material behind the shock moves at half that speed, $u = 10\unit{km/s}$. The shock front moves faster than $u$, so conservation of momentum, $p = \rho Uu$, gives more than $\rho u^2 = 270\unit{GPa}$ for $\rho = 2700\unit{kg/m^3}$. That is well over a hundred times the $1.6\unit{GPa}$ quoted above. Its traces include the dense silica minerals coesite and stishovite.

![Left: sketch of the pressures and temperatures of the main types, with straight lines for three temperature gradients (dashed) and depth for a density of 2800 kilograms per cubic metre; the fields overlap and have no sharp borders. Right: calculated peak temperature beside a dyke at 1100 °C intruded in rock at 100 °C, against distance from the contact in dyke widths; the grey band is the onset of metamorphism, 150 to 200 °C](../../../figures/geology/metamorphism/metamorphic-regimes-and-aureole.svg)

## How wide is an aureole?

A dyke is a sheet of magma. Let its width be $w$, its initial temperature $T_m$ and that of the host rock $T_0$, with the same thermal diffusivity $\kappa \approx 10^{-6}\unit{m^2/s}$ in both. Solving the [conduction problem](../../thermodynamics/temperature-and-heat/thermal-conduction.md) at a distance $x$ from the centre of the dyke, with $a = w/2$, gives

$$
T(x,t) = T_0 + \frac{T_m - T_0}{2}\left[\operatorname{erf}\frac{a - x}{2\sqrt{\kappa t}} + \operatorname{erf}\frac{a + x}{2\sqrt{\kappa t}}\right].
$$

Here $\operatorname{erf}$ is the error function. Outside the dyke the temperature first rises, then falls. Setting $\partial T/\partial t = 0$ gives $(x - a)\,e^{-(x-a)^2/4\kappa t} = (x + a)\,e^{-(x+a)^2/4\kappa t}$, and taking logarithms,

$$
t_\text{peak} = \frac{ax}{\kappa\ln\dfrac{x+a}{x-a}}.
$$

Take $T_m = 1100\unit{^\circ C}$ and $T_0 = 100\unit{^\circ C}$. At the contact the host reaches $600\unit{^\circ C}$, the mean of the two. At half a width from the contact the peak is $342\unit{^\circ C}$, at one width $261\unit{^\circ C}$, at two widths $197\unit{^\circ C}$. So noticeable effects should fade within a dyke width or two, as is observed.

At a given number of widths from the contact the peak temperature does not depend on $w$, but the times grow as $w^2$. One width away, a $10\unit{m}$ dyke gives its peak after about $3.4$ years. A sheet $10\unit{km}$ thick would need $3.4$ million years. That is why large intrusions have aureoles up to several kilometres wide with well-grown crystals. The estimate ignores the latent heat of the magma, which makes the aureole hotter, and moving water, which can carry heat further or remove it.

## Reading the evidence, and its limits

The type is inferred from field relations and thin sections. Grade that falls away from a granite in every direction points to contact metamorphism. A foliation across a whole mountain belt points to regional metamorphism. Alteration that follows fractures and veins points to fluids.

- **"Metamorphism means melting."** If much of the rock melts, the process is igneous.
- **"Depth alone sets the temperature."** The same $300\unit{^\circ C}$ may be reached at $3\unit{km}$ near an intrusion and beyond $30\unit{km}$ in a subducting slab.
- **Treating the types as exclusive.** An aureole may lie inside a regional belt and be altered by hot water as well.
- **One mineral as proof of impact.** Lightning can also produce minerals usually taken as shock markers, so several lines of evidence are needed.
- **Expecting equilibrium.** Dry rocks react slowly, and high-temperature minerals can survive at the surface.

## Connections

The next page describes the [textures and foliation](metamorphic-textures-and-foliation.md) produced by directed stress. The minerals that mark increasing temperature are the subject of [metamorphic grade](metamorphic-grade-and-index-minerals.md), and whole assemblages that of [metamorphic facies](metamorphic-facies.md). How conditions change during one episode is followed in [pressure-temperature-time paths](pressure-temperature-time-paths.md).
