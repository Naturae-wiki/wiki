---
id: planetary-science/planetary-atmospheres/greenhouse-effect-on-terrestrial-planets
title: The greenhouse effect on Venus, Earth and Mars
summary: How infrared absorption in an atmosphere lifts the surface temperature above the emission temperature, with the warming worked out and compared for Venus, Earth and Mars, three planets with very different atmospheres.
prerequisites: [geophysics/climate-and-energy/earths-radiative-balance, planetary-science/planetary-atmospheres/vertical-structure-of-planetary-atmospheres]
tags: [planetary-science, atmospheres, radiation, greenhouse-effect, energy-balance]
aliases: [effetto serra, effetto serra planetario]
references:
  - title: "Elementary greenhouse models (The Climate Laboratory)"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/elementary-greenhouse.ipynb
    license: CC-BY-4.0
    note: Checked the single opaque layer model, the result that the surface is 2 to the power 1/4 times the emission temperature, and the 255 K, 303 K and 288 K values.
  - title: "Zero-dimensional energy balance model (The Climate Laboratory)"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/zero-dim-ebm.ipynb
    license: CC-BY-4.0
    note: Checked the albedo of about 0.30, the outgoing longwave radiation of 238.5 W per square metre and the transmissivity of about 0.61.
  - title: "Radiative-convective equilibrium (The Climate Laboratory)"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/rce.ipynb
    license: CC-BY-4.0
    note: Checked the critical lapse rate of 6.5 K per km used as a reasonable fit to observations.
  - title: "The Massive Atmosphere of Venus (Astronomy 2e, 10.3)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59840/index.cnxml
    license: CC-BY-4.0
    note: Checked the 96 percent CO2, the 90 bar surface pressure, the sulfuric acid clouds and a surface above 700 K. Its claim of almost a million times Earth's CO2 is too high; recomputed from 90 bar.
  - title: "The Nearest Planets: An Overview (Astronomy 2e, 10.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59845/index.cnxml
    license: CC-BY-4.0
    note: Checked the Venus surface temperature of 730 K, cloud reflectivity of about 70 percent, and the Mars surface pressure of 0.007 bar with 95 percent CO2.
  - title: "Physical and Orbital Data for the Planets (Astronomy 2e, appendix)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Took the semi-major axes 0.72, 1.00 and 1.52 AU, the diameter of Mars and the surface gravities used in the calculations.
  - title: "A research roadmap for assessing the feasibility of warming Mars"
    author: Kite, Essunfeld, Hecht, Mischna, Wordsworth, Mohseni et al.
    url: https://arxiv.org/abs/2604.02242
    license: CC0-1.0
    note: Checked the annual mean temperature of Mars of 210 K and the absorbed and emitted power of about 1.6e16 W, from which the albedo is computed.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A planet with an atmosphere that absorbs infrared radiation has a surface warmer than the temperature at which it radiates to space. The planet as a whole must still send out as much energy as it absorbs from the Sun, but most of that infrared now leaves from gas high above the ground, where the air is cold. To push the required flux out from that cold level, the layers below, and the surface beneath them, have to be warmer. The size of this warming, the greenhouse effect, depends on how opaque the atmosphere is and on how temperature falls with height. Venus, Earth and Mars make a natural experiment: three rocky planets at similar distances from the Sun whose surface temperatures differ by more than their sunlight alone can explain.

## Emission temperature and greenhouse warming

The starting point is the balance described in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) and in the page on [planetary equilibrium temperature](../solar-system-overview/planetary-equilibrium-temperature.md). A planet at distance $a$ from the Sun receives the flux $S = S_0/a^2$, with $S_0 = 1368\unit{W/m^2}$ at $1\unit{AU}$ and $a$ in astronomical units. It intercepts this over its cross-section $\pi R^2$, reflects a fraction $A$ (the Bond albedo) and radiates over its whole surface $4\pi R^2$. Setting the outgoing infrared equal to the absorbed sunlight defines the **emission temperature** $T_e$:

$$
\sigma T_e^4 = \frac{(1-A)\,S}{4}, \qquad T_e = \left[\frac{(1-A)\,S}{4\sigma}\right]^{1/4},
$$

