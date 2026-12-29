---
id: hydrology/water-cycle/snow-hydrology
title: "Snow hydrology and snowmelt"
summary: "Snowpack accumulation and properties, the snowmelt energy balance, degree-day models and snow-fed river regimes."
prerequisites: [hydrology/water-cycle/water-balance, meteorology/atmosphere/surface-energy-balance]
tags: [hydrology, snow, snowmelt, energy-balance]
aliases: [idrologia nivale, fusione nivale, equivalente in acqua della neve]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Snowmelt"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Snowmelt"
    license: "CC-BY-SA-4.0"
    note: "Energy fluxes of a snowpack and their usual signs, snow emissivity 0.97 to 1.0, earlier melt in northern Alaska, Red River flood of 1997."
  - title: "Snow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Snow"
    license: "CC-BY-SA-4.0"
    note: "Density 0.1 to 0.8 g/cm3, settling to 30% and 50% of water, definition of snow water equivalent, degree-day and energy models, rivers, remote sensing."
  - title: "Albedo"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Albedo"
    license: "CC-BY-SA-4.0"
    note: "Snow albedo: up to 0.9 when fresh, about 0.4 when melting, down to 0.2 when dirty."
---
Rain can reach a river within hours or days. Snow can wait for months. A snow-covered mountain is a reservoir without a dam: it fills in winter, when little water is needed, and empties in spring and early summer. Two questions follow. How much water is stored? And how fast will it be released? The first is a matter of weighing the snow, the second of counting the energy that reaches it, because every kilogram of ice needs a fixed amount of heat to melt.

## How much water is in the snow

Depth alone does not tell. Snow is a mixture of ice, air and sometimes liquid water, with a density between about $100$ and $800\ \mathrm{kg/m^3}$. The useful quantity is the **snow water equivalent**, SWE: the depth of water that would remain if the snow melted completely. For depth $d$ and mean density $\rho_s$,

$$
\mathrm{SWE} = d\,\frac{\rho_s}{\rho_w} ,
$$

with $\rho_w = 1000\ \mathrm{kg/m^3}$. A pack $1.5\ \mathrm{m}$ deep with $\rho_s = 300\ \mathrm{kg/m^3}$ holds $450\ \mathrm{mm}$ of water.

Fresh snow settles under its own weight, and its crystals become rounder and bond together. A seasonal pack may reach about 30% of the density of water in this way. Melting and refreezing take it further, to about 50% by late spring. The depth can therefore fall while the SWE stays the same.

The mass balance of the pack is the [water balance](water-balance.md) with its own terms: snowfall and rain held in the pore space add mass; melt that drains away, evaporation, *sublimation* (ice passing directly to vapour) and wind transport remove it. Wind and slope aspect make the store very uneven, so one measurement point can misrepresent a valley.

## Ripening, then melting

A cold pack does not release water as soon as the air warms. It passes through three stages.

1. **Warming.** The whole pack must reach $0\ ^\circ\mathrm{C}$. The heat needed is its **cold content**.
2. **Ripening.** The first meltwater is held between the grains by [capillarity](../../fluid-dynamics/fluid-statics/capillarity.md).
3. **Output.** Once the pores hold all they can, further melt drains out at the base.

The cold content is small compared with the heat of melting. For $400\ \mathrm{mm}$ of SWE, that is $400\ \mathrm{kg/m^2}$, at $-8\ ^\circ\mathrm{C}$, with the specific heat of ice $2100\ \mathrm{J/(kg\,K)}$, it is $2100\times400\times8 = 6.7\ \mathrm{MJ/m^2}$. Melting the same pack takes $334\ \mathrm{kJ/kg}\times400\ \mathrm{kg/m^2} = 134\ \mathrm{MJ/m^2}$, twenty times more.

## The energy balance of melting

At $0\ ^\circ\mathrm{C}$ the snow cannot become warmer, so any net gain of energy goes into melting. With all fluxes in $\mathrm{W/m^2}$, positive towards the snow,

$$
Q_M = (1-\alpha)S + L_\downarrow - L_\uparrow + Q_H + Q_E + Q_G + Q_R .
$$

Here $S$ is incoming sunlight and $\alpha$ the albedo; $L_\downarrow$ and $L_\uparrow$ are infrared radiation from the air and from the snow; $Q_H$ is sensible heat from the air; $Q_E$ is latent heat, positive when vapour condenses on the snow; $Q_G$ comes from the ground and $Q_R$ from rain. This is the [surface energy balance](../../meteorology/atmosphere/surface-energy-balance.md) with melting added.

A flux $Q_M$ melts a mass $Q_M/L_f$ per unit area and time, with $L_f = 334\ \mathrm{kJ/kg}$ the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) of fusion. As a depth of water, the melt rate is

$$
M = \frac{Q_M}{\rho_w L_f} .
$$

Over a day, $1\ \mathrm{W/m^2}$ gives $86\,400/334\,000 = 0.26\ \mathrm{mm}$.

**Worked example.** A spring day has mean sunlight $S = 200\ \mathrm{W/m^2}$ and air at $5\ ^\circ\mathrm{C}$. Assume a sky emissivity of $0.80$ and a snow emissivity of $0.98$, inside the range $0.97$ to $1.0$ given for snow.

