---
id: solar-physics/solar-magnetism/sunspots
title: Sunspots
summary: The structure of sunspots, umbra and penumbra, their strong magnetic fields and why they appear dark.
prerequisites: [solar-physics/solar-magnetism/solar-magnetography, plasma-physics/magnetohydrodynamics/frozen-in-flux]
tags: [solar-physics, sunspots, magnetohydrodynamics]
aliases: [macchie solari, macchia solare, ombra e penombra]
references:
  - title: "Astronomy 2e, The Solar Cycle"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked the temperatures of 3800 K and 5800 K, sizes, lifetimes, groups, Galileo's 1612 observations and the role of suppressed convection.
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the pressure of the photosphere (below a tenth of an atmosphere) and the rise speed of granules, 2 to 3 km/s.
  - title: "Flare-productive active regions"
    author: Toriumi and Wang, Living Reviews in Solar Physics 16, 3 (2019)
    url: https://doi.org/10.1007/s41116-019-0019-7
    license: CC-BY-4.0
    note: Checked umbral fields of 2900 to 3300 G, sometimes above 4000 G, the flux needed for a penumbra, pores, and the merging of small elements into spots.
  - title: "Transverse oscillations and an energy source in a strongly magnetized sunspot"
    author: Yuan et al., Nature Astronomy 7, 856 (2023)
    url: https://doi.org/10.1038/s41550-023-01973-3
    license: CC-BY-4.0
    note: Checked that the umbral field is strongly vertical, and that magnetic pressure exceeds gas pressure in the umbra.
  - title: "Solar irradiance measurements"
    author: Kopp, Living Reviews in Solar Physics 22, 1 (2025)
    url: https://doi.org/10.1007/s41116-025-00040-5
    license: CC-BY-4.0
    note: Checked that the measured total irradiance falls while sunspots cross the disc.
  - title: "Sunspot"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sunspot
    license: CC-BY-SA-4.0
    note: Checked the Wilson effect, umbral temperatures of 3000 to 4500 K, the more inclined field and radial filaments of the penumbra, and the suppression of convection.
  - title: "The Role of Sunspots Magnetic Configuration in the Formation of Umbral Fine-Structures"
    author: Hamedivafa (2023), arXiv:2405.08666
    url: https://arxiv.org/abs/2405.08666
    license: CC-BY-4.0
    note: Checked umbral dots as bright fine structure of the umbra linked to heat transfer, and the outward Evershed flow in the penumbra.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sunspot is a place where a thick bundle of magnetic field breaks through the surface of the Sun. The field is some thousands of times stronger than the Earth's, strong enough to hold the hot gas still. Just below the surface of the Sun, heat travels upwards mostly in moving gas. Stop the motion and less heat arrives, so the surface above cools and shines less. A sunspot is therefore not a hole and not a cloud but a region with its heating turned down. It looks black only by contrast: at 3800 K it is hotter than the filament of an incandescent lamp.

## Umbra and penumbra

A developed spot has two parts. The dark core is the **umbra**, with a typical temperature of about $3800\unit{K}$ (values from 3000 to $4500\unit{K}$ are quoted), against $5800\unit{K}$ outside. Around it lies the **penumbra**, less dark and combed into thin, roughly radial filaments. Many spots are larger than the Earth, and a few have exceeded $140\,000\unit{km}$ in diameter. They last from a few hours to a few months and often come in groups. Small dark spots without a penumbra are called *pores*.

The two parts correspond to two directions of the field. Magnetograms and vector maps, made with the [methods of the previous page](solar-magnetography.md), show about $0.3\unit{T}$ in the umbra, sometimes more than $0.4\unit{T}$, and nearly vertical field lines. Outwards the field weakens and leans over, and at the outer edge of the penumbra it is close to horizontal. The reason for the fan is simple. The pressure of the surrounding gas, which squeezes the bundle together, falls quickly with height, so the bundle spreads as it rises, and its outer field lines are bent the most.

Whether a spot has a penumbra depends on its **magnetic flux**, the field strength times the area. Pores have up to about $5\times10^{12}\unit{Wb}$ and spots with more than this develop a penumbra. (Papers write $5\times10^{20}\unit{Mx}$; one weber is $10^8$ maxwell.)

![Schematic cut through a sunspot, not to scale. The field lines are nearly vertical in the umbra and spread out above the penumbra. Outside the spot convection carries heat to the surface; inside, the strong field suppresses most of it. The visible surface, drawn as a thick line, lies deeper in the umbra, as the short arrow shows.](../../../figures/solar-physics/solar-magnetism/sunspot-cross-section.svg)

## Pressure balance and the sunken surface

A magnetic field pushes sideways with the pressure $B^2/2\mu_0$. If the bundle is in balance with its surroundings, then at every height

$$
p_\text{e}=p_\text{i}+\frac{B^2}{2\mu_0},
$$

where $p_\text{e}$ is the gas pressure outside and $p_\text{i}$ the gas pressure inside. This simple form leaves out the tension of the curved field lines, which matters in detail.

Put in numbers. For $B=0.3\unit{T}$ the magnetic pressure is $3.6\times10^4\unit{Pa}$. The gas pressure at the visible surface is less than a tenth of the Earth's atmospheric pressure. We take $10^4\unit{Pa}$. The surroundings are therefore not able to confine such a field at that level. The balance must be struck deeper, where the outside pressure is higher. The gas inside is then thin at the height of the normal surface, we see through it, and the visible surface of the umbra lies lower. This is the **Wilson depression**.

How much lower? In a layer of constant temperature the pressure grows with depth as $e^{z/H}$, with the scale height

$$
H=\frac{k_\text{B}T}{\mu m_\text{u}g}=\frac{1.38\times10^{-23}\times5800}{1.3\times1.66\times10^{-27}\times274}\unit{m}=135\unit{km},
$$