with $\sigma = 5.67\times10^{-8}\unit{W\,m^{-2}\,K^{-4}}$. The **greenhouse warming** is the excess of the mean surface temperature over it, $\Delta T = T_s - T_e$. A second measure, independent of the planet's distance, compares the flux the surface emits with the flux that escapes:

$$
g = 1 - \frac{\sigma T_e^4}{\sigma T_s^4}.
$$

$g$ is the fraction of the surface emission that the atmosphere stops from reaching space. It is zero for an airless body and approaches one for an atmosphere that is opaque from top to bottom.

## Why opacity warms the surface

The simplest model, worked through in the Climate Laboratory, puts a single layer of gas above the ground, transparent to sunlight and absorbing all infrared. At the top, the layer alone radiates to space, so its temperature is $T_e$. It radiates the same flux $\sigma T_e^4$ downwards. It is heated only by the surface below, so $\sigma T_s^4 = 2\sigma T_e^4$, and $T_s = 2^{1/4}T_e \approx 1.19\,T_e$. The surface is warmer because it receives sunlight and back-radiation from the layer.

Stack $N$ such opaque layers, numbered $k = 1$ at the top to $k = N$ at the bottom, and call the surface $k = N+1$. In steady state, the net upward infrared flux between any two neighbouring levels must equal what leaves the top, $\sigma T_e^4$, otherwise energy would pile up somewhere. Between level $k+1$ and level $k$ the upward flux is $\sigma T_{k+1}^4$ and the downward flux is $\sigma T_k^4$, so

$$
\sigma T_{k+1}^4 - \sigma T_k^4 = \sigma T_e^4 .
$$

With $T_1 = T_e$ this gives $T_k^4 = k\,T_e^4$, and at the surface

$$
T_s = (N+1)^{1/4}\,T_e .
$$

The more opaque the atmosphere, the more steps the energy must take, and the steeper the temperature rise towards the ground. Each layer stands for a thickness of gas of infrared optical depth about one, so $N$ measures the total optical depth.

Pure radiative equilibrium overestimates the warming. One layer already gives $303\unit{K}$ for Earth against an observed $288\unit{K}$, and with more layers the lower atmosphere becomes so steep in temperature that it is unstable and convects, as explained in the page on [vertical structure](vertical-structure-of-planetary-atmospheres.md). Convection fixes the lapse rate $\Gamma$ instead. A more useful picture then follows: infrared escapes, on average, from an **emission level** at height $z_e$ where the temperature equals $T_e$, and the surface lies below it on the convective profile,

$$
T_s \approx T_e + \Gamma\, z_e .
$$

Adding absorbing gas raises $z_e$; with the lapse rate unchanged, the surface warms.

## Three planets compared

The emission temperatures follow from the orbital distances and albedos; the surface values are measured averages.

```python
sigma, S0 = 5.67e-8, 1368.0
data = [("Venus", 0.72, 0.70, 730), ("Earth", 1.00, 0.30, 288), ("Mars", 1.52, 0.25, 210)]
for name, a, A, Ts in data:
    Te = ((1 - A) * S0 / a**2 / (4 * sigma)) ** 0.25
    g = 1 - (Te / Ts) ** 4
    print(f"{name:6s} Te = {Te:4.0f} K  Ts = {Ts} K  dT = {round(Ts - Te):4d} K  g = {g:5.2f}")
```

```output
Venus  Te =  243 K  Ts = 730 K  dT =  487 K  g =  0.99
Earth  Te =  255 K  Ts = 288 K  dT =   33 K  g =  0.39
Mars   Te =  210 K  Ts = 210 K  dT =    0 K  g = -0.01
```

The Mars albedo of $0.25$ is not a separate input: absorbed and emitted power are both about $1.6\times10^{16}\unit{W}$, and Mars, with diameter $6779\unit{km}$, intercepts $S\,\pi R^2 = 592 \times 3.61\times10^{13} \approx 2.14\times10^{16}\unit{W}$, so it absorbs $1.6/2.14 \approx 0.75$ of the sunlight. For Earth, $g = 0.39$ means that $1-g = 0.61$ of the surface emission escapes, the transmissivity found in the Climate Laboratory's tuned energy balance model.

![Bar chart of temperature in kelvins for Venus, Earth and Mars. For each planet a dashed bar gives the emission temperature computed from distance and albedo, 243, 255 and 210 K, and a solid bar beside it the measured mean surface temperature, 730, 288 and 210 K, so the gap between the bars is the greenhouse warming.](../../../figures/planetary-science/planetary-atmospheres/greenhouse-three-planets.svg)

