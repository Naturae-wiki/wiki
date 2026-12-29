---
id: geology/geomorphology/landscape-evolution
title: "Landscape evolution"
summary: "The balance of tectonic uplift and erosion, process rates, steady-state topography and the cycle concepts of Davis and Penck."
prerequisites: [geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport, geology/tectonics-and-mountain-building/isostasy]
tags: [geomorphology, erosion, tectonic-uplift, denudation, cosmogenic-nuclides]
aliases: ["evoluzione del paesaggio", "evoluzione del rilievo", "ciclo di erosione di Davis"]
references:
  - title: "Cycle of erosion"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cycle_of_erosion
    license: CC-BY-SA-4.0
    note: "Checked: stages of Davis, first detailed account in 1889, peneplain, Penck's posthumous work of 1924, parallel retreat of L. C. King, criticism and present status."
  - title: "Denudation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Denudation
    license: CC-BY-SA-4.0
    note: "Checked: definition, measurement from river loads and cosmogenic isotopes, stream power law, yearly variation up to a factor of five, uplift rates often above denudation rates."
  - title: "Cosmogenic nuclide"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Cosmogenic_nuclide
    license: CC-BY-SA-4.0
    note: "Checked: spallation in the top 60 cm or so, half-life of beryllium-10 of 1.387 million years, production varying by a factor of 30 between sea level and 5 km."
  - title: "Geomorphology"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geomorphology
    license: CC-BY-SA-4.0
    note: "Checked: landscapes as a balance of uplift and denudation, rivers as local base level, views of Davis and Penck, feedbacks between climate and tectonics."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Mountains look permanent, but every river carrying mud is taking them away. At the rates measured today, erosion could remove a mountain range in a time that is short compared with the age of the continents. High ground exists because something keeps lifting it, or did so not very long ago. The shape of the land is the running balance of two opposing processes, like the level of water in a leaking bath with the tap open. Landscape evolution studies how that balance changes with time, and what a landscape can tell about its past.

## Three rates that must not be confused

**Erosion** detaches and carries away rock and soil. **Denudation** is the total lowering of the land by all processes, including material removed in solution. At a point on the ground, define

- $U$, the **rock uplift rate**: the upward speed of the rock relative to a fixed level;
- $E$, the denudation rate, as a thickness of rock removed per unit time;
- **surface uplift**, the change of ground elevation $z$.

The three are linked by a budget:

$$
\frac{\partial z}{\partial t} = U - E .
$$

This is exact as bookkeeping if rock moves only vertically and no sediment is deposited. Rock may rise quickly while the surface stays where it is. Typical rates are given in millimetres per year, and $1\unit{mm/yr}$ is the same as $1\unit{km}$ per million years.

Erosion cannot lower land without limit. The lowest level to which running water can cut is **base level**, for most rivers the sea, and for each hillslope the river at its foot.

**Isostasy pays back.** Removing rock lightens the crust, which rises, as [isostasy](../tectonics-and-mountain-building/isostasy.md) requires. Over a wide region in full balance, taking off a thickness $E$ of density $\rho_c$ lifts the rest by $(\rho_c/\rho_m)E$, with $\rho_m$ the density of the mantle. With $2670$ and $3300\unit{kg/m^3}$ the ratio is $0.81$. The mean surface falls by only 19% of the thickness removed, so lowering a region by $1\unit{km}$ on average means eroding $5.2\unit{km}$ of rock. This is why old, worn-down belts expose rocks that were once deep in the crust.

## Steady-state topography

Erosion generally becomes faster as land becomes steeper and higher. Rivers cutting into rock are often described by the **stream-power law** $E = KA^mS^n$, in which $A$ is the area drained upstream, $S$ the channel slope, $K$ a measure of how easily the rock is eroded and $m$, $n$ positive exponents.

This gives a feedback that opposes change. If uplift exceeds erosion, slopes steepen until erosion catches up. When $E = U$ everywhere, elevation no longer changes: the landscape is in **steady state**. Solving for slope,

$$
S = \left(\frac{U}{KA^m}\right)^{1/n},
$$

so faster uplift or harder rock means steeper rivers. Steady state does not mean that nothing happens. Rock passes through a fixed shape, as water does through a standing wave in a river. Hillslopes follow the rivers, but only up to the angle at which they fail: beyond it, faster uplift brings more [landslides](mass-wasting.md) and hardly steeper slopes.

How long does the adjustment take? Take a deliberately simple model in which the mean denudation rate is proportional to mean height $h$ above base level, $E = h/\tau$. Let $U_\text{t}$ be the rate at which tectonics alone would raise the surface, so that $U = U_\text{t} + (\rho_c/\rho_m)E$. The budget becomes

$$
\frac{\dd h}{\dd t} = U_\text{t} - \left(1 - \frac{\rho_c}{\rho_m}\right)\frac h\tau .
$$

If $U_\text{t}$ drops to zero, $h$ decays exponentially, not in time $\tau$ but in $\tau/(1 - \rho_c/\rho_m) = 5.2\,\tau$. For $\tau = 4$ million years this is $21$ million years. If $U_\text{t}$ is constant, $h$ approaches a steady value over the same time.

