---
id: oceanography/observing-and-climate/argo-and-autonomous-platforms
title: "Argo floats and autonomous platforms"
summary: "The global array of profiling floats, gliders, moorings and drifters, and what they have revealed about the ocean."
prerequisites: [oceanography/observing-and-climate/ctd-and-hydrographic-surveys]
tags: [argo, profiling-floats, gliders, ocean-heat-content, ocean-observing]
aliases: [galleggianti Argo, profilatori automatici, alianti sottomarini]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Argo (oceanography)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Argo_(oceanography)"
    license: "CC-BY-SA-4.0"
    note: "Cycle of 10 days, 1000 and 2000 m, float size and the density example at Station Papa, 3000 floats in November 2007, spacing of 3 degrees, one million profiles in 2012, seasonal bias, life span."
  - title: "Ocean heat content"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_heat_content"
    license: "CC-BY-SA-4.0"
    note: "Nearly 4000 floats in 2020, gain of the top 2000 m from 2003 to 2018: 0.58 +/- 0.08 W/m2 or 9.3 ZJ per year, record values in 2024 and 2025."
  - title: "Underwater glider"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Underwater_glider"
    license: "CC-BY-SA-4.0"
    note: "Buoyancy engine and wings, sawtooth path, missions of weeks to months and thousands of kilometres, depth ratings, sensors."
  - title: "Sea surface temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_surface_temperature"
    license: "CC-BY-SA-4.0"
    note: "Only for the array of moored and drifting buoys deployed across the equatorial Pacific between 1985 and 1994."
---

A research ship is an excellent laboratory and a poor sampling network. It is in one place at a time, it is expensive, and it seldom visits the Southern Ocean in winter. The solution was to leave the instruments at sea and let them work alone. A robot little more than a metre long sinks, drifts, rises while it measures, sends its data to a satellite and sinks again, for years, without a propeller. Several thousand of them now watch the upper half of the ocean continuously.

The idea rests on one economy: moving *vertically* in the sea is cheap. Water is stratified by very small differences in density, so a small change of volume is enough to travel two kilometres. The horizontal motion is left to the currents, and becomes a measurement.

## The cycle of an Argo float

**Argo** is an international array of **profiling floats**. A standard float repeats a cycle of about ten days:

1. it sinks to a *parking depth* of $1000\unit{m}$ and drifts there for about nine days;
2. it descends to $2000\unit{m}$;
3. it rises to the surface, recording conductivity, temperature and pressure on the way;
4. it transmits the profile and its position by satellite, then sinks again.

The sensors are those of a [CTD](ctd-and-hydrographic-surveys.md): salinity is computed from conductivity, temperature and pressure, and density from the equation of state. The surfacing is unavoidable, because sea water conducts electricity and radio waves do not get through it.

The displacement between two surfacings gives the mean current at the parking depth. A drift at $0.05\unit{m/s}$ covers $39\unit{km}$ in nine days. The float is also carried by the surface current while it transmits. At $0.3\unit{m/s}$, a stay of $10\unit{h}$ adds $11\unit{km}$ of spurious displacement, an error of $0.014\unit{m/s}$ if it is not corrected. Early floats did stay up for $8$ to $12$ hours. With faster satellite links the stay is about $20$ minutes, the displacement $0.4\unit{km}$ and the error below $0.001\unit{m/s}$.

## The buoyancy engine

