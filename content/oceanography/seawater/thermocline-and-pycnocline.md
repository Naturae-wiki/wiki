---
id: oceanography/seawater/thermocline-and-pycnocline
title: "Thermocline, halocline and pycnocline"
summary: "Layers of rapid change of temperature, salinity and density, seasonal and permanent thermoclines, and their stability."
prerequisites: [oceanography/seawater/ocean-temperature-distribution]
tags: [oceanography, thermocline, halocline, pycnocline, stratification]
aliases: [termoclino, aloclino, picnoclino]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pycnocline"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pycnocline"
    license: "CC-BY-SA-4.0"
    note: "Definition, permanent pycnocline 200-1000 m at low and mid latitudes, contrast up to 20 °C, seasonal cycle, polar halocline, pycnostad."
  - title: "Thermocline"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermocline"
    license: "CC-BY-SA-4.0"
    note: "Semi-permanent in the tropics, variable at mid latitudes, weak or absent near the poles; permanent thermocline below the yearly maximum mixed layer."
  - title: "Halocline"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Halocline"
    license: "CC-BY-SA-4.0"
    note: "Destabilising halocline at mid latitudes and salt fingering; stabilising halocline of the Arctic, Bering Sea and Southern Ocean; estuaries and fjords."
  - title: "Ocean stratification"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_stratification"
    license: "CC-BY-SA-4.0"
    note: "Upper-ocean stratification increased by 0.7-1.2% per decade between 1960 and 2018, mainly through temperature."
---

Dive through a calm summer sea and at some depth the water turns cold within a metre or two. You have crossed a thermocline. The ocean is not a smooth gradation from warm to cold: most of the change is packed into certain layers, and these layers behave like lids. Water above and water below can meet only if something pays the energy to lift the heavy water and push down the light.

Three words describe such layers according to what changes:

- **thermocline**: temperature changes rapidly with depth;
- **halocline**: salinity does;
- **pycnocline**: density does.

"Rapidly" means fast compared with the water above and below; no universal threshold exists. The first two are described by what we measure, but the third controls the motion.

## Permanent and seasonal thermoclines

At low and middle latitudes a **permanent thermocline** lies between about $200$ and $1000\unit{m}$, with a temperature contrast that may reach $20\unit{^\circ C}$. It lies deeper than the winter's strongest mixing, so the seasons do not erase it. Two supplies maintain it. Heat is brought down from the warm surface by mixing and by the slow sinking of surface water in the [subtropical gyres](../circulation/ocean-gyres.md). Cold water is supplied from below by the deep circulation. The relative weight of mixing and wind-driven sinking differs from place to place.

On top of it, at middle latitudes, a **seasonal thermocline** appears each year.

1. In late winter the [mixed layer](ocean-temperature-distribution.md) is deep and cold.
2. In spring the net heat flux turns positive. Warm water is lighter, the wind can stir only a thin part of it, and a warm layer forms above a sharp gradient.
3. In summer the layer warms further. The remains of the winter mixed layer survive below it as a nearly uniform band, a *pycnostad*.
4. In autumn cooling and storms eat into the gradient from above, until the winter mixing reaches the permanent thermocline again.

In polar seas there is generally no permanent thermocline, since the water is cold from top to bottom.

![Left: schematic temperature profiles for a middle latitude; the seasonal thermocline lies above the permanent one, and the two curves join at depth. Right: contributions of temperature and salinity to the squared buoyancy frequency between the levels of the tropical cast discussed in the text. In the second layer they reinforce each other, in the third salinity opposes](../../../figures/oceanography/seawater/seasonal-thermocline-and-stability.svg)

## How stable is the layering?

The measure of stability is the **buoyancy frequency** $N$, derived in [stratification](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md): a parcel displaced vertically in a stable fluid oscillates with angular frequency $N$, where, for an incompressible fluid and $z$ upward,

$$
N^2=-\frac g\rho\frac{\dd\rho}{\dd z}.
$$

Seawater is slightly compressible, and a parcel moved to a new depth is compressed like its new neighbours. What counts is the part of the density difference due to temperature and salinity. Assume that the parcel moves without exchanging heat or salt, and let $\alpha$ be the thermal expansion coefficient (in $\mathrm{K^{-1}}$) and $\beta$ the haline contraction coefficient (per $\mathrm{g/kg}$), both at the local pressure. For small differences,

$$
\frac{\delta\rho}{\rho}=-\alpha\,\delta\theta+\beta\,\delta S ,
$$

where $\theta$ is the [potential temperature](potential-temperature-and-density-of-seawater.md), that is, temperature corrected for the warming by compression. Inserting this,

$$
N^2=g\left(\alpha\,\frac{\dd\theta}{\dd z}-\beta\,\frac{\dd S}{\dd z}\right).
$$

