---
id: meteorology/weather-systems/anticyclones-and-blocking
title: "Anticyclones and blocking"
summary: "Subsiding high-pressure systems, settled weather, inversions, and persistent blocking patterns behind heatwaves and cold spells."
prerequisites: [meteorology/weather-systems/extratropical-cyclones, meteorology/winds/atmospheric-rossby-waves]
tags: [meteorology, anticyclones, blocking, subsidence, inversions]
aliases: ["anticicloni", "alta pressione", "blocco atmosferico"]
references:
  - title: "High-pressure area"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/High-pressure_area
    license: CC-BY-SA-4.0
    note: "Checked: rotation, subsidence and clear skies, haze and fog, warm subtropical and cold Siberian highs, the 1085.7 hPa reading at Tosontsengel in 2001. The 1089.1 hPa value is from the WMO list."
  - title: "Block (meteorology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Block_(meteorology)
    license: CC-BY-SA-4.0
    note: "Checked: duration, spring maximum over eastern Pacific and Atlantic, omega and Rex blocks (1950), cold winters such as 1962/63, summers such as 2003, forecasting difficulty."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A low is a busy place: air streams in near the ground, rises and makes cloud. An **anticyclone**, or high, is the opposite. Air sinks gently, warms and dries out, and spreads along the ground. The sky is often clear and the wind light. In summer this means heat, in winter frost or stubborn fog.

Most highs in middle latitudes drift eastwards between two [extratropical cyclones](extratropical-cyclones.md) and pass in a few days. Sometimes one stays in place and the usual procession of lows has to go around it. This is **blocking**. The same weather then repeats for a week or more, and ordinary sunshine or frost can add up to a heatwave, a drought or a severe cold spell.

## Wind in a high, and why it is light

Air turns clockwise around a high in the northern hemisphere and counterclockwise in the southern, and near the ground friction makes it drift outwards.

There is a limit to how steep a high can be. For steady circular motion of speed $V$ at radius $R$ the inward Coriolis acceleration $fV$ must balance the outward pressure force per unit mass, written $fV_g$ with $V_g$ the geostrophic speed, and also supply the centripetal acceleration (see [gradient wind](../winds/gradient-and-cyclostrophic-wind.md)):

$$
\frac{V^2}{R} = fV - fV_g\quad\Longrightarrow\quad V = \frac{fR}{2}\left(1 - \sqrt{1 - \frac{4V_g}{fR}}\right).
$$

A real solution requires $V_g \le fR/4$, which means a pressure gradient of at most $\rho f^2R/4$. The limit goes to zero at the centre. Integrating it from the centre outwards, the pressure can fall by no more than

$$
\Delta p_\text{max} = \frac{\rho f^2R^2}{8}.
$$

At 45°, with $f = 1.03\times10^{-4}\unit{s^{-1}}$ and $\rho = 1.2\unit{kg/m^3}$, this is $4\unit{hPa}$ within $500\unit{km}$ and $16\unit{hPa}$ within $1000\unit{km}$. Lows have no such limit. That is why isobars are widely spaced in the middle of a high but can be crowded around a low.

## Subsidence and the inversion

Highs are fed by convergence near the top of the troposphere, typically on the western side of an upper trough. The air sinks, slowly, at a speed of the order of a centimetre per second, or nearly $1\unit{km}$ per day.

**Drying.** Sinking air is compressed and warms at the dry rate, $9.8\unit{K/km}$. Take air saturated at $0\unit{^\circ C}$ at $700\unit{hPa}$ and bring it adiabatically to $850\unit{hPa}$, about $1.6\unit{km}$ lower. Its temperature becomes $273.15\,(850/700)^{2/7} = 288.7\unit{K}$, or $15.6\unit{^\circ C}$. The vapour content is unchanged, and the relative humidity drops from 100% to 42%. Clouds evaporate.

**The inversion.** Suppose that the surrounding air cools with height at $6.5\unit{K/km}$. Air that sinks by $1.5\unit{km}$ arrives warmer than what was there before by $(9.8 - 6.5)\times1.5 = 5.0\unit{K}$. At the ground the air cannot sink at all, and the lowest kilometre is stirred by turbulence and follows the dry adiabat. Between the stirred layer and the warmed air above, the temperature jumps upwards. This is a **subsidence inversion**, a very stable lid.

![Computed example of a subsidence inversion. Dashed: temperature before, falling by 6.5 K per km. Solid: after air from 3 km has sunk to 1.5 km, with less sinking below, while the lowest kilometre has been stirred without gaining heat overall. The arrow follows one parcel. The jump at 1 km is 3.3 K](../../../figures/meteorology/weather-systems/subsidence-inversion.svg)

What happens under the lid depends on the season and the surface.

- **Summer, dry land.** Strong sunshine heats a layer that cannot mix with cooler air above. Days are hot, nights clear and cooler.
- **Winter, or moist air.** Long clear nights cool the ground. Fog or a grey sheet of stratus forms below the inversion and may last for days, while mountains above it stand in sunshine.
- **Cities.** Smoke and exhaust gases stay in the shallow layer, and [air quality](../applied-meteorology/air-pollution-meteorology.md) worsens day by day.

