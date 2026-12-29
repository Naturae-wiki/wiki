---
id: planetary-science/solar-system-overview/snow-line-and-composition-gradient
title: The snow line and the composition gradient of the solar system
summary: Why the inner solar system is made of rock and metal while the outer system is rich in ices, explained by the condensation front of water ice in the solar nebula, with the frost point computed from the Clausius-Clapeyron equation.
prerequisites: [planetary-science/solar-system-overview/architecture-of-the-solar-system, astrophysics/planetary-systems-and-exoplanets/planet-formation]
tags: [planetary-science, solar-system, planet-formation, protoplanetary-disks, condensation]
aliases: [linea della neve, linea del ghiaccio, sequenza di condensazione]
references:
  - title: "Formation of the Solar System"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59873/index.cnxml
    license: CC-BY-4.0
    note: Checked the condensation sequence, the metal-rock-ice trend outward, methane and ammonia ices beyond Saturn, and the water problem for Earth and Mars.
  - title: "Water Properties"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68863/index.cnxml
    license: CC-BY-4.0
    note: Vapour pressure of water at 0 degrees Celsius and the enthalpies of melting and vaporisation used for the frost point.
  - title: "Hydrodynamics modeling of the water snow line in young protoplanetary disks with dust-size-dependent opacities"
    author: Vorobyov, Topchieva, Skliarevskii, Pavlyuchenkov, Zwintz
    url: https://arxiv.org/abs/2608.17921
    license: CC-BY-4.0
    note: Checked that the snow line moves outward then inward as a young disk evolves, that opacity shifts it by up to a factor of two, and the icy-aggregate recycling across it.
  - title: "Mercury"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59835/index.cnxml
    license: CC-BY-4.0
    note: Checked the water ice in permanently shadowed craters near Mercury's poles, similar to the situation on the Moon.
  - title: "Using Spectra to Measure Stellar Radius, Composition, and Motion"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59896/index.cnxml
    license: CC-BY-4.0
    note: Checked that oxygen is among the most abundant of the few per cent of heavy elements in stars.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Walk outward through the solar system and the materials change. Mercury, Venus, Earth and Mars are dense balls of rock around iron cores. The asteroid belt holds dry stony bodies in its inner part and darker, carbon-rich and water-bearing ones farther out. Beyond, the giant planets, their moons, the comets and the Kuiper belt objects contain large amounts of ice. The simplest explanation is temperature. The disk of gas and dust from which the planets formed was hot near the young Sun and cold far from it, and each substance could only exist as a solid where the disk was colder than its condensation temperature. The most important boundary is the one for water, the most abundant ice-forming molecule: the **snow line**, or frost line, the distance beyond which water vapour freezes onto grains.

## Condensation in a cooling disk

In the [planet formation](../../astrophysics/planetary-systems-and-exoplanets/planet-formation.md) picture, the solar nebula collapsed into a rotating disk, heated during infall, and then cooled. As it cooled, the gas made solids in a sequence set by volatility. Metals and silicates condense at the highest temperatures, so they were available as solid grains over most of the disk. Sulfur compounds and hydrated, carbon-rich silicates followed. Water ice could only appear where the temperature fell low enough, and still colder regions beyond Saturn's orbit allowed methane and ammonia to freeze as well.

Solids matter because planets grow from them. Dust grains stick into aggregates, aggregates become planetesimals, and planetesimals build planetary embryos. Gas joins in only once a solid core is massive enough to capture it. So the line where a major ice appears is the line where the supply of building material jumps. Hydrogen and helium make up most of the nebula, but oxygen is among the most abundant of the heavier elements, and water is the main reservoir of it in cold gas, so ice adds a large mass of solids where it becomes stable.

## The frost point from the Clausius–Clapeyron equation

Ice in contact with vapour is stable when the partial pressure of water exceeds the saturation vapour pressure of ice at the local temperature. The saturation pressure falls steeply as temperature drops, and the Clausius–Clapeyron equation gives its shape. For a phase change with molar enthalpy $\Delta H$, treating the vapour as an ideal gas and neglecting the volume of the solid, the slope of the coexistence curve is

$$
\frac{\dd \ln p_\text{sat}}{\dd T} = \frac{\Delta H}{RT^2},
$$

with $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$. Taking $\Delta H$ constant and integrating from a reference point $(T_0, p_0)$,

$$
\ln\frac{p_\text{sat}}{p_0} = -\frac{\Delta H}{R}\left(\frac1T-\frac1{T_0}\right).
$$

Setting $p_\text{sat}$ equal to the actual water partial pressure $p$ and solving for the temperature gives the frost point,

$$
T_\text{frost} = \left[\frac1{T_0}-\frac{R}{\Delta H}\ln\frac{p}{p_0}\right]^{-1}.
$$

The dimensions work: $R/\Delta H$ has units of $\mathrm{K^{-1}}$, like $1/T_0$. The enthalpy for ice turning directly into vapour is the sum of the enthalpies of melting and vaporisation, $6.09 + 44.02 \approx 50.1\unit{kJ/mol}$ (the vaporisation value is for $298\unit{K}$; it is slightly larger at the freezing point, which raises the frost points below by about a kelvin), and the vapour pressure over ice at $T_0 = 273.15\unit{K}$ is $p_0 = 613\unit{Pa}$.