Temperature stabilises where it rises upward. Salinity stabilises where it falls upward. The two terms can work together or against each other, and the sign of their sum decides.

## Worked example: a tropical cast

The [software of the seawater standard](https://www.teos-10.org/pubs/gsw/html/gsw_rho_t_exact.html) is documented with an example cast of six levels. At $125\unit{dbar}$ the potential temperature is $22.78\unit{^\circ C}$ and the salinity $35.03\unit{g/kg}$; at $250\unit{dbar}$ they are $10.23\unit{^\circ C}$ and $34.85\unit{g/kg}$. A decibar is nearly one metre of water, and the levels are $124\unit{m}$ apart. With mean coefficients $\alpha=2.30\times10^{-4}\unit{K^{-1}}$ and $\beta=7.4\times10^{-4}\unit{kg/g}$,

$$
\begin{aligned}
g\alpha\frac{\Delta\theta}{\Delta z}&=9.81\times2.30\times10^{-4}\times\frac{12.55}{124}=2.28\times10^{-4}\unit{s^{-2}},\\
-g\beta\frac{\Delta S}{\Delta z}&=-9.81\times7.4\times10^{-4}\times\frac{0.178}{124}=-1.0\times10^{-5}\unit{s^{-2}} .
\end{aligned}
$$

So $N^2=2.2\times10^{-4}\unit{s^{-2}}$, $N=1.5\times10^{-2}\unit{rad/s}$, and the period $2\pi/N$ is about $7$ minutes. Between $600$ and $1000\unit{dbar}$ the same calculation gives $N^2=8.5\times10^{-6}\unit{s^{-2}}$ and $36$ minutes. The thermocline is some $25$ times more stable than the water below it.

Salinity decreases downward here, so it works against stability, but temperature outweighs it more than twenty times. Where warm salty water lies over cold fresher water, the faster diffusion of heat can still set off *salt fingers*, thin columns that sink, with others rising between them, although the layering as a whole is stable.

## Where salt decides

Cold water expands little with temperature. Take a polar example with rounded, assumed values: $-1.5\unit{^\circ C}$ and $32.0\unit{g/kg}$ at the top, $1.0\unit{^\circ C}$ and $34.8\unit{g/kg}$ a hundred metres below. With mean coefficients $\alpha=4.5\times10^{-5}\unit{K^{-1}}$ and $\beta=7.8\times10^{-4}\unit{kg/g}$, temperature contributes $-\alpha\times2.5=-1.1\times10^{-4}$ to the relative density difference, and salt $+\beta\times2.8=2.2\times10^{-3}$. Salt wins by a factor of nearly twenty, although the colder water is on top. Such a halocline is found in the Arctic Ocean. It keeps the warmer water below away from the ice, and so allows ice to form. Rain in the tropics and rivers in [estuaries](../coasts-and-sea-ice/estuaries.md) make haloclines too.

## The price of mixing

Let a light layer of thickness $d$ and density deficit $\Delta\rho$ be stirred uniformly down to a depth $D$. The deficit of mass per unit area, $\Delta\rho\,d$, had its centre at depth $d/2$ and ends with it at $D/2$. The potential energy therefore grows by

$$
E=\Delta\rho\,d\,g\,\frac{D-d}{2}.
$$

For a summer layer of $20\unit{m}$ that is $8\unit{K}$ warmer than the water below, with $\alpha=2.1\times10^{-4}\unit{K^{-1}}$, $\Delta\rho=1.7\unit{kg/m^3}$. Mixing it to $100\unit{m}$ costs $E\approx1.4\times10^4\unit{J/m^2}$. The heat stored in the layer is far greater, $1025\times3990\times20\times8=6.5\times10^8\unit{J/m^2}$; at a net loss of $100\unit{W/m^2}$ it takes about $76$ days to remove. Mechanical energy is small beside the heat, but only a small part of the wind's work reaches the base of the layer. In practice autumn uses both routes together.

## Consequences and common mistakes

A strong pycnocline holds back the upward supply of [nutrients](../ocean-chemistry-and-life/nutrients-in-the-ocean.md) and the downward supply of oxygen. It also carries [internal waves](../waves-and-tides/internal-waves-in-the-ocean.md) and bends [sound](sound-in-the-ocean.md). Observations show that the stratification of the upper ocean increased by $0.7$ to $1.2\%$ per decade between 1960 and 2018, mainly because the surface warmed faster than the water below.

- **Equating thermocline and pycnocline.** They often coincide at low latitudes; in polar seas they need not.
- **Calling the pycnocline impermeable.** Turbulence crosses it, only slowly.
- **Judging deep stability from measured density.** Most of the increase of density with depth is compression, which gives no stability.
- **Reading a warm layer under a cold one as unstable.** Check the salinity first.
