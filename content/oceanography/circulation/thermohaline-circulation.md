---
id: oceanography/circulation/thermohaline-circulation
title: "Thermohaline circulation"
summary: "The density-driven overturning of the global ocean, the conveyor belt picture, upwelling of deep water and its timescale."
prerequisites: [oceanography/circulation/deep-water-formation]
tags: [overturning-circulation, conveyor-belt, sandstrom-theorem, deep-upwelling, southern-ocean]
aliases: [circolazione termoalina, nastro trasportatore oceanico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Thermohaline circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermohaline_circulation"
    license: "CC-BY-SA-4.0"
    note: "Definition, conveyor belt, route, Sandström's experiments, oldest water about 1000 years in the North Pacific, debate on where deep water upwells."
  - title: "Southern Ocean overturning circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Southern_Ocean_overturning_circulation"
    license: "CC-BY-SA-4.0"
    note: "Upwelling of 27 ± 7 Sv, split 22 ± 4 and 5 ± 5 Sv, about 80% of deep water rising there, 60-90 years for half the water, role of the westerlies."
  - title: "Atlantic meridional overturning circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atlantic_meridional_overturning_circulation"
    license: "CC-BY-SA-4.0"
    note: "Why deep water forms in the Atlantic and not in the Pacific, return pathways, position of Antarctic Bottom Water below North Atlantic Deep Water."
---

Water that sinks off Greenland this winter may not see the sky again for centuries. It creeps south through the Atlantic, mixes with colder water from Antarctica, and spreads into the Indian and Pacific Oceans. Somewhere it rises, drifts back near the surface, and in the end returns to the North Atlantic. This slow overturning renews the deep sea and stores heat and carbon in it.

The name **thermohaline circulation** comes from *thermo*, temperature, and *haline*, salt: the two things that set the density of sea water. The name says what makes water sink. It does not say what keeps the circulation going, and this difference is the central point of the page.

## The conveyor belt and its limits

Dense water is made in two regions, as explained in [deep water formation](deep-water-formation.md).

- **North Atlantic Deep Water** forms around Greenland and flows south at depths of about $1.5$ to $4\unit{km}$.
- **Antarctic Bottom Water** is denser. It lies beneath, and spreads north along the bottom of the basins that are open to the Southern Ocean.

Why the Atlantic and not the North Pacific? The surface of the Atlantic is saltier. Winds carry part of the water that evaporates there across Central America, and it falls as rain into the Pacific. Pacific surface water is too fresh to sink more than several hundred metres, even when it is very cold.

The oceanographer Wallace Broecker drew this as a **conveyor belt**, a single loop through all the oceans. The picture is good for the main idea: the basins are connected, and what sinks in one place must rise in others. Taken literally it misleads. There is no single ribbon of water. There are at least two overturning cells, linked in the Southern Ocean, and eddies, gyres and mixing scatter neighbouring parcels onto very different paths.

![Schematic section from Antarctica to the Arctic through the Atlantic, not to scale. Blue: North Atlantic Deep Water, which rises towards the surface in the Southern Ocean. Dark: Antarctic Bottom Water, which spreads north and returns by mixing with the water above. Red: warm return flow near the surface](../../../figures/oceanography/circulation/overturning-cells-schematic.svg)

## Can cooling alone drive it?

A pan of soup overturns because it is heated from *below*. The ocean is heated and cooled at the same level, its surface. In 1908 Johan Sandström argued from experiments that this makes a great difference. A simple energy argument shows why.

Follow a closed streamline of a steady flow, and integrate the equation of motion along it. The kinetic energy returns to its starting value, gravity does no net work around a closed loop, and the Coriolis force is perpendicular to the velocity. What remains is

$$
-\oint\frac1\rho\,\dd p+\oint\vec F\cdot\dd\vec l=0 ,
$$

with $\rho$ the density, $p$ the pressure and $\vec F$ the friction force per unit mass. If friction only brakes the motion, the second term is negative, so the first must be positive. Let $\nu=1/\rho$ be the specific volume. Since $p\nu$ returns to the same value after a loop, $\oint(p\,\dd\nu+\nu\,\dd p)=0$ and therefore

$$
\oint p\,\dd\nu>0 .
$$

The water must **expand at high pressure and contract at low pressure**, as in any [heat engine](../../thermodynamics/second-law/heat-engines.md) that delivers work. High pressure means depth. So the water has to be warmed at a greater depth than that at which it is cooled, or $\vec F$ must include a force that pushes, such as the wind.

Sunlight is absorbed near the surface. Heat reaches the deep water mainly because winds and [tides](../waves-and-tides/tidal-dissipation.md) stir it down: see [ocean mixing](ocean-mixing.md). Without them, cooling at the poles would fill the deep sea with cold water, and the deep circulation would become very weak. Sinking is caused by density, but the **energy** is thought to come largely from winds and tides; how much the surface heating and cooling contribute is still discussed. For this reason many authors prefer the neutral name *meridional overturning circulation*.

## Where does the deep water rise?

There are two ways back to the surface.

**Through mixing.** Turbulence warms the deep water from above, and it rises across the density layers. The balance between uniform upwelling and mixing is derived in [ocean mixing](ocean-mixing.md). It requires more mixing than is measured in most of the open ocean, though strong mixing over rough topography supplies part of it.

**Along sloping layers in the Southern Ocean.** Around Antarctica no continent blocks the flow, and strong westerly winds blow all the way round. A westerly wind stress $\tau_x$ drives an [Ekman transport](ekman-transport.md) to its left in the southern hemisphere, that is northwards. The volume transport per unit width is $\tau_x/(\rho|f|)$, with $f$ the Coriolis parameter. Along a latitude circle of length $\ell$ the total is

$$
\Psi=\frac{\tau_x\,\ell}{\rho|f|}.
$$

This water must be replaced from below. The layers of equal density slope steeply upwards to the south across the [Antarctic Circumpolar Current](antarctic-circumpolar-current.md), so deep water can come up along them with little mixing. Eddies carry water the opposite way and cancel part of the wind's effect.

*Example.* At $55^\circ$ S, $\ell=2.3\times10^7\unit{m}$ and $|f|=1.19\times10^{-4}\unit{s^{-1}}$. For stresses of $0.10$ to $0.15\unit{N/m^2}$, assumed here as typical of strong steady westerlies, $\Psi=19$ to $28\unit{Sv}$ ($1\unit{Sv}=10^6\unit{m^3/s}$). *Check:* the observed upwelling of deep water in the Southern Ocean is estimated at $27\pm7\unit{Sv}$. The order of magnitude is right, although a full comparison must include the eddies.

Of these $27\unit{Sv}$ about $22\pm4$ become lighter at the surface and move north, and $5\pm5$ become denser and sink again as bottom water. It is estimated that some $80\%$ of the deep water returns in the Southern Ocean. The share of the North Pacific is debated: Broecker placed most of the upwelling there, while more recent models and observations favour the south.

## How long does a cycle take?

The mean time that water spends in a reservoir is its volume divided by the flow through it. This **residence time** assumes a steady state.

The ocean covers $A=3.6\times10^{14}\unit{m^2}$ and is $3.7\unit{km}$ deep on average. The part below $1\unit{km}$ has a volume of roughly $V=A\times2.7\unit{km}=9.7\times10^{17}\unit{m^3}$. If $27\unit{Sv}$ are $80\%$ of the upwelling, the total is $\Psi_\text{tot}=34\unit{Sv}$, and

$$
t=\frac V{\Psi_\text{tot}}=\frac{9.7\times10^{17}\unit{m^3}}{3.4\times10^7\unit{m^3/s}}=2.9\times10^{10}\unit{s}\approx900\unit{yr}.
$$

The uncertainty of $\pm7\unit{Sv}$ alone allows from about $700$ to $1200$ years. *Check:* the oldest deep waters, in the North Pacific, have been away from the surface for about $1000$ years.

The average hides a wide spread. A deep current along a western boundary, $100\unit{km}$ wide, $2\unit{km}$ thick and carrying $17\unit{Sv}$, flows at $8.5\unit{cm/s}$, and could cover $15\,000\unit{km}$ in six years. Spread over a basin $5000\unit{km}$ wide, the same transport moves at $1.7\unit{mm/s}$ and needs three centuries. Real parcels do some of both. For the last part of the way, from $1$-$3.5\unit{km}$ up to the surface in the Southern Ocean, half of the water is estimated to need $60$ to $90$ years.

## How it is measured

The speeds are too small to be followed with current meters everywhere, so the evidence is indirect.

- **Tracers.** Dissolved oxygen falls and nutrients rise with time since the last contact with air. *Carbon-14* [decays](../../nuclear-physics/decays/radioactive-decay-law.md) with a half-life of $5700$ years: in $1000$ years of isolation $11\%$ of it disappears. Surface water already starts with less than the air and water masses mix, so an age needs corrections.
- **Density sections.** The geostrophic relation gives transports between stations across a basin.
- **Moored arrays.** Since 2004 one has measured the [Atlantic overturning](atlantic-meridional-overturning-circulation.md) continuously at $26^\circ$ N. Two decades are short beside a cycle of centuries.

## Common mistakes

- **Equating it with the Gulf Stream.** The Gulf Stream is mainly part of a wind-driven [gyre](ocean-gyres.md) and would exist without deep sinking.
- **Thinking that sinking water pulls the surface water behind it** as the main motor. Without a return path to the surface, the sinking would stop once the deep basins were full.
- **Taking an age as a travel time.** Every sample is a mixture of waters with many histories.
- **Believing that a slow flow is unimportant.** Even at millimetres per second it renews practically the whole deep ocean in a millennium.

The balance between cooling, which helps the northern sinking, and fresh water, which hinders it, can have more than one solution. The two-box model of Henry Stommel shows this, and is worked out in [abrupt climate change](../../climate-science/paleoclimate/abrupt-climate-change.md).
