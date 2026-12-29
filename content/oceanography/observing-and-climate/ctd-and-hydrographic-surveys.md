---
id: oceanography/observing-and-climate/ctd-and-hydrographic-surveys
title: "CTD instruments and hydrographic surveys"
summary: "Measuring conductivity, temperature and depth from ships, water sampling rosettes, and repeat hydrography sections."
prerequisites: [oceanography/seawater/measuring-salinity]
tags: [oceanography, ctd, hydrography, water-sampling, ocean-observations]
aliases: [sonda CTD, campagne idrografiche, rosetta campionatrice]
references:
  - title: "CTD (instrument)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/CTD_(instrument)"
    license: "CC-BY-SA-4.0"
    note: "Sensors, 24 Hz scans, lowering at about 0.5 m/s, downcast and upcast, titanium housings beyond 10,500 m, cost of sampling one point at a time."
  - title: "Nansen bottle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nansen_bottle"
    license: "CC-BY-SA-4.0"
    note: "Nansen bottle of 1894 with reversing thermometers, Niskin bottle of 1966 in plastic, closure by messenger or signal, up to 36 bottles on a rosette."
  - title: "Ocean temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_temperature"
    license: "CC-BY-SA-4.0"
    note: "Error of slow sensors on downcast and upcast; warming 1981-2019 of 0.4 °C per century at 1000 m, 0.1 at 2000 m and 0.3 at 4500 m near 55° S."
  - title: "World Ocean Circulation Experiment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/World_Ocean_Circulation_Experiment"
    license: "CC-BY-SA-4.0"
    note: "Field phase from 1990 to 1998, analysis and modelling until 2002, use of chemical tracers."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most of the ocean cannot be seen from a satellite. Radio waves and light are absorbed near the surface, so to know what the water is like at three thousand metres something has to go there. The classical way is to stop a ship, lower an instrument on a cable to just above the bottom, and bring it back with samples of water. The instrument is the **CTD**, named after conductivity, temperature and depth. Repeated along a line across an ocean, such casts produce a vertical slice of the sea. Many of the deep sections in textbooks were made in this way.

## What the instrument measures

A CTD has three basic sensors: a cell for electrical conductivity, a thermistor or platinum thermometer, and a pressure gauge. Everything else is calculated:

- **salinity** from conductivity, temperature and pressure, as explained in [measuring salinity](../seawater/measuring-salinity.md);
- **depth** from pressure;
- **density** from salinity, temperature and pressure through the [equation of state](../seawater/equation-of-state-of-seawater.md).

Other sensors often share the frame: dissolved oxygen, chlorophyll fluorescence, light, turbidity. The housing must resist the pressure; with titanium it can work deeper than $10\,500\unit{m}$. A conducting cable carries power and data, so the profile appears on board while the instrument is going down.

A typical sensor package records $24$ scans per second and is lowered at about $0.5\unit{m/s}$. That gives $24/0.5 = 48$ scans per metre, one every $2\unit{cm}$. Before electronic profilers, a cast with bottles and thermometers gave one value at each of a few tens of depths.

## From pressure to depth

Depth is not measured: pressure is. In water at rest the [hydrostatic balance](../../fluid-dynamics/fluid-statics/hydrostatic-pressure.md) is

$$
\frac{\dd p}{\dd z} = \rho g ,
$$

with $z$ the depth, positive downwards on this page, and $p$ the pressure above that of the atmosphere. Oceanographers use the decibar, $1\unit{dbar} = 10^4\unit{Pa}$, because it is close to the pressure of one metre of seawater.

If density were constant the depth would be $p/(\rho g)$. Seawater is slightly compressible, and we can include this with a linear law, neglecting the effects of temperature and salinity:

$$
\rho = \rho_0\left(1+\frac{p}{B}\right).
$$

Separate the variables and integrate from the surface:

$$
z = \int_0^p\frac{\dd p'}{\rho_0g\,(1+p'/B)} = \frac{B}{\rho_0g}\ln\!\left(1+\frac pB\right).
$$

*Worked example.* A CTD reads $5000\unit{dbar} = 5.0\times10^7\unit{Pa}$. Take $\rho_0 = 1028\unit{kg/m^3}$, $g = 9.81\unit{m/s^2}$, and $B = 2.34\times10^9\unit{Pa}$, which makes the density $1050\unit{kg/m^3}$ at that pressure. Then

$$
z = \frac{2.34\times10^9}{1028\times9.81}\,\ln(1.0214)\unit{m} = 4.91\times10^3\unit{m}.
$$

*Check:* the standard TEOS-10 software gives $4909\unit{m}$ at latitude $30^\circ$. The simple rule "one decibar is one metre" is wrong by $2\%$ here, and constant density $\rho_0$ would give $4958\unit{m}$. Because $g$ varies with latitude and density with place, data are stored against pressure, and depth is computed when needed.

## Sensors that do not agree in time

The three sensors sit centimetres apart and do not respond equally fast. This matters most for salinity. As a rule of thumb from the previous page, an error of $1\unit{K}$ in the temperature used for the calculation changes the salinity by about $0.9$.

