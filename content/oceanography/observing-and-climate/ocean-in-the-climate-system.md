---
id: oceanography/observing-and-climate/ocean-in-the-climate-system
title: "The ocean in the climate system"
summary: "The ocean's heat capacity, poleward heat transport, uptake of carbon and its role in setting climate timescales."
prerequisites: [oceanography/circulation/thermohaline-circulation, geophysics/climate-and-energy/earths-radiative-balance]
tags: [climate, heat-capacity, heat-transport, carbon-uptake, timescales]
aliases: [oceano e clima, ruolo dell'oceano nel sistema climatico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ocean heat content"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_heat_content"
    license: "CC-BY-SA-4.0"
    note: "Over 90 % of excess energy 1971-2018, 9.3 ZJ per year in 2003-2018, a third below 700 m by 2020, 30-40 % of sea-level rise 1900-2020 from expansion, carbon uptake tripled since the early 1960s."
  - title: "Atlantic meridional overturning circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atlantic_meridional_overturning_circulation"
    license: "CC-BY-SA-4.0"
    note: "Northward heat flow in the Atlantic, share up to 25 %, 4 to 10 C effect on north-western Europe, atmosphere carrying most heat, debated past weakening, projected weakening."
  - title: "Effects of climate change on oceans"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Effects_of_climate_change_on_oceans"
    license: "CC-BY-SA-4.0"
    note: "Uptake of about a quarter of human CO2 emissions, stratification and reduced mixing, assessment of 2021 that the overturning very likely weakens in this century."
---

Two towns at the same latitude, one on a western coast and one in the middle of a continent, receive the same sunlight. The first has mild winters and cool summers, the second freezes and bakes. The difference is the sea. It stores summer heat and gives it back in winter, and what it does for a town over a season it does for the planet over centuries.

The ocean acts on climate in three ways. It *stores* heat, which slows every change. It *moves* heat, which makes the high latitudes warmer than their own sunlight would. And it *absorbs* carbon dioxide, which changes the greenhouse effect itself. Each of the three depends on how fast surface water is exchanged with the deep, partly through the [thermohaline circulation](../circulation/thermohaline-circulation.md).

## A reservoir a thousand times larger than the air

The heat capacity per unit area of a layer of water of depth $h$ is $\rho c_ph$. With $\rho=1025\unit{kg/m^3}$, $c_p=3990\unit{J/(kg\,K)}$, a mean depth of $3700\unit{m}$ and a sea covering $71\%$ of the globe, the average over the Earth's surface is

$$
C_\text{ocean} = 0.71\times1025\times3990\times3700 = 1.07\times10^{10}\unit{J\,m^{-2}\,K^{-1}} .
$$

The mass of air above a square metre is $p_\text{s}/g$. With $c_{p,\text{air}}=1004\unit{J/(kg\,K)}$,

$$
C_\text{air} = \frac{p_\text{s}}{g}\,c_{p,\text{air}} = \frac{1.013\times10^5}{9.81}\times1004 = 1.04\times10^7\unit{J\,m^{-2}\,K^{-1}} .
$$

The ratio is about $1000$. The whole atmosphere is matched by the top $3.6\unit{m}$ of the sea.

Observations agree with this. More than $90\%$ of the energy gained by the climate system between 1971 and 2018 is in the ocean. The details are in [ocean heat uptake](../../climate-science/carbon-ocean-and-cryosphere/ocean-heat-uptake.md).

## How heat capacity sets the response

Let $T$ be a small departure of surface temperature from equilibrium, $F$ a change in the energy supply in $\mathrm{W/m^2}$, and $\lambda T$ the extra loss that a warmer surface has, with $\lambda$ the feedback parameter. If a layer of heat capacity $C$ takes part,

$$
C\,\frac{\dd T}{\dd t} = F-\lambda T .
$$

Consider a periodic supply $F=F_0\cos\omega t$, with $\omega=2\pi/P$, and try $T=A\cos(\omega t-\varphi)$. The cosine and sine parts must balance separately:

$$
\lambda A = F_0\cos\varphi,\qquad \omega CA = F_0\sin\varphi .
$$

Squaring and adding, and then dividing, we find

$$
A = \frac{F_0}{\sqrt{\lambda^2+\omega^2C^2}},\qquad \tan\varphi = \frac{\omega C}{\lambda}.
$$

There are two regimes. Slow changes, $\omega C\ll\lambda$, reach the full equilibrium $F_0/\lambda$. Fast ones, $\omega C\gg\lambda$, are reduced to $F_0/(\omega C)$ and lag by a quarter of a period. The boundary is the time constant $\tau=C/\lambda$. With $\lambda=1.2\unit{W\,m^{-2}\,K^{-1}}$ as in the page on [climate models](../../geophysics/climate-and-energy/climate-models.md), $\tau$ is $0.27$ years for the air alone, $5.4$ years for a mixed layer of $70\unit{m}$ over $71\%$ of the globe, and $280$ years for the whole ocean.

**Worked example: the seasons at sea.** In middle latitudes suppose that the net supply of heat swings by $\pm100\unit{W/m^2}$ over the year, a round value, above a mixed layer of $50\unit{m}$. With $\omega=1.99\times10^{-7}\unit{s^{-1}}$, $\omega C = 41\unit{W\,m^{-2}\,K^{-1}}$. This is far larger than $\lambda$, so

$$
A \approx \frac{100}{41}\unit{K} = 2.4\unit{K},
$$

and the maximum comes almost three months after the peak of the supply. **Check:** the sea is indeed warmest in late summer, not at the solstice, and its annual range is a few kelvins, while continents at the same latitude swing by tens. Soil conducts poorly, so only its top few metres take part.

![Amplitude of the temperature response to a periodic forcing of 1 watt per square metre, against the period, for three heat capacities: the atmosphere alone, a mixed layer of 70 metres and the whole ocean. The dotted line is the equilibrium response. Calculated with the formula of the text](../../../figures/oceanography/observing-and-climate/response-against-period.svg)

The real ocean lies between the last two cases. The mixed layer follows within years, and the deep water exchanges heat with it slowly. This produces a fast and a slow stage of warming. It also means that at any time during a rising forcing the surface lags behind its equilibrium value.

## Carrying heat towards the poles

The tropics absorb more sunlight than they emit as infrared, and the polar regions emit more than they absorb. Air and sea carry the difference, which the global mean of [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) does not show. Consider an ocean section at constant latitude. The heat crossing it per second is $\rho c_p\iint v\,\Theta\,\dd x\,\dd z$, with $v$ the northward velocity and $\Theta$ the temperature. If the net volume crossing is zero, the zero of the temperature scale drops out. If a volume $\Psi$ per second goes north at mean temperature $\Theta_1$ and the same volume returns at $\Theta_2$,

$$
Q = \rho c_p\Psi\,(\Theta_1-\Theta_2).
$$

A current therefore carries heat only when the return flow has a different temperature. This is why the [overturning](../circulation/atlantic-meridional-overturning-circulation.md), with warm water above and cold water below, is so effective. For $\Psi=17\times10^6\unit{m^3/s}$ and a difference of $15\unit{K}$, the figures used in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md), $Q=1.0\times10^{15}\unit{W}$, one petawatt.

