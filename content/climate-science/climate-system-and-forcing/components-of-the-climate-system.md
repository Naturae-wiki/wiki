---
id: climate-science/climate-system-and-forcing/components-of-the-climate-system
title: "Components of the climate system"
summary: "Atmosphere, ocean, cryosphere, land surface and biosphere, their heat capacities and response times, and how they interact."
prerequisites: [geophysics/climate-and-energy/earths-radiative-balance]
tags: [climate-system, ocean, atmosphere, cryosphere, heat-capacity]
aliases: ["Sistema climatico", "Componenti del sistema climatico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_system"
    license: "CC-BY-SA-4.0"
    note: "The five components, ocean 71% of the surface and nearly 4 km deep, ice sheets about 2 km high, fast and slow carbon cycle, internal variability."
  - title: "Water cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_cycle"
    license: "CC-BY-SA-4.0"
    note: "Table of residence times: atmosphere 9 days, oceans 3200 years, Antarctica 20 000 years, soil moisture, snow."
  - title: "Water distribution on Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_distribution_on_Earth"
    license: "CC-BY-SA-4.0"
    note: "Volume of the oceans (1.338 billion cubic km) and of atmospheric water (12 900 cubic km)."
  - title: "Earth's energy budget"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Earth%27s_energy_budget"
    license: "CC-BY-SA-4.0"
    note: "Imbalance of 0.90 W/m2 (460 TW) for 2005-2019, over 90% of the extra heat stored in the ocean since 1970."
---

On a summer evening by the sea the air cools within an hour of sunset, while the water stays almost as warm as at noon. A glacier in the mountains behind may still be adjusting to the weather of past decades. The parts of the climate system respond to the same Sun at very different speeds, and much of the behaviour of climate comes from fast parts coupled to slow ones.

The **climate system** is usually divided into five components: the **atmosphere** (air), the **hydrosphere** (liquid water, mostly ocean), the **cryosphere** (ice, snow and frozen ground), the **land surface**, or more broadly the lithosphere, and the **biosphere** (living things). They exchange energy, water, momentum and chemical elements. As a whole, the system gains and loses energy almost entirely as radiation, as described in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md).

## What each component does

- The **atmosphere** is nitrogen and oxygen for the most part, but trace gases, chiefly water vapour and carbon dioxide, control its infrared opacity. It moves fast, and carries heat and moisture between regions in days.
- The **ocean** covers $71\,\%$ of the surface. It stores heat and dissolved carbon and moves them with currents, quickly near the surface and slowly at depth.
- The **cryosphere** reflects sunlight, insulates the sea and the soil beneath it, and stores fresh water. Most of the frozen water is in the ice sheets of Greenland and Antarctica, about $2\unit{km}$ high on average.
- The **land surface** sets the roughness felt by the wind, the reflectivity, and how much water is available for evaporation. Mountains steer the winds. On geological times the position of the continents shapes ocean circulation.
- The **biosphere** changes the reflectivity and the evaporation of the land, and takes part in the carbon cycle through photosynthesis and respiration.

## Heat capacities compared

How much energy per square metre is needed to warm a component by one kelvin? This is its **heat capacity per unit area** $C$, in $\mathrm{J\,m^{-2}\,K^{-1}}$: the mass per unit area times the [specific heat](../../thermodynamics/temperature-and-heat/heat-capacity.md).

**Atmosphere.** In hydrostatic balance the surface pressure $p_s$ is the weight of the air above each square metre, so the mass per unit area is $p_s/g$. With $p_s\approx1.0\times10^5\unit{Pa}$, $g=9.81\unit{m/s^2}$ and $c_p=1004\unit{J\,kg^{-1}\,K^{-1}}$,

$$
C_\text{a}=\frac{p_s}{g}\,c_p\approx1.02\times10^4\unit{kg/m^2}\times1004\unit{J\,kg^{-1}\,K^{-1}}\approx1.0\times10^7\unit{J\,m^{-2}\,K^{-1}} .
$$

**Ocean.** A layer of depth $h$, density $\rho$ and specific heat $c_w$ has $C=\rho c_w h$. With $\rho=1025\unit{kg/m^3}$ and $c_w=3990\unit{J\,kg^{-1}\,K^{-1}}$, each metre contributes $4.1\times10^6\unit{J\,m^{-2}\,K^{-1}}$. The depth that equals the whole atmosphere is

$$
h=\frac{1.02\times10^7}{4.09\times10^6}\unit{m}\approx2.5\unit{m}.
$$

The full ocean holds $1.338\times10^{18}\unit{m^3}$. Spread over the entire globe, of area $5.1\times10^{14}\unit{m^2}$, this gives $C_\text{o}\approx1.1\times10^{10}\unit{J\,m^{-2}\,K^{-1}}$, about a thousand times $C_\text{a}$. The ocean has some 260 times the mass of the air, and about four times its specific heat.

**Land.** Rock is massive, but heat enters it only by conduction. For a surface temperature that oscillates with period $P$ above a uniform solid of thermal diffusivity $\kappa$, the solution of the diffusion equation decays as $e^{-z/d}$. Inserting $T\propto e^{i\omega t-qz}$ with $\omega=2\pi/P$ into $\partial_tT=\kappa\,\partial_z^2T$ gives $i\omega=\kappa q^2$, so $q=(1+i)\sqrt{\omega/2\kappa}$ and

$$
d=\sqrt{\frac{2\kappa}{\omega}}=\sqrt{\frac{\kappa P}{\pi}} .
$$

