---
id: oceanography/coasts-and-sea-ice/estuaries
title: "Estuaries"
summary: "Mixing of river and sea water, salt-wedge, partially mixed and well-mixed estuaries, and estuarine circulation."
prerequisites: [oceanography/seawater/seawater-composition-and-salinity, oceanography/waves-and-tides/ocean-tides]
tags: [estuary, estuarine-circulation, salt-wedge, stratification, tidal-mixing]
aliases: [estuari, circolazione estuarina, cuneo salino]
references:
  - title: "Estuary"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Estuary"
    license: "CC-BY-SA-4.0"
    note: "Definition, origin in the Holocene, types by geomorphology and by circulation, and the examples named for each type."
  - title: "Estuarine water circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Estuarine_water_circulation"
    license: "CC-BY-SA-4.0"
    note: "Water and salt budget, residence time, return of water with the tide, tidal flux 10-100 times the river flow, fjords and inverse estuaries."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Where a river reaches the sea, light fresh water meets heavy salt water. Left alone, the river water would spread over the sea water like oil. The tide does not leave it alone: it drags the whole mass back and forth over a rough bed and stirs it. An **estuary** is the place where this contest happens, and most of its physics follows from asking which side is winning.

A widely used definition is a semi-enclosed coastal body of water, freely connected to the open sea, in which sea water is measurably diluted by fresh water from the land. Most present estuaries are young. They formed when the rising sea flooded river valleys and glacial troughs, beginning roughly $10\,000$ to $12\,000$ years ago.

## River against tide

At $10\unit{^\circ C}$, water with a [salinity](../seawater/seawater-composition-and-salinity.md) of $35\unit{g/kg}$ is $27\unit{kg/m^3}$ denser than fresh water. The river therefore supplies stratification, and turbulence must do work against gravity to remove it.

Let $Q_r$ be the river discharge in $\mathrm{m^3/s}$, $h$ the depth, and $\Delta\rho$ the density difference between sea and river. Fresh water arrives as a thin surface layer. Spreading it evenly over the depth moves its mass deficit $\Delta\rho$ per unit volume down by $h/2$ on average. The power required is

$$
P_\text{mix} = \tfrac12\,\Delta\rho\,g\,h\,Q_r .
$$

The [tide](../waves-and-tides/ocean-tides.md) supplies power through friction on the bed. With a tidal current $U\cos\omega t$, a stress $\rho C_d u^2$ and a bed of area $WL$ (width times length), the mean dissipation is

$$
P_\text{tide} = \rho C_d U^3\,\overline{|\cos\omega t|^3}\;WL = \frac{4}{3\pi}\,\rho C_d U^3\,WL .
$$

Only a small part of $P_\text{tide}$ goes into mixing; nearly all ends as heat. What matters is the ratio

$$
\frac{P_\text{mix}}{P_\text{tide}} = \frac{3\pi}{8\,C_d}\,\frac hL\;\frac{(\Delta\rho/\rho)\,g\,Q_r}{W\,U^3} .
$$

The last fraction is, apart from the choice of tidal speed (often the root-mean-square value instead of the peak $U$), the *estuarine Richardson number*. A large value means a layered estuary, a small one a mixed estuary. The cube makes the tidal current by far the most sensitive factor.

**Example.** Take $Q_r=1000\unit{m^3/s}$, $h=10\unit{m}$, $W=2\unit{km}$, $L=50\unit{km}$, $\Delta\rho=24\unit{kg/m^3}$ and an assumed drag coefficient $C_d=0.0025$. Mixing needs $1.2\unit{MW}$. With $U=1\unit{m/s}$ the tide dissipates $109\unit{MW}$, so $1.1\%$ of it is enough. With $U=0.5\unit{m/s}$ the tide gives $13.6\unit{MW}$ and $8.7\%$ would be needed, more than bed turbulence usually delivers. The same estuary can thus be mixed at spring tides and stratified at neaps.

## The types

- **Salt wedge.** The river dominates and the tide is weak. Fresh water flows out over a tongue of sea water that thins landward. Shear at the sharp interface raises internal waves, which break and lift some salt into the upper layer. The process is related to the [Kelvin–Helmholtz instability](../../fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability.md). The Mississippi is the standard example.
- **Partially mixed.** Tidal turbulence exchanges water in both directions between the layers. Salinity increases gradually from surface to bottom as well as seaward, and a two-layer mean flow persists. Chesapeake Bay is an example.
- **Well mixed.** The tide removes the vertical gradient almost entirely, and salinity varies mainly along the estuary. The lower part of Delaware Bay is an example.
- **Fjord.** A deep basin behind a shallow sill. A brackish layer flows out at the surface, while the water below the sill may stay stagnant for a long time and lose its oxygen.
- **Inverse.** In dry climates evaporation exceeds river inflow, and salinity inside exceeds that of the sea. Spencer Gulf in South Australia is an example.

These are stages of a continuous range. One estuary may move from class to class with the season.

![Left: schematic salinity sections of three estuaries, river on the left and sea on the right; lines join equal salinities from 5 to 30 g/kg. Right: tidally averaged current in the example of the text, positive towards the sea. Dashed: circulation driven by the density gradient alone; solid: with a river flow of 2 cm/s added.](../../../figures/oceanography/coasts-and-sea-ice/estuary-types-and-circulation.svg)