By [Archimedes' principle](../../fluid-dynamics/fluid-statics/buoyancy.md) a float of mass $m$ and volume $V$ is in equilibrium where the water density equals $m/V$. The mass is fixed, so the float must change its volume. A pump pushes oil from inside the rigid hull into an external rubber bladder; the volume increases by the volume of the oil. Withdrawing the oil makes the float sink.

Let $\rho_\text{s}$ and $\rho_\text{d}$ be the water densities at the surface and at the greatest depth, and $V_\text{d}$ the volume that balances the float at depth. Neutrality at the two levels requires

$$
m = \rho_\text{d}V_\text{d} = \rho_\text{s}(V_\text{d}+\Delta V)
\quad\Rightarrow\quad
\frac{\Delta V}{V_\text{d}} = \frac{\rho_\text{d}-\rho_\text{s}}{\rho_\text{s}} .
$$

This assumes that the hull does not shrink. A real hull is compressed a little at depth and expands on the way up, by a fraction $\kappa\,\Delta p$, where $\kappa$ is its compressibility and $\Delta p$ the change of pressure. That part is free, and the pump must supply only

$$
\frac{\Delta V_\text{pump}}{V_\text{d}} \approx \frac{\rho_\text{d}-\rho_\text{s}}{\rho_\text{s}}-\kappa\,\Delta p .
$$

**Worked example.** At a station in the Gulf of Alaska, typical values are $\rho_\text{s}=1025.6\unit{kg/m^3}$ and, at $2000\unit{m}$, $\rho_\text{d}=1036.9\unit{kg/m^3}$. Most of the difference is the compression of the water itself. For a hull of $16\,600\unit{cm^3}$,

$$
\Delta V = 16\,600\times\frac{11.3}{1025.6}\unit{cm^3} = 183\unit{cm^3},
$$

about a glass of oil. If all of it were pumped out against the pressure at $2000\unit{m}$, $2.0\times10^7\unit{Pa}$, the work would be $p\,\Delta V = 3.7\unit{kJ}$. That is an upper limit for the ideal work, since part of the oil can be pumped higher up, although a real pump wastes some energy as well. Four years contain about $146$ cycles, hence at most $0.53\unit{MJ}$, or $0.15\unit{kWh}$, of ideal pumping work. **Check:** this is a modest load for a pack of batteries, which is compatible with the observed lifetimes: the mean first exceeded four years for floats deployed in 2005.

**Why the float stays at its parking depth.** Suppose it is pushed down slightly. The surrounding water becomes denser, by compression and by stratification. If the hull is stiffer than water, the density of the float increases less, so it is now lighter than its surroundings and returns. The equilibrium is stable, and costs no energy.

![(a) Schematic of one float cycle, depth against time: descent to 1000 metres, drift for about nine days, dive to 2000 metres and measuring ascent (thick red). The speeds of the vertical legs are illustrative. (b) Standard error of a global mean built from N independent profiles, for a local scatter of 0.3 K assumed in the text; the point for one year treats all its profiles as independent, which is optimistic; the dotted line is the mean warming of the top 2000 metres in one year](../../../figures/oceanography/observing-and-climate/float-cycle-and-sampling-error.svg)

## How many floats are needed

The original plan asked for one float every $3^\circ$ of latitude and longitude, about $3000$ in all. That number was reached in November 2007, and by 2020 the array had nearly $4000$. The ocean covers $3.6\times10^{14}\unit{m^2}$, so each of $4000$ floats represents $9\times10^4\unit{km^2}$, a square of $300\unit{km}$ on a side. This is wider than many [mesoscale eddies](../circulation/mesoscale-eddies.md). Argo therefore does not map single eddies. It samples them at random and relies on averages.

If the local scatter of a quantity is $s$ and $N$ profiles are independent, the standard error of their mean is $s/\sqrt N$. Take $s=0.3\unit{K}$ as an illustrative value for the eddy scatter of the temperature averaged over $2000\unit{m}$. With $N=4000$, one cycle gives $0.3/\sqrt{4000}=0.005\unit{K}$.

Is that good enough for climate? From 2003 to 2018 the top $2000\unit{m}$ gained $9.3\times10^{21}\unit{J}$ per year. With density $1025\unit{kg/m^3}$ and specific heat $3990\unit{J/(kg\,K)}$, treating the whole ocean area as at least $2000\unit{m}$ deep, the mean warming is

$$
\frac{9.3\times10^{21}}{3.6\times10^{14}\times1025\times3990\times2000}\unit{K} \approx 0.003\unit{K}
$$

per year. One cycle cannot detect it, but some $36$ cycles a year and many years can. The gain is smaller than $\sqrt{36}$, because a float often stays in the same eddy for several cycles and its successive profiles are not fully independent. The random error is not the main worry. A sensor drift of $0.003\unit{K}$ common to all floats would imitate a full year of warming, whatever $N$ is. For this reason ship-based measurements of high accuracy remain necessary as a reference.

## Gliders, moorings and drifters

Each platform samples a different part of space and time.

| Platform | Moves by | Strong point | Weak point |
| --- | --- | --- | --- |
| Profiling float | currents | global coverage | no control of position |
| Glider | buoyancy and wings | repeated sections, coasts, fronts | slow |
| Mooring | fixed to the bottom | rapid changes at one place | one place |
| Surface drifter | surface currents | temperature and surface flow | no profile |

A **glider** has the same buoyancy engine and a pair of wings. In a steady glide its net weight in water is balanced by lift $L$ and drag $D$. Lift is perpendicular to the path and drag is along it, so a path inclined at an angle $\gamma$ to the horizontal satisfies $\tan\gamma = D/L$. With an illustrative $L/D = 2$, each kilometre of descent gives two kilometres forward, and so does each kilometre of ascent. The track is a sawtooth, steered between fixes at the surface. Missions last from weeks to months and can cover thousands of kilometres. Common models are limited to $200$ to $1500\unit{m}$, and special ones have reached $6000\unit{m}$.

**Moorings** resolve what the ten-day cycle misses, such as tides and the passage of [equatorial waves](../circulation/equatorial-currents-and-waves.md). An array of moored and drifting buoys was placed across the equatorial Pacific from 1985 to 1994 to follow [El Niño](../circulation/el-nino-and-la-nina.md).

## What the array has changed

- **Seasons.** South of $30^\circ\mathrm S$, the older data contain four times as many profiles in summer as in winter. The Argo data show no such bias.
- **Quantity.** The millionth Argo profile came in November 2012, twice what research ships collected in the whole twentieth century.
- **Heat.** The warming of the top $2000\unit{m}$ is observed directly, with new records in both 2024 and 2025. Its use in the energy budget is explained in [ocean heat uptake](../../climate-science/carbon-ocean-and-cryosphere/ocean-heat-uptake.md).
- **Salt.** Salty regions of the surface are becoming saltier and fresh ones fresher. This is interpreted as a sign of a stronger water cycle.

Gaps remain. Standard floats do not see the water below $2000\unit{m}$; *Deep Argo* floats, tested since 2014, are designed for $4000$ or $6000\unit{m}$. Coverage under sea ice, in marginal seas and in narrow boundary currents is thinner than the average suggests. A growing group of floats also measures oxygen, chlorophyll, nutrients and pH.

## Common mistakes

- **"Floats follow the water."** They follow it horizontally at the parking depth. They do not move vertically with it, so the path is not that of a water parcel.
- **"More floats remove every error."** Averaging reduces independent errors. Shared calibration errors and unsampled regions remain.

Floats see the interior at scattered points, while [satellite altimetry](satellite-altimetry.md) sees the whole surface but nothing below. Together they separate the expansion of warming water from the addition of new water.
