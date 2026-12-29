---
id: meteorology/clouds-and-precipitation/atmospheric-stability-and-convection
title: "Atmospheric stability and convection"
summary: "Stable, unstable and conditionally unstable air, parcel theory, CAPE and convective inhibition as predictors of weather."
prerequisites: [meteorology/clouds-and-precipitation/thermodynamic-diagrams]
tags: [stability, convection, cape, parcel-theory, thunderstorms]
aliases: ["stabilità atmosferica", "instabilità condizionale", "energia potenziale convettiva disponibile"]
references:
  - title: "Atmospheric instability"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Atmospheric_instability
    license: CC-BY-SA-4.0
    note: "Checked: stability classes, conditional instability, lifted index thresholds, CAPE and convective inhibition."
  - title: "Convective available potential energy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Convective_available_potential_energy
    license: CC-BY-SA-4.0
    note: "Checked: the integral with virtual temperature, parcel choices, typical values and updraught speeds, Oklahoma City value of 3 May 1999."
  - title: "Lapse rate"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lapse_rate
    license: CC-BY-SA-4.0
    note: "Checked: dry and saturated rates and their formula, and the three classes of stability."
  - title: "Lifting condensation level"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lifting_condensation_level
    license: CC-BY-SA-4.0
    note: "Checked: definition and the rule of 125 m per degree of difference between temperature and dew point."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two summer afternoons can look the same at noon, both hot and humid with a few small clouds. On one of them the clouds stay small and fade at sunset. On the other, one cloud suddenly shoots up to twelve kilometres and brings hail. The difference was present in the air all along: in how temperature and humidity were distributed with height, and in whether something pushed the air past a barrier.

The tool for reading it is **parcel theory**. Imagine lifting a small mass of air. If it arrives warmer than its new surroundings it is lighter and goes on rising by itself; if it arrives colder it sinks back. A ball resting in a valley, on a hilltop, or in a small hollow beside a deep cliff is the picture for the three cases. The third, stable to a nudge and unstable to a good push, is the one that makes thunderstorms.

## Three classes of stability

The rule compares three rates of cooling with height, derived in [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) and drawn on [thermodynamic diagrams](thermodynamic-diagrams.md):

- $\Gamma = -\dd T/\dd z$, the **environmental lapse rate**, measured in the air of the day;
- $\Gamma_d = 9.8\unit{K/km}$, the cooling of a rising *unsaturated* parcel;
- $\Gamma_s$, the cooling of a rising *saturated* parcel. It is smaller, because condensation releases latent heat, and depends on temperature and pressure: $4.4\unit{K/km}$ at $15\unit{^\circ C}$ and $850\unit{hPa}$, close to $\Gamma_d$ in very cold air.

A layer is

- **absolutely stable** if $\Gamma < \Gamma_s$: any parcel lifted a little ends up colder than its surroundings;
- **absolutely unstable** if $\Gamma > \Gamma_d$: any parcel lifted a little ends up warmer. This rarely lasts, except close to strongly heated ground, because the overturning mixes it away;
- **conditionally unstable** if $\Gamma_s < \Gamma < \Gamma_d$: stable for unsaturated air, unstable for saturated air.

The average tropospheric value, $6.5\unit{K/km}$, falls in the third class in the warm lower troposphere. So a local lapse rate is not enough to decide what will happen. We must follow a parcel through the whole depth.

## Buoyancy and the journey of a parcel

A parcel of virtual temperature $T_{v,p}$ in surroundings at $T_{v,e}$ and the same pressure has the [buoyant](../../fluid-dynamics/fluid-statics/buoyancy.md) acceleration

$$
B = g\,\frac{\rho_e - \rho_p}{\rho_p} = g\,\frac{T_{v,p} - T_{v,e}}{T_{v,e}},
$$

because at equal pressure the density is inversely proportional to $T_v$. The [virtual temperature](../atmosphere/atmospheric-humidity-variables.md) allows for the lightness of water vapour.

Lift a parcel from the ground:

1. It cools at $\Gamma_d$ until it saturates at the **lifting condensation level** (LCL), the expected cloud base. Its height is close to $125\unit{m}$ for each degree of difference between temperature and dew point.
2. Above, it cools at $\Gamma_s$. At first it is often still colder than the surroundings and has to be pushed.
3. At the **level of free convection** (LFC) it becomes warmer than the surroundings and rises unaided.
4. At the **equilibrium level** (EL), usually near the tropopause, the temperatures are equal again. The rising air overshoots a little, sinks back and spreads into the anvil of the cloud.

![Left: air is unstable (A), conditionally unstable (B) or stable (C) according to where its temperature line falls relative to the dry adiabat (solid) and the saturated adiabat (dashed), drawn for 15 °C and 850 hPa. Right: an invented sounding (dashed) and a parcel lifted from the ground (solid), with the levels in km; the shaded area represents CAPE. The LFC, computed with virtual temperature, lies about 0.4 km below the point where the two temperature curves cross](../../../figures/meteorology/clouds-and-precipitation/stability-classes-and-cape.svg)

## CAPE and convective inhibition

The energy the parcel gains per kilogram is the work of the buoyancy between LFC and EL, the **convective available potential energy**:

$$
\mathrm{CAPE} = \int_{z_\text{LFC}}^{z_\text{EL}} B\,\dd z .
$$

The work needed to force it through the layer below, where $B < 0$, is the **convective inhibition**, given here as a positive number:

$$
\mathrm{CIN} = -\int_0^{z_\text{LFC}} \min(B, 0)\,\dd z .
$$

