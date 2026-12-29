---
id: meteorology/general-circulation/poleward-energy-transport
title: Poleward energy transport
summary: Why the tropics absorb more sunlight than they radiate away while the polar regions do the opposite, how large the resulting poleward flow of energy is, and how the atmosphere and ocean share the job of carrying it.
prerequisites: [geophysics/climate-and-energy/earths-radiative-balance]
tags: [meteorology, climate, general-circulation, energy-budget, oceanography]
aliases: [trasporto meridiano di energia, trasporto di calore verso i poli]
references:
  - title: "EOS 314 Physical Oceanography, chapter 3: Surface fluxes"
    author: Klymak
    url: https://github.com/jklymak/Eos314Text/blob/main/Chap03Fluxes.tex
    license: CC-BY-4.0
    note: Checked that the ocean gains heat near the equator and loses it at high latitudes, carries roughly 30 per cent of the poleward transport, and the box method of integrating surface fluxes.
  - title: "The Seasons (Astronomy 2e, Earth, Moon, and Sky)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59785/index.cnxml
    license: CC-BY-4.0
    note: Checked the 23.5 degree tilt of Earth's axis used to compute the annual-mean insolation.
  - title: "The Climate Laboratory: Heat transport"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/heat-transport.ipynb
    license: CC-BY-4.0
    note: Checked the band budget for northward transport, the moist static energy, and a total transport of 5 to 6 PW peaking near 35 degrees, where absorbed and outgoing radiation balance.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Averaged over the globe and over many years, Earth emits as much infrared radiation as the sunlight it absorbs, as [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) explains. That balance does not hold latitude by latitude. Near the equator the Sun is high all year and the ground and air absorb far more sunlight than they radiate away; near the poles the Sun is low or absent for months and the emitted infrared exceeds the absorbed sunlight. If nothing moved energy between latitudes, the tropics would heat up and the polar regions would cool until each column balanced on its own, with an equator-to-pole contrast far larger than the one we live with. Instead the atmosphere and the ocean carry a steady flow of energy poleward, a few petawatts in each hemisphere. That flow is the reason the general circulation exists, and its weather systems are the means by which much of it is delivered.

## Why the budget is unbalanced

The sunlight reaching the top of the atmosphere at latitude $\varphi$, averaged over a day, depends on the Sun's declination $\delta$ and on the length of the day. With $h_0$ the hour angle of sunset, given by $\cos h_0 = -\tan\varphi\tan\delta$, integrating the cosine of the solar zenith angle from sunrise to sunset gives the daily mean

$$
\bar Q = \frac{S}{\pi}\left(h_0\sin\varphi\sin\delta + \cos\varphi\cos\delta\sin h_0\right),
$$

with $S$ the solar constant. Averaging over a year, with the declination swinging between $\pm23.5^\circ$ because of the tilt of Earth's axis, gives about $415\unit{W/m^2}$ at the equator and $172\unit{W/m^2}$ at the poles for $S = 1361\unit{W/m^2}$. The poles receive less than half of the equatorial value, not nothing, because the summer half-year of continuous daylight partly makes up for the polar night.

Two further effects sharpen the contrast in absorbed energy. The albedo rises towards the poles, where snow, sea ice and low sunlight angles reflect more. The outgoing infrared, on the other hand, varies much less with latitude than the absorbed sunlight, because it depends on the temperature of the emitting layers and on cloud tops and humidity, which differ between equator and pole by tens of per cent rather than by factors of several. The result is a net gain of energy at low latitudes and a net loss at high latitudes; in the idealised calculation below the change of sign falls near $37^\circ$.

## From net radiation to transport

Let $R(\varphi)$ be the long-term mean net downward radiation at the top of the atmosphere per unit area, and let $T(\varphi)$ be the total northward energy transport across the latitude circle at $\varphi$, carried by air and water together. In a steady state the energy entering a thin band between $\varphi$ and $\varphi + \dd\varphi$ through radiation must leave through the change in transport. The band has area $2\pi a^2\cos\varphi\,\dd\varphi$, with $a$ the Earth's radius, so

