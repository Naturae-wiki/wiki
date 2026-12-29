---
id: meteorology/atmosphere/atmospheric-boundary-layer
title: "The atmospheric boundary layer"
summary: "The turbulent lowest kilometre: daytime mixed layer, nocturnal stable layer, inversions and the logarithmic wind profile."
prerequisites: [meteorology/atmosphere/surface-energy-balance, fluid-dynamics/viscous-fluids/boundary-layer]
tags: [boundary-layer, turbulence, inversion, wind-profile, stability]
aliases: ["strato limite atmosferico", "strato limite planetario"]
references:
  - title: "Planetary boundary layer"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Planetary_boundary_layer
    license: CC-BY-SA-4.0
    note: "Checked: definition, depths from 50 m to over 4000 m, surface layer about 10 per cent, entrainment layer, day and night cycle, cross-isobar angles."
  - title: "Log wind profile"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Log_wind_profile
    license: CC-BY-SA-4.0
    note: "Checked: the logarithmic law, zero-plane displacement, ranges of roughness length, and its use up to about 100 m."
  - title: "Monin–Obukhov similarity theory"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Monin–Obukhov_similarity_theory
    license: CC-BY-SA-4.0
    note: "Checked: the Obukhov length and its sign, dimensionless shear, the 1968 Kansas functions and typical errors of 10 to 20 per cent."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a clear summer morning smoke from a chimney spreads out in a flat sheet not far above the roofs. By early afternoon the same smoke is stirred through a kilometre of air. What changed is the **atmospheric boundary layer**, the lowest part of the atmosphere, which feels the ground directly through friction and heating and usually responds to changes at the surface within an hour or less. Everything we breathe, and most of what we build, sits inside it.

Keep one picture in mind. The ground does two things to the air. It drags on the wind, which makes eddies at any hour. And it heats the air by day and cools it by night. Heating from below makes eddies stronger, cooling from below kills them. So the layer is deep by day and shallow by night, and it is rebuilt every morning.

## Layers by day and by night

Above the boundary layer lies the **free atmosphere**, where the wind is close to [geostrophic](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md) and friction is small. Within the layer, over land and in fair weather, the parts are easiest to recognise in a profile of the [potential temperature](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) $\theta$, which does not change when air moves up or down without exchanging heat. Where $\theta$ is uniform the air is well mixed; where it increases with height the air is stable and resists vertical motion.

**By day**, from the ground up:

- the **surface layer**, about the lowest tenth, where wind and temperature change quickly with height;
- the **mixed layer**, where rising thermals and the sinking air between them make $\theta$ nearly uniform;
- the **capping inversion**, or entrainment layer, a stable lid. Thermals overshoot into it, sink back and drag some warm air down with them. In a strong lid the temperature itself rises with height, which is what **inversion** means.

**By night** the ground radiates heat away and cools the air touching it. A **stable boundary layer** grows upwards from the surface, often with a temperature inversion. Above it the old mixed layer survives, no longer stirred, as the **residual layer**.

![Left: idealised potential temperature on a fair day (solid) and before the next dawn (dashed, shifted slightly to stay visible), with the numbers of the worked example. Right: mean wind over grass for three states of stability, all with 5 m/s at 10 m, calculated from the Kansas functions with Obukhov lengths of plus and minus 50 m. Stable air has the strongest change of wind with height above 10 m](../../../figures/meteorology/atmosphere/boundary-layer-day-and-night.svg)

The depth varies widely. With the same wind of about $8\unit{m/s}$ it may be $50\unit{m}$ over the winter Arctic, $300\unit{m}$ on a mid-latitude night and $2000\unit{m}$ in the trade-wind belt. Over deserts it can pass $4000\unit{m}$ in late afternoon. Over the sea the daily cycle is much weaker, because the surface temperature hardly changes.

## How deep does the mixed layer grow?

Suppose that at dawn $\theta$ increases with height at a uniform rate $\gamma$. The ground supplies a heat flux $H$ (in $\mathrm{W/m^2}$, part of the [surface energy balance](surface-energy-balance.md)). Mixing up to a height $h$ brings all the air below to the value $\theta$ had at $h$. The air at the ground warms by $\gamma h$, the air at $h$ not at all, so the mean warming is $\gamma h/2$. The heat needed is $\rho c_ph\cdot\gamma h/2$. Setting it equal to the heat supplied in a time $t$,

$$
\tfrac12\rho c_p\gamma h^2 = Ht \quad\Rightarrow\quad h = \sqrt{\frac{2Ht}{\rho c_p\gamma}} .
$$

**Example.** Take an average $H = 200\unit{W/m^2}$, $\rho = 1.2\unit{kg/m^3}$, $c_p = 1004\unit{J/(kg\,K)}$ and $\gamma = 5\unit{K/km}$. After $3$ hours $h = 850\unit{m}$. After $6$ hours $h = 1200\unit{m}$, and the air near the ground has warmed by $\gamma h = 6.0\unit{K}$. Growth slows as $\sqrt t$, because each new metre needs more heat. The estimate leaves out the warm air entrained at the top, which makes the real layer somewhat deeper, and any large-scale sinking, which makes it shallower.

