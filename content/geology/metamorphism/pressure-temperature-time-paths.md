---
id: geology/metamorphism/pressure-temperature-time-paths
title: "Pressure-temperature-time paths"
summary: "How mineral zoning and inclusions record burial and exhumation histories, and clockwise paths in collision zones."
prerequisites: [geology/metamorphism/metamorphic-facies]
tags: [metamorphism, geothermobarometry, garnet-zoning, exhumation, continental-collision]
aliases: ["percorsi pressione-temperatura-tempo", "percorsi P-T-t", "geotermobarometria"]
references:
  - title: "Pressure-temperature-time path"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pressure-temperature-time_path
    license: CC-BY-SA-4.0
    note: "Checked: stages, clockwise and anticlockwise paths and settings, textures of each stage, garnet zoning, pseudosections, monazite and zircon dating, thermal modelling."
  - title: "Geothermobarometry"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geothermobarometry
    license: CC-BY-SA-4.0
    note: "Checked: exchange and net-transfer reactions, garnet-biotite thermometer, GASP barometer, elastic thermobarometry, equilibrium assumptions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A schist picked up on a mountain may once have lain thirty kilometres down at five hundred degrees. It did not jump there and back. It was buried, slowly warmed, lifted and cooled, and each stage may have left a mark: a small crystal trapped inside a larger one, a garnet whose rim differs from its core, a border of new minerals around an old one. Read in the right order, these marks are like entries in a travel diary.

The [metamorphic facies](metamorphic-facies.md) of a rock gives one point on the pressure-temperature diagram. A **pressure-temperature-time path** (P-T-t path) is the whole curve followed by the rock, with ages attached where they can be measured. Its shape depends on the tectonic process, and this is what makes it worth the effort.

## Stages and shapes

Three stages are separated by temperature. **Prograde** metamorphism is the part with rising temperature. The **peak** is the highest temperature. **Retrograde** metamorphism follows during cooling. The highest pressure need not occur at the peak of temperature.

Paths are named by their sense on a diagram with temperature to the right and pressure *upwards*.

- **Clockwise:** pressure reaches its maximum first, temperature later. After burial the rock often loses pressure at nearly constant temperature (*near-isothermal decompression*), then cools. This is the common pattern of [continental collision](../tectonics-and-mountain-building/continental-collision.md) and is also found in subduction settings.
- **Anticlockwise:** the rock is heated first, at low pressure, and reaches its highest pressure later. It then cools at nearly constant pressure (*near-isobaric cooling*). The usual explanation is magma intruded into or beneath the crust, which brings heat quickly and thickens the crust only slightly.

## Why collision paths turn clockwise

Pressure is transmitted at once. When a sheet of rock is thrust on top of another, the rock below feels the extra weight immediately. Heat must [diffuse](../../thermodynamics/temperature-and-heat/thermal-conduction.md), over a time of order $L^2/\kappa$. With $\kappa = 10^{-6}\unit{m^2/s}$ and $L = 35\unit{km}$ this is $39$ million years. Pressure therefore leads and temperature lags.

A one-dimensional model shows the effect. Assume a crust $35\unit{km}$ thick, with conductivity $2.5\unit{W/(m\,K)}$, a constant heat flux of $30\unit{mW/m^2}$ entering from below, at a depth of $150\unit{km}$, and radioactive heating of $1\unit{\mu W/m^3}$ in its upper $20\unit{km}$. Now place an identical crust on top, instantaneously. After $20$ million years, erosion starts to remove $1\unit{mm}$ per year. Follow a rock that was $10\unit{km}$ deep, at $180\unit{^\circ C}$, and is suddenly at $45\unit{km}$. For a density of $2800\unit{kg/m^3}$ its pressure is $\rho gz = 1.24\unit{GPa}$. Solving the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) numerically gives:

| Time / million years | Depth / km | Pressure / GPa | Temperature / °C |
|---|---|---|---|
| 0 | 45 | 1.24 | 180 |
| 20 | 45 | 1.24 | 456 |
| 33 | 32 | 0.88 | 496 (peak) |
| 45 | 20 | 0.55 | 445 |

The rock is hottest $13$ million years *after* erosion began, when it has already risen $13\unit{km}$. Between $27$ and $38$ million years its temperature stays within $10\unit{^\circ C}$ of the peak, although the pressure falls from $1.04$ to $0.73\unit{GPa}$: a near-isothermal decompression. It keeps warming while it rises because the thickened crust is still approaching its new, hotter steady state.

