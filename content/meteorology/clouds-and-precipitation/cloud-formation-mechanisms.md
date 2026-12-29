---
id: meteorology/clouds-and-precipitation/cloud-formation-mechanisms
title: "Lifting mechanisms and cloud formation"
summary: "How air is lifted to saturation by convection, orography, fronts and convergence, and the cloud base that results."
prerequisites: [meteorology/clouds-and-precipitation/atmospheric-stability-and-convection]
tags: [meteorology, clouds, lifting-condensation-level, fronts, convection]
aliases: ["meccanismi di sollevamento dell'aria", "formazione delle nubi", "livello di condensazione forzata"]
references:
  - title: "Lifting condensation level"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lifting_condensation_level
    license: CC-BY-SA-4.0
    note: "Checked: definition of the level, its difference from the dew point, lapse rates of 9.8 and about 1.8 K/km, Espy's 125 m per kelvin, about 10 m of extra lift for supersaturation."
  - title: "Cloud"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cloud
    license: CC-BY-SA-4.0
    note: "Checked: convective, frontal or cyclonic and orographic lift, cloud forms expected in stable and unstable air, non-adiabatic cooling, cloudiness by latitude."
  - title: "Warm front"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Warm_front
    license: CC-BY-SA-4.0
    note: "Checked: slope of about 1 in 200 and slow, persistent lifting over the colder air."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most clouds are made by lifting. Air that rises meets lower pressure, expands and cools, and if it rises far enough it becomes too cold to keep all its water as vapour. So two questions explain most of what is seen in the sky. How high must this air rise before it saturates? And what is pushing it up? The first answer sets the height of the cloud base. The second, together with the stability of the air, sets whether the cloud is a small heap that lives for minutes or a grey sheet that covers a country for a day.

Four agents do the lifting: heating from below, mountains, fronts, and air streams that run together. They differ enormously in speed, and that difference is the key to this page.

## How high is the cloud base?

Lift a parcel of unsaturated air without exchanging heat or mixing. It cools at the dry adiabatic rate found in [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), $\Gamma_d = g/c_p = 9.8\unit{K/km}$. The height at which its relative humidity reaches $100\%$ with respect to liquid water is the **lifting condensation level** (LCL).

The [dew point](../atmosphere/atmospheric-humidity-variables.md) $T_d$ at the ground is not the temperature at cloud base, because the dew point also falls as the parcel rises. Here is why. While no water condenses, the vapour is a fixed fraction of the air, so its partial pressure $e$ falls in proportion to the total pressure $p$. With hydrostatic balance and the ideal gas law,

$$
\frac{1}{e}\frac{\dd e}{\dd z} = \frac{1}{p}\frac{\dd p}{\dd z} = -\frac{g}{R_dT}.
$$

By definition $e = e_s(T_d)$, and the [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) gives $\dd\ln e_s/\dd T_d = L/(R_vT_d^2)$. Dividing one by the other,

$$
\Gamma_\text{dew} = -\frac{\dd T_d}{\dd z} = \frac{g\,R_v\,T_d^2}{R_d\,T\,L}.
$$

With $R_d = 287\unit{J/(kg\,K)}$, $R_v = 461.5\unit{J/(kg\,K)}$, $L = 2.50\times10^6\unit{J/kg}$, $T = 293\unit{K}$ and $T_d = 288\unit{K}$ this is $1.8\unit{K/km}$. The gap $T - T_d$ therefore closes at $9.8 - 1.8 = 8.0\unit{K}$ per kilometre, and

$$
z_\text{LCL} \approx \frac{T - T_d}{\Gamma_d - \Gamma_\text{dew}} \approx 125\unit{m/K}\times(T - T_d).
$$

James Espy proposed this rule in the nineteenth century.

**Example.** At the ground $T = 28\unit{^\circ C}$ and $T_d = 10\unit{^\circ C}$. The rule gives a base at $125\times18 = 2250\unit{m}$. A step-by-step calculation gives $2240\unit{m}$, where the parcel is at $6.1\unit{^\circ C}$, nearly four degrees below the dew point measured at the ground. On a humid day with $T - T_d = 4\unit{K}$ the base would be at only $500\unit{m}$.

Real droplets need a slight supersaturation to start on their [condensation nuclei](../../geophysics/atmosphere-and-ocean/cloud-physics.md), of the order of $0.5\%$. That adds only about $10\unit{m}$ of lift.

## Four ways to lift air

![Sketch, not to scale, of the four lifting mechanisms: a, thermals rising from warm ground, with slow sinking between them; b, wind forced up a mountain; c, warm air gliding up a wedge of colder air; d, streams that meet near the ground and must rise. In each case cloud begins at the dotted condensation level](../../../figures/meteorology/clouds-and-precipitation/four-lifting-mechanisms.svg)

**Convection.** The sun heats the ground, the ground heats the lowest air, and buoyant thermals rise. Those that pass the condensation level carry a cumulus on top. The air between them sinks slowly, so the sky stays partly clear. How far the cloud grows depends on the [stability of the air](atmospheric-stability-and-convection.md) above its base.