$$
\frac{\dd T}{\dd\varphi} = 2\pi a^2\cos\varphi\,R(\varphi),\qquad T(\varphi) = 2\pi a^2\int_{-\pi/2}^{\varphi} R(\varphi')\cos\varphi'\,\dd\varphi' .
$$

The transport vanishes at the South Pole, where nothing crosses, and must vanish again at the North Pole; that requires the global mean of $R$ to be zero, which is the global balance. The same box-by-box bookkeeping is used for the ocean alone, with surface heat fluxes in place of $R$. The transport is largest where $R$ changes sign, at the latitude where bands stop gaining and start losing energy.

![Top: annual-mean absorbed sunlight for an idealised Earth with uniform albedo 0.30 (solid), peaking at the equator, against a uniform outgoing infrared flux of 238 W per square metre (dashed). Bottom: the northward energy transport that balances them, zero at both poles and reaching about 5.5 PW near 37 degrees, northward in the north and southward in the south.](../../../figures/meteorology/general-circulation/insolation-and-transport.svg)

The figure takes an extreme but instructive case: uniform albedo and an outgoing infrared that is the same everywhere, which is what a planet with perfectly efficient transport and a uniform temperature would emit. The peak transport is $5.5\unit{PW}$ ($1\unit{PW} = 10^{15}\unit{W}$) near $37^\circ$. The real planet has a higher polar albedo, which increases the required transport, and a warmer, more strongly emitting tropics, which decreases it; the two effects partly cancel, so the idealised number should be read as an order of magnitude for the real transport, not as a measurement. It happens to lie close to the 5 to 6 PW, peaking near $35^\circ$, that a comprehensive climate model gives.

## Worked example: a two-box Earth

Split each hemisphere at $30^\circ$. Because the area of a cap is proportional to $1 - \sin\varphi$ and $\sin30^\circ = 0.5$, the band from the equator to $30^\circ\mathrm{N}$ covers exactly half of the hemisphere, an area $\pi a^2 = \pi\times(6.371\times10^{6}\unit{m})^2 = 1.275\times10^{14}\unit{m^2}$. Averaging the annual-mean insolation over this band gives $399\unit{W/m^2}$, against a global mean of $340\unit{W/m^2}$, which is $S/4$. With albedo $0.30$ the band absorbs $0.70\times399 = 279\unit{W/m^2}$, while it emits the global mean absorbed flux, $0.70\times340 = 238\unit{W/m^2}$, in the uniform-emission limit. The surplus is $41\unit{W/m^2}$, and over the band's area it amounts to

$$
41.2\unit{W/m^2}\times1.275\times10^{14}\unit{m^2} = 5.3\times10^{15}\unit{W} = 5.3\unit{PW},
$$

which must cross $30^\circ\mathrm{N}$ northward, close to the curve in the figure.

What does $5.3\unit{PW}$ mean locally? The latitude circle at $30^\circ$ has length $2\pi a\cos30^\circ = 3.47\times10^{7}\unit{m}$, so the transport is $1.5\times10^{8}\unit{W}$ for each metre of the circle. If the atmosphere carried it all as sensible heat through its full mass per unit area, $p_s/g \approx 10^{4}\unit{kg/m^2}$, the required correlation between northward wind $v$ and temperature $T$ would be $\overline{vT} = 1.5\times10^{8}/(10^{4}\times1004) \approx 15\unit{K\,m/s}$: for instance, poleward winds of $3\unit{m/s}$ in air $5\unit{K}$ warmer than average, matched by equal equatorward winds in colder air. These figures are illustrative, but they are the size of the temperature and wind fluctuations of mid-latitude weather systems.

## How the atmosphere and the ocean carry it

The quantity the atmosphere transports is the *moist static energy*, $h = c_pT + gz + Lq$, the sum of enthalpy, potential energy and the latent heat of the water vapour, with $q$ the specific humidity. Each term can be moved by the zonal-mean overturning (the Hadley cell in the tropics) or by *eddies*, the travelling cyclones and anticyclones and stationary waves of middle latitudes. In the Hadley cell, air moves poleward high up, where $gz$ is large, and returns near the surface, where $Lq$ is large; these two contributions largely offset each other, so the net export of energy by the cell is much smaller than either. Poleward of about $30^\circ$ the eddies dominate: warm, moist air streams poleward ahead of cyclones and cold, dry air returns behind them.

The ocean gains heat at the surface in the tropics and loses it at high latitudes, especially where cold, dry winds blow over warm western boundary currents. It carries roughly $30\%$ of the total poleward transport, with the atmosphere carrying the rest, according to the estimates summarised in Klymak's oceanography notes. Direct ocean estimates scatter widely, which shows how hard the measurement is. The Atlantic is unusual: its overturning circulation carries heat northward at all latitudes, even in the South Atlantic.

## Checks and limits

The transport formula passes two tests. Dimensionally, $a^2R$ is $\mathrm{m^2\times W/m^2 = W}$. And if $R$ were zero everywhere, as on a planet whose every column were in radiative balance, $T$ would vanish. The idealised curve is antisymmetric about the equator because the annual-mean sunlight is symmetric; the real transport is not, because the hemispheres differ in land, ice and ocean circulation, and a small net energy flux crosses the equator. A further limit is the steady-state assumption: the present imbalance of about $1\unit{W/m^2}$ in the global mean, discussed on the radiative-balance page, is small compared with the latitudinal differences of tens of watts per square metre that drive the transport.

## Common misconceptions

The poles are not cold because they are farther from the Sun; the low Sun spreads its beam over a larger area and passes through more air. The winds and currents do not transport heat "because hot air rises": vertical convection redistributes heat in the column, while the poleward transport is a horizontal flow driven by the pressure differences that the heating contrast creates. And the ocean currents are not the main carrier of heat to high latitudes overall: with roughly $30\%$ of the total, the ocean carries the smaller share, and the atmosphere the larger.

## Connections

The radiation terms come from [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md), and the ocean's part relies on the circulation described in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md). The atmospheric part is the subject of later pages: the mean overturning in *Hadley, Ferrel and polar cells*, the eddies that grow by *baroclinic instability*, and the westerly *jet streams* that steer them. [Climate models](../../geophysics/climate-and-energy/climate-models.md) must reproduce this transport to get the equator-to-pole temperature contrast right.