![Left: mean height computed from the simple model in the text, with a characteristic erosion time of 4 million years, for three histories of uplift: sudden, constant, and rising then falling over 40 million years. The names mark the idea each curve illustrates, not models by those authors. Right: beryllium-10 in quartz at the surface against steady erosion rate, in metres per million years, for a production of 4 atoms per gram per year. The dashed line neglects radioactive decay](../../../figures/geology/geomorphology/uplift-histories-and-beryllium.svg)

## Davis, Penck and King

The first general theories were built without measured rates. **William Morris Davis** set out his *cycle of erosion* in detail in 1889. Land is raised, in the usual version quickly, and then left at rest. In *youth* rivers cut deep valleys and relief grows. In *maturity* relief is greatest, and then slopes become gentler as the uplands are lowered. In *old age* little remains but a low, rolling plain near base level, the **peneplain**. New uplift starts another cycle.

**Walther Penck**, whose main work appeared after his death in 1924, held that uplift and denudation act at the same time. The form of slopes then depends on their ratio and on whether uplift is speeding up or slowing down. **Lester King** argued that slopes keep their angle and retreat parallel to themselves, leaving broad plains at their foot.

Each saw part of the truth. Davis's cycle resembles what the budget predicts for a short pulse of uplift, and Penck's view is closer to the modern equation. The cycle was criticised because it was largely deductive, represented processes poorly, and needed long periods of stability followed by sudden movement. Whether particular high, flat surfaces are uplifted peneplains is still debated.

## Measuring erosion

**From rivers.** Weigh what the river exports. Suppose a basin of $10^5\unit{km^2}$ sends out 50 million tonnes of suspended, bed and dissolved load per year. At $2700\unit{kg/m^3}$ this is $1.85\times10^7\unit{m^3}$ of rock, a layer of $0.19\unit{mm}$ per year over the basin. Loads can vary up to fivefold from one year to the next, farming increases them and dams trap them, so a few years of data may mislead.

**From cosmic rays.** Fast neutrons from cosmic rays split oxygen and silicon nuclei in quartz and make beryllium-10, with a half-life of $1.387$ million years. The production rate $P$ falls with depth $x$ as $e^{-\rho x/\Lambda}$, with $\Lambda \approx 160\unit{g/cm^2}$, so it drops by a factor $e$ in about $60\unit{cm}$ of rock. A grain in ground eroding at steady speed $\varepsilon$ was at depth $x = \varepsilon t$ a time $t$ ago. Adding what it gathered on the way up, and allowing for decay with constant $\lambda$,

$$
N = \int_0^\infty P\,e^{-\rho\varepsilon t/\Lambda}\,e^{-\lambda t}\,\dd t = \frac{P}{\lambda + \rho\varepsilon/\Lambda} .
$$

The slower the erosion, the longer the grain stays near the surface and the more atoms it holds.

**Example.** Quartz from near sea level, where $P \approx 4$ atoms per gram per year, holds $N = 10^5$ atoms per gram. With $\rho = 2.7\unit{g/cm^3}$ and $\lambda = 5.0\times10^{-7}\unit{yr^{-1}}$,

$$
\varepsilon = \frac\Lambda\rho\left(\frac PN - \lambda\right) = 59.3\unit{cm}\times3.95\times10^{-5}\unit{yr^{-1}} = 2.3\times10^{-3}\unit{cm/yr},
$$

or $23\unit{m}$ per million years. The result is an average over the time needed to remove one attenuation length, $59.3/0.00234 \approx 25$ ka. Sand from a river mixes grains from the whole basin and gives a basin average. If instead a boulder has not eroded, $\varepsilon = 0$, the same nuclide gives the time since it was exposed, for example by a retreating [glacier](glacial-landforms.md). $P$ depends on altitude and latitude: it is some 30 times larger at $5\unit{km}$ than at sea level.

Slower histories, over millions of years, come from minerals that record when rock cooled on its way to the surface.

## Common mistakes and limits

- **Equating rock uplift with surface uplift.** High erosion can cancel fast rock uplift.
- **"Erosion lowers mountains, so it cannot raise them."** Valleys cut into a plateau unload the crust, and the peaks between them can rise even as mean height falls.
- **Reading age from appearance.** A rugged landscape is not necessarily young. Hard rock, climate and present uplift also make steep land.
- **Assuming steady state.** Climate and base level change faster than many landscapes adjust. A $^{10}\mathrm{Be}$ rate also assumes steady erosion, and a recent landslide upsets it.
- **Mixing time scales.** Rates over years, millennia and millions of years need not agree.

How strongly climate controls erosion, and so tectonics, is an open question.

## Connections

The removal of grains is treated in [erosion and sediment transport](../weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md). The stream-power law is developed in [river profiles and base level](river-profiles-and-base-level.md), and the source of uplift in [orogeny](../tectonics-and-mountain-building/orogeny.md). Old erosion surfaces buried by sediment are [unconformities](../stratigraphy-and-dating/unconformities.md).
