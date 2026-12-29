---
id: meteorology/atmosphere/composition-of-the-atmosphere
title: Composition of the atmosphere
summary: The permanent and variable gases of dry air, water vapour, trace gases and aerosols, the mean molar mass of air, and how the composition has changed over Earth's history.
prerequisites: []
tags: [meteorology, atmosphere, atmospheric-chemistry]
aliases: [composizione dell'atmosfera, composizione dell'aria]
references:
  - title: "Atmosphere of Earth"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atmosphere_of_Earth
    license: CC-BY-SA-4.0
    note: Checked the mole fractions of N2, O2, Ar and CO2, the water vapour range, mean molar mass, atmospheric mass, oxygen sinks and early atmospheres.
  - title: "Earth's Atmosphere (Astronomy 2e, Earth as a Planet)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59827/index.cnxml
    license: CC-BY-4.0
    note: Checked 78 % nitrogen, 21 % oxygen and 1 % argon, the atmospheric mass of about 5e18 kg, escape of hydrogen and helium and the CO2 stored in carbonate rocks.
  - title: "Homosphere"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Homosphere
    license: CC-BY-SA-4.0
    note: "Checked: uniform mixing by turbulence, top at about 90 km, separation by weight above, ozone and water vapour as exceptions."
  - title: "Ozone layer"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ozone_layer
    license: CC-BY-SA-4.0
    note: "Checked: ozone share of several parts per million in the stratosphere."
  - title: "Great Oxidation Event"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Great_Oxidation_Event
    license: CC-BY-SA-4.0
    note: "Checked: start about 2.46 to 2.43 billion years ago and end near 2 billion years ago."
  - title: "Carbon dioxide in the atmosphere of Earth"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Carbon_dioxide_in_the_atmosphere_of_Earth
    license: CC-BY-SA-4.0
    note: "Checked: 280 ppm before the industrial era and the rise since."
  - title: "Water vapor"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Water_vapor
    license: CC-BY-SA-4.0
    note: "Checked: range of 10 ppm to 5 %, 0.25 % by mass, residence time of 9 to 10 days, humid air less dense than dry air."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Air is a mixture, and a remarkably steady one. Take a litre of dry air over the Pacific, over a city or from a balloon at ten kilometres, and almost four molecules in five are nitrogen, one in five is oxygen, and about one in a hundred is argon. Everything else together is less than a tenth of a percent. Against this fixed background a few gases vary a great deal from place to place and from year to year, and those variable gases, water vapour above all, matter far more for weather and climate than their small share suggests. This page describes what air is made of, why the main proportions are so constant, and how the mixture came to be what it is.

## Permanent and variable gases

Meteorologists split the constituents into two groups. The *permanent* gases have proportions that are, for practical purposes, the same everywhere in roughly the lowest hundred kilometres. By mole fraction (that is, by number of molecules) dry air is 78.08 % nitrogen, 20.95 % oxygen and 0.93 % argon. Neon, helium, krypton and xenon are present in still smaller, steady amounts. These gases are either chemically unreactive or so abundant that sources and sinks barely change them on human timescales.

The *variable* gases change in space or time. Water vapour is the extreme case: its mole fraction ranges from about 10 parts per million in the coldest parts of the atmosphere to as much as 5 % in hot, humid air masses. On average it makes up roughly a quarter of a percent of the atmosphere by mass. Because it varies so much, the composition of air is quoted for *dry* air, and water vapour is described separately by the quantities on the page on [atmospheric humidity variables](atmospheric-humidity-variables.md). Carbon dioxide, at about 0.04 %, is variable in a slower sense: it is fairly well mixed across the globe, but it has risen from about 280 parts per million before the industrial era to about 424 in 2024. Methane, nitrous oxide and ozone are further trace gases. Ozone is unusual in being concentrated at height: its share peaks in the stratosphere at several parts per million, far more than in the air we breathe yet still a tiny fraction of the total.

![Mole fractions of the main gases of dry air on a logarithmic axis, with a band showing how widely the water vapour fraction varies, from about ten parts per million in the coldest air to five percent in hot, humid air.](../../../figures/meteorology/atmosphere/air-composition-bars.svg)

Air also carries *aerosols*: liquid and solid particles in suspension, such as mineral dust, sea salt, pollen, volcanic ash, soot and droplets of sulfuric acid. They are not gases and are not part of the mole fractions above, but they scatter sunlight and, crucially, serve as the nuclei on which cloud droplets form.

## Why the mixture is uniform

Below roughly 100 km the air is stirred by turbulence much faster than molecules can separate by weight. In still air each gas would settle into its own exponential profile, with a scale height inversely proportional to its molar mass, and heavy argon would thin out with height faster than light nitrogen. Turbulent mixing overwhelms this tendency, so the proportions of long-lived gases stay fixed even though the total pressure falls by a factor of more than a million between the ground and 100 km. This well-mixed region is called the homosphere. Its top is not sharp, and some sources place it nearer 90 km. Above it, molecular diffusion wins and the lighter species become relatively more abundant with height.

