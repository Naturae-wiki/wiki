---
id: planetary-science/surfaces-and-impacts/remote-sensing-of-planetary-surfaces
title: Spectroscopic remote sensing of planetary surfaces
summary: How reflected sunlight, thermal emission and gamma rays and neutrons measured from orbit reveal minerals, temperatures, ices and elements on planetary surfaces, and what depth each method samples.
prerequisites: [astrophysics/observational-foundations/astronomical-spectroscopy, planetary-science/solar-system-overview/albedo-and-phase-curves]
tags: [planetary-science, spectroscopy, remote-sensing]
aliases: [telerilevamento planetario, spettroscopia di riflettanza]
references:
  - title: "Radiation (The Climate Laboratory)"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/radiation.ipynb
    license: CC-BY-4.0
    note: Checked the Planck spectrum, Wien's displacement law and that solar and planetary emission spectra barely overlap.
  - title: "Asteroids (Astronomy 2e, 13.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59866/index.cnxml
    license: CC-BY-4.0
    note: Checked asteroid reflectivities of 3 to 4 and 15 percent, carbon-rich and silicate spectra, Vesta meteorites matched by spectra, and Psyche confirmed by radar.
  - title: "The Geology of Mars (Astronomy 2e, 10.4)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59843/index.cnxml
    license: CC-BY-4.0
    note: Checked that the gamma-ray spectrometer on Mars Odyssey found abundant subsurface hydrogen, probably as ice.
  - title: "Revealing Exotic Nanophase Iron in Lunar Samples Through Impact-Driven Spatial Fingerprints"
    author: Huang, Hirabayashi
    url: https://arxiv.org/abs/2602.11317
    license: CC-BY-4.0
    note: Checked that nanophase iron from space weathering darkens and reddens reflectance spectra and matters for interpreting remote sensing data.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A spacecraft in orbit cannot pick up a rock, but it can measure, wavelength by wavelength, the energy coming off the ground beneath it. Three kinds of signal carry most of the information. Sunlight reflected from the surface has had some wavelengths absorbed by the minerals it met, so its spectrum carries their fingerprints. Heat radiated by the surface itself tells its temperature and, through how fast it warms and cools, its texture, and its spectral details also depend on mineralogy. Finally, cosmic rays striking the ground knock loose neutrons and excite nuclei, and the gamma rays and neutrons that escape reveal which elements are present, hydrogen above all. Each method answers a different question and looks to a different depth, and maps of the Moon, Mars, Mercury and the asteroids are built by combining them.

## Three windows on a surface

The photons involved span an enormous range of energy, and the energy decides what they interact with. Visible and near-infrared photons carry about $1\unit{eV}$ to a few electronvolts, comparable to the energies of electrons in the outer shells of ions in a crystal; they are absorbed when they promote such electrons, especially in iron-bearing minerals. Mid-infrared photons, around a tenth of an electronvolt, match the vibrations of chemical bonds in silicates, carbonates and ices. Gamma rays carry hundreds of thousands to millions of electronvolts and interact with atomic nuclei. The general principle that a spectrum records the energy levels of the emitter or absorber is the subject of [astronomical spectroscopy](../../astrophysics/observational-foundations/astronomical-spectroscopy.md); here the levels belong to a solid surface.

## Reflected sunlight and mineral absorption bands

The reflectance of a surface is the ratio of the light it sends back to the light falling on it, and its average over the spectrum is the albedo discussed in [albedo and phase curves](../solar-system-overview/albedo-and-phase-curves.md). Albedo alone already sorts materials coarsely: most asteroids reflect only 3 to 4 percent of the light, like coal, while another large group reflects about 15 percent. The spectrum separates them further. The dark bodies show the subdued spectra of silicates mixed with dark carbon compounds; the brighter ones show the clearer absorption features of silicate minerals, and the spectrum of the asteroid Vesta matched a class of meteorites closely enough to identify them as pieces of it.

The absorption features arise because ferrous iron sitting in a crystal site has electron energy levels split by the electric field of the surrounding oxygen ions. The size of the splitting depends on the geometry of the site, so iron in different minerals absorbs at slightly different near-infrared wavelengths. Measuring the centres and depths of these bands therefore distinguishes minerals, while bonds in water, hydroxyl and carbonates add their own vibrational bands at longer wavelengths.

Two complications intervene. Grain size changes the path light takes inside each grain, so the same mineral as a fine powder and as a coarse sand gives bands of different depth. And on airless bodies, [space weathering](space-weathering-and-regolith.md) produces nanophase iron that darkens the whole spectrum, reddens its slope and weakens the bands. A mature soil and a fresh crater wall of the same rock look different, which is why fresh craters are favoured targets.

## Thermal emission and where it takes over

A surface also radiates as a warm body, close to a blackbody at its own temperature. By Wien's displacement law the peak of the emission lies at $\lambda_\text{max} = b/T$ with $b = 2.898\times10^{-3}\unit{m\,K}$. Sunlight, emitted by a source near $5800\unit{K}$, peaks near half a micrometre, and a planetary surface at a few hundred kelvin peaks near ten micrometres. The two spectra barely overlap, so an instrument can measure reflection at short wavelengths and emission at long ones.

The crossover wavelength, where emitted and reflected radiance are equal, sets the boundary between the two regimes. The reflected spectral radiance from a matte surface of albedo $a$ at distance $d$ from a Sun of radius $R_\odot$ is $a\,B_\lambda(T_\odot)\,(R_\odot/d)^2$, where $B_\lambda$ is the Planck function; the emitted radiance is $\varepsilon B_\lambda(T)$ for emissivity $\varepsilon$. Equating the two gives the crossover.

