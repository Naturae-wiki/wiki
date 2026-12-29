---
id: meteorology/clouds-and-precipitation/orographic-precipitation
title: "Orographic precipitation and rain shadows"
summary: "Forced ascent over mountains, enhanced windward rain, dry leeward slopes and the warm foehn wind."
prerequisites: [meteorology/clouds-and-precipitation/cloud-formation-mechanisms]
tags: [meteorology, precipitation, mountains, rain-shadow, foehn]
aliases: ["precipitazioni orografiche", "ombra pluviometrica", "effetto föhn"]
references:
  - title: "Orographic lift"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Orographic_lift
    license: CC-BY-SA-4.0
    note: "Checked: forced ascent and cooling, maximum rain slightly upwind of the crest, drying on the lee side, cap, banner, lenticular and foehn-wall clouds."
  - title: "Rain shadow"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Rain_shadow
    license: CC-BY-SA-4.0
    note: "Checked: annual precipitation on both sides of the Southern Alps and at Bergen, Oslo and Skjåk."
  - title: "Foehn wind"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Foehn_wind
    license: CC-BY-SA-4.0
    note: "Checked: the four mechanisms, existence of foehn without precipitation, rises of up to 14 K in hours, regional names, effects on snow and fires."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cross the Southern Alps of New Zealand from west to east and the climate changes abruptly. The western side receives the equivalent of $6300$ to $8900\unit{mm}$ of rain a year and feeds glaciers. Scarcely $50\unit{km}$ east of the peaks the total is below $760\unit{mm}$, and in places below $380$. The latitude and the season are the same; what differs is the side of the mountain. The prevailing wind comes from the Tasman Sea, and the range makes it rise, rain and then sink.

That is the whole idea. On the **windward** side air is forced up, cools and drops water. On the **leeward** side, or lee, it descends, warms and becomes dry. The wet side has *orographic precipitation*, the dry side lies in a *rain shadow*, and the warm, dry wind that may blow down into it is called a *foehn*.

## Going up: forced ascent and rain

Wind of speed $U$ that follows ground of slope $s$ rises at $w = Us$. As the page on [lifting mechanisms](cloud-formation-mechanisms.md) shows, it cools by $9.8\unit{K/km}$ until it reaches its condensation level, and cloud forms above. From there it cools more slowly, because condensation releases [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md).

How much rain can this make? Let $r_s$ be the saturation mixing ratio, in kilograms of vapour per kilogram of dry air. Saturated air that rises at $w$ condenses, per unit volume and time, the mass $\rho w\,(-\dd r_s/\dd z)$. Adding up a column of cloud from its base to its top gives the condensation per unit area:

$$
P_\text{max} = \int_{z_1}^{z_2}\rho\,w\left(-\frac{\dd r_s}{\dd z}\right)\dd z .
$$

This is an upper limit for the rainfall rate, reached if every droplet falls out at once. Check the units: $\mathrm{(kg/m^3)(m/s)(1/m)(m) = kg/(m^2\,s)}$, and $1\unit{kg/m^2}$ of water is $1\unit{mm}$ of rain.

**Example.** Take $U = 10\unit{m/s}$ and $s = 1/50$, so $w = 0.2\unit{m/s}$, and saturated air at $10\unit{^\circ C}$ and $1000\unit{hPa}$ at the bottom of a cloud $3\unit{km}$ deep. Following the saturated adiabat, the integral gives $3.6\unit{mm/h}$. Air at $20\unit{^\circ C}$ would give $4.6$ and air at $0\unit{^\circ C}$ only $2.3\unit{mm/h}$. These rates are moderate. Mountain totals are large because the wind keeps bringing moist air to the same place: $3.6\unit{mm/h}$ for a day is $86\unit{mm}$.

Real rates are often lower, since part of the water evaporates or is carried over the crest. The making of rain also takes time. In a warm cloud a droplet needs some $40$ minutes to become a raindrop by [collisions](../../geophysics/atmosphere-and-ocean/cloud-physics.md), and in that time a wind of $10\unit{m/s}$ carries it more than $20\unit{km}$. Narrow hills are therefore poor rain makers on their own. They work better by enhancing rain that already falls from a frontal cloud above: the drops sweep up droplets of the low cloud on the hill. If the air is conditionally unstable, the ascent may instead set off [convection](atmospheric-stability-and-convection.md), with showers far heavier than the estimate.

The rain maximum of a broad range usually lies on the windward side, a little upwind of the crest, where the air is still rising and the wind has not yet carried the drops past it.

## Going down: why the lee is dry and warm

![Left: schematic section of a 3 km range, with wind from the left. Right: computed temperature of air that starts at 15 °C with dew point 10 °C, assuming that all condensed water falls out on the way up. It cools at the dry rate to the condensation level at 0.63 km, more slowly in cloud to the crest, and warms at the dry rate all the way down (dashed)](../../../figures/meteorology/clouds-and-precipitation/air-crossing-a-mountain-range.svg)

