---
id: oceanography/seawater/ocean-temperature-distribution
title: "Temperature distribution in the ocean"
summary: "Surface temperature patterns, the mixed layer, the deep cold ocean, and the seasonal cycle of the upper ocean."
prerequisites: [oceanography/seawater/seawater-composition-and-salinity, geophysics/atmosphere-and-ocean/physical-oceanography]
tags: [oceanography, sea-surface-temperature, mixed-layer, seasonal-cycle]
aliases: [distribuzione della temperatura nell'oceano, temperatura superficiale del mare, strato rimescolato]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ocean temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_temperature"
    license: "CC-BY-SA-4.0"
    note: "Over 30 °C in the tropics, about -2 °C beside sea ice, deep water 0-3 °C and about 90% of the volume, measurement by CTD and Argo."
  - title: "Sea surface temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_surface_temperature"
    license: "CC-BY-SA-4.0"
    note: "Definitions of surface, diurnal range up to 6 °C on calm days, engine-intake bias 0.6 °C, warming 0.88 °C from 1850-1900 to 2011-2020."
  - title: "Mixed layer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mixed_layer"
    license: "CC-BY-SA-4.0"
    note: "Sources of mixing, depth criteria (0.5 °C, 0.125 in sigma-t), over 2000 m in the Labrador Sea, 2.5 m of water equal to the atmosphere in heat capacity."
  - title: "Ocean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean"
    license: "CC-BY-SA-4.0"
    note: "Mean temperature of the world ocean 3.9 °C; water below the thermocline between -1 and 3 °C."
  - title: "Thermocline"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermocline"
    license: "CC-BY-SA-4.0"
    note: "Northern surface maximum in August-September and minimum in February-March; deeper mixed layer in winter."
---

A swimmer in the tropics floats in water at nearly thirty degrees. A kilometre below, the water is as cold as the inside of a refrigerator. The warm sea we know is a thin skin: averaged over its whole volume, the ocean is at only about $3.9\unit{^\circ C}$. The Sun heats the ocean from above, warm water floats, and the wind can stir the heat down only so far. The cold below comes from the polar seas, where the surface itself is cold.

This page describes the pattern and explains two of its features with simple estimates: why the deep ocean is cold everywhere, and why the sea is warmest weeks after the strongest sunshine.

## The surface pattern

The temperature near the surface follows latitude first of all, because the heat received from the Sun does. In the tropics it can exceed $30\unit{^\circ C}$. Next to sea ice it is held near $-2\unit{^\circ C}$, the freezing point of water with the usual [salinity](seawater-composition-and-salinity.md): further cooling makes ice rather than colder water.

Currents and winds bend this simple pattern:

- **Boundary currents** carry warm water poleward on the western sides of the basins, as described in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md).
- **[Upwelling](../circulation/upwelling.md)** brings cold water up along some coasts and along the equator in the eastern Pacific.
- **Year-to-year variations** such as [El Niño](../circulation/el-nino-and-la-nina.md) shift the warm water of the Pacific eastward.

The pattern also has a trend. The global mean surface temperature very likely rose by $0.88\unit{^\circ C}$ between 1850–1900 and 2011–2020, of which $0.60\unit{^\circ C}$ between 1980 and 2020.

## The mixed layer

Below the surface there is a layer in which temperature and salinity hardly change with depth. This **mixed layer** is kept uniform by turbulence, which has three main sources: breaking waves and the circulations they help to drive, the shear of wind-driven currents, and convection when the surface water becomes denser by cooling, by evaporation or by the salt that growing ice leaves behind.

Its depth usually ranges from a few metres to several hundred. Convection makes the deepest ones, more than $2000\unit{m}$ in places such as the Labrador Sea. There is no unique definition. A common criterion takes the depth at which the temperature has fallen by $0.5\unit{^\circ C}$ from its surface value; another uses a density increase of $0.125\unit{kg/m^3}$. Such a depth records the mixing of the past weeks, not necessarily turbulence at this moment.

The layer is a large store of heat. With density $\rho=1025\unit{kg/m^3}$ and specific heat $c_p=3990\unit{J/(kg\,K)}$, the top $2.5\unit{m}$ of water have a heat capacity of $1025\times3990\times2.5=1.02\times10^7\unit{J/(m^2\,K)}$. The atmosphere, with about $10^4\unit{kg}$ of air above each square metre and $1004\unit{J/(kg\,K)}$, has $1.0\times10^7$: the same.

![Left: example of a tropical profile, the test cast published with the TEOS-10 software; straight lines join the six measured levels. Right: computed seasonal departure of the temperature of slabs 25, 50 and 100 m deep, heated by a sinusoidal flux of amplitude 100 watts per square metre with its maximum on 21 June. The dashed curve shows the timing of the flux, not its size](../../../figures/oceanography/seawater/temperature-profile-and-slab-cycle.svg)