The three cases differ in kind, not only in size. Venus has a lower emission temperature than Earth despite being closer to the Sun, because its sulfuric acid clouds reflect about $70\%$ of the sunlight. Its surface is nevertheless the hottest, because its atmosphere of $96\%$ carbon dioxide at a surface pressure of $90\unit{bar}$ holds roughly a hundred thousand times as much $\mathrm{CO_2}$ above each square metre as Earth's air (about $10^{6}\unit{kg/m^2}$, from $90\unit{bar}$ divided by a surface gravity of $8.9\unit{m/s^2}$). Earth sits in the middle with a modest warming, much of it due to water vapour, whose amount itself depends on temperature. Mars shows no greenhouse warming that this crude comparison can resolve: the mean surface temperature and the emission temperature agree to within the precision of the inputs, so the true warming is at most a few kelvins; the slightly negative $g$ is rounding in the inputs, not a physical result.

## Worked example: how opaque is Venus?

Treat the Venus atmosphere as a stack of opaque layers. With $T_e = 243\unit{K}$ and $T_s = 730\unit{K}$,

$$
N + 1 = \left(\frac{T_s}{T_e}\right)^4 = \left(\frac{730}{243}\right)^4 = (3.00)^4 \approx 81,
$$

so the atmosphere behaves like about $80$ opaque layers, against $(288/255)^4 - 1 \approx 0.63$ of one layer for Earth. Earth's value below one is the sign that its atmosphere is partly transparent in the infrared, through spectral windows.

The surface flux tells the same story in other units. Venus's ground radiates $\sigma T_s^4 = 5.67\times10^{-8}\times730^4 \approx 1.61\times10^{4}\unit{W/m^2}$, while the planet absorbs on average only $(1-0.70)\times2639/4 \approx 198\unit{W/m^2}$. Only about $1.2\%$ of what the ground emits escapes to space.

For Earth, the emission level picture gives a height that can be checked against the atmosphere. With $\Gamma = 6.5\unit{K/km}$, the value used in the Climate Laboratory's radiative-convective model, $z_e = (288 - 255)/6.5 \approx 5\unit{km}$, which lies in the middle troposphere, as it should if the troposphere does most of the absorbing.

## Checks and limits

Without an absorbing atmosphere, $N = 0$ and $T_s = T_e$; the Moon, at Earth's distance, is the airless limit, and Mars is close to it. Dimensionally, $(1-A)S/4\sigma$ has units of $\mathrm{W\,m^{-2}}/(\mathrm{W\,m^{-2}\,K^{-4}}) = \mathrm{K^4}$, so $T_e$ is a temperature. The formula $T_s = T_e + \Gamma z_e$ needs a troposphere that convects: on a body whose atmosphere is in radiative equilibrium down to the ground, the layer model applies instead.

## Common misconceptions

The amount of greenhouse gas alone does not set the warming. Mars has a surface pressure of only $0.007\unit{bar}$, but $95\%$ of it is carbon dioxide, and with its surface gravity of $0.38$ of Earth's the column of gas above each square metre has a mass of nearly $190\unit{kg}$, almost all of it $\mathrm{CO_2}$. Earth's carbon dioxide, a trace gas measured in parts per million, makes a column of only a few kilograms per square metre. Mars still warms its surface far less. Its thin air means that absorption lines stay narrow, its cold surface emits less in the main carbon dioxide band, and it lacks the water vapour feedback that amplifies Earth's warming.

The greenhouse effect does not trap energy indefinitely: in steady state the planet emits exactly what it absorbs, and only the temperature profile changes. Nor is Venus hot because it is near the Sun: with no atmosphere and its present albedo, its surface would be colder than Earth's. Finally, a garden greenhouse warms mainly by stopping warm air from rising and mixing away, so the name is a loose analogy.

## Connections

This page rests on [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) and the convective lapse rates of the [vertical structure of planetary atmospheres](vertical-structure-of-planetary-atmospheres.md). It leads to *runaway and moist greenhouse states*, where the water vapour feedback has no stable end, which may explain how Venus reached its present state, and to *origin and evolution of planetary atmospheres*, which asks why the three planets kept such different amounts of gas.