where $\mu=1.3$ is the mean molecular mass of the mostly neutral gas and $g=274\unit{m/s^2}$. If the visible layer of the umbra also has a pressure of about $10^4\unit{Pa}$, the outside pressure at that depth must be $(1+3.6)\times10^4\unit{Pa}$, which is reached at $z=H\ln4.6\approx210\unit{km}$. Real depressions are larger, partly because $H$ grows with the rising temperature below the surface. The effect can be seen without measuring any field. When a round spot nears the edge of the disc, the side of the penumbra towards the disc centre is foreshortened more than the opposite side, as expected for a shallow dish.

## Why the field stops convection

By the [frozen-in theorem](../../plasma-physics/magnetohydrodynamics/frozen-in-flux.md) the gas can move freely along the field lines but cannot cross them without dragging them along. A convection cell needs horizontal motion at the top and bottom, and this bends a vertical field. Who wins depends on the energy densities. Granules rise at 2 to $3\unit{km/s}$. The gas density follows from the ideal gas law, $\rho=\mu m_\text{u}p/k_\text{B}T=2.7\times10^{-4}\unit{kg/m^3}$, so at $2.5\unit{km/s}$ the kinetic energy density is

$$
\tfrac12\rho v^2=8.4\times10^2\unit{J/m^3},
$$

about 40 times less than the magnetic $3.6\times10^4\unit{J/m^3}$. The flow cannot overturn the field. The two would be equal for

$$
B_\text{eq}=v\sqrt{\mu_0\rho}=0.046\unit{T}.
$$

This *equipartition field* has a second meaning. Flows that converge and sweep field lines together can hardly push them beyond $B_\text{eq}$, because the field then resists. Spots exceed it several times. The extra squeezing is done by the pressure of the outside gas, once the gas inside has cooled and partly drained away. The field also arrives from below already gathered in bundles, which merge at the surface into pores and then into spots.

Convection is not shut off entirely. An umbra with no convective heat supply would be darker than observed. Small bright points in the umbra, the *umbral dots*, and the bright filaments of the penumbra mark places where hot gas still rises in narrow channels. In the penumbra there is also a mostly horizontal outflow along the filaments, the *Evershed flow*, discovered through its Doppler shift.

## How dark is dark?

Treat both surfaces as black bodies. The total power per unit area is $\sigma T^4$, so

$$
\frac{F_\text{umbra}}{F_\text{phot}}=\left(\frac{3800}{5800}\right)^4=0.18 .
$$

The umbra still emits $1.2\times10^7\unit{W/m^2}$. The contrast depends on colour, because at a single wavelength the ratio is that of two Planck functions, $\left(e^{hc/\lambda k_\text{B}T_\text{phot}}-1\right)/\left(e^{hc/\lambda k_\text{B}T_\text{umbra}}-1\right)$. At $500\unit{nm}$ it is $0.07$ and at $1600\unit{nm}$ it is $0.38$. In green light an umbra looks almost black, in the infrared merely dim.

![Brightness of an umbra at 3800 kelvin relative to a photosphere at 5800 kelvin, if both radiate as black bodies. The umbra is much darker in blue and green light than in the infrared. The dashed line is the ratio summed over all wavelengths.](../../../figures/solar-physics/solar-magnetism/sunspot-contrast.svg)

## Worked example: one spot

Consider a round spot at the centre of the disc, with an umbra of radius $8000\unit{km}$ and an outer radius of $20\,000\unit{km}$. Let the umbral field be $0.28\unit{T}$ and let the penumbra emit $80\%$ of the normal flux (illustrative values).

**Flux.** The umbra alone carries $\Phi=\pi(8\times10^6)^2\times0.28=5.6\times10^{13}\unit{Wb}$, about eleven times what is needed for a penumbra.

**Missing light.** The umbra occupies $(8/20)^2=16\%$ of the spot. The mean brightness is $0.16\times0.18+0.84\times0.80=0.70$, so $30\%$ is missing. The spot covers $(20\,000/695\,700)^2=8.3\times10^{-4}$ of the disc, and the Sun is dimmed by about $0.30\times8.3\times10^{-4}=2.5\times10^{-4}$. (This takes the disc as uniformly bright. Since its centre is brighter than its average, the real dip is about a quarter larger.) Satellites measure such dips as spots cross the disc.

**Where the heat goes.** The blocked power is $0.30\times\sigma(5800\unit{K})^4\times\pi(2\times10^7\unit{m})^2=2.4\times10^{22}\unit{W}$. It does not reappear at once as a bright ring. The convection zone is so massive that it stores the excess with a tiny rise in temperature and releases it over a time far longer than the life of the spot.

## Checks and misconceptions

- **Weak-field limit.** For $B\to0$ the balance gives $p_\text{i}=p_\text{e}$ and the depression vanishes, as it must.
- **Dimensions.** $B^2/2\mu_0$ is in $\mathrm{T^2\,A^2/N}=\mathrm{N/m^2}$, a pressure.
- **"Spots are cool because the field uses up heat."** The field does no such work. It hinders the supply while radiation goes on.
- **"More spots, dimmer Sun."** True for one spot over days. Over the solar cycle the bright *faculae* outweigh the spots and the Sun is slightly brighter when it is spotted.
- **"A spot is a solid patch."** It is a pattern in moving plasma. Galileo followed spots across the disc in 1612 to show that the Sun rotates, but they also drift with respect to the average rotation.

## Connections

Spots are the most visible part of larger magnetic structures, treated in *active regions, plages and faculae*. Their numbers and polarities follow *the solar cycle*, and the origin of the field is the subject of *the solar dynamo*. Where spots of opposite polarity are pressed together, energy builds up for *solar flares*.
