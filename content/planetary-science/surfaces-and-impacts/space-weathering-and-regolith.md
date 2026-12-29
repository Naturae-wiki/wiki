---
id: planetary-science/surfaces-and-impacts/space-weathering-and-regolith
title: Space weathering and regolith
summary: How micrometeoroid impacts, the solar wind and cosmic rays grind the surfaces of airless bodies into a layer of loose soil and slowly darken and redden it by making tiny grains of metallic iron.
prerequisites: [planetary-science/surfaces-and-impacts/impact-cratering-mechanics]
tags: [planetary-science, regolith, space-weathering, airless-bodies]
aliases: [regolite, alterazione spaziale]
references:
  - title: "The Lunar Surface (Astronomy 2e, 9.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59832/index.cnxml
    license: CC-BY-4.0
    note: Checked that lunar soil is porous, fine and made by impacts, boots sinking a few centimetres, and the day and night temperatures.
  - title: "Revealing Exotic Nanophase Iron in Lunar Samples Through Impact-Driven Spatial Fingerprints"
    author: Huang, Hirabayashi
    url: https://arxiv.org/abs/2602.11317
    license: CC-BY-4.0
    note: Checked that solar wind and micrometeoroids make nanophase iron under a few tens of nm that darkens and reddens spectra, and a 12 km/s typical impact speed.
  - title: "Micrometeoroid Impacts: Dual Pathways for Iron Reduction and Oxidation on Lunar and Asteroidal Surfaces"
    author: Huang, Hirabayashi, Orlando
    url: https://arxiv.org/abs/2510.27092
    license: CC-BY-4.0
    note: Checked that nanophase metallic iron is a key indicator of lunar space weathering, from solar wind and micrometeoroid impacts.
  - title: "Cosmic Rays (Astronomy 2e, 20.4)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59912/index.cnxml
    license: CC-BY-4.0
    note: Checked that cosmic rays are mostly protons moving near the speed of light.
  - title: "Space Weather"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59884/index.cnxml
    license: CC-BY-4.0
    note: Took the average solar wind speed of 400 km/s used in the worked example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A body with no air and no magnetic field shield is exposed to everything space throws at it. Large impacts are rare, but tiny dust grains strike constantly at many kilometres per second, a steady stream of charged particles from the Sun hits every sunlit square metre, and fast cosmic-ray nuclei pass through the top of the ground. Over millions of years these agents do two things. They break solid rock into a loose blanket of fragments, the **regolith**, and they change the outer skin of each fragment so that the surface grows darker and its colours shift towards the red. The second change, called **space weathering**, matters well beyond geology, because nearly everything we know about the composition of distant asteroids and moons comes from the light reflected by these altered grains.

## What regolith is

Regolith is the layer of unconsolidated debris that covers bedrock on the Moon, Mercury, asteroids and many icy satellites. On the Moon it is a fine, porous soil of shattered rock, mostly dust and sand-sized particles, with larger fragments and boulders mixed in. Apollo astronauts found it loosely packed enough that their boots sank several centimetres. It is not soil in the terrestrial sense, since it contains no organic matter and was not made by water or wind; every grain is a product of impacts.

Each impact, from a basin-forming collision down to a grain of dust, fractures the target, throws material out and buries what was there before. Large impacts deliver fresh, coarse blocks from depth. The far more numerous small impacts grind those blocks down and churn the top layer over and over, a process called **impact gardening**. The result is a layer that becomes finer upwards and thicker with time, because its thickness grows with the number of craters a surface has accumulated. That is why older surfaces carry deeper regolith, and why the same counting that dates surfaces in [crater counting](crater-counting-and-surface-ages.md) also predicts how much soil lies on them.

The porous structure has thermal consequences. A loose powder conducts heat poorly, so the top of the lunar soil heats above the boiling point of water near local noon and cools to about $100\unit{K}$ at night, swings larger and faster than solid rock would show.

![Schematic of a regolith column, fine soil over coarse ejecta over fractured bedrock, next to a single soil grain; solar wind ions of about 1 keV damage a thin outer rim, micrometeoroids striking at around 10 km/s melt and vaporise material that forms glass containing nanophase iron, and cosmic rays pass far deeper into the soil.](../../../figures/planetary-science/surfaces-and-impacts/space-weathering-processes.svg)

## The agents and their energies

Three agents act together, and the difference between them is largely one of energy per particle and depth reached.

**Micrometeoroids** are dust grains, mostly far smaller than a millimetre, striking at typical speeds of order $10\unit{km/s}$. The specific kinetic energy of a body moving at $v$ is $\tfrac12 v^2$ per unit mass. Each impact is a miniature version of the hypervelocity events described in [impact cratering mechanics](impact-cratering-mechanics.md): a shock melts and partly vaporises target material around the point of impact. The melt quenches into glass that welds neighbouring fragments into small clumps called agglutinates, and the vapour recondenses as thin coatings on nearby grains.