**Orography.** Wind that meets a hill or range has to go over it, if it cannot go around. Over ground of slope $s$ a wind $U$ rises at $w = Us$. The [page on mountain rain](orographic-precipitation.md) follows this air across the range.

**Fronts.** Where warm and cold [air masses](../weather-systems/air-masses.md) meet they mix little, and the lighter warm air ends up above. At a warm front it glides up a surface that rises only about $1\unit{m}$ in $200\unit{m}$, so the ascent is slow but lasts for hours over a wide area. A cold front has a steeper boundary and usually moves faster. It lifts the warm air ahead of it more abruptly, in a narrower band.

**Convergence.** Where more air flows in horizontally than flows out, near the ground, the excess has only one way to go. For slow motions of nearly constant density in a layer of depth $h$, mass conservation gives

$$
w(h) = -\int_0^h\left(\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y}\right)\dd z,
$$

the depth of the layer times the mean convergence. This happens around the centre of a low, where friction turns the wind inwards, along sea-breeze fronts, and in the [intertropical convergence zone](../general-circulation/trade-winds-and-the-itcz.md). The categories overlap: air also converges at fronts, and a mountain slope heated by the sun lifts air by convection as well.

## How fast is the lifting?

The table compares the time needed to raise air by $1\unit{km}$, a typical distance to saturation. The input values are chosen as plausible examples.

| Mechanism | Example | $w$ | Time for $1\unit{km}$ |
|---|---|---|---|
| Convection | thermal | $2\unit{m/s}$ | $8\unit{min}$ |
| Sea-breeze front | wind changes by $5\unit{m/s}$ in $10\unit{km}$, $h = 1\unit{km}$ | $0.5\unit{m/s}$ | $33\unit{min}$ |
| Orography | $10\unit{m/s}$ up a slope of 1 in 50 | $0.2\unit{m/s}$ | $83\unit{min}$ |
| Warm front | $10\unit{m/s}$ relative to the front, slope 1 in 200 | $0.05\unit{m/s}$ | $5.6\unit{h}$ |
| Large-scale convergence | $10^{-5}\unit{s^{-1}}$, $h = 1\unit{km}$ | $0.01\unit{m/s}$ | $28\unit{h}$ |

The speeds span a factor of $200$. Slow ascent is not weak in its effects: spread over hundreds of kilometres it can lift far more air than one thermal, and it produces the long rains of [mid-latitude cyclones](../weather-systems/extratropical-cyclones.md).

## Stability decides the shape

The lifting agent starts the cloud, and the stability of the air decides its form.

- **Stable air**, pushed up, tends to return to its level. It rises only where it is forced and spreads into sheets: cirrostratus, altostratus and nimbostratus over a warm front, a smooth lens-shaped cap over a mountain.
- **Unstable air** needs only a push. Once lifted past its *level of free convection* it is warmer than its surroundings and climbs by itself, making cumulus and cumulonimbus.

So the same mountain may wear a quiet cap in winter and set off thunderstorms on a summer afternoon. A warm front in unstable air can hide cumulonimbus inside its grey layer. The [cloud types](cloud-classification.md) are, to a large extent, a record of this.

## How it is observed

A field of small cumulus shows the condensation level directly. All the bases lie at nearly the same height, because the air below has been stirred to a nearly uniform temperature and humidity, so every thermal saturates at the same level. The base can be measured with a ceilometer, which times a laser pulse reflected by the cloud, and compared with $125\,(T - T_d)$ from the weather station below. A [sounding](thermodynamic-diagrams.md) gives the same level graphically: follow the dry adiabat from $T$ and the line of constant mixing ratio from $T_d$ until they cross.

On the largest scale, satellites show cloud concentrated where air converges and rises, near the equator and around latitude $50^\circ$ in both hemispheres, and scarce near $30^\circ$, where it sinks.

## Common mistakes and limits

- **"Clouds form at the height where the air has the dew point measured at the ground."** They form higher, and colder, because the dew point falls by nearly $2\unit{K/km}$ on the way up.
- **Using the wrong air.** The formula needs the air that actually rises. Thermals mix, so averages over the lowest few hundred metres work better than a reading taken over hot tarmac. For a cloud at a warm front, the surface air below it is irrelevant: the cloudy air came from the other side of the front.
- **Expecting cloud wherever air rises.** Dry thermals may stop at an inversion below their condensation level, and the sky stays blue.
- **Thinking lifting is the only way.** Air near the ground can saturate by losing heat to a cold surface, by radiation or by taking up vapour. The result is usually [fog](fog.md).
- **Parcel theory.** The derivation neglects mixing with drier surroundings, which raises the level.

## Connections

This page combines the parcel of [stability and convection](atmospheric-stability-and-convection.md) with the sources of vertical motion described under [fronts](../weather-systems/fronts.md) and [vorticity and divergence](../winds/vorticity-and-divergence-in-weather.md). What happens to the droplets above cloud base, and whether they fall, is the subject of [precipitation processes](precipitation-processes.md).