With the round value $\kappa=10^{-6}\unit{m^2/s}$, assumed here for soil and rock, $d$ is $0.17\unit{m}$ for the daily cycle and $3.2\unit{m}$ for the yearly one. Taking a volumetric heat capacity of $2\times10^6\unit{J\,m^{-3}\,K^{-1}}$, also a round assumption, the land involved in the seasons stores about $6\times10^6\unit{J\,m^{-2}\,K^{-1}}$, less than the air above it. A well-stirred ocean layer of $50\unit{m}$ stores some thirty times more. This is the main reason why continental interiors have hotter summers and colder winters than coasts.

**Ice.** Here [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) counts more than heat capacity. To melt an ice column of $2000\unit{m}$, with density $917\unit{kg/m^3}$ and latent heat $3.34\times10^5\unit{J/kg}$, takes $6.1\times10^{11}\unit{J/m^2}$. A steady surplus of $1\unit{W/m^2}$ would need about 19 000 years. Real ice sheets can lose mass faster than this, because the ice also flows into the sea.

## Response times

Let $T$ be a small temperature departure of a component from balance. Suppose it receives an extra flux $F$ and loses heat at the rate $\lambda T$, with $\lambda$ in $\mathrm{W\,m^{-2}\,K^{-1}}$. Then

$$
C\,\frac{\dd T}{\dd t}=F-\lambda T
\quad\Longrightarrow\quad
T(t)=\frac F\lambda\left(1-e^{-t/\tau}\right),\qquad \tau=\frac C\lambda .
$$

The assumptions are a single uniform temperature, a constant $\lambda$ and $T(0)=0$. For loss to space without feedbacks, $\lambda\approx3.75\unit{W\,m^{-2}\,K^{-1}}$, from the derivative of the Stefan–Boltzmann law. All values of $C$ below are averaged over the globe, so ocean layers are multiplied by $0.71$.

| Reservoir | $C$ ($\mathrm{J\,m^{-2}\,K^{-1}}$) | $\tau=C/\lambda$ |
|---|---|---|
| Atmosphere | $1.0\times10^7$ | 32 days |
| Upper $50\unit{m}$ of ocean | $1.5\times10^8$ | 1.2 years |
| Whole ocean, if well mixed | $1.1\times10^{10}$ | 91 years |

![Heat capacity per square metre of globe, on a logarithmic scale, and the response time that follows from a loss of 3.75 W per square metre and per kelvin. The land bar is the layer reached by the yearly cycle, with round values for soil and rock, per square metre of land.](../../../figures/climate-science/climate-system-and-forcing/heat-capacity-and-response-time.svg)

Feedbacks reduce $\lambda$ and lengthen all these times. With $\lambda=1.2$, the illustrative value used in [climate models](../../geophysics/climate-and-energy/climate-models.md), they become about three times longer. The last row also hides a second delay, because the deep ocean is not well mixed. It exchanges water with the surface slowly, so its adjustment takes many centuries.

**Check against observation.** Between 2005 and 2019 the Earth gained about $0.9\unit{W/m^2}$, or $460\unit{TW}$. If the atmosphere alone took this up, it would warm by $0.9\times3.16\times10^7/1.02\times10^7\approx2.8\unit{K}$ per year. Nothing like that is seen. More than $90\,\%$ of the heat accumulated since 1970 has gone into the ocean, as [ocean heat uptake](../carbon-ocean-and-cryosphere/ocean-heat-uptake.md) describes.

## How the components interact

**Water.** The air holds about $12\,900\unit{km^3}$ of water, equal to a layer of $25\unit{mm}$ over the globe. A molecule stays there about 9 days on average. Dividing, precipitation must be about $2.8\unit{mm}$ per day, or one metre per year. Evaporating that water takes $2.5\times10^6\unit{J/kg}\times2.8\unit{kg\,m^{-2}\,day^{-1}}\approx81\unit{W/m^2}$, energy moved from the surface to the air. Mean residence times are about 3200 years in the ocean and 20 000 years in the Antarctic ice.

**Momentum and heat.** Winds drive surface currents, and sea-surface temperature in turn heats the air and shapes the winds. El Niño arises from this two-way coupling, which neither fluid would produce alone.

**Reflectivity.** Snow, ice and vegetation change the absorbed sunlight, which changes temperature and hence snow, ice and vegetation. The [ice–albedo feedback](../feedbacks-and-sensitivity/ice-albedo-feedback.md) is the best-known loop.

**Carbon.** Photosynthesis, respiration and exchange with surface waters move carbon quickly. Volcanic degassing, rock weathering and sedimentation move it on geological times.

What counts as external depends on the time scale. In a study of one century an ice sheet may be treated as fixed, while over a glacial cycle it is one of the main variables. Human activity is a part of the biosphere in one sense, but climate science normally treats its emissions as an external forcing.

## Common mistakes

- **Reading the residence time as the response time.** The first describes how long matter stays; the second how fast a temperature adjusts. They need not be similar.
- **Giving the system a single response time.** Surface temperature after a sudden forcing has a fast part, over years, and a slow one, over centuries.
- **Counting all the mass of the land.** Only the layer reached by conduction in the period considered takes part.
- **Judging importance by mass.** Carbon dioxide is a tiny part of the air, yet it is important to the radiation balance.

## Where it leads

[Energy balance models](../feedbacks-and-sensitivity/energy-balance-models.md) use the heat capacities of this page to follow temperature in time. [Internal climate variability](../variability-and-natural-forcing/internal-climate-variability.md) shows how a slow component turns random weather into slow fluctuations.
