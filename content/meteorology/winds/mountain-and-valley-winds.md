---
id: meteorology/winds/mountain-and-valley-winds
title: "Mountain, valley and katabatic winds"
summary: "Slope and valley circulations, cold drainage winds, foehn and bora, and mountain lee waves."
prerequisites: [meteorology/winds/sea-and-land-breezes, meteorology/clouds-and-precipitation/orographic-precipitation]
tags: [local-winds, katabatic-wind, foehn, lee-waves, mountain-meteorology]
aliases: ["brezze di monte e di valle", "venti catabatici", "föhn e bora"]
references:
  - title: "Katabatic wind"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Katabatic_wind
    license: CC-BY-SA-4.0
    note: "Checked: radiative and fall-wind types, bora, piteraq, Antarctic winds near 160 knots, coastal polynyas, blue ice, distinction from foehn."
  - title: "Foehn wind"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Foehn_wind
    license: CC-BY-SA-4.0
    note: "Checked: the four causes of foehn warming, dry foehn events, rises of up to 14 degrees C in hours, regional names, wildfires and melting."
  - title: "Mountain breeze and valley breeze"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mountain_breeze_and_valley_breeze
    license: CC-BY-SA-4.0
    note: "Checked: daily cycle, upslope by day and downslope by night, need for calm clear weather, likeness to sea and land breezes."
  - title: "Orographic lift"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Orographic_lift
    license: CC-BY-SA-4.0
    note: "Checked: lenticular, rotor and cap clouds and the foehn wall; stable air crossing a barrier in strong wind."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Mountains shape the wind in two different ways. On quiet, clear days they *make* wind: sunlit slopes warm the air beside them and it creeps upwards, and at night the same slopes chill the air and it drains down. On windy days they *disturb* wind that comes from elsewhere: air is forced over a ridge and may plunge down the far side as a hot, dry foehn or an icy bora, or go on bobbing up and down in waves far downwind. The first kind belongs with the [sea breeze](sea-and-land-breezes.md): heating sets it going, and it follows the clock. The second depends on the weather systems that push air against the barrier.

## Slope winds and valley winds

Compare two points at the same height, one beside a slope and one above the middle of the valley.

**By day** the slope absorbs sunlight and warms the air that touches it. The air above the valley, far from any ground, warms less. The slope air is lighter than its neighbour at the same level and rises along the slope: this is the **anabatic** or upslope wind. Where it leaves the ridges, cumulus often forms, and sometimes afternoon showers. Gentle sinking over the middle of the valley closes the loop.

**By night** the slope loses heat by radiation and chills the air beside it. This air is denser than its neighbour and slides down: the **katabatic** or downslope wind. It collects on the valley floor as a pool of cold air, which is why frost and [fog](../clouds-and-precipitation/fog.md) prefer low ground.

On a larger scale, the whole valley exchanges air with the plain. By day a **valley wind** blows up the valley, by night a **mountain wind** blows out of it. One reason is simple geometry. Take a V-shaped valley, and close it with an imaginary lid at ridge height. Under each square metre of lid there is on average only half as much air as under the same lid over the plain. If the same heat enters through each square metre, the valley air warms twice as much. The previous page found $3.7\unit{K}$ for a layer $1\unit{km}$ deep over flat land; in a valley $1\unit{km}$ deep the same heat would give about $7.5\unit{K}$. Pressure at the valley floor falls below that of the plain at the same level, and air flows in. At night the valley cools more, and the flow reverses.

![Cross-sections of a valley, looking up the valley (a sketch, not to scale). By day air rises along the warm slopes, sinks in the middle, and a wind blows up the valley, away from the reader (cross). By night cold air drains down the slopes, rises gently in the middle, and a wind blows down the valley, towards the reader (dot)](../../../figures/meteorology/winds/slope-and-valley-winds-day-night.svg)

These winds need clear skies and weak large-scale wind.

## Katabatic winds: how fast can cold air drain?

Let a layer of depth $h$ be colder by $\Delta T$ than the air around it, at temperature $T$, on a slope of angle $\alpha$. Its excess weight per unit mass is $g' = g\,\Delta T/T$, the *reduced gravity*, and the part along the slope is $g'\sin\alpha$. In a steady flow this balances drag, $C_DV^2/h$, as on the page about [forces](forces-on-air-parcels.md):