![Left: calculated path of a rock buried by thrusting, in the model described in the text; numbers are millions of years after thrusting, the square is the temperature peak, the dotted line is the instantaneous burial and the dashed line is the geotherm before it. Right: pressure (dashed) and temperature (solid) of the same rock as fractions of their maxima; temperature peaks 13 million years after the pressure starts to fall](../../../figures/geology/metamorphism/clockwise-path-thermal-model.svg)

**Limiting cases.** Erosion competes with conduction, and the ratio is measured by the number $vL/\kappa$, where $v$ is the erosion rate. Here it is $1.1$, so neither dominates. For $vL/\kappa \gg 1$ the rock rises so fast that it hardly has time to exchange heat. For $vL/\kappa \ll 1$ it stays close to the steady geotherm at every depth.

The model is simple on purpose. Real burial takes time, sheets heat and deform each other, and rocks also move sideways.

## Reading the path in the rock

**Textures give the order.** Small crystals enclosed in a porphyroblast grew before it or during its growth, so they may preserve prograde minerals. Large, well-formed crystals and the matrix in balance with them usually represent conditions near the peak. Rims around older minerals (*coronas*), fine finger-like intergrowths (*symplectites*) and veins that cut other grains indicate later, often retrograde, reactions. The relation to [foliation](metamorphic-textures-and-foliation.md) links these stages to deformation.

**Compositions give numbers.** Geothermobarometry applies the [law of mass action](../../thermodynamics/open-and-chemical-systems/law-of-mass-action.md) to minerals. For a reaction between minerals in equilibrium,

$$
\Delta H^\circ - T\,\Delta S^\circ + (p - p^\circ)\,\Delta V + RT\ln K = 0,
$$

where $K$ is the equilibrium constant computed from measured compositions. The other symbols are the changes of enthalpy, entropy and volume of the reaction, taken as constant, and $R$ is the gas constant. A measured $K$ fixes one line in the P-T diagram, with slope

$$
\frac{\dd p}{\dd T} = \frac{\Delta S^\circ - R\ln K}{\Delta V}.
$$

If $\Delta V$ is tiny, the line is steep and the reaction is a **thermometer**. An example is the exchange of iron and magnesium between garnet and biotite. If $\Delta V$ is large, the line is flatter and the reaction is a **barometer**. An example is the reaction between garnet, aluminium silicate, quartz and plagioclase. The intersection of two lines estimates $p$ and $T$.

**Zoning gives a sequence.** Garnet grows outwards in shells. Diffusion inside it is slow at moderate temperatures, so each shell can keep the composition it had when it formed, and an electron microprobe can measure it from core to rim. Combined with inclusions at different radii, the profile traces part of the prograde path.

**Models test it.** A *pseudosection* maps the stable minerals for the composition of one particular rock. The observed assemblages must lie in its fields in the right order.

**Dating adds time.** Monazite, a phosphate of light rare earths, contains thorium and uranium that decay to lead. Grains enclosed in successive garnet zones can date the growth of each zone. Zircon is dated in a similar way, by [uranium-lead dating](../stratigraphy-and-dating/uranium-lead-dating.md), and records high-temperature events well, but it reacts less readily during metamorphism.

## Common mistakes and limits

- **Mixing up the sense of rotation.** If depth or pressure is plotted downwards, a "clockwise" path runs anticlockwise on the page. Look at the axes first.
- **Joining peak pressure and peak temperature in one point.** They may differ by millions of years. The mineral assemblage mostly records conditions near the peak temperature.
- **Assuming that the diary is complete.** Water and carbon dioxide lost during heating are not there to reverse the reactions. By one estimate only about one sample in twenty shows all three stages.
- **Trusting any pair of minerals.** The method assumes that they grew in equilibrium and were not altered later. At high temperature, diffusion also smooths out garnet zoning.
- **Converting every pressure into depth.** $p = \rho gz$ holds if the rock carries only the weight above it. Whether tectonic stress adds much to the pressure recorded by minerals is debated.
- **One path for a whole mountain belt.** Neighbouring rocks can follow different paths. A line drawn through the peak conditions of many samples is not the path of any one of them.

## Connections

The page builds on [metamorphic facies](metamorphic-facies.md) and on the zones of [metamorphic grade](metamorphic-grade-and-index-minerals.md). The paths constrain models of [orogeny](../tectonics-and-mountain-building/orogeny.md) and of [isostatic](../tectonics-and-mountain-building/isostasy.md) uplift driven by erosion. The high-pressure, low-temperature rocks of [subduction zones](../tectonics-and-mountain-building/subduction-zones.md) must return quickly, or be kept cool, to avoid being overprinted on the way up.