![Spectral radiance from a sunlit airless surface at 1 au, on logarithmic axes: reflected sunlight for an illustrative albedo of 0.1 falls steeply beyond 1 micrometre, while thermal emission at 390 K and 250 K rises to peaks near 7 and 12 micrometres; the curves cross near 3 and 5 micrometres, so a hotter surface takes over at shorter wavelengths.](../../../figures/planetary-science/surfaces-and-impacts/reflected-vs-thermal.svg)

Thermal spectra contain mineral information too, since silicate bond vibrations change the emissivity at mid-infrared wavelengths. Thermal measurements at different times of day add a physical property, the **thermal inertia**: a loose, fine regolith heats and cools quickly, while solid rock and boulders stay warm into the night. Night-time maps therefore pick out exposed rock and young craters.

## Worked example: the crossover on a hot and a cool surface

Take the Sun as a $5772\unit{K}$ blackbody of radius $6.957\times10^{8}\unit{m}$, a surface at $d = 1.496\times10^{11}\unit{m}$ with an illustrative albedo $a = 0.1$ and emissivity $0.95$, and surface temperatures of $390\unit{K}$ (roughly the lunar noon, which exceeds the boiling point of water) and $250\unit{K}$.

```python
import numpy as np
h, c, k = 6.626e-34, 2.998e8, 1.381e-23
B = lambda l, T: 2 * h * c**2 / l**5 / np.expm1(h * c / (l * k * T))
l = np.logspace(-6, -4, 2000)
refl = 0.1 * B(l, 5772) * (6.957e8 / 1.496e11) ** 2
for T in (390, 250):
    cross = l[np.argmax(0.95 * B(l, T) > refl)]
    print(f"T = {T} K: peak {2.898e-3 / T * 1e6:.1f} um, crossover {cross * 1e6:.1f} um")
```

```output
T = 390 K: peak 7.4 um, crossover 2.8 um
T = 250 K: peak 11.6 um, crossover 4.5 um
```

A spectrometer working near $3\unit{\mu m}$, where water and hydroxyl bands are sought, therefore sees a mixture of reflected and emitted light on a hot surface and must remove the thermal part before any band depth is interpreted. As a check, the cooler surface pushes the crossover to longer wavelengths, as it must, because its emission falls steeply as $T$ drops. In the limit of a cold surface, at $100\unit{K}$ under the same illumination, the same calculation puts the crossover beyond $10\unit{\mu m}$.

## Gamma rays and neutrons: elements and hydrogen

Galactic cosmic rays, mostly protons moving close to the speed of light, penetrate the top of an airless surface or one with a thin atmosphere and break up nuclei, releasing fast neutrons. Some neutrons excite nuclei that then emit gamma rays at energies characteristic of each element, and naturally radioactive elements add their own lines. A gamma-ray spectrometer counts these lines and maps elemental abundances, independent of mineralogy.

Neutrons that leak out carry a separate signal: how much hydrogen lies near the surface. A neutron slows by elastic collisions with nuclei. In a head-on collision with a nucleus of mass number $A$, conservation of momentum and kinetic energy gives the ratio of final to initial neutron energy

$$
\frac{E'}{E} = \left(\frac{A-1}{A+1}\right)^2 .
$$

For hydrogen, $A = 1$, the ratio is zero: a neutron can lose all its energy in one collision, like a billiard ball striking an identical one. For oxygen, $A = 16$, it is $0.78$, so at most 22 percent is lost; for silicon, $A = 28$, at most 13 percent. Averaged over collision angles, slowing an illustrative $1\unit{MeV}$ neutron to thermal energy ($kT \approx 0.025\unit{eV}$ at $290\unit{K}$) takes about 18 collisions with hydrogen but about 146 with oxygen. A soil containing hydrogen therefore converts intermediate-energy neutrons to slow ones very efficiently, and fewer of them escape. A dip in the intermediate-energy neutron flux measured from orbit marks hydrogen, most often in water ice. Using measurements of this kind, the gamma-ray spectrometer on Mars Odyssey found large amounts of hydrogen just below the surface of Mars, probably as frozen water.

## Misconceptions and limits

Each method sees only a skin. Reflected light samples the outer grains, thermal emission a somewhat deeper layer, and neutrons and gamma rays the upper part of the regolith; none sees bedrock under a soil cover. A colour or a dark spectrum is not a composition: grain size, space weathering and viewing geometry all change spectra without any change in minerals. And spatial resolution differs greatly: neutron and gamma-ray maps are coarse because the particles cannot be focused, while reflectance images can be sharp. Metals are especially hard to identify spectrally; the metallic nature of the asteroid Psyche was confirmed by radar, not by its spectrum.

## Connections

This page applies [astronomical spectroscopy](../../astrophysics/observational-foundations/astronomical-spectroscopy.md) and builds on [albedo and phase curves](../solar-system-overview/albedo-and-phase-curves.md). Its interpretation depends on [space weathering and regolith](space-weathering-and-regolith.md), and its instruments complement those on landers in [in-situ planetary instruments](../exploration-methods/in-situ-planetary-instruments.md) and the radar methods of [planetary radar](../exploration-methods/planetary-radar.md). Later pages on *lunar geology*, *Mars* and *asteroid spectral types* use the maps these methods produce.
