---
id: solar-physics/solar-interior/the-sun-as-a-star
title: The Sun as a star
summary: The Sun's mass, radius, luminosity, age and composition, how each number is measured, and where the Sun sits among the main-sequence stars it resembles.
prerequisites: [astrophysics/stars/stellar-structure]
tags: [solar-physics, stars, main-sequence, stellar-parameters]
aliases: [il Sole come stella, parametri solari]
references:
  - title: "The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the table of solar characteristics (distance, mass, diameter, density, gravity, solar constant, luminosity, G2V, 5800 K) and the abundances by mass and number.
  - title: "Mass, Energy, and the Theory of Relativity"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59886/index.cnxml
    license: CC-BY-4.0
    note: Checked that helium is 0.71 percent less massive than the four hydrogen nuclei that form it.
  - title: "Evolution from the Main Sequence to Red Giants"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59925/index.cnxml
    license: CC-BY-4.0
    note: Took the table of main-sequence lifetimes against mass and spectral type used in the figure.
  - title: "Sources of Sunshine: Thermal and Gravitational Energy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59895/index.cnxml
    license: CC-BY-4.0
    note: Checked the contraction timescale of roughly 100 million years and the central temperature of 15 million K.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Sun is the one star we can study up close, and almost every number in stellar astrophysics is quoted in its units: a star has so many solar masses, so many solar luminosities. It is worth knowing exactly how those units are obtained and how well. The picture to keep in mind is a ball of hot, ionised hydrogen and helium about 109 Earth diameters across, held up by its own pressure as described in [stellar structure](../../astrophysics/stars/stellar-structure.md), and shining steadily because nuclear fusion in its core replaces the energy that leaks from its surface. Nothing about it is exotic. That is the point: it is an ordinary main-sequence star that happens to be 150 million kilometres away rather than many light years.

## The basic numbers

The quantities that define the Sun as a star are few. The mean Earth–Sun distance, the astronomical unit, is $1\,\mathrm{AU} = 1.496\times10^{11}\unit{m}$. The mass is $M_\odot \approx 1.99\times10^{30}\unit{kg}$, about 333,000 Earth masses. The radius of the photosphere, the layer from which visible light escapes, is $R_\odot \approx 6.96\times10^{8}\unit{m}$. The luminosity, the total power radiated at all wavelengths, is $L_\odot \approx 3.8\times10^{26}\unit{W}$. The effective temperature, defined as the temperature of a black body of the same radius and luminosity, is close to $5800\unit{K}$, and the spectral class is G2V: a G star of luminosity class V, that is, on the main sequence. From mass and radius follow a mean density of $1.41\times10^{3}\unit{kg/m^3}$, only a little more than water, and a surface gravity of $274\unit{m/s^2}$, about 28 times that at the Earth's surface.

The age is about 4.5 billion years. The surface composition by mass is about 73 percent hydrogen, 25 percent helium and 2 percent everything else; astronomers write these mass fractions as $X$, $Y$ and $Z$, so roughly $X = 0.73$, $Y = 0.25$, $Z = 0.02$. By number of atoms hydrogen is even more dominant, 92 percent, because each helium atom weighs four times as much. Oxygen, carbon, iron and neon lead the remaining 2 percent by mass.

## How each number is measured

None of these values is measured with a ruler. Each rests on a chain of reasoning, and the order matters.

The **distance** comes first. Kepler's third law fixes the relative sizes of planetary orbits, so one absolute distance in the Solar System scales them all. Radar echoes from Venus and other planets supply it: the round-trip time of a pulse times the speed of light gives a distance in metres, and the astronomical unit follows.

The **mass** comes from the Earth's orbit. For a light body in a nearly circular orbit of radius $a$ and period $P$ around a mass $M$, gravity provides the centripetal force:

$$
\frac{G M m}{a^2} = m\,\frac{4\pi^2 a}{P^2}
\quad\Longrightarrow\quad
M = \frac{4\pi^2 a^3}{G P^2},
$$