The key feature is that $p$ enters only through a logarithm. Each factor of ten in pressure changes $1/T_\text{frost}$ by $R\ln 10/\Delta H = 3.8\times10^{-4}\unit{K^{-1}}$, which near $170\unit{K}$ moves the frost point by roughly $10$ to $15\unit{K}$. The condensation temperature of water is therefore a robust number, of order $150$ to $200\unit{K}$, even though the gas pressure in the disk is poorly known.

## Where the line falls

To place the line we need the temperature of the disk against distance. The simplest estimate treats each grain as a small dark sphere in sunlight, which, as on the [planetary equilibrium temperature](planetary-equilibrium-temperature.md) page, reaches

$$
T(r) = 278.7\unit{K}\left(\frac{r}{1\unit{AU}}\right)^{-1/2}
$$

for the present Sun. Setting $T(r) = T_\text{frost}$ gives $r_\text{snow} = (278.7\unit{K}/T_\text{frost})^2\unit{AU}$.

```python
import numpy as np
R, dH = 8.314, 50.1e3          # J/(mol K), J/mol
p0, T0 = 613.3, 273.15         # Pa, K: vapour over ice at 0 degC
for p in [1e-1, 1e-2, 1e-3, 1e-4]:          # water partial pressure, Pa
    T = 1 / (1 / T0 - R / dH * np.log(p / p0))
    r = (278.7 / T) ** 2                       # AU, grain temperature law
    print(f"p = {p:7.4f} Pa   T_frost = {T:5.1f} K   r = {r:4.2f} AU")
```

```output
p =  0.1000 Pa   T_frost = 195.8 K   r = 2.03 AU
p =  0.0100 Pa   T_frost = 182.1 K   r = 2.34 AU
p =  0.0010 Pa   T_frost = 170.3 K   r = 2.68 AU
p =  0.0001 Pa   T_frost = 159.9 K   r = 3.04 AU
```

The partial pressures here are illustrative, chosen to span a plausible range for the nebula. Take the middle case by hand: $\ln(10^{-3}/613.3) = -13.33$, so $1/T_\text{frost} = 1/273.15 + (8.314/50\,100)(13.33) = 3.661\times10^{-3} + 2.212\times10^{-3} = 5.873\times10^{-3}\unit{K^{-1}}$, giving $T_\text{frost} = 170\unit{K}$ and $r_\text{snow} = (278.7/170.3)^2 = 2.68\unit{AU}$. A thousandfold range of pressure moves the line only between about $2$ and $3\unit{AU}$, inside the orbit of Jupiter at $5.2\unit{AU}$ and within or just inside the asteroid belt.

![Temperature of a dark grain falls with distance from the Sun as the inverse square root (solid curve); the horizontal dashed and dotted lines are the frost points of water ice for two vapour pressures a thousand times apart, and the dots where they cross the curve mark snow lines between about 2 and 3 AU, separating a rock-and-metal zone from a zone where ice is also solid.](../../../figures/planetary-science/solar-system-overview/snow-line-temperature.svg)

## A line that moved

The calculation above is a snapshot with today's Sun and transparent surroundings, and the real disk differed in ways that move the answer. The midplane of a young, massive disk is opaque and heated by the release of gravitational energy as gas spirals inward, so it is warmer than a bare grain at the same distance; as accretion slows and the disk thins, it cools. Hydrodynamic models of young disks find that the water snow line first moves outward while the disk is building up and then retreats as it cools, and that it need not even be circular while the disk is gravitationally unstable. The same models show that grain growth, by changing the opacity, can shift the line inward by nearly a factor of two. So the snow line is better thought of as a moving front than as a fixed address.

The front also does more than divide two zones. Icy aggregates are stickier than bare silicate grains, so they grow larger. When drifting aggregates cross inward they lose their ice; the vapour and freed silicate grains diffuse back across, refreeze and feed further growth just outside the line. This pile-up is one reason the region just beyond the snow line is considered favourable for forming the cores of giant planets.

## Checking the picture against the solar system

The composition gradient fits the prediction in broad outline. The terrestrial planets, inside any plausible snow line, are dense and dry by cosmic standards. The asteroid belt straddles the computed range, and its outer members are, on average, more primitive, darker and richer in hydrated minerals than its inner ones. Jupiter, the most massive planet, sits beyond the line, as expected if the extra solids helped it build a core quickly. At Saturn's distance the same grain-temperature law gives about $90\unit{K}$, and beyond it methane and ammonia ices join water, as seen in the outer moons and comets.

The picture also fails in instructive ways. Earth has oceans, and Mercury and the Moon have polar ice. Such water must have been delivered later by bodies from beyond the line, or retained in hydrated minerals, so a perfectly sharp boundary in composition is not expected and is not observed.

## Common misconceptions

The snow line is not where liquid water is possible on a planet's surface; that is the habitable zone, which depends on a planet's atmosphere, and lies much closer to the Sun. Nor is the condensation temperature $273\unit{K}$: at the low pressures of the nebula, vapour goes straight to ice at well below the melting point, as the calculation shows. The present snow line, computed for today's Sun, is not the line during planet formation, which moved with time. Finally, "inside the snow line" does not mean "no water at all": hydrated minerals can carry water inward, and later impacts can bring more.

## Connections

This page builds on [planet formation](../../astrophysics/planetary-systems-and-exoplanets/planet-formation.md) and on the inventory in the [architecture of the solar system](architecture-of-the-solar-system.md). The categories of the bodies it explains are set out in [planets, dwarf planets and small bodies](classification-of-solar-system-bodies.md). How the giant planets may have moved after forming, mixing material across the line, is the subject of [giant planet migration and the Nice model](giant-planet-migration-and-the-nice-model.md).