Both are in $\mathrm{J/kg}$, the same as $\mathrm{m^2/s^2}$. If buoyancy is the only force, the vertical speed $w$ obeys $\dd w/\dd t = w\,\dd w/\dd z = B$, that is $\dd(w^2/2) = B\,\dd z$. A parcel that leaves the LFC with negligible speed reaches the EL with

$$
w_\text{max} = \sqrt{2\,\mathrm{CAPE}},
$$

and one that arrives below the inhibition layer needs a speed of $\sqrt{2\,\mathrm{CIN}}$ to break through.

**A quick estimate.** A parcel $4\unit{K}$ warmer than surroundings at $250\unit{K}$ through $8\unit{km}$ has $\mathrm{CAPE} = 9.81\times(4/250)\times8000 = 1260\unit{J/kg}$ and $w_\text{max} = 50\unit{m/s}$. A few degrees over a great depth are enough for a violent updraught.

**The effect of moisture.** For the invented sounding of the figure the surface is at $1000\unit{hPa}$ and $30\unit{^\circ C}$. The lowest kilometre is well mixed. A $1\unit{K}$ inversion follows up to $1.3\unit{km}$, then $7\unit{K/km}$ up to $12\unit{km}$ and constant temperature beyond. Above the mixed layer the relative humidity is $50\,\%$. A numerical ascent gives, for three values of the surface dew point:

| Dew point | LCL | LFC | EL | CIN | CAPE | $w_\text{max}$ |
|---|---|---|---|---|---|---|
| $18\unit{^\circ C}$ | $1.5\unit{km}$ | $3.0\unit{km}$ | $11.3\unit{km}$ | $130\unit{J/kg}$ | $1100\unit{J/kg}$ | $47\unit{m/s}$ |
| $20\unit{^\circ C}$ | $1.3\unit{km}$ | $2.3\unit{km}$ | $12.3\unit{km}$ | $57\unit{J/kg}$ | $2200\unit{J/kg}$ | $67\unit{m/s}$ |
| $22\unit{^\circ C}$ | $1.0\unit{km}$ | $1.7\unit{km}$ | $12.8\unit{km}$ | $9\unit{J/kg}$ | $3600\unit{J/kg}$ | $85\unit{m/s}$ |

The temperature profile is the same in all three. Four degrees of dew point more than triple the CAPE and almost remove the inhibition. In the first case a push of $16\unit{m/s}$ would be needed, more than ordinary thermals provide; in the second $11\unit{m/s}$, in the third only $4\unit{m/s}$. Ignoring the virtual correction would change the middle row to a CAPE of $2060$ and a CIN of $105\unit{J/kg}$: a modest error in the large number, a serious one in the small number.

## Reading the numbers as a forecast

In settings that favour severe storms, values below about $1000\unit{J/kg}$ count as small and values above $2500$ as large. Over tropical oceans about $500\unit{J/kg}$ is typical. Oklahoma City had $5890\unit{J/kg}$ two hours before the tornado outbreak of 3 May 1999. Simpler indices exist too. The **lifted index** is the temperature of the surroundings minus that of the parcel at $500\unit{hPa}$. Thunderstorms are expected below $-2$ and severe weather below $-6$. In the table's middle case it is about $-6$.

CAPE says how strong convection *could* be, not whether it will start. That depends on CIN and on a trigger: heating of the ground, a front, a mountain slope, a sea breeze, all described under [lifting mechanisms](cloud-formation-mechanisms.md). Moderate inhibition can even favour the most violent storms. It stops small clouds from using up the energy during the morning, while the [boundary layer](../atmosphere/atmospheric-boundary-layer.md) below grows warmer and moister. When the lid breaks, the energy is released at once.

The ingredients are measured by [radiosondes](../observation-and-forecasting/radiosondes-and-upper-air-observations.md), usually hours before the storm and at some distance from it, and are filled in with satellites and forecast models.

## Common mistakes and limits

- **"Hot days are unstable days."** With warm, dry air aloft, a hot day may have no CAPE at all. What counts is the contrast with height and the moisture below.
- **Taking $w_\text{max}$ as a prediction.** Rising air mixes with drier air, carries the weight of its water, and must push other air aside. A load of $10\unit{g}$ of water per kilogram cancels the buoyancy of an excess of about $2.5\unit{K}$. Observed updraughts reach about $50\unit{m/s}$ in strong mid-latitude storms, and nearer to $5$ to $10\unit{m/s}$ in most oceanic tropical ones.
- **Quoting CAPE without its parcel.** A parcel from the surface, an average over the mixed layer and the most unstable parcel give different values for one sounding.
- **"High CAPE means tornadoes."** The way storms organise also depends on how the wind changes with height. Severe storms have occurred with low CAPE, and high CAPE often passes without a cloud.
- **Forgetting the assumptions.** The parcel here exchanges no heat, loses its condensed water at once and never freezes it. Each assumption shifts the result.

## Connections

Shallow convection without deep instability gives fair-weather cumulus (see [cloud classification](cloud-classification.md)). With enough CAPE and a trigger it leads to [thunderstorms](../weather-systems/thunderstorms.md), and with strong wind shear to [supercells](../weather-systems/supercells-and-tornadoes.md). The laboratory relative of this problem, a fluid layer heated from below, is [Rayleigh–Bénard convection](../../fluid-dynamics/instabilities-and-turbulence/rayleigh-benard-convection.md), where viscosity and conduction set a threshold that is unimportant at the scale of a cloud.