which is [Kepler's third law](../../mechanics/gravitation-and-central-forces/keplers-laws.md) solved for the mass. The Earth's own mass drops out. A subtle point: planetary orbits give the product $GM_\odot$ extremely precisely, but $G$ itself is measured only in laboratory experiments and is known to far fewer digits, so the solar mass in kilograms is less certain than $GM_\odot$.

The **radius** is the measured angular diameter, about 32 arcminutes, times the distance. The **luminosity** comes from the solar constant $S$, the power per square metre crossing a surface facing the Sun at 1 AU above the atmosphere, about $1370\unit{W/m^2}$. If the Sun radiates equally in all directions, all of its output crosses a sphere of radius 1 AU, so $L_\odot = 4\pi a^2 S$. The **effective temperature** then follows from the Stefan–Boltzmann law for a sphere, $L = 4\pi R^2\sigma T_\text{eff}^4$, with $\sigma = 5.67\times10^{-8}\unit{W\,m^{-2}\,K^{-4}}$.

The **composition** of the photosphere is read from the strengths of absorption lines in the solar spectrum, interpreted with a model of the [stellar atmosphere](../../astrophysics/stars/stellar-atmospheres.md). Cecilia Payne (later Payne-Gaposchkin) showed in her 1925 thesis that the Sun and stars are made mostly of hydrogen and helium, a result first received with disbelief. Helium produces no strong lines in the photospheric spectrum, so its abundance relies on other arguments, including the interior models discussed below.

The **age** cannot be measured on the Sun directly. It is inferred from radioactive dating of meteorites and lunar rocks, about 4.5 billion years, on the well-supported assumption that the Sun and the planets formed together. Stellar evolution models give a consistent age, and oscillations of the solar surface, the subject of a later page on *helioseismology*, test those models from the inside.

## Worked example: from orbit and sunlight to the solar parameters

The following short computation redoes the chain with $a = 1.496\times10^{11}\unit{m}$, a year of $365.25$ days, $G = 6.674\times10^{-11}\unit{N\,m^2\,kg^{-2}}$, $S = 1370\unit{W/m^2}$ and $R_\odot = 6.96\times10^8\unit{m}$.

```python
import math
G, a, P = 6.674e-11, 1.496e11, 365.25 * 86400
S, R, sigma = 1370.0, 6.96e8, 5.670e-8
M = 4 * math.pi**2 * a**3 / (G * P**2)
L = 4 * math.pi * a**2 * S
T = (L / (4 * math.pi * R**2 * sigma)) ** 0.25
rho = M / (4 / 3 * math.pi * R**3)
g = G * M / R**2
print(f"M = {M:.3g} kg, L = {L:.3g} W, T_eff = {T:.0f} K")
print(f"mean density = {rho:.0f} kg/m^3, surface gravity = {g:.0f} m/s^2")
```

```output
M = 1.99e+30 kg, L = 3.85e+26 W, T_eff = 5780 K
mean density = 1408 kg/m^3, surface gravity = 274 m/s^2
```

Each line can be checked by hand. For the mass, $a^3 = 3.35\times10^{33}\unit{m^3}$ and $P^2 = 9.96\times10^{14}\unit{s^2}$, so $M = 39.5\times3.35\times10^{33}/(6.674\times10^{-11}\times9.96\times10^{14}) = 1.99\times10^{30}\unit{kg}$. For the luminosity, $4\pi a^2 = 2.81\times10^{23}\unit{m^2}$, times $1370$ gives $3.85\times10^{26}\unit{W}$. The effective temperature of 5780 K agrees with the rounded 5800 K quoted above.

## How long the Sun can shine

The luminosity sets an energy budget. Fusing four hydrogen nuclei into one helium nucleus converts 0.71 percent of their mass into energy. Suppose, as an assumption to be tested, that about a tenth of the Sun's mass, roughly the hot central region, is turned from hydrogen into helium during its main-sequence life. The energy released is $0.1\times0.0071\times M_\odot c^2 = 0.1\times0.0071\times1.99\times10^{30}\times(3.0\times10^8)^2 \approx 1.3\times10^{44}\unit{J}$. Divided by $L_\odot = 3.85\times10^{26}\unit{W}$, that is $3.3\times10^{17}\unit{s}$, or about 10 billion years. Gravitational contraction alone, by comparison, could power the present luminosity for only about 100 million years, which is why the 4.5-billion-year age of the Earth requires a nuclear source.

The estimate of 10 billion years matches the 9 billion years tabulated for a G0 star of 1.1 solar masses in the figure below. The Sun is therefore a little less than halfway through its main-sequence life.

![Main-sequence lifetime against mass for spectral types O5 to M0, on logarithmic axes. The tabulated points follow a dashed line proportional to the inverse cube of the mass, normalised to 10 billion years at one solar mass, except the B0 and O5 stars, which lie above it; the Sun today, at 4.5 billion years, sits below its own end point on that line.](../../../figures/solar-physics/solar-interior/sun-among-main-sequence-stars.svg)

## The Sun among main-sequence stars

On the main sequence, luminosity rises steeply with mass, roughly as $L\propto M^4$ near one solar mass. The fuel available scales as $M$, so the lifetime scales as $t\propto M/L\propto M^{-3}$. A star of 2 solar masses lives about an eighth as long as the Sun; a star of half a solar mass about eight times as long. The dashed line in the figure is this scaling, and the tabulated lifetimes follow it across five decades in time, with the most massive stars lying above it: their luminosity rises less steeply than $M^4$, so they live longer than the simple scaling predicts, though still only millions of years.

In the [Hertzsprung–Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md) the Sun sits in the middle of the main sequence, between the hot, rare O and B stars and the cool M dwarfs. This middle position is the sense in which it is a typical star.

## Limiting cases and checks

Two checks keep the numbers honest. First, dimensions: $4\pi^2a^3/(GP^2)$ has units $\mathrm{m^3}/(\mathrm{N\,m^2\,kg^{-2}}\,\mathrm{s^2}) = \mathrm{m^3\,kg^2}/(\mathrm{kg\,m^3}) = \mathrm{kg}$, as it should. Second, the effective temperature should be far below the central temperature, about 15 million K, because the photosphere is the cool outer boundary of a star whose energy is made in the core; 5800 K against $1.5\times10^{7}\unit{K}$ is consistent with that picture. If the solar constant were measured only in visible light, the luminosity would come out too low, since a substantial part of the output is infrared; the instruments used are sensitive to all wavelengths for exactly this reason.

## Common misconceptions

"The Sun is an average star" is true only in a limited sense. It is typical in structure and composition and lies mid-way along the main sequence, but it is not the most common kind of star: red dwarfs such as Proxima Centauri, our nearest stellar neighbour, are more common, so most stars are less massive and much fainter than the Sun.

The Sun is not "burning" in the chemical sense; combustion could supply its luminosity for only a tiny fraction of its age. Nor is it solid or liquid anywhere: it is gas and plasma throughout, and the "surface" is just the depth below which the gas becomes opaque. Finally, the surface composition is not the composition of the core, where fusion has already turned a large share of the hydrogen into helium.

## Where this leads

This page assumes the equations of [stellar structure](../../astrophysics/stars/stellar-structure.md) and fixes the numbers that a solar model must reproduce. Later pages build that model. *The solar core and hydrogen burning* explains the reactions that supply the luminosity, *the standard solar model* calibrates the structure equations to the mass, radius, luminosity and age found here, *solar neutrinos* test the core directly, and *helioseismology* probes the interior with the Sun's oscillations. The fate of the Sun after its main-sequence life is part of [stellar evolution](../../astrophysics/stars/stellar-evolution.md).