## Why the bottom water flows inland

The most surprising feature of an estuary is its mean circulation. Averaged over the tide, water near the bed moves towards the land.

Let $x$ point seaward and $z$ upward, with $z=0$ at the surface. Suppose that the density is uniform in the vertical but grows seaward at a constant rate $\rho_x=\partial\rho/\partial x$. Let the mean surface have a slope $\eta_x$. Hydrostatic pressure gives

$$
\frac{\partial p}{\partial x} = \rho g\,\eta_x - g\,\rho_x\,z .
$$

Because $z$ is negative, the second term grows with depth and pushes landward. The first is uniform. The fresh end stands slightly higher, so $\eta_x<0$ and this term pushes seaward. The surface slope wins at the top and the density gradient at the bottom.

To find the current, balance this force with vertical friction, using a constant eddy viscosity $A$ in $\mathrm{m^2/s}$ and neglecting rotation, wind and acceleration:

$$
\rho A\,\frac{\partial^2u}{\partial z^2} = \rho g\,\eta_x - g\,\rho_x\,z .
$$

Require no stress at the surface, $\partial u/\partial z=0$ at $z=0$, and no slip at the bed, $u=0$ at $z=-h$. Integrating twice gives

$$
u = \frac{g\eta_x}{2A}\,(z^2-h^2) - \frac{g\rho_x}{6\rho A}\,(z^3+h^3) .
$$

For the density-driven part, impose zero net transport, $\int_{-h}^0u\,\dd z=0$. The two integrals are $-\tfrac23h^3$ and $\tfrac34h^4$, so $\eta_x=-\tfrac38\,h\rho_x/\rho$. Writing $\sigma=z/h$,

$$
u = \frac{g\,\rho_x h^3}{48\,\rho A}\,\left(1-9\sigma^2-8\sigma^3\right).
$$

At the surface the bracket is $1$ (seaward), at $\sigma=-0.75$ it is $-0.69$ (landward), and at the bed it is zero. River flow adds the seaward profile $\tfrac32u_r(1-\sigma^2)$, with $u_r$ its depth-averaged speed.

**Example.** Salinity rises by $30\unit{g/kg}$ over $60\unit{km}$ in water $10\unit{m}$ deep. With a contraction coefficient of $7.6\times10^{-4}$ per $\mathrm{g/kg}$, $\rho_x=3.9\times10^{-4}\unit{kg/m^4}$. For an assumed $A=0.002\unit{m^2/s}$ the surface speed is $3.9\unit{cm/s}$. The surface slope is $1.4\times10^{-6}$: only $9\unit{cm}$ over the whole estuary. These speeds are much smaller than tidal currents, yet they persist from tide to tide and decide where salt, mud and larvae go.

## The budget of water and salt

Two conservation laws give the exchange with the sea without any dynamics. Consider a steady state averaged over many tides, with no rain or evaporation. An upper layer leaves with flow $Q_1$ and salinity $S_1$; a lower layer enters with $Q_2$ and $S_2$. Then

$$
Q_1 = Q_2+Q_r,\qquad Q_1S_1 = Q_2S_2 ,
$$

and solving,

$$
Q_1 = \frac{S_2}{S_2-S_1}\,Q_r,\qquad Q_2=\frac{S_1}{S_2-S_1}\,Q_r .
$$

**Example.** For $Q_r=1000\unit{m^3/s}$, $S_1=25$ and $S_2=31\unit{g/kg}$, the outflow is $5170\unit{m^3/s}$ and the inflow $4170\unit{m^3/s}$. *Check:* $5167\times25=4167\times31$. The estuary pumps in four times as much sea water as the river supplies fresh water. As $S_1\to S_2$ the flows diverge: strong mixing requires strong exchange. As $S_1\to0$ the outflow is just the river.

The time needed to replace the fresh water in a volume $V$ with mean salinity $\overline S$ is $T=(V/Q_r)(1-\overline S/S_2)$. It controls how long pollutants and nutrients remain. Water that leaves on the ebb may return on the flood, so the true exposure can be longer.

## Measuring, and common mistakes

Salinity sections are taken with [CTD](../observing-and-climate/ctd-and-hydrographic-surveys.md) casts repeated through a tidal cycle, and currents with moored acoustic profilers. The mean exchange is hard to observe, because the flow through the mouth during a tide is often 10 to 100 times the river flow. A small error in the large oscillating flow ruins the small average.

- **Sampling once.** Salinity at a fixed point changes through the tide as the whole gradient moves past.
- **"The river pushes the sea out."** In a stratified or partially mixed estuary the river *draws in* sea water below.
- **Calling every river mouth an estuary of one type.** Discharge and spring-neap changes move the boundary.

Upstream, the same density contrast acts underground in [saltwater intrusion](../../hydrology/groundwater/saltwater-intrusion.md) into coastal aquifers. In deep or polluted estuaries, stratification cuts off the supply of [dissolved oxygen](../ocean-chemistry-and-life/dissolved-oxygen-in-the-ocean.md) to the bottom water.