Is a petawatt much? The part of the globe north of $45^\circ$ has an area $2\pi R^2(1-\sin45^\circ) = 7.5\times10^{13}\unit{m^2}$. If all this heat were released there, it would supply $14\unit{W/m^2}$, more than three times the forcing of a doubling of carbon dioxide, and more in the North Atlantic, where it is concentrated.

The effect must not be overstated. Most of the poleward heat is carried by the atmosphere, and the share of the Atlantic overturning is put at up to a quarter of the total for the northern hemisphere. North-western Europe is thought to be $4$ to $10\unit{^\circ C}$ warmer, depending on the place, than it would be without that circulation. The contrast with the same latitudes in America is larger, but much of it is due to the path of the winds.

## Taking up carbon

The ocean absorbs roughly a quarter of the carbon dioxide emitted by human activity ($29\%$ in 2015–2024, according to the [global carbon budget](../../climate-science/carbon-ocean-and-cryosphere/global-carbon-budget.md)), and the yearly amount roughly tripled between the early 1960s and the late 2010s. Two steps are involved, and the slower one decides.

**Chemistry.** Dissolved carbon dioxide reacts with carbonate ions to form bicarbonate, so sea water holds far more carbon than the gas alone. The reserve of carbonate is limited, however. When the partial pressure of $\mathrm{CO_2}$ rises by a small fraction $\delta$, total dissolved carbon rises only by $\delta/R$, where $R$ is the [Revelle factor](../ocean-chemistry-and-life/ocean-carbon-pumps.md), observed between $8$ and $13$.

