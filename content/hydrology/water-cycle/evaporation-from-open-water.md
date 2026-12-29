---
id: hydrology/water-cycle/evaporation-from-open-water
title: "Evaporation from open water"
summary: "Physics of evaporation, the energy balance and mass transfer methods, the Penman equation and evaporation pans."
prerequisites: [hydrology/water-cycle/water-balance, thermodynamics/temperature-and-heat/latent-heat]
tags: [hydrology, evaporation, surface-energy-balance]
aliases: [evaporazione da specchi liquidi, formula di Penman, evaporimetro]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Penman equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Penman_equation"
    license: "CC-BY-SA-4.0"
    note: "The equation (Penman 1948), Shuttleworth's version with its wind function and units, and the fit used for the saturation vapour pressure."
  - title: "Psychrometric constant"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Psychrometric_constant"
    license: "CC-BY-SA-4.0"
    note: "Definition from specific heat, pressure, latent heat (2.45 MJ/kg) and the ratio 0.622."
  - title: "Pan evaporation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pan_evaporation"
    license: "CC-BY-SA-4.0"
    note: "Class A pan dimensions and procedure, factors 0.75 and 0.8, reasons for the difference from lakes, trends in pan records."
---

A puddle disappears on a dry, windy day although nothing has boiled. At any temperature some molecules at the surface of the water have enough energy to escape, and others return from the air. **Evaporation** is the net loss, and it needs two things at once. Energy must be supplied, since the escaping molecules carry away latent heat. And the vapour must be removed, or the air above the water saturates and as many molecules come back as leave. Each requirement gives a method for calculating evaporation. Penman's achievement in 1948 was to combine them, so that the hardest quantity to measure, the temperature of the water surface, drops out.

## Vapour transfer

Let $e_s(T)$ be the saturation vapour pressure at temperature $T$. It increases steeply with $T$, following the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md). In a very thin layer touching the water, the air is practically saturated at the surface temperature $T_s$, so its vapour pressure is $e_s(T_s)$. Higher up, at a standard height, the vapour pressure is $e_a$. Turbulence carries vapour from the larger value to the smaller at a rate roughly proportional to the difference:

$$
\lambda E = f(u)\,\left[e_s(T_s) - e_a\right] .
$$

This is the **mass transfer** or Dalton-type equation. $E$ is the evaporation rate as a mass per unit area and time; since $1\unit{kg/m^2}$ of water is a layer of $1\unit{mm}$, it is quoted in $\mathrm{mm/day}$. The latent heat is $\lambda = 2.45\unit{MJ/kg}$ near $20\unit{^\circ C}$, and $f(u)$ is an empirical function that grows with the wind speed $u$. Note that evaporation depends on the vapour pressure of the *water's* temperature, not on the relative humidity alone: warm water evaporates even into saturated cooler air, which is how steam fog forms.

The method needs $T_s$ and a wind function valid for the site, and small errors in $T_s$ matter.

## Energy balance

Consider a water body of unit area for one day or longer. The net radiation $R_n$, absorbed minus emitted, is shared among evaporation, sensible heat $H$ passed to the air, and heat $G$ stored in the water:

$$
R_n = \lambda E + H + G .
$$

Heat carried by inflowing water is neglected. The sensible heat is transported by the same turbulent eddies as the vapour, so it has the same wind function:

$$
H = \gamma\,f(u)\,(T_s - T_a), \qquad \gamma = \frac{c_p\,p}{0.622\,\lambda} .
$$

Here $T_a$ is the air temperature, $c_p$ the specific heat of air, $p$ the atmospheric pressure, and $0.622$ the ratio of the molar masses of water and dry air. The factor $\gamma$, about $0.067\unit{kPa/K}$ at sea level, is the **psychrometric constant**. It appears because a vapour pressure $e$ corresponds to a mass of vapour $0.622\,e/p$ per mass of air. Dividing the two fluxes eliminates the wind:

$$
B = \frac{H}{\lambda E} = \gamma\,\frac{T_s - T_a}{e_s(T_s) - e_a} ,
\qquad
E = \frac{R_n - G}{\lambda(1 + B)} .
$$

$B$ is the **Bowen ratio**. With temperatures and vapour pressures measured at two levels, this gives evaporation without any wind function. For a deep lake $G$ is the difficulty: in spring much of the radiation warms the water instead of evaporating it, and the heat comes back in autumn. Lake evaporation can therefore peak months after the sunshine does.

## The Penman equation

Both methods need $T_s$. To eliminate it, assume that $T_s$ and $T_a$ are close enough to replace the saturation curve by its tangent, of slope $\Delta = \dd e_s/\dd T$ at $T_a$:

$$
e_s(T_s) \approx e_s(T_a) + \Delta\,(T_s - T_a) .
$$

1. Let $\delta e = e_s(T_a) - e_a$ be the **vapour pressure deficit** of the air. The transfer equation becomes $\lambda E = f\,[\delta e + \Delta\,(T_s - T_a)]$.
2. From the sensible heat, $T_s - T_a = H/(\gamma f)$, and from the energy balance with $G$ neglected, $H = R_n - \lambda E$.
3. Substituting, $\lambda E = f\,\delta e + \dfrac{\Delta}{\gamma}\,(R_n - \lambda E)$.
4. Multiply by $\gamma$ and collect $\lambda E$:

