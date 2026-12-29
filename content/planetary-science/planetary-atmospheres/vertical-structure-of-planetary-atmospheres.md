---
id: planetary-science/planetary-atmospheres/vertical-structure-of-planetary-atmospheres
title: Vertical structure of planetary atmospheres
summary: Scale height, lapse rates and the layering into troposphere, stratosphere and thermosphere, compared for Venus, Earth, Mars and Jupiter from their gravity, composition and temperature.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-thermodynamics, planetary-science/solar-system-overview/planetary-equilibrium-temperature]
tags: [planetary-science, atmospheres, scale-height, lapse-rate]
aliases: [struttura verticale delle atmosfere, altezza di scala]
references:
  - title: "Earth's Atmosphere (Astronomy 2e)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59827/index.cnxml
    license: CC-BY-4.0
    note: Checked the 1 bar surface pressure, a troposphere about 10 km deep ending near minus 50 C, the stratosphere to about 50 km and ozone heating.
  - title: "The Nearest Planets: An Overview and The Massive Atmosphere of Venus (Astronomy 2e)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59840/index.cnxml
    license: CC-BY-4.0
    note: Took surface pressures (90 and 0.007 bar), surface gravities, CO2 and N2 fractions, Venus's troposphere to 50 km and surface above 700 K.
  - title: "The Geology of Mars (Astronomy 2e)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59843/index.cnxml
    license: CC-BY-4.0
    note: Checked the Viking 1 lander's summer maximum of 240 K and minimum of 190 K.
  - title: "Atmospheres of the Giant Planets (Astronomy 2e)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59859/index.cnxml
    license: CC-BY-4.0
    note: Checked cloud tops near 140 K at 0.1 bar on Jupiter, a stratospheric minimum near 120 K and warming above it from ultraviolet absorption.
  - title: "Radiative equilibrium (The Climate Laboratory)"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/radeq.ipynb
    license: CC-BY-4.0
    note: Checked that a model atmosphere without ozone has no stratospheric inversion and is nearly isothermal aloft.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every substantial planetary atmosphere thins out upwards, roughly exponentially, and every one is layered by temperature. Two simple ideas explain most of what we see. Hydrostatic balance with the ideal gas law fixes how fast pressure falls with height, through a length called the scale height that depends on temperature, molecular mass and gravity. And the way energy moves fixes how temperature changes with height: in the dense lower layers heat is carried upwards by convection, so temperature falls at close to the adiabatic lapse rate; higher up radiation takes over, and wherever a gas absorbs sunlight directly the temperature can rise again. Venus, Earth, Mars and Jupiter share this pattern but differ in its scale, because their gravity, composition and heating differ.

## Scale height

For an ideal gas of molar mass $\mu$ at temperature $T$, the density is $\rho = p\mu/(RT)$, with $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$. Hydrostatic balance, $\dd p/\dd z = -\rho g$, then reads

$$
\frac{\dd p}{\dd z} = -\frac{\mu g}{RT}\,p = -\frac{p}{H},\qquad H = \frac{RT}{\mu g}.
$$

If $T$ and $g$ are constant, integrating gives $p(z) = p_0\,e^{-z/H}$: pressure, and density with it, falls by a factor $e$ every scale height. The scale height has units of $\mathrm{J\,mol^{-1}}$ divided by $\mathrm{kg\,mol^{-1}\,m\,s^{-2}}$, which is metres. A hot atmosphere, a light gas or weak gravity all give a tall, extended atmosphere; a cold, heavy gas on a massive planet gives a compact one. Real atmospheres are not isothermal, but over a layer where $T$ changes by tens of per cent the exponential with a local $H$ remains a good description.

A second consequence of hydrostatic balance is that the surface pressure measures the mass of the column above: $p_0 = (M_\text{atm}/4\pi R_p^2)\,g$, with $R_p$ the planet's radius, as long as the atmosphere is thin compared with the planet.

## Lapse rates and the troposphere

The [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) page shows that a parcel of dry gas rising adiabatically cools at $\Gamma_d = g/c_p$, where $c_p$ is the specific heat at constant pressure per unit mass. Where the atmosphere is heated from below, by a sunlit surface or, on a giant planet, by heat leaking from the interior, any steeper decline of temperature is unstable, and convection holds the profile near $\Gamma_d$, or near the smaller moist rate if a condensable gas is present. This convective lower layer is the **troposphere**. It is where clouds form and weather happens. On Earth it is about $10\unit{km}$ deep and ends near $-50\,^\circ\mathrm{C}$; on Venus it extends to at least $50\unit{km}$; on Jupiter and Saturn the visible ammonia clouds mark its upper part.

Convection stops where the gas above can radiate the heat to space more easily than it can carry it upwards. A simple estimate of the temperature there uses the [equilibrium temperature](../solar-system-overview/planetary-equilibrium-temperature.md) $T_e$. Consider a thin upper layer that absorbs a small fraction $\varepsilon$ of the planet's outgoing infrared flux $\sigma T_e^4$ and, being thin, emits $\varepsilon\sigma T_s^4$ both upwards and downwards. Balance requires $2\varepsilon\sigma T_s^4 = \varepsilon\sigma T_e^4$, so

$$
T_s = 2^{-1/4}\,T_e \approx 0.84\,T_e .
$$

This "skin temperature" is the coldest an atmosphere heated only from below tends to get. For Earth, $T_e = 255\unit{K}$ gives $T_s = 214\unit{K}$, close to the observed temperature at the top of the troposphere.

## Stratospheres and thermospheres