Water vapour is the main exception within the homosphere because it does not survive long enough to be mixed: it condenses, after an average stay of only 9 to 10 days. Ozone is another, since it is made and destroyed within the stratosphere. The amount of vapour air can hold before condensing rises steeply with temperature, as the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) describes, so cold air is necessarily dry. For the same reason nearly all water vapour sits in the lowest layer of the atmosphere, the troposphere.

## The mean molar mass of air

Many calculations treat air as a single [ideal gas](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) with an effective molar mass, the mole-fraction-weighted average of its constituents:

$$
M_\text{air} = \sum_i x_i M_i ,
$$

where $x_i$ is the mole fraction of gas $i$ and $M_i$ its molar mass. The specific gas constant of dry air then follows as $R_d = R/M_\text{air}$, with $R = 8.314\unit{J/(mol\,K)}$.

```python
x = {"N2": 0.7808, "O2": 0.2095, "Ar": 0.0093, "CO2": 0.0004}
M = {"N2": 28.013, "O2": 31.999, "Ar": 39.948, "CO2": 44.010}
Md = sum(x[g] * M[g] for g in x)              # g/mol
print(f"dry air: M = {Md:.2f} g/mol, R_d = {8.314/Md*1000:.0f} J/(kg K)")
xv = 0.02                                     # 2 % water vapour, warm humid air
Mm = (1 - xv) * Md + xv * 18.015
print(f"humid air: M = {Mm:.2f} g/mol")
```

```output
dry air: M = 28.97 g/mol, R_d = 287 J/(kg K)
humid air: M = 28.75 g/mol
```

The four gases account for the whole mixture to within about a hundredth of a percent, and the result agrees with the tabulated mean of about 28.96 g/mol. The second line shows a fact that surprises many people: humid air is *less* dense than dry air at the same temperature and pressure, because a water molecule (18 g/mol) is lighter than the nitrogen and oxygen molecules it replaces.

## Worked example: how much air is there?

Surface pressure is the weight of the air column per unit area, so the mass of air above one square metre is $p/g$. With the standard sea-level pressure $p_0 = 101\,325\unit{Pa}$ and $g = 9.81\unit{m/s^2}$,

$$
\frac{p_0}{g} = \frac{101\,325}{9.81} \approx 1.03\times10^{4}\unit{kg/m^2},
$$

about ten tonnes on every square metre. Multiplying by Earth's surface area, $4\pi R^2$ with $R = 6.371\times10^{6}\unit{m}$, i.e. $5.10\times10^{14}\unit{m^2}$, gives $5.3\times10^{18}\unit{kg}$.

The tabulated mass of the atmosphere is $5.15\times10^{18}\unit{kg}$. Our estimate is about 2 % high, and the reason is a useful check on the method: mountains and high plateaus stand above sea level, so the mean pressure over Earth's actual surface is lower than $p_0$. From the composition we can split the total: the mass fraction of argon is $x_\text{Ar}M_\text{Ar}/M_\text{air} = 0.0093\times39.95/28.97 \approx 1.3\,\%$, so the atmosphere holds roughly $7\times10^{16}\unit{kg}$ of argon, more than its 0.93 % mole fraction alone would suggest.

## How the composition has changed

Today's air is not Earth's original atmosphere. The earliest gas envelope was probably dominated by hydrogen and helium captured from the solar nebula, and these light gases escaped. Volcanic outgassing then supplied water vapour, carbon dioxide and nitrogen; most of the water condensed into oceans, and much of the carbon dioxide was later locked into carbonate rocks. Free oxygen was essentially absent until the [Great Oxidation Event](../../evolutionary-biology/history-of-life/great-oxidation-event.md), which began about 2.4 to 2.5 billion years ago, when oxygen released by photosynthetic cyanobacteria finally outpaced the reduced iron, sulfur and methane that had been consuming it. Oxygen levels have fluctuated since, rising notably as land plants spread.

Nitrogen dominates today because it is largely unreactive and does not dissolve readily or condense, so it accumulated over geological time. In the industrial era, human activity has raised the concentrations of carbon dioxide, methane and nitrous oxide, a change that is tiny in mole fraction but large in its effect on [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md).

## Common misconceptions

Oxygen is not the main gas of air; nitrogen is, by almost four to one. Air does not become "thinner in oxygen" with height in the sense of a lower percentage: up to about 100 km the fraction stays near 21 %, and what falls is the total density, so each breath holds fewer molecules of every gas. A small mole fraction does not mean a small effect: carbon dioxide and water vapour together are on average about half a percent of the molecules, yet they account for most of the absorption of infrared radiation by the gases of the air. Finally, percentages quoted for air are by volume or mole unless stated otherwise; by mass, oxygen is about 23 % and argon about 1.3 %.

## Where this leads

The composition fixes the gas constant and heat capacities used throughout meteorology, from the hydrostatic weight of the air described in [atmospheric pressure and its measurement](atmospheric-pressure-and-its-measurement.md) to the moist quantities of the humidity page. The vertical distribution of ozone and water vapour shapes the temperature profile treated in [vertical structure of the atmosphere](vertical-structure-of-the-atmosphere.md), and the radiatively active trace gases connect this page to the climate pages.
