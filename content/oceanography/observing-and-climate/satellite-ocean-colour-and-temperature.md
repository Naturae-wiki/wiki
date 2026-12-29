---
id: oceanography/observing-and-climate/satellite-ocean-colour-and-temperature
title: "Satellite sea-surface temperature and ocean colour"
summary: "Infrared and microwave sea-surface temperature, chlorophyll from ocean colour, and satellite salinity."
prerequisites: [oceanography/seawater/light-in-the-ocean, oceanography/ocean-chemistry-and-life/marine-primary-productivity]
tags: [remote-sensing, sea-surface-temperature, ocean-colour, chlorophyll, salinity]
aliases: [temperatura superficiale del mare da satellite, colore dell'oceano, telerilevamento oceanico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Sea surface temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_surface_temperature"
    license: "CC-BY-SA-4.0"
    note: "Skin and bulk temperature, layer seen in the infrared and microwave, two-wavelength method, clouds, records since 1967 and 1982, ship-intake bias of 0.6 C."
  - title: "Ocean color"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_color"
    license: "CC-BY-SA-4.0"
    note: "Absorption by chlorophyll and dissolved matter, water signal below 10 % of the total, first sensor in 1978, SeaWiFS in 1997, optically complex coastal water."
  - title: "Aquarius (SAC-D instrument)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aquarius_(SAC-D_instrument)"
    license: "CC-BY-SA-4.0"
    note: "1.4 GHz radiometers, 2.5 m reflector, orbit at 657 km, resolution 150 km, goal of 0.2, salinity range 32 to 37, June 2011 to June 2015, SMOS launched in November 2009."
---

A satellite cannot dip a thermometer into the sea or fill a bottle. All it receives is radiation. Fortunately the ocean sends three useful messages upwards. It glows in the infrared and in microwaves because it is warm. It returns a little sunlight whose colour depends on what lives in the water. And the strength of its microwave glow depends slightly on how salty it is.

Each message must be read through an atmosphere that absorbs, scatters and glows by itself. Most of this page is about how to separate the sea from the air. In exchange for that effort, one instrument covers whole ocean basins in days, something no fleet of ships could do.

## Temperature from the infrared

By [Planck's law](../../thermodynamics/temperature-and-heat/thermal-radiation.md), a black body at temperature $T$ emits at wavelength $\lambda$ the spectral radiance

$$
B(\lambda,T) = \frac{2hc^2}{\lambda^5}\,\frac{1}{e^{x}-1},\qquad x = \frac{hc}{\lambda k_BT}.
$$

At $288\unit{K}$ the maximum is near $10\unit{\mu m}$. This happens to fall in the *atmospheric window* between about $8$ and $14\unit{\mu m}$, where gases absorb weakly, and water is almost a black body there. Differentiating $\ln B$ with respect to $T$ gives the sensitivity:

$$
\frac1B\frac{\partial B}{\partial T} = \frac{x}{T\,(1-e^{-x})} .
$$

At $\lambda=11\unit{\mu m}$ and $T=288\unit{K}$, $x=4.54$ and the result is $1.6\%$ per kelvin. To measure a tenth of a kelvin, the radiance must be known to $0.16\%$. The temperature obtained by inverting Planck's law is the **brightness temperature**.

**Removing the atmosphere.** Even in the window, water vapour absorbs part of the signal and replaces it with its own, colder emission. Model the air as one layer at temperature $T_a$ that absorbs a small fraction $q_i$ in channel $i$. For small temperature differences the radiances can be replaced by temperatures, and the satellite reads

$$
T_i = (1-q_i)T_s+q_iT_a = T_s-q_i(T_s-T_a),
$$

with $T_s$ the temperature of the sea. One channel cannot separate $T_s$ from $q_i$. Take two, near $11$ and $12\unit{\mu m}$, where water vapour absorbs differently. Then $T_1-T_2 = (q_2-q_1)(T_s-T_a)$, and eliminating $T_s-T_a$ gives the **split-window** formula

$$
T_s = T_1+\gamma\,(T_1-T_2),\qquad \gamma=\frac{q_1}{q_2-q_1}.
$$

The ratio $\gamma$ depends little on the amount of vapour, because $q_1$ and $q_2$ grow together. In practice the coefficients are fitted to measurements by drifting buoys.

**Worked example.** Let $T_s=293.0\unit{K}$, $T_a=280.0\unit{K}$, $q_1=0.20$, $q_2=0.32$ (illustrative values). The channels read $T_1=290.40\unit{K}$ and $T_2=288.84\unit{K}$: the first is wrong by $2.6\unit{K}$. With $\gamma=0.20/0.12=1.67$, $T_s=290.40+1.67\times1.56=293.0\unit{K}$. **Check:** if both $q$ are doubled, $\gamma$ is unchanged and the formula still returns $293.0\unit{K}$. The price is noise. Independent errors of $0.1\unit{K}$ in the two channels become $0.1\sqrt{(1+\gamma)^2+\gamma^2} = 0.31\unit{K}$.

**What is measured.** Infrared radiation leaves from a *skin* about $0.01\unit{mm}$ thick. Evaporation cools this skin, while on a calm sunny day a warm layer forms beneath it. A buoy a metre down measures something else. Comparing the two requires a correction, and this matters for climate records.

## Temperature from microwaves

Clouds are opaque in the infrared. Cloud droplets are about a hundredth of a millimetre across, far smaller than a wavelength of centimetres, so microwaves pass through non-raining cloud with little loss.

At long wavelengths $x\ll1$ and $B\approx2ck_BT/\lambda^4$, proportional to $T$. Leaving aside the emission of the air and the sky radiation reflected by the sea, which must also be corrected for, the brightness temperature is then

$$
T_B = eT_s ,
$$

with $e$ the **emissivity**. For the sea at these frequencies $e$ is roughly 0.3 to 0.6, depending on frequency, angle and polarisation, and it varies with wind, which roughens the surface and makes foam. If $T_s=288\unit{K}$, an error of $0.001$ in $e$ shifts $T_B$ by $0.3\unit{K}$. Several frequencies and polarisations are therefore measured, to find wind, vapour and temperature together.

The second price is sharpness. An antenna of diameter $D$ at height $H$ cannot resolve less than about $\lambda H/D$, by [diffraction](../../optics/wave-optics/fraunhofer-diffraction.md). For $\lambda=4.3\unit{cm}$ ($6.9\unit{GHz}$), $D=2\unit{m}$ and $H=700\unit{km}$ this is $15\unit{km}$. An infrared telescope of $10\unit{cm}$ would have a limit of $80\unit{m}$. Combined products use the infrared for detail and microwaves to fill the cloudy regions.

## Chlorophyll from the colour of the sea

The page on [light in the ocean](../seawater/light-in-the-ocean.md) shows that the light returned by the water is proportional to $b_\text{b}/(a+b_\text{b})$, with $a$ the absorption and $b_\text{b}$ the backscattering coefficient. Phytoplankton contain chlorophyll, which absorbs blue strongly and green weakly. More plankton means less blue, and the *ratio* of blue to green reflectance falls. A ratio is a good choice, since factors common to both colours, such as the height of the Sun, cancel.

**A minimal model.** Let $C$ be the chlorophyll concentration in $\mathrm{mg/m^3}$, neglect $b_\text{b}$ beside $a$, and give each colour an absorption $a = a_0+a^*C$. Then

$$
\rho = \frac{R_\text{blue}}{R_\text{green}} = \beta\,\frac{a_{0g}+a^*_gC}{a_{0b}+a^*_bC},
\qquad
C = \frac{\beta a_{0g}-\rho a_{0b}}{\rho a^*_b-\beta a^*_g},
$$

where $\beta$ is the ratio of backscattering in blue and green. Take as illustrative values $\beta=1.5$, $a_{0b}=0.01$, $a_{0g}=0.06\unit{m^{-1}}$, $a^*_b=0.05$ and $a^*_g=0.01\unit{m^2/mg}$. The ratio is $6.1$ for $C=0.1$, $1.75$ for $C=1$ and $0.47$ for $C=10\unit{mg/m^3}$. **Check:** $\rho=1.75$ in the second formula gives $C=(0.090-0.0175)/(0.0875-0.015)=1.0$. The curve is smooth on a logarithmic scale over a hundredfold range. Operational algorithms use an empirical curve of this type, fitted to ship samples.

![(a) Ratio of blue to green reflectance against chlorophyll concentration in the minimal model of the text, with its three computed points; the coefficients are illustrative. (b) Split-window example: both channels read too low as the absorption by the air grows, while the combination of the two recovers the true 293 K](../../../figures/oceanography/observing-and-climate/band-ratio-and-split-window.svg)

**Atmospheric correction.** Of the light that reaches the sensor over the ocean, less than $10\%$ comes from the water. The rest is sunlight scattered by air molecules and [aerosols](../../climate-science/climate-system-and-forcing/aerosols-and-climate.md). If the share is $10\%$, a calibration error of $0.5\%$ of the total is an error of $5\%$ of the water signal. A standard remedy uses the near infrared, where water absorbs so strongly that the open sea is almost black: what is seen there is haze, and its contribution is extrapolated to the visible.

**From colour to production.** Chlorophyll is a measure of the plant material present, not of its growth. To estimate [marine primary productivity](../ocean-chemistry-and-life/marine-primary-productivity.md) one must add light, temperature and an assumption on how efficiently the cells use light. The result is a model product, and more uncertain than the chlorophyll itself. The amount of chlorophyll per cell also changes with light and nutrients.

The first ocean-colour sensor flew in 1978. Regular coverage began with SeaWiFS in 1997 and continues with others.

## Salinity from space

Dissolved ions make sea water a conductor, and conductivity changes its emissivity. The effect enters through the imaginary part of the relative permittivity, $\sigma/(2\pi\nu\varepsilon_0)$, where $\sigma$ is the conductivity and $\nu$ the frequency. For $\sigma=4.3\unit{S/m}$ it is $55$ at $1.4\unit{GHz}$, comparable with the real part of roughly $75$, but only $8$ at $10\unit{GHz}$. Salinity is therefore visible at low frequency and nearly invisible at high frequency.

Low frequency means a long wave, here $21\unit{cm}$, and poor sharpness. The Aquarius instrument, active from June 2011 to June 2015, had a reflector of $2.5\unit{m}$ at $657\unit{km}$: $\lambda H/D = 56\unit{km}$. Its actual resolution was $150\unit{km}$, coarser as expected, since it looked sideways and a real beam is wider than this minimal estimate. The aim was to detect changes of $0.2$ in a quantity that ranges from about $32$ to $37$ over the open ocean. The European satellite SMOS, launched in 2009, produced the first maps.

## Validation and common mistakes

Satellites need the sea-going instruments. Buoys, ships and [Argo floats](argo-and-autonomous-platforms.md) provide calibration, and the satellite fills the space between them. The older instruments have biases too: thermometers in the cooling-water intakes of ships read about $0.6\unit{^\circ C}$ too warm.

- **Taking the skin for the ocean.** None of these methods sees below the lit layer, and infrared sees a hundredth of a millimetre.
- **Reading a green coast as a bloom.** Silt and dissolved organic matter also change the colour. The band ratio is reliable mainly in the open sea.
- **Forgetting the gaps.** Infrared and colour data exist for clear sky, so an average of what is available is not an average over all weather.
- **Joining sensors without overlap.** A trend can be created by the change of instrument.