Above the troposphere the temperature profile is set by radiation, and it depends on what absorbs sunlight. On Earth, ozone absorbs solar ultraviolet near the top of the stratosphere, which extends to about $50\unit{km}$; the heating makes temperature rise with height, a temperature inversion. Radiative models without ozone give no such inversion, only a nearly isothermal upper atmosphere. Jupiter has an inversion too, from absorption of solar ultraviolet by molecules and by the photochemical haze above the clouds: its stratosphere reaches a minimum near $120\unit{K}$ above the cloud tops and warms above it. The carbon dioxide atmospheres of Venus and Mars lack an ozone layer of Earth's kind, and with it an ozone-heated stratosphere. Higher still, the gas is so thin that absorption of extreme ultraviolet by atoms and molecules, which are then ionised or split, heats it efficiently while it can radiate only poorly. The result is the **thermosphere**, where temperature generally rises again with height and the gas begins to escape to space.

## Comparing four planets

Take representative temperatures: $250\unit{K}$ for Earth's troposphere, $700\unit{K}$ near Venus's surface, $210\unit{K}$ for Mars (between the 190 and 240 K measured by the Viking 1 lander), and $140\unit{K}$ at Jupiter's $0.1\unit{bar}$ cloud tops. Molar masses follow from composition: Earth's 78.1 per cent nitrogen, 21.0 per cent oxygen and 0.93 per cent argon give $\mu = 0.0290\unit{kg/mol}$; Venus and Mars, about 96 per cent carbon dioxide and 3 per cent nitrogen, $\mu \approx 0.0432\unit{kg/mol}$; Jupiter's 75 per cent hydrogen and 25 per cent helium by mass give $1/\mu = 0.75/0.002 + 0.25/0.004$, so $\mu = 0.00229\unit{kg/mol}$. Gravities are $9.81$, $8.93$ and $3.73\unit{m/s^2}$ for Earth, Venus and Mars, and $GM/R^2 = 24.8\unit{m/s^2}$ for Jupiter.

```python
R = 8.314
for name, T, mu, g in [("Earth", 250, 0.0290, 9.81), ("Venus", 700, 0.0432, 8.93),
                       ("Mars", 210, 0.0432, 3.73), ("Jupiter", 140, 0.00229, 24.8)]:
    print(f"{name:8s} H = {R*T/(mu*g)/1e3:5.1f} km")
```

```output
Earth    H =   7.3 km
Venus    H =  15.1 km
Mars     H =  10.8 km
Jupiter  H =  20.5 km
```

Jupiter, despite its strong gravity, has the tallest scale height, because its gas is about thirteen times lighter than air. Mars's thin atmosphere is nonetheless deep, because of its weak gravity.

![Pressure as a fraction of the reference-level pressure against height for isothermal atmospheres with the computed scale heights of Earth, Mars, Venus and Jupiter, on a logarithmic pressure axis where each profile is a straight line. A steeper line means a larger scale height and a more extended atmosphere.](../../../figures/planetary-science/planetary-atmospheres/isothermal-pressure-profiles.svg)

## Worked example: how much air

Venus has a surface pressure of $90\unit{bar} = 9.0\times10^{6}\unit{Pa}$ and Mars $0.007\unit{bar} = 700\unit{Pa}$. The mass per square metre of column is $p_0/g$: for Venus $9.0\times10^{6}/8.93 = 1.0\times10^{6}\unit{kg/m^2}$, for Mars $700/3.73 = 188\unit{kg/m^2}$. Multiplying by surface area, with diameters $12\,102$ and $6\,790\unit{km}$, gives total atmospheric masses of $4.6\times10^{20}\unit{kg}$ and $2.7\times10^{16}\unit{kg}$, a ratio of about $17\,000$. The two atmospheres have almost the same composition, yet Venus holds more than ten thousand times as much gas.

The scale height also tells how pressure varies with terrain. On Earth, with $H = 7.3\unit{km}$, the pressure at $8.8\unit{km}$ is $e^{-8.8/7.3} = 0.30$ of the sea-level value.

## Checks and limits

As $T \to 0$ or $g \to \infty$, $H \to 0$ and the atmosphere collapses onto the surface; as $g \to 0$ it spreads without limit, which is one reason small bodies keep little gas. For Jupiter, $c_p$ estimated as $\tfrac72R/\mu$ for hydrogen and $\tfrac52R/\mu$ for helium, weighted by mass, is about $1.2\times10^{4}\unit{J\,kg^{-1}\,K^{-1}}$, giving $\Gamma_d \approx 24.8/12\,200 \approx 2\unit{K/km}$, much gentler than Earth's $9.8\unit{K/km}$. The estimate ignores the freezing of rotational modes in cold hydrogen and is only indicative. The isothermal formula fails over many scale heights where $T$ changes strongly, and the constant-$g$ assumption fails in very extended atmospheres.

## Common misconceptions

The top of the troposphere is not where the atmosphere "ends": with $H = 7.3\unit{km}$ the pressure $10\unit{km}$ up is still $e^{-10/7.3} \approx 0.25$ of its surface value, so roughly a quarter of Earth's air lies above the troposphere. Nor is the stratosphere warm because it is closer to the Sun; it is warm because a particular gas absorbs sunlight there, and without ozone Earth would have no stratospheric inversion. A large surface pressure does not imply a large scale height, as Venus and Mars show. And "temperature falls with height" holds only in tropospheres; Earth's thermosphere, for instance, is far hotter than its surface.

## Where this leads

This page builds on [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) and the [planetary equilibrium temperature](../solar-system-overview/planetary-equilibrium-temperature.md). The greenhouse warming of the lower troposphere is the subject of *the greenhouse effect on Venus, Earth and Mars*, condensation within it of *clouds and photochemical hazes*, and the escape of gas from the thermosphere of *atmospheric escape*.