## Warm highs and cold highs

High surface pressure means a heavy column of air. There are two ways to get it.

**Cold highs** are shallow. Dense cold air near the ground adds weight. If the pressure at $2\unit{km}$ is $800\unit{hPa}$, a layer below it at $-10\unit{^\circ C}$ gives a surface pressure of $800\,e^{gz/(R_dT)} = 1037\unit{hPa}$; at $-35\unit{^\circ C}$ it gives $1066\unit{hPa}$. Because the pressure falls quickly with height in cold air, the high fades aloft. The Siberian High is of this kind. It can stay for more than a month in midwinter. The highest sea-level pressures on record come from this region. Tosontsengel in Mongolia reported $1085.7\unit{hPa}$ on 19 December 2001, and the World Meteorological Organization now lists a still higher value, $1089.1\unit{hPa}$. The station is high above the sea, and values reduced to sea level in such places depend on the method of reduction.

**Warm highs** are deep. Their air is warm through most of the troposphere, and the extra mass comes from convergence near its top. They strengthen with height. The subtropical highs, such as the one near the Azores, belong here: they lie under the sinking branch of the [Hadley cell](../general-circulation/three-cell-circulation.md). Blocking highs are also warm and deep, which is why they can steer the jet stream.

## Blocking

**The patterns.** In an **omega block** a high stands between two lows, one to its west and one to its east on its equatorward side, and the height contours trace the Greek letter $\Omega$. In a **Rex block** or dipole, described by Daniel Rex in 1950, the high lies directly poleward of a low. In both, the westerly jet splits or makes a long detour, and between high and low the wind may even blow from the east.

![Idealised contours of the height of the 500 hPa surface, northern hemisphere (invented fields, not observations). The two thick contours have the same heights in each panel; the wind runs along the contours from west to east on the outside. Left: ordinary westerly flow with a weak wave. Centre: omega block. Right: Rex block, with the flow split around a high-low pair and closed circulations inside](../../../figures/meteorology/weather-systems/blocking-patterns.svg)

**Why stationary?** For a [Rossby wave](../winds/atmospheric-rossby-waves.md) of wavelength $\lambda$ in a westerly flow $U$, without variation from south to north, the speed relative to the ground is

$$
c = U - \beta\left(\frac{\lambda}{2\pi}\right)^2,\qquad \beta = \frac{2\Omega\cos\varphi}{a},
$$

with $\Omega$ the angular speed of the Earth, $a$ its radius and $\varphi$ the latitude. The wave stands still when $\lambda_s = 2\pi\sqrt{U/\beta}$. At 50°, $\beta = 1.47\times10^{-11}\unit{m^{-1}s^{-1}}$. For $U = 15\unit{m/s}$, $\lambda_s = 6300\unit{km}$, about a quarter of that latitude circle. A wave of $5000\unit{km}$ still moves east at $5.7\unit{m/s}$. So systems move slowly when waves are long and the westerlies weak, which is what is seen in blocked periods. This linear formula does not explain a block: it gives neither the large amplitude nor the persistence.

**What keeps a block alive?** Several mechanisms have been proposed: the breaking of large Rossby waves, which leaves a pool of low-vorticity air far from the tropics; travelling cyclones that are stretched against the block and feed it with more such air; latent heating in those cyclones; and resonance with mountains and land-sea contrasts. Their relative weight is not settled. Models still have trouble predicting when a block starts and ends.

**Where and when.** Blocks last from several days to a few weeks. In the northern hemisphere long episodes are most frequent in spring, over the eastern Pacific and the Atlantic.

## Heatwaves and cold spells

The weather depends on where one stands relative to the high. *Under* a summer block, subsidence, sunshine and light winds heat the air day after day. If the soil dries out, less solar energy goes into evaporation and more into heating the air. Persistent highs of this kind accompanied the European summers of 1976 and 2003. In winter, on the *eastern* side of a northern hemisphere block, winds blow from high latitudes. Blocking over the North Atlantic accompanied the severe European winters of 1941/42 and 1962/63. Places under the neighbouring lows may meanwhile have persistent rain. How a warmer climate will change the frequency of blocks is uncertain.

## Common mistakes and limits

- **"High pressure means fine weather."** Under an inversion it can mean a week of fog or low cloud.
- **"Sinking air is cold air."** It is warmed by compression. The cold of a winter high comes from radiation and from the origin of the [air mass](air-masses.md).
- **Calling every slow high a block.** The term requires that the westerly flow be interrupted or split for several days. Definitions differ in the length and extent they demand, and counts of blocks differ with them.
- **Reading pressure as weather.** The same $1030\unit{hPa}$ may mark a shallow cold high or a deep warm one, with quite different futures.

## Connections

The page uses the wave speed derived in [atmospheric Rossby waves](../winds/atmospheric-rossby-waves.md) and the lapse rates of [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md). Highs give air the time to become an [air mass](air-masses.md). The difficulty of predicting blocks is a central test for [ensemble forecasting](../observation-and-forecasting/ensemble-forecasting.md).