Let the thermometer follow the true temperature $T$ with a time constant $\tau$. In a layer of constant gradient, crossed at speed $w$, its reading lags by the change that occurs in a time $\tau$:

$$
\delta T = \tau\,w\left|\frac{\dd T}{\dd z}\right| .
$$

*Example.* With an uncorrected lag $\tau = 0.1\unit{s}$, $w = 0.5\unit{m/s}$ and a sharp thermocline of $0.4\unit{K/m}$, $\delta T = 0.02\unit{K}$, and the salinity error is $0.018$. That is comparable with real differences between deep water masses, which are often a few hundredths. On the way down into colder water the reading is too warm, so the salinity comes out too low; on the way up the sign reverses. Such false **spikes** are reduced by pumping water at a steady rate past both sensors and by shifting the two records in time before combining them.

![Calculated salinity spike. Left: a thermocline between 20 and 25 m where temperature falls by 2 K, while the true salinity is uniform. Right: error of the computed salinity for a thermometer with a lag of 0.1 s, moving at 0.5 m/s. Solid line: going down. Dashed line: coming up.](../../../figures/oceanography/observing-and-climate/salinity-spike-from-sensor-lag.svg)

## Bottles: the rosette

Sensors drift, and many properties have no good sensor. Water must be collected.

The classical sampler is the **Nansen bottle** of 1894. Several were clamped on a cable; a weight sent down the wire turned each one over, closing it and fixing the reading of a *reversing thermometer*. The **Niskin bottle**, patented in 1966, is a plastic tube open at both ends, whose caps snap shut. Plastic contaminates samples less than brass.

Today up to $36$ bottles stand in a ring around the CTD, the **rosette**. They go down open, so that water flushes through them. The downcast profile shows where the interesting layers are. On the way up the winch stops at each chosen depth and a signal closes one bottle.

On deck the samples are drawn in a fixed order, dissolved gases first, because they exchange with the air. They serve two purposes:

- **calibration**: bottle salinities, measured in the laboratory against standard seawater, correct the drift of the conductivity cell; oxygen titrations do the same for the oxygen sensor;
- **chemistry**: [nutrients](../ocean-chemistry-and-life/nutrients-in-the-ocean.md), dissolved carbon, alkalinity, and *transient tracers* such as chlorofluorocarbons, whose known history in the air shows when a water mass was last at the surface.

## Sections and repeat hydrography

A **hydrographic section** is a line of stations, usually from coast to coast and from surface to bottom. Its price is ship time. Going down $5000\unit{m}$ at $0.5\unit{m/s}$ takes $2.8$ hours, and coming back as long, without counting stops for bottles. Assume $6$ hours per station, a section of $3000\unit{km}$, stations every $55\unit{km}$ and a ship steaming at $20\unit{km/h}$. The $56$ stations take $14$ days and the steaming about $6$: three weeks for one slice.

The spacing is a compromise. [Mesoscale eddies](../circulation/mesoscale-eddies.md) are tens to a few hundred kilometres wide; stations that are too far apart would mistake an eddy for a feature of the mean ocean.

From neighbouring profiles one computes the horizontal difference of density, and from it the change of the [geostrophic current](../circulation/geostrophic-currents.md) with depth. Temperature and salinity plotted against each other identify the [water masses](../circulation/water-masses-and-ts-diagrams.md).

The **World Ocean Circulation Experiment** surveyed the oceans in this way in its field phase from 1990 to 1998, with analysis until 2002. The international programme [GO-SHIP](https://www.go-ship.org/About.html) now repeats selected sections about once per decade.

Why must the work be so accurate? Between 1981 and 2019 the ocean warmed at a rate near $0.1\unit{^\circ C}$ per century at $2000\unit{m}$. Between two visits ten years apart that is $0.01\unit{K}$. To see it, each survey needs errors of a few thousandths of a degree, kept over decades and across different ships.

Even perfect sensors face natural variability. If temperature falls by $0.5\unit{K}$ per $1000\unit{m}$, an assumed but typical deep gradient, an internal wave or eddy that lifts the water by $20\unit{m}$ changes the temperature at fixed depth by the same $0.01\unit{K}$. Averaging many stations, and comparing water of equal density and not of equal depth, helps to separate the two.

## What ships still do best

[Argo floats](argo-and-autonomous-platforms.md) now collect far more profiles than ships, in all seasons. Standard floats stop at $2000\unit{m}$, though, and carry no bottles. Ships provide the full depth, the chemistry, and the reference values against which floats are checked. Their weakness is sampling: one place at a time, with few visits in winter storms.

Common mistakes:

- **Reading decibars as exact metres.** The difference grows to tens of metres in the deep sea.
- **Interpreting a narrow salinity spike in a thermocline as a real layer.** First check for sensor lag.
- **Comparing two sections as if they were climate means.** Each is a snapshot, a few weeks long, of an ocean full of eddies.
- **Using upcast data as if they were clean.** On the way up the sensors travel in the wake of the frame.