Follow air that starts at sea level at $15\unit{^\circ C}$ with a dew point of $10\unit{^\circ C}$, a relative humidity of $72\%$, and crosses a crest at $3000\unit{m}$.

1. **Dry ascent.** It saturates at $630\unit{m}$ and $8.9\unit{^\circ C}$.
2. **Saturated ascent.** It cools on average by $5.8\unit{K/km}$ and reaches the crest at $-4.9\unit{^\circ C}$. The mixing ratio has dropped from $7.6$ to $3.8\unit{g/kg}$: half the vapour has condensed. Assume that all of it rains out.
3. **Dry descent.** Sinking air warms, and there is no cloud water left to evaporate. It therefore warms by $9.8\unit{K/km}$ from the very top: $-4.9 + 29.3 = 24.5\unit{^\circ C}$ (with unrounded values).

The air arrives $9.5\unit{K}$ warmer than it left, with a relative humidity of $20\%$. An energy balance confirms it. The latent heat of the water left behind has warmed the air:

$$
\Delta T \approx \frac{L\,\Delta r}{c_p} = \frac{2.50\times10^6\times3.8\times10^{-3}}{1004} = 9.5\unit{K}.
$$

If nothing rains out, all droplets evaporate again on the way down. Ideally the path is then reversed, and the air returns to $15\unit{^\circ C}$. In this mechanism it is the *loss* of water that counts, not the condensation by itself.

## Foehn without rain

This account is in most textbooks, but it cannot be the whole story: warm foehn winds also blow when no rain falls on the windward side. Four mechanisms are recognised, and they often act together.

- **Condensation and precipitation**, as above.
- **Drawing down air from aloft.** The low-level air is blocked by the mountain, and the air that descends in the lee comes from near crest height. In a normal, stable atmosphere that air has a higher [potential temperature](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md).
- **Turbulent mixing** over rough mountains, which brings heat downwards.
- **Sunshine** in the cloudless lee.

The second is easy to estimate. Let the temperature fall by $6.5\unit{K/km}$ from $15\unit{^\circ C}$ at sea level. At $3000\unit{m}$ it is $-4.5\unit{^\circ C}$. Bring this air down dry and it arrives at $24.8\unit{^\circ C}$, about as warm as in the rainy case, without a drop of rain. A high temperature in the valley therefore does not show which mechanism acted. Observers look for rain upwind and trace the origin of the air.

**When is air blocked?** Climbing against stable stratification costs energy. A stream of speed $U$ can lift itself by at most about $U/N$, where $N$ is the [buoyancy frequency](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md). With $U = 10\unit{m/s}$ and $N = 0.011\unit{s^{-1}}$ this is $900\unit{m}$. Such air passes over a hill of $300\unit{m}$, but much of it is stopped or turned aside by a $3000\unit{m}$ range. Condensation helps, because latent heat reduces the effective $N$, so moist air crosses more easily.

## How the evidence looks

- **Rain gauges** across a range. In Norway, Bergen west of the mountains records about $2250\unit{mm}$ a year, Oslo to the east $760\unit{mm}$, and Skjåk, deep in a sheltered valley, only $280\unit{mm}$.
- **Weather stations** in the lee. At the onset of foehn the temperature jumps, by up to $14\unit{K}$ in a matter of hours, while the humidity falls and the wind becomes strong and gusty.
- **Clouds.** A bank of cloud along the crest that ends abruptly on the lee side, the *foehn wall*, marks where droplets evaporate. Lens-shaped *lenticular* clouds stand still in the waves downwind while the air blows through them.

Local names abound: chinook east of the Rocky Mountains, zonda in Argentina, favonio in the southern Alps. These winds melt or sublimate snow quickly and spread wildfires.

## Common mistakes and limits

- **"The lee is dry because the mountain stops the clouds."** The descent matters as much as the lost water: sinking air warms, and its droplets evaporate.
- **"The windward side is a fixed side."** It depends on the wind of the day. A storm from the other direction rains on the usually dry slope. A climatic rain shadow needs a prevailing wind.
- **"The higher, the wetter."** On high ranges the cold air near the top holds little vapour, and rain can decrease again above some level.
- **"Every wind that blows down a mountain is warm."** A [bora or katabatic wind](../winds/mountain-and-valley-winds.md) also warms by compression, but starts so cold that it arrives cold.
- **Limits of the example.** It treats one parcel that neither mixes nor exchanges heat, uses saturation over liquid water even below $0\unit{^\circ C}$, and ignores that the wind changes over the range.

## Connections

The calculation rests on the dry and saturated adiabats of [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), and can be read off a [thermodynamic diagram](thermodynamic-diagrams.md). Rain shadows help to make several of the world's [deserts](../../geology/geomorphology/deserts-and-dunes.md) and steppes. Windward rain fills rivers, and enters the [hydrological cycle](../../hydrology/water-cycle/hydrological-cycle.md) as one of its most uneven terms.