- Infrared from the air: $0.80\,\sigma(278.15)^4 = 272\ \mathrm{W/m^2}$.
- Infrared leaving the snow, including the 2% reflected: $309 + 5 = 315\ \mathrm{W/m^2}$, after rounding at the end. The net is $-43\ \mathrm{W/m^2}$.
- Sensible heat, with aerodynamic resistance $100\ \mathrm{s/m}$ and $\rho c_p = 1296\ \mathrm{J/(m^3\,K)}$: $1296\times5/100 = 65\ \mathrm{W/m^2}$.
- Let the vapour pressure of the air equal that of the snow surface ($611\ \mathrm{Pa}$, a relative humidity near 70%), so $Q_E = 0$. Neglect ground heat and rain.

With old snow, $\alpha = 0.40$, sunlight adds $120\ \mathrm{W/m^2}$ and $Q_M = 142\ \mathrm{W/m^2}$: $37\ \mathrm{mm}$ of water in a day. With fresh snow, $\alpha = 0.80$, it adds $40$, $Q_M = 62\ \mathrm{W/m^2}$, and the melt is $16\ \mathrm{mm}$. A light snowfall in spring can more than halve the melt under the same sky.

**What rain does.** The heat carried by $50\ \mathrm{mm}$ of rain at $10\ ^\circ\mathrm{C}$ melts only $50\times4186\times10/334\,000 = 6\ \mathrm{mm}$. Condensation is more effective: each millimetre of vapour condensing on the snow releases enough heat to melt about $2500/334 = 7.5\ \mathrm{mm}$. Large melt in warm, humid, windy storms therefore comes mainly from the air, and the rain itself adds its own volume.

## Degree-day models

Radiation, wind and humidity are seldom measured in mountains; temperature often is. The **degree-day** method assumes that daily melt is proportional to the excess of mean air temperature $T$ over a threshold $T_0$, usually near $0\ ^\circ\mathrm{C}$:

$$
M = f_m\,\max(T - T_0,\,0) ,
$$

with the melt factor $f_m$ in $\mathrm{mm\,{}^\circ C^{-1}\,day^{-1}}$.

Why can this work? Two of the fluxes grow almost linearly with air temperature. In the example, sensible heat grows by $13\ \mathrm{W/m^2}$ per degree, and infrared from the air by $4\times0.80\,\sigma T^3 \approx 3.7$. Together, $16.7\ \mathrm{W/m^2}$ per degree would melt $16.7\times0.26 = 4.3\ \mathrm{mm}$ per degree and day. Sunlight does not depend directly on air temperature, so it is hidden inside a calibrated factor. In the two cases above, dividing the melt by $5\ ^\circ\mathrm{C}$ gives apparent factors of $7.3$ and $3.2$. A melt factor is thus a property of the site and season, not a constant of nature. It tends to rise in spring, as the sun climbs and the snow darkens.

## Rivers fed by snow

![Schematic calculation with a degree-day model: 3 millimetres of precipitation every day, melt factor 4 millimetres per degree and day, a 9 degree seasonal amplitude, and annual means of 7 and 0.5 degrees Celsius at 1000 and 2000 metres. Left: at 1000 metres the store peaks at 237 millimetres in late February; at 2000 metres it peaks at 531 in mid April and is gone in late May. Right: rain plus melt per month, October to September](../../../figures/hydrology/water-cycle/snowpack-and-outflow-at-two-altitudes.svg)

In this model both sites receive the same $1095\ \mathrm{mm}$ in a year, spread evenly. At $2000\ \mathrm{m}$ nothing leaves from November to March, and $540\ \mathrm{mm}$, half of the year's water, leaves in May. This is a **snow-fed** (nival) regime: low flow in winter and one spring peak. A real basin covers many altitudes, whose melt periods follow each other, so its peak is broader. Melt also varies through the day, and small mountain streams rise and fall with it.

The Colorado River, for example, receives much of its water from the snowpack of the Rocky Mountains. Where the snow thaws upstream while the river downstream is still frozen, ice can dam the flow and worsen flooding, a danger on the north-flowing Red River, which had a famous snowmelt flood in 1997.

If warming turns snowfall into rain and brings melt forward, the same annual precipitation gives more flow in winter and less in summer. Earlier melt has been observed in several regions. In northern Alaska, the melt date had advanced by 8 days between the mid-1960s and 2002.

## Measurement and common mistakes

Observers weigh a core of snow taken with a tube, or let the pack press on a *snow pillow*. Satellites map the snow-covered area in visible and infrared light when clouds permit. Passive microwave sensors see through clouds and give estimates of SWE.

- **Reading depth as water.** A pack that sinks may only be getting denser.
- **Expecting melt whenever $T > 0\ ^\circ\mathrm{C}$.** A cold pack must ripen first. Conversely, strong sun can melt snow in air slightly below zero.
- **Carrying a melt factor to another place.** Forest, slope and latitude change the radiation that it hides.

Meltwater leaving the pack then meets the ground, where [infiltration](../surface-water/infiltration.md) decides its next step.
