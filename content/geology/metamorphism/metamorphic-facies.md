---
id: geology/metamorphism/metamorphic-facies
title: "Metamorphic facies"
summary: "Mineral assemblages that define greenschist, amphibolite, granulite, blueschist and eclogite facies, and their tectonic meaning."
prerequisites: [geology/metamorphism/metamorphic-grade-and-index-minerals, thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule]
tags: [metamorphism, metamorphic-facies, eclogite, blueschist, phase-equilibria]
aliases: ["facies metamorfiche", "facies metamorfica"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Metamorphic facies"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphic_facies
    license: CC-BY-SA-4.0
    note: "Checked: Eskola 1920 and Turner, mineral assemblages of each facies in basaltic and pelitic rocks, gradational boundaries, tectonic associations."
  - title: "Metamorphic rock"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphic_rock
    license: CC-BY-SA-4.0
    note: "Checked: facies of the middle and lower crust, sequence in a subducting slab, density of eclogite, eclogite xenoliths, paired metamorphic belts of Japan."
  - title: "Metamorphism"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Metamorphism
    license: CC-BY-SA-4.0
    note: "Checked: facies named after rocks formed from basalt, water released on forming eclogite and flux melting, equilibrium as minimum Gibbs energy."
---

Take a piece of basalt and bury it in three different places. Under a growing mountain range it may turn into a dark rock of hornblende and feldspar. In a subduction zone it becomes a blue schist and later a dense rock of red garnet and green pyroxene. Next to a shallow intrusion it is baked into hornfels. The chemistry is nearly the same each time. The minerals differ because the combinations of pressure and temperature differ. A **metamorphic facies** is the name given to one such range of conditions, recognised by the set of minerals that it produces.

## Definition

A metamorphic facies is a set of mineral assemblages that recur together in rocks of different composition and that are taken to have formed under similar pressure and temperature. An **assemblage** is a group of minerals that coexisted in equilibrium. Three points matter.

- **It is a set.** One facies includes a basaltic rock, a mudstone and a limestone metamorphosed side by side, each with its own minerals.
- **It is a region, not a point**, in the pressure-temperature diagram. The boundaries are wide and gradual, because each is a bundle of reactions that depend on composition.
- **It describes conditions, not a place or an age.**

The Finnish petrologist Pentti Eskola proposed the idea in 1920, borrowing the word *facies* from [sedimentary geology](../weathering-and-sedimentary-rocks/sedimentary-environments-and-facies.md). He built on the [index minerals](metamorphic-grade-and-index-minerals.md) mapped by Barrow, which work well only for mudstones. Francis Turner and others later refined the scheme. The names come mostly from the products of basalt, which are especially sensitive to conditions.

## The main facies

| Facies | Typical minerals in metamorphosed basalt | Conditions |
|---|---|---|
| Zeolite | zeolites, albite, quartz, chlorite | lowest temperature and pressure |
| Prehnite-pumpellyite | prehnite, pumpellyite, chlorite, albite | slightly higher |
| **Greenschist** | chlorite, albite, epidote, actinolite | low temperature, low to moderate pressure |
| **Amphibolite** | hornblende, plagioclase, with or without garnet | medium to high temperature |
| **Granulite** | orthopyroxene, clinopyroxene, plagioclase | highest temperature at moderate pressure |
| **Blueschist** | glaucophane, lawsonite, chlorite | low temperature, high pressure |
| **Eclogite** | omphacite, garnet, no plagioclase | high pressure |
| Hornfels group | hornblende or pyroxene with plagioclase | low pressure, beside intrusions |

At the same grade other rocks look different. In the amphibolite facies a mudstone holds muscovite, biotite and quartz, often with garnet, staurolite, kyanite or sillimanite, while an impure dolomite holds tremolite or diopside.

Two trends help to remember the table. With rising *temperature* the water-rich minerals (chlorite, then amphibole) give way to dry ones (pyroxene). With rising *pressure* bulky plagioclase gives way to denser sodium minerals: glaucophane, then omphacite.

![Approximate fields of the metamorphic facies. The dotted boundaries are schematic: real ones are wide and gradual, and published diagrams differ. The red lines are constant gradients of 8, 25 and 60 °C/km from a surface at 10 °C, with depth computed for a rock density of 2800 kilograms per cubic metre](../../../figures/geology/metamorphism/metamorphic-facies-diagram.svg)

## Why a few minerals are enough: the phase rule

A rock sample may contain ten chemical elements in quantity, yet often only four to six minerals. The [Gibbs phase rule](../../thermodynamics/thermodynamic-phase-transitions/gibbs-phase-rule.md) explains this. With $C$ components and $P$ phases in equilibrium, the number of intensive variables that can still be varied freely is

$$
F = C - P + 2 .
$$

A mineral assemblage found over a whole region must have been stable while both temperature and pressure varied from place to place. So $F\ge2$, and therefore

$$
P \le C .
$$

This is the *mineralogical phase rule*: normally there are no more phases than components.

**Example.** Describe basalt by six components: $\mathrm{Na_2O}$, $\mathrm{CaO}$, $\mathrm{(Fe,Mg)O}$ taken as one, $\mathrm{Al_2O_3}$, $\mathrm{SiO_2}$ and $\mathrm{H_2O}$. A greenschist with chlorite, albite, epidote, actinolite, quartz and a water-rich fluid has $P = 6$, so $F = 2$. Temperature and pressure can vary, and the assemblage fills an area of the diagram. In the amphibolite facies, hornblende, plagioclase, quartz and fluid give $P = 4$ and $F = 4$. The two extra freedoms are compositions of the minerals, which are [solid solutions](../minerals/solid-solution-in-minerals.md). Hence inside this facies the minerals stay the same while their compositions shift, and those shifts can be calibrated as thermometers.

The count is a simplification: iron and magnesium do not behave identically, and the oxidation of iron adds another component. A rock with *more* phases than the rule allows either sat exactly on a reaction line or, more often, never reached equilibrium.

## From facies to tectonics

Rock pressure depends on depth, $p = \rho gz$, or $27.5\unit{MPa}$ per kilometre for $\rho = 2800\unit{kg/m^3}$. Temperature at the same depth differs greatly between settings. Compare a rock at $30\unit{km}$, where $p = 0.82\unit{GPa}$, starting from $10\unit{^\circ C}$ at the surface:

- With $8\unit{^\circ C/km}$: $T = 10 + 8\times30 = 250\unit{^\circ C}$. This is **blueschist** facies.
- With $25\unit{^\circ C/km}$: $T = 760\unit{^\circ C}$. This lies in the lower-temperature part of the **granulite** facies, not far from the gradual boundary with the amphibolite facies.

Same depth, same pressure, quite different rock. A gradient as hot as $60\unit{^\circ C/km}$ reaches $610\unit{^\circ C}$ at only $10\unit{km}$.

A sequence of facies along such a line is a **facies series**, and each type has its setting.

- **Low temperature, high pressure:** zeolite or prehnite-pumpellyite, blueschist, eclogite. This needs a gradient near or below about $10\unit{^\circ C/km}$. Cold ocean floor in a [subduction zone](../tectonics-and-mountain-building/subduction-zones.md) sinks faster than heat can flow into it. Blueschist is therefore a sign of former subduction.
- **Medium pressure:** greenschist, amphibolite, granulite, the Barrovian series of [collision belts](../tectonics-and-mountain-building/continental-collision.md).
- **Low pressure, high temperature:** the Buchan series and hornfels, in volcanic arcs, thinned crust and contact aureoles.

In Japan, belts of the first and third kind run side by side. Such **paired metamorphic belts** are read as the trench side and the arc side of one former subduction zone. Whether every pair formed in its present position, or was brought together later by faults, is debated.

**Eclogite and sinking slabs.** Part of the change to eclogite can be written for the sodium feldspar:

$$
\mathrm{NaAlSi_3O_8 \rightarrow NaAlSi_2O_6 + SiO_2}.
$$

Albite, with molar volume $100.1\unit{cm^3/mol}$, turns into jadeite ($60.4$), a component of omphacite, and quartz ($22.7$). The volume falls by $17\%$ and the density rises from $2.62$ to $3.16\unit{g/cm^3}$. **Check:** both sides have a mass of $262.2\unit{g/mol}$, so the density must increase by the inverse of the volume ratio, $1/0.830 = 1.20$, as it does. The whole rock also becomes denser, which helps to pull the slab down. The water-bearing minerals break down in the same step, and the water rises into the mantle above and helps it to melt.

## How the evidence is observed

Geologists identify assemblages under the microscope, looking for minerals that touch one another without reaction rims. The facies is then plotted on a map. Because blueschist minerals change when warmed, their survival shows that the rocks came back up without much heating. Eclogite also reaches the surface as **xenoliths**, fragments carried up by magma. Seismic velocities and xenoliths indicate that the middle continental crust is largely in amphibolite facies, and the lower crust in granulite facies.

## Common mistakes and limits

- **Confusing the rock with the facies.** A quartzite can belong to the greenschist facies although it is neither green nor a schist.
- **Reading the diagram as exact.** Boundaries move with rock composition and with the amount and composition of the fluid.
- **Expecting a diagnosis from any rock.** Pure marble or quartzite has nearly the same minerals in many facies.
- **Assuming that a rock keeps its whole history.** It usually shows the assemblage from near its highest temperature. Earlier stages survive as inclusions and zoned crystals, studied under [P-T-t paths](pressure-temperature-time-paths.md).
- **Treating "facies" as the sedimentary term.** There it means the character of a deposit; here it means conditions of recrystallisation.

## Connections

Facies extend [metamorphic grade](metamorphic-grade-and-index-minerals.md) from a line to a plane. They rest on the idea of [phase equilibrium](../../thermodynamics/thermodynamic-phase-transitions/conditions-for-phase-equilibrium.md) and supply evidence on [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md): ancient blueschists are among the best signs that subduction was already at work when they formed.