**The night is different.** Let the air lose $40\unit{W/m^2}$ for $8$ hours, or $1.15\unit{MJ/m^2}$, about a quarter of the $4.32\unit{MJ/m^2}$ gained by day. Spread over $1200\unit{m}$ this would cool the air by $0.8\unit{K}$. But the loss is confined to about $200\unit{m}$, so the mean cooling is $4.8\unit{K}$, and $9.6\unit{K}$ at the ground if it decreases linearly to zero at the top. A small loss gives a large change because the layer is thin. For the same reason pollutants released at night stay concentrated, the starting point of [air pollution meteorology](../applied-meteorology/air-pollution-meteorology.md).

## The logarithmic wind profile

The [boundary layer](../../fluid-dynamics/viscous-fluids/boundary-layer.md) on a smooth plate is thin and may be laminar. The atmospheric one is turbulent, and eddies, not viscosity, carry momentum down to the ground. Near the surface the stress $\tau$ is nearly constant with height. It defines the **friction velocity** $u_* = \sqrt{\tau/\rho}$, in $\mathrm{m/s}$. The eddies at height $z$ can be no larger than about $z$, so they act like a viscosity $K = \kappa u_*z$, with $\kappa \approx 0.41$ the von Kármán constant. This is the argument of the [mixing length](../../fluid-dynamics/instabilities-and-turbulence/turbulence-modeling.md). From $\tau = \rho K\,\dd u/\dd z$,

$$
\frac{\dd u}{\dd z} = \frac{u_*}{\kappa z} \quad\Rightarrow\quad u(z) = \frac{u_*}{\kappa}\ln\frac{z}{z_0} .
$$

The constant of integration $z_0$ is the **roughness length**, the height at which the extrapolated wind vanishes. It is much smaller than the obstacles themselves: roughly $0.001$ to $0.005\unit{m}$ for snow or flat desert, $0.01$ to $0.05\unit{m}$ for grassland, $0.5$ to $1\unit{m}$ for forest. Over tall crops, woods or towns $z$ is replaced by $z - d$, with a displacement $d$ of about two thirds to three quarters of the obstacle height.

**Example.** Over grass with $z_0 = 0.03\unit{m}$, a wind of $5.0\unit{m/s}$ at $10\unit{m}$ gives $u_* = 0.41\times5.0/\ln(333) = 0.35\unit{m/s}$ and a stress $\rho u_*^2 = 0.15\unit{Pa}$. The law then predicts $3.6\unit{m/s}$ at $2\unit{m}$ and $7.0\unit{m/s}$ at $100\unit{m}$. This is why the height of an anemometer must be stated with its reading, and why [wind turbines](../../energy-engineering/renewable-energy-and-storage/wind-turbines.md) are tall.

**When heating matters.** The law holds for *neutral* air, in which buoyancy plays no part. Shear feeds the turbulence at the rate $u_*^3/(\kappa z)$ per unit mass, and buoyancy at the rate $(g/\theta)H/(\rho c_p)$. The height at which the two are equal in size is $|L|$, where

$$
L = -\frac{u_*^3\,\theta\,\rho c_p}{\kappa gH}
$$

is the **Obukhov length**, negative by day ($H > 0$) and positive at night. With $u_* = 0.35\unit{m/s}$, $\theta = 300\unit{K}$ and $H = 200\unit{W/m^2}$, $L \approx -20\unit{m}$: above some $20\unit{m}$ the afternoon turbulence is mostly convection. Monin and Obukhov proposed in 1954 that the shear, multiplied by $\kappa z/u_*$, depends on $z/L$ alone. The function was measured over flat farmland in Kansas in 1968. For stable air it is $1 + 4.7\,z/L$, valid up to $z = L$: damped eddies need more shear to carry the same momentum.

## How it is observed

Radiosondes give profiles of temperature, humidity and wind through the whole layer. Instrumented masts measure the lowest tens or hundreds of metres continuously, and lidars follow the dust and haze whose sudden decrease marks the top. From an aircraft that top is often visible as the upper edge of the haze, or as a field of cumulus with level bases.

## Common mistakes and limits

- **"The boundary layer is one kilometre deep."** That is a typical daytime value over land. The depth ranges over a factor of about a hundred.
- **Confusing the inversion with the boundary layer.** By day the inversion is the lid on top; at night it often reaches the ground and coincides with the layer.
- **Using the logarithmic law up to the top.** It belongs to the surface layer, up to roughly $100\unit{m}$. Higher up, the Earth's rotation turns the wind: the surface wind crosses the isobars at some $10^\circ$ over open water and $30^\circ$ over rough hills (see [surface winds and friction](../winds/surface-winds-and-friction.md)).
- **Taking $z_0$ as the height of the grass.** It is a fitted length, and published tables give ranges, not exact values.
- **Trusting similarity functions everywhere.** Errors of $10$ to $20\,\%$ are normal even over flat ground, and hills, cities and very stable nights fit worse. Stable layers remain a weak point of weather and climate models.

## Connections

The daytime mixed layer is where [convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md) begins, and cumulus clouds form when it grows past the condensation level. Cooling at night under a clear sky can saturate the stable layer and make [fog](../clouds-and-precipitation/fog.md). Differences in heating between land and sea, or town and country, drive [sea breezes](../winds/sea-and-land-breezes.md) and the [urban heat island](../applied-meteorology/urban-climate-and-microclimates.md).