$$
V = \sqrt{\frac{g'h\sin\alpha}{C_D}} .
$$

- **A mountain evening.** With $\Delta T = 3\unit{K}$, $T = 280\unit{K}$, $h = 20\unit{m}$, $\alpha = 10^\circ$ and $C_D = 0.02$ (chosen large, to include mixing with the air above), $V = 4.3\unit{m/s}$.
- **An ice sheet.** With $\Delta T = 20\unit{K}$, $T = 240\unit{K}$, $h = 200\unit{m}$, a slope of only $1$ in $100$ and $C_D = 0.003$, $V = 23\unit{m/s}$.

The inputs are illustrative, but they show why Antarctica and Greenland have the great katabatic winds: the slope is gentle, yet the layer is deep, very cold and continuously renewed. Where valleys near the coast funnel the flow, speeds of around $160$ knots ($82\unit{m/s}$) are reported, far beyond this simple estimate. The wind strips snow from the surface and pushes sea ice away from the coast, leaving open water. In Greenland such storms are called *piteraq*.

Descending air warms by compression at $9.8\unit{K/km}$, so a katabatic wind must keep losing heat to the ice, or start very cold, to stay denser than its surroundings.

## Foehn: warm air from above

A **foehn** is a dry, relatively warm wind blowing down the lee side of a mountain range. In the Rocky Mountains it is called *chinook*. It can raise the temperature by as much as $14\unit{^\circ C}$ in a matter of hours. Two mechanisms do most of the explaining.

**1. Rain on the windward side.** Air at $10\unit{^\circ C}$ starts at $500\unit{m}$. It cools at the dry [adiabatic rate](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md), $9.8\unit{K/km}$, to the cloud base at $1\unit{km}$ ($5.1\unit{^\circ C}$). In cloud, condensation releases latent heat and it cools at only about $6\unit{K/km}$, reaching the ridge at $2.5\unit{km}$ with $-3.9\unit{^\circ C}$. If the condensed water has fallen as [rain or snow](../clouds-and-precipitation/orographic-precipitation.md), the air warms at the dry rate all the way down and arrives at $500\unit{m}$ with

$$
-3.9 + 9.8\times2.0 = 15.7\unit{^\circ C} .
$$

The gain is $(9.8 - 6.0)\unit{K/km}\times1.5\unit{km} = 5.7\unit{K}$. The relative humidity has dropped from $100\%$ at the ridge to about $33\%$.

**2. Air drawn down from aloft.** Many foehns blow without any rain upwind. If the low-level air is too stable or too slow to climb, it stays blocked on the windward side, and only air already near ridge height crosses. Suppose that the surroundings cool by $6.5\unit{K/km}$. At $2.5\unit{km}$ the air is at $-3.0\unit{^\circ C}$, and descending to $500\unit{m}$ it reaches $16.6\unit{^\circ C}$. The gain is $6.6\unit{K}$, with no condensation at all.

![Temperature and height for the two foehn mechanisms. Solid line with circles: air rises from the upwind valley, forms cloud above 1 km, loses its rain and descends dry. Dashed line with squares: air already at ridge height descends dry. The dotted line is the temperature of the surroundings upwind, falling by 6.5 K per km. Both reach the lee valley warmer than the air upwind](../../../figures/meteorology/winds/foehn-two-mechanisms.svg)

Turbulent mixing over the mountains and strong sunshine under the clear lee sky add further warming. The mechanisms often act together, in proportions that change from case to case. Foehn melts snow quickly and helps wildfires to spread. From the lee valley one sees a wall of cloud on the ridge, the *foehn wall*.

## Bora: the cold counterpart

The **bora** of the Adriatic is also air falling down a mountain side, and it also warms by $9.8\unit{K/km}$. The difference lies in where it comes from. Behind a cold front, a deep mass of cold air piles up on the inland side of the coastal range and spills over the passes. If it leaves a pass at $1\unit{km}$ with $-8\unit{^\circ C}$, it reaches the sea at $1.8\unit{^\circ C}$. When the coast was at $10\unit{^\circ C}$, this is a violent cold wind. Winds of this kind, fed by cold air that arrives from elsewhere rather than by cooling on the slope, are called **fall winds**.

The labels are not used in one way by everyone. Many authors reserve *katabatic* for cold winds driven by their own weight, while others call any downslope wind katabatic. The Santa Ana winds of California share features of both groups.

## Lee waves

Stable air pushed over a ridge sinks behind it, overshoots, and rises again. Each parcel oscillates at the buoyancy frequency $N$, explained in [stratification](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md), while the wind $U$ carries it along. In one period $2\pi/N$ it travels

$$
\lambda \approx \frac{2\pi U}{N} .
$$

For $N = 0.011\unit{s^{-1}}$, the value for an atmosphere cooling by $6.5\unit{K/km}$, the period is $9.5$ minutes, and a wind of $15\unit{m/s}$ gives $\lambda = 8.6\unit{km}$. The waves stand still relative to the mountain while the air blows through them. Where the crests reach saturation, smooth **lenticular clouds** form at the upwind edge and evaporate at the downwind edge, so they seem to hover. Below the crests the air can overturn in a turbulent **rotor**, a hazard for [aircraft](../applied-meteorology/aviation-meteorology.md). The same waves can accelerate the wind down the lee slope in foehn and bora storms.

The ratio $U/N$, here $1.4\unit{km}$, is also roughly the greatest height that the stream can climb. It tells whether low-level air crosses the range or is blocked, as in the second foehn mechanism.

## Common mistakes and limits

- **"Foehn needs rain on the other side."** Rain helps, but dry foehns are common.
- **"Descending air is always warm on arrival."** It always warms on the way down if no heat is lost; whether it arrives warm depends on its starting temperature, as the bora shows.
- **Mixing up the names.** A *valley wind* blows from the valley, up; a *mountain wind* blows from the mountain, down.
- **Trusting the estimates in detail.** Real layers mix, and the wave formula assumes uniform $U$ and $N$.

## Connections

The page joins the thermal circulation of [sea and land breezes](sea-and-land-breezes.md) to the lifting studied in [orographic precipitation](../clouds-and-precipitation/orographic-precipitation.md). Cold pools in valleys trap smoke, a theme of [air pollution meteorology](../applied-meteorology/air-pollution-meteorology.md), and drainage off the ice sheets shapes the climate of the polar regions.
