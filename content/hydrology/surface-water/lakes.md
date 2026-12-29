---
id: hydrology/surface-water/lakes
title: "Lake hydrology"
summary: "Lake water balances, residence time, thermal stratification and seasonal turnover, and closed-basin lakes."
prerequisites: [hydrology/water-cycle/water-balance, fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification]
tags: [hydrology, lakes, limnology, stratification]
aliases: [idrologia dei laghi, limnologia fisica, stratificazione termica dei laghi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lake"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lake"
    license: "CC-BY-SA-4.0"
    note: "Global area, inputs and outputs, endorheic lakes, layers, holomictic and meromictic classes, density maximum near 4 °C."
  - title: "Lake stratification"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lake_stratification"
    license: "CC-BY-SA-4.0"
    note: "Layers, dimictic and polymictic lakes, slow heat diffusion, oxygen in the hypolimnion, effect of rising temperatures."
  - title: "Lake retention time"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lake_retention_time"
    license: "CC-BY-SA-4.0"
    note: "Definition as volume over flow, limits for stratified lakes, values for Como, Garda, Erie and Superior."
  - title: "Aral Sea"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aral_Sea"
    license: "CC-BY-SA-4.0"
    note: "Area, volume and salinity in 1960, 1990 and 1998, rates of level fall by decade, diverted flow."
---

A lake looks like water standing still, but it is water passing through. Streams, rain and groundwater bring it in; an outlet, evaporation and seepage take it away. The level tells which side is winning. Inside, the lake has a life of its own through the year: in many climates it splits in summer into a warm layer floating on a cold one, and mixes from top to bottom when the surface cools. How long water stays, and whether it is mixed, decide much of what happens to oxygen, nutrients and pollutants.

## The water balance of a lake

Lakes cover about $2.5\times10^6\unit{km^2}$, about $0.5\,\%$ of the Earth's surface or $1.7\,\%$ of the land. For a lake of volume $V$ and surface area $A$ the [water balance](../water-cycle/water-balance.md) reads

$$
\frac{\dd V}{\dd t} = Q_\text{in} - Q_\text{out} + (P - E)\,A + G ,
$$

where $Q_\text{in}$ and $Q_\text{out}$ are the stream flows, $P$ and $E$ the precipitation on the lake and the evaporation from it (a depth per unit time), and $G$ the net inflow of groundwater. If the level $h$ changes by $\dd h$, the volume changes by $\dd V = A(h)\,\dd h$. The function $A(h)$ comes from a survey of the bed.

Stream flows and level are measured directly. Evaporation has to be estimated ([evaporation from open water](../water-cycle/evaporation-from-open-water.md)), and $G$ is often found as what is left over, so it collects the errors of the other terms.

Lakes with an outlet regulate themselves. When the level rises, the outflow increases quickly, and the level settles again. This also makes a lake smooth the floods that pass through it ([flood routing](flood-routing.md)).

## Residence time

For a lake in a steady state, with total outflow $Q$ (evaporation included), the **residence time** is

$$
\tau = \frac VQ .
$$

It is the average time that water spends in the lake. If the lake is well mixed, it also sets the pace at which the lake cleans itself. Let a dissolved, inert pollutant have concentration $C$, and let its supply stop at $t = 0$. Assume that it leaves only with the outflow (evaporation is then negligible or left out of $Q$). The mass $VC$ decreases at the rate $QC$, so

$$
V\frac{\dd C}{\dd t} = -QC \quad\Longrightarrow\quad C(t) = C_0\,e^{-t/\tau} .
$$

After one residence time $37\,\%$ is left, and after three, $5\,\%$.

Listed values range from days to thousands of years: $2.6$ years for Lake Erie, $4.5$ for Lake Como, $27$ for Lake Garda and $191$ for Lake Superior. An inert pollutant would fall to $5\,\%$ in about $8$ years in Erie and nearly six centuries in Superior. These are idealised figures. Deep lakes are not well mixed, and part of the inflow may run straight to the outlet while deep water lingers. Substances that settle or decay disappear faster.

## Stratification and turnover

Fresh water is densest near $4^\circ\mathrm{C}$. Between $4$ and $20^\circ\mathrm{C}$ its density is given to within $0.06\unit{kg/m^3}$ by

$$
\rho(T) \approx 1000\left[1 - 7\times10^{-6}\,(T - 4)^2\right]\unit{kg/m^3},
$$

with $T$ in degrees Celsius. In summer the surface is warmed, and three layers form: the **epilimnion**, warm and stirred by the wind; the **metalimnion**, where the temperature falls rapidly with depth (the *thermocline*); and the **hypolimnion**, cold and quiet.

Why does the wind not mix it all? Take a layer of thickness $h_1$ and density $\rho_1$ above another with $h_2$ and $\rho_2 > \rho_1$, in a basin with vertical walls. Per unit area, with heights measured from the bed, the potential energy before mixing is

$$
W_0 = \rho_2g\,\frac{h_2^2}{2} + \rho_1g\,h_1\left(h_2 + \frac{h_1}{2}\right) .
$$

After complete mixing the mass $\rho_1h_1 + \rho_2h_2$ has its centre at half the total depth, so

$$
W_1 = (\rho_1h_1 + \rho_2h_2)\,g\,\frac{h_1 + h_2}{2} .
$$

Here the density of the mixture is taken as the average. Subtracting, the terms in $h_1^2$ and $h_2^2$ cancel and

$$
W_1 - W_0 = \tfrac12\,g\,(\rho_2 - \rho_1)\,h_1h_2 .
$$

**Example.** Let $10\unit{m}$ at $20^\circ\mathrm{C}$ lie on $20\unit{m}$ at $6^\circ\mathrm{C}$. The densities are $998.21$ and $999.97\unit{kg/m^3}$, a difference of $1.76$. The energy needed is $\tfrac12\times9.81\times1.76\times10\times20 = 1.7\times10^3\unit{J/m^2}$. That seems little, but only a small part of the wind's work reaches the thermocline. If the change occurs over $6\unit{m}$, the buoyancy frequency is $N = \sqrt{(9.81/999)(1.76/6)} = 0.054\unit{rad/s}$, a period of two minutes. This is a very stiff [stratification](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md), about four times that of the upper-ocean example on that page.

Heat crosses still water very slowly: molecular diffusion over one metre takes a month or more. In practice the layers last until the surface *cools*. To bring the $10\unit{m}$ layer from $20$ to $6^\circ\mathrm{C}$ it must lose $1000\times4186\times10\times14 = 5.9\times10^8\unit{J/m^2}$. At a net loss of $100\unit{W/m^2}$, a round value assumed here, this takes $68$ days. So summer layers persist into autumn. As the surface cools, the density contrast shrinks, sinking water deepens the upper layer, and finally one windy spell mixes the whole lake: the **turnover**.

![Schematic temperature profiles of a dimictic lake 30 metres deep. In summer a warm epilimnion lies above the metalimnion (shaded) and the cold hypolimnion; at turnover the column is uniform; under winter ice the coldest water is at the top](../../../figures/hydrology/surface-water/lake-seasonal-temperature-profiles.svg)

Below $4^\circ\mathrm{C}$ the order is reversed, and colder water floats. A lake that freezes is weakly stratified in winter and turns over again in spring. If it also stratifies in summer, it mixes twice a year and is **dimictic**. A **monomictic** lake mixes once a year, a **polymictic** one often, usually because it is shallow. **Meromictic** lakes never mix completely, in many cases because salty water lies at the bottom.

Density changes faster with temperature in warm water. From $24$ to $25^\circ\mathrm{C}$ it falls about ten times as much as from $5$ to $6^\circ\mathrm{C}$. Tropical lakes can therefore be stably layered with a difference of only a few degrees.

## Why mixing matters

Oxygen enters at the surface and is produced where there is light. In summer the hypolimnion is cut off from both, while organic matter sinking from [primary production](../../ecology/ecosystems-and-biosphere/primary-production.md) consumes its oxygen. In productive lakes it can become anoxic, and phosphorus is then released from the sediment. Turnover brings oxygen down and nutrients up. Studies of many lakes find that surfaces are warming faster than deep water, which strengthens and tends to prolong stratification, though the response varies with depth, clarity and wind.

## Closed-basin lakes

An **endorheic** lake has no outlet, so it loses water only by evaporation and seepage. If seepage is negligible, its budget is balanced mainly by a change of area. With inflow $I$ (streams and groundwater) and net evaporation $e = E - P > 0$, the steady area is

$$
A_* = \frac Ie .
$$

If $I = 2.0\unit{km^3/yr}$ and $e = 1.0\unit{m/yr}$, then $A_* = 2000\unit{km^2}$. A lasting fall of the inflow by $25\,\%$ shrinks the lake to $1500\unit{km^2}$. The adjustment takes time. For a small departure $\delta h$ of the level, linearising $A\,\dd h/\dd t = I - eA(h)$ gives a relaxation time $A/(eA')$, with $A' = \dd A/\dd h$. In a conical basin $A \propto h^2$, hence $A/A' = h/2$. A maximum depth of $30\unit{m}$ gives $15$ years. Closed lakes are thus slow recorders of climate, and old shorelines show past wet periods. Salt brought by rivers stays behind, which is why most of these lakes are saline.

The Aral Sea shows the mechanism at work. In 1960 it had $68\,000\unit{km^2}$, $1100\unit{km^3}$ and about $10\unit{g/L}$ of salt. Its rivers were then diverted for irrigation. From 1961 to 1970 the level fell by $0.20\unit{m}$ a year, a deficit of $0.20\unit{m}\times68\,000\unit{km^2} \approx 14\unit{km^3}$ a year. By 1998 the area had shrunk by $60\,\%$ and the volume by $80\,\%$. In 1990 the salinity was about $30\unit{g/L}$; if the salt had simply been conserved, the volume would have been a third of the original, $370\unit{km^3}$, consistent with the course of the shrinkage.

## Common mistakes

- **Treating residence time as the age of all the water.** It is an average, and a stratified lake contains water of very different ages.
- **Assuming that deep water is always at $4^\circ\mathrm{C}$.** In lakes whose surface never cools that far, the bottom is warmer.
- **Neglecting evaporation in the budget of a closed lake.** There it is the main outflow.