**Mixing.** How much an ocean layer takes therefore depends on its volume. A round budget, with $R=10$:

- the atmosphere at $280$ parts per million held $590\unit{Pg}$ of carbon ($1\unit{Pg}=10^{15}\unit{g}$);
- a mixed layer of $70\unit{m}$, with $2.0\times10^{-3}\unit{mol/kg}$, holds $620\unit{Pg}$;
- the whole ocean holds about $38\,000\unit{Pg}$.

Add a small amount of carbon and let air and sea reach equilibrium. The amounts gained are in the ratio $(620/10):590 = 0.105$ for the mixed layer, which so takes about $10\%$ of the addition. For the whole ocean the ratio is $3800:590=6.4$, and the share is $87\%$. This budget leaves out the land. In 2015–2024 the ocean took $3.2$ and the air $5.6\unit{Pg}$ of carbon per year, so the observed share of the ocean in what the two received was $36\%$, between the two limits. On a time scale of decades the added carbon has reached the upper ocean but not all the deep. The remainder will follow over centuries. This estimate holds for small additions; for large ones $R$ grows and the share falls. The process also lowers the pH, which is *ocean acidification*.

## Timescales, and what may change

| Part of the ocean | Time to respond | What it controls |
| --- | --- | --- |
| Mixed layer | months to years | seasons, early warming |
| Thermocline | years near the equator, decades elsewhere | [El Niño](../circulation/el-nino-and-la-nina.md), heat and carbon uptake |
| Deep water | centuries to millennia | final warming, final share of carbon |

The deep value can be estimated: a volume of $1.3\times10^{18}\unit{m^3}$ renewed at $17$ to $34\times10^6\unit{m^3/s}$ takes $1200$ to $2500$ years.

Warm water also expands. The gain of $9.3\times10^{21}\unit{J}$ per year observed in 2003-2018, with an expansion coefficient of $1.7\times10^{-4}\unit{K^{-1}}$, raises the sea by $1.1\unit{mm}$ per year. This is about a third of the observed rate, in line with the $30$ to $40\%$ found for 1900-2020.

The three roles are connected. Warming from above makes the ocean more stratified and hinders the exchange with the deep, which reduces the uptake of both heat and carbon. Warmer water also dissolves less gas. Projections assessed in 2021 find it very likely that the Atlantic overturning will weaken in this century. Whether it has already weakened is debated, because direct measurements are short.

## Common mistakes

- **"The ocean cancels the warming."** It delays it. Heat capacity does not appear in the equilibrium value $F/\lambda$.
- **"The Gulf Stream alone keeps Europe warm."** Winds and stored summer heat matter as well, and part of the current is driven by wind and would exist without sinking.
- **"The ocean will always take a quarter of the emissions."** That fraction depends on how fast emissions grow and on the state of the ocean.