## The seasonal cycle as a slab

Treat the mixed layer as a slab of fixed depth $h$ and uniform temperature $T$. Assume that heat enters only through the surface, with net flux $Q$ in $\mathrm{W/m^2}$ (sunlight minus infrared, evaporative and direct losses), and neglect heat carried by currents and mixed in from below. The energy balance per unit area is

$$
\rho c_p h\,\frac{\dd T}{\dd t}=Q(t).
$$

Let the flux oscillate about zero, $Q=Q_0\cos\omega t$, with $t=0$ at its maximum and $\omega=2\pi/(1\ \text{year})=1.99\times10^{-7}\unit{s^{-1}}$. Integrating,

$$
T-\bar T=\frac{Q_0}{\rho c_p h\,\omega}\,\sin\omega t .
$$

Two results follow. The amplitude is inversely proportional to the depth of the layer. And the temperature lags the flux by a quarter of a cycle, three months, because the water goes on warming as long as $Q$ is positive.

**Worked example.** Take $Q_0=100\unit{W/m^2}$, a round value chosen for illustration, and $h=50\unit{m}$. The amplitude is

$$
\frac{100}{1025\times3990\times50\times1.99\times10^{-7}}\unit{K}=2.5\unit{K},
$$

a range of $5\unit{K}$ from winter to summer. For $h=25\unit{m}$ it doubles, for $h=100\unit{m}$ it halves.

**Check.** With the maximum flux on 21 June, the slab is warmest around 20 September. In the northern hemisphere the sea surface is observed to be warmest in August and September and coldest in February and March. The delay is about right. Real maxima tend to come a little earlier, as expected if $h$ is not constant: the layer is shallow in summer, so it warms fast, and it deepens in autumn, when cold water is stirred in from below while the flux may still be positive. The water between the summer and winter depths forms the seasonal [thermocline](thermocline-and-pycnocline.md).

The same equation covers a single day. A flux of $500\unit{W/m^2}$ for six hours warms $50\unit{m}$ of water by only $0.05\unit{K}$. On a calm day the heat stays in the top metre or so and warms it by $2.6\unit{K}$. This is why daily variations are small in wind, while they can reach $6\unit{^\circ C}$ on calm days.

## Why the deep ocean is cold

Below the mixed layer the temperature falls, quickly at first, through the thermocline, then slowly. In the deep ocean it lies between about $-1$ and $3\unit{^\circ C}$ at all latitudes. This water makes up about $90\%$ of the volume.

Suppose that the deep water stood still and heat came down by [conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md) alone. The thermal conductivity of seawater is about $0.6\unit{W/(m\,K)}$, so the thermal diffusivity is

$$
\kappa=\frac{0.6}{1025\times3990}=1.5\times10^{-7}\unit{m^2/s},
$$

and heat would need a time of order $L^2/\kappa=(1000\unit{m})^2/\kappa\approx7\times10^{12}\unit{s}$, some two hundred thousand years, to penetrate one kilometre. That is long, but short beside the age of the oceans, and turbulence speeds it up greatly. A resting tropical ocean would by now be warm to the bottom.

It is cold because it is refilled. Water cooled at the surface in a few polar and subpolar regions [sinks](../circulation/deep-water-formation.md), spreads through all the basins and rises slowly elsewhere, against the heat that is mixed down. The warm surface of the tropics and the cold depths beneath it are thus evidence of a circulation too slow to be seen directly.

At great depth the measured temperature rises again very slightly towards the bottom, because of compression. The [potential temperature](potential-temperature-and-density-of-seawater.md) removes that effect.

## How it is measured

"Surface" depends on the instrument. Infrared satellites see a skin some micrometres thick, microwave sensors about a centimetre, ships and buoys the top metres. The records must be adjusted to one another. Water taken from ships' engine intakes, for example, was too warm by about $0.6\unit{^\circ C}$. At depth, temperature comes from [lowered instruments](../observing-and-climate/ctd-and-hydrographic-surveys.md), which record it together with conductivity and pressure, and from [autonomous floats](../observing-and-climate/argo-and-autonomous-platforms.md).

## Common mistakes and where it leads

- **Taking the surface as typical of the ocean.** Most of the water is within a few degrees of freezing.
- **Expecting the warmest sea at the solstice.** The flux is then largest, and the temperature is rising fastest.
- **Treating the mixed layer as a fixed box.** The slab explains the delay and gives a plausible size of the cycle, but its depth changes several-fold during the year in many regions.
- **Assuming that cold water lies below warm water without exception.** In polar seas a cold, fresh layer often floats on warmer, saltier water.

The last point shows that temperature alone does not decide what floats. That is the task of the [equation of state](equation-of-state-of-seawater.md). The slow gain of heat by the whole ocean is treated in [ocean heat uptake](../../climate-science/carbon-ocean-and-cryosphere/ocean-heat-uptake.md).