**Solar wind ions**, mainly protons, leave the Sun together with electrons at an average speed of about $400\unit{km/s}$. They penetrate only the outermost layer of exposed grains, where they knock atoms out of place, and sputter some away. The damaged outer rim of a lunar grain loses its crystalline order.

**Galactic cosmic rays**, mostly protons moving close to the speed of light, carry vastly more energy per particle and pass deep into the soil. They do little to the optical properties but leave tracks and produce rare isotopes in the grains, which record how long each grain has lain near the surface.

## Why weathered surfaces are darker and redder

Both micrometeoroid vapour and solar wind irradiation create a reducing environment in which iron in silicate minerals is reduced to metal. The metal collects as **nanophase iron**, particles typically smaller than a few tens of nanometres, scattered in glassy rims and agglutinates. Laboratory studies and returned samples agree that these particles are the main cause of the optical changes.

The mechanism is absorption. A metal particle much smaller than the wavelength of visible light absorbs light efficiently, and its absorption is stronger at shorter wavelengths. Sprinkled through the transparent outer skin of a grain, the particles therefore reduce the overall reflectance (darkening), reduce blue reflectance more than red (reddening the spectrum's slope), and weaken the absorption bands of minerals such as pyroxene and olivine, because less light passes through the crystal and back out. A mature soil and the fresh rock beneath it can look like different materials, even when their bulk chemistry is identical. The bright rays around young craters such as Tycho are freshly exposed, little-weathered material; they fade as they mature.

## Worked example: energies per particle

Compare the energy a solar wind proton brings with that of a micrometeoroid, per unit mass. A proton of mass $m_p = 1.673\times10^{-27}\unit{kg}$ at $v = 4.0\times10^5\unit{m/s}$ has

$$
E = \tfrac12 m_p v^2 = \tfrac12(1.673\times10^{-27})(4.0\times10^5)^2 = 1.34\times10^{-16}\unit{J} \approx 0.84\unit{keV}.
$$

That is a few hundred times the energy of a chemical bond of a few electronvolts, enough to displace many atoms along its short path. A micrometeoroid at $12\unit{km/s}$ carries $\tfrac12 v^2 = 7.2\times10^7\unit{J/kg}$. A tonne of TNT is defined as $4.184\times10^9\unit{J}$, so TNT releases $4.184\times10^6\unit{J/kg}$, and the dust grain carries about seventeen times the energy of its own mass of high explosive.

```python
mp, eV = 1.673e-27, 1.602e-19
E_p = 0.5 * mp * (4.0e5) ** 2
e_mm = 0.5 * (12e3) ** 2          # J/kg
print(f"proton {E_p:.2e} J = {E_p/eV:.0f} eV; micrometeoroid {e_mm:.1e} J/kg = {e_mm/4.184e6:.0f} x TNT")
```

```output
proton 1.34e-16 J = 835 eV; micrometeoroid 7.2e+07 J/kg = 17 x TNT
```

The check on scale is instructive. Per particle the micrometeoroid wins by an enormous margin, since even a $1\unit{\mu m}$ grain contains some $10^{10}$ atoms. Per atom, the proton is far more energetic: the micrometeoroid's $7.2\times10^7\unit{J/kg}$ corresponds to roughly $0.75\unit{eV}$ for each nucleon-mass, about a thousand times less than the proton. That is why the two agents act differently: the impact delivers enough total energy to melt and vaporise, while the ion delivers concentrated damage to a thin layer.

## Misconceptions and limits

Space weathering is not erosion by wind or water, and it does not need an atmosphere; it is what happens because there is none. It also does not act equally everywhere. A planetary magnetic field, as on Mercury in part, deflects some of the solar wind, and the solar wind flux falls with distance from the Sun, so the balance between ion and impact weathering differs from body to body. On icy surfaces the products differ again, since there is little iron to reduce. Finally, a dark, red spectrum does not by itself mean a different composition: weathering can make the same rock look darker and redder, which must be allowed for before any mineral is identified.

## Connections

This page builds on [impact cratering mechanics](impact-cratering-mechanics.md) for the physics of each impact, and its examples come from [the Moon](../terrestrial-planets-and-the-moon/the-moon.md). Regolith thickness connects to [crater counting and surface ages](crater-counting-and-surface-ages.md). The optical changes are essential background for *spectroscopic remote sensing of planetary surfaces* and for the brightness behaviour in [albedo and phase curves](../solar-system-overview/albedo-and-phase-curves.md). Later pages on *asteroid spectral types* and *lunar geology* rely on it.