$$
\lambda E = \frac{\Delta\,R_n + \gamma\,f(u)\,\delta e}{\Delta + \gamma} .
$$

This is the **Penman equation**. The first term is the *radiation* term, the second the *aerodynamic* term, and they are weighted by $\Delta$ and $\gamma$. All inputs are standard weather data. If heat storage is known, $R_n$ is replaced by $R_n - G$.

One widely used wind function, due to Shuttleworth, is $f(u) = 6.43\,(1 + 0.536\,u)$, in $\mathrm{MJ\,m^{-2}\,day^{-1}\,kPa^{-1}}$ with $u$ in $\mathrm{m/s}$ at $2\unit{m}$ height.

**Limits.** In saturated air, $\delta e = 0$ and $\lambda E = \Delta R_n/(\Delta+\gamma)$: evaporation continues, driven by radiation alone. With no radiation, dry air still evaporates water, and the heat comes from the air, so $H < 0$.

## Worked example

A shallow pond on a summer day: $T_a = 20\unit{^\circ C}$, relative humidity $60\%$, $u = 2\unit{m/s}$, $R_n = 14\unit{MJ\,m^{-2}\,day^{-1}}$, a mean of $162\unit{W/m^2}$.

- An empirical fit gives $e_s(20\unit{^\circ C}) = 2.35\unit{kPa}$ and $\Delta = 0.146\unit{kPa/K}$; also $\gamma = 0.0673\unit{kPa/K}$.
- $\delta e = 0.40\times2.35 = 0.938\unit{kPa}$, and $f = 6.43\times2.07 = 13.3$.
- Radiation term: $0.146\times14/0.213 = 9.6\unit{MJ\,m^{-2}\,day^{-1}}$.
- Aerodynamic term: $0.0673\times13.3\times0.938/0.213 = 3.95\unit{MJ\,m^{-2}\,day^{-1}}$.

The sum is $13.5$, so $E = 13.5/2.45 = 5.5\unit{mm/day}$. A pond of one hectare loses $55\unit{m^3}$ per day.

**Checks.** The energy left for sensible heat is only $H \approx 0.5\unit{MJ\,m^{-2}\,day^{-1}}$, so $B \approx 0.03$ and $T_s - T_a = 0.47/(0.0673\times13.3) \approx 0.5\unit{K}$. The tangent was a good approximation: solving the balance with the full curve $e_s(T)$ also gives $5.52\unit{mm/day}$. For scale, the average over the world's oceans is about $1.2\unit{m}$ a year, or $3.3\unit{mm/day}$, from the fluxes in [the hydrological cycle](hydrological-cycle.md). A sunny summer day should exceed it, and does.

![Evaporation from the Penman equation against wind speed, for the temperature and net radiation of the example and four values of relative humidity. In saturated air wind makes no difference; in dry air it matters a great deal. The point is the worked example.](../../../figures/hydrology/water-cycle/penman-wind-humidity.svg)

## Evaporation pans

The direct approach is to watch water disappear. The **Class A pan** is a cylinder $120.7\unit{cm}$ wide and $25\unit{cm}$ deep, set on a wooden base. Each day it is refilled to a fixed mark, and the water added, corrected for rain, is the evaporation. A pan usually loses more than a nearby lake, because the sun heats its metal sides and the shallow water stores little heat. Lake evaporation is estimated as

$$
E_\text{lake} = K_p\,E_\text{pan} ,
$$

with a **pan coefficient** $K_p$ often taken as $0.75$ for the Class A pan; for a pan sunk in the ground it is nearer $0.8$. A pan that loses $7.5\unit{mm}$ in a day thus suggests $5.6\unit{mm}$ from a lake. The coefficient is meant for long averages: on a single day a deep lake and a pan can behave quite differently. Heavy rain spoils the reading, and a frozen pan cannot be used.

Pan records also carry a warning about interpretation. In the 1990s many were reported to show *falling* evaporation while the climate warmed. The cause is debated: proposals include reduced sunlight, moister surroundings, and weaker winds, for instance near growing trees. Another analysis of $154$ instruments found no coherent trend. A pan measures the demand of the air just above it, not the evaporation of the landscape.

## Common mistakes and next steps

- **"Evaporation needs heat, so it stops at night."** Water keeps evaporating from stored heat as long as $e_s(T_s) > e_a$.
- **Mixing units.** Shuttleworth's wind function requires $\mathrm{kPa}$, $\mathrm{m/s}$ and $\mathrm{MJ\,m^{-2}\,day^{-1}}$.
- **Forgetting $G$** for deep lakes over periods shorter than a year.
- **Using the open-water rate for land.** Soil and leaves resist the flow of vapour. Adding that resistance leads to the Penman-Monteith equation of [evapotranspiration](evapotranspiration.md).

Evaporation from open water is a direct loss from [reservoirs](../surface-water/reservoirs.md), and appears as the term $e$ in the [water balance](water-balance.md) of any lake.
