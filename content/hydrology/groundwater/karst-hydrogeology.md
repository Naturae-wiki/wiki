---
id: hydrology/groundwater/karst-hydrogeology
title: "Karst hydrogeology"
summary: "Flow through conduits and fractures in limestone, springs, rapid recharge, tracer tests and vulnerability to pollution."
prerequisites: [hydrology/groundwater/aquifers-and-aquitards, geology/geomorphology/karst-and-caves]
tags: [groundwater, karst, springs, tracer-tests]
aliases: [Idrogeologia carsica, Acquiferi carsici, Sorgenti carsiche]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Karst"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Karst"
    license: "CC-BY-SA-4.0"
    note: "Growth of conduits by dissolution, limits of aquifer tests, Barton Springs velocities 0.8-11.3 km/d, vulnerability, share of drinking water (about 25% as of 2007)."
  - title: "Karst spring"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Karst_spring"
    license: "CC-BY-SA-4.0"
    note: "High and variable discharge, arrival within a few days of rain, types of springs (estavelle, Vauclusian, submarine, intermittent), poor filtering."
---

In a sandy aquifer, water creeps through millions of tiny pores and may need years to travel a kilometre. In a limestone massif it can cover the same distance in a few hours, because it runs through pipes and caves that the water itself has dissolved. The study of groundwater in such rocks is **karst hydrogeology**. Its central fact is contrast: a small volume of large openings carries most of the flow, while a large volume of small openings holds most of the water. Rules learnt in sand, about velocity, filtering or the use of a single well, can fail badly here.

## An aquifer that builds itself

Water that contains carbon dioxide dissolves calcite, as described in [karst and caves](../../geology/geomorphology/karst-and-caves.md). It first enters narrow fractures and bedding planes. A fracture that is slightly wider than its neighbours carries more fresh, aggressive water, so it is enlarged faster, and then carries still more. This positive feedback concentrates the flow into a few **conduits** that join like the branches of a river and lead to a spring.

The result is described with three kinds of openings, or *porosities*:

- the **matrix**, the pores between the grains and crystals of the rock;
- the **fractures**, from hairline cracks to openings of some millimetres;
- the **conduits**, from centimetres to caves many metres wide.

Karst develops best in dense, fractured limestone. In chalk, which is very porous, the flow is spread more evenly and conduits are usually less developed. The proportions differ from one aquifer to another, so "limestone" on a geological map is not enough to predict the behaviour (see [aquifers and aquitards](aquifers-and-aquitards.md)).

## How fast each opening carries water

The mechanism of the contrast is the friction on the walls, which matters less and less as the opening grows.

**Fracture.** For [laminar flow](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md) between two smooth parallel walls a distance $a$ apart, the mean velocity under a gradient of head $i$ follows from the parabolic profile. With $y$ measured from the middle and $\nu$ the kinematic viscosity, the balance of forces is $\nu\,\dd^2u/\dd y^2=-gi$. With $u=0$ at $y=\pm a/2$,

$$
u(y)=\frac{gi}{2\nu}\left(\frac{a^2}{4}-y^2\right),\qquad
v=\frac1a\int_{-a/2}^{a/2}u\,\dd y=\frac{g\,a^2}{12\,\nu}\,i .
$$

The discharge per unit length of fracture is $va\propto a^3$ (the *cubic law*). An opening twice as wide carries eight times as much water, which explains the feedback above.

**Conduit.** In a pipe of diameter $D$ the flow is usually turbulent. The balance between the slope of the head and the friction on the walls is expressed by the Darcy-Weisbach formula with friction factor $f$:

$$
i=\frac{f}{D}\,\frac{v^2}{2g}\quad\Longrightarrow\quad v=\sqrt{\frac{2gDi}{f}} .
$$

Here $v$ grows as $\sqrt i$, not as $i$, so [Darcy's law](hydraulic-conductivity.md) does not hold.

**Example.** Take $i=10^{-4}$ in a conduit, with $D=1.0\ \mathrm{m}$ and an assumed $f=0.10$ for rough walls:

$$
v=\sqrt{\frac{2\times9.81\times1.0\times10^{-4}}{0.10}}=0.14\ \mathrm{m/s}\approx12\ \mathrm{km/d},\qquad Q=v\,\frac{\pi D^2}{4}=0.11\ \mathrm{m^3/s}.
$$

The Reynolds number $vD/\nu$ is about $1.4\times10^5$ with $\nu=10^{-6}\ \mathrm{m^2/s}$: turbulent, as assumed. For comparison, dye tests in the Barton Springs part of the Edwards Aquifer in Texas gave velocities of $0.8$ to $11.3\ \mathrm{km/d}$, so the estimate is slightly above the observed range; a rougher or winding conduit, or a smaller gradient, would lower it. A fracture with $a=1\ \mathrm{mm}$ and the same gradient gives $v=8\times10^{-5}\ \mathrm{m/s}$, or $7\ \mathrm{m/d}$. In a matrix with an assumed conductivity of $10^{-7}\ \mathrm{m/s}$ and porosity $0.10$, the pore velocity is $10^{-10}\ \mathrm{m/s}$, that is $3\ \mathrm{mm}$ per year. In a real massif, the gradients in the three systems are different, but no plausible difference removes the contrast.

## Recharge and springs

Recharge has two forms. Part of the rain seeps slowly through soil and small fractures. Another part enters directly through *sinkholes* and swallow holes, where whole streams disappear, with hardly any filtering. Karst plateaus can therefore be rainy and yet have few surface rivers.

The conduits converge, so the outflow is concentrated in few **springs**, some with a very large discharge. They can react to a storm within hours or days, and may become turbid. Some dry up in the dry season. An *estavelle* works as a spring or as a sink according to the season; a *Vauclusian* spring rises under pressure from a deep flooded shaft; many submarine springs flow from conduits drowned by the rise of the sea.

The decrease of the discharge after rain reveals the store behind the spring. If a reservoir releases water in proportion to the volume $V$ it holds, $Q=\alpha V$, and conservation gives $\dd V/\dd t=-Q$, so that

$$
\frac{\dd Q}{\dd t}=-\alpha Q\quad\Longrightarrow\quad Q=Q_0\,e^{-\alpha t},\qquad V_0=\frac{Q_0}{\alpha}.
$$

A karst spring often needs two or more such terms: a fast one for the conduits and a slow one for the fractures and matrix.

![Computed recession of a spring as the sum of a fast and a slow reservoir, on a logarithmic scale. The late straight part reveals the slow store.](../../../figures/hydrology/groundwater/karst-spring-recession.svg)

In the figure, the fast reservoir starts at $4.0\ \mathrm{m^3/s}$ with $\alpha=0.25\ \mathrm{d^{-1}}$, the slow one at $1.0\ \mathrm{m^3/s}$ with $\alpha=0.010\ \mathrm{d^{-1}}$. The stored volumes are

$$
V_1=\frac{4.0\times86\,400}{0.25}=1.4\times10^6\ \mathrm{m^3},\qquad V_2=\frac{1.0\times86\,400}{0.010}=8.6\times10^6\ \mathrm{m^3}.
$$

The conduits supply $80\%$ of the peak, but the slow store contains $86\%$ of the water. It keeps the spring alive in summer. The separation is a model: different sums of exponentials can fit the same record, and the terms do not correspond exactly to physical compartments.

## Tracing the hidden paths

A pumping test assumes a uniform aquifer, and a map of heads assumes that levels vary smoothly between wells. In karst, two boreholes a few metres apart may find a cave and solid rock. Conventional tests therefore need to be completed by observing the springs and by **tracer tests**. A harmless fluorescent dye is poured into a sinking stream, and the possible springs are sampled for days or weeks. The test shows which points are connected, how long the water takes, and how much of the dye returns:

$$
M=\int Q(t)\,c(t)\,\dd t .
$$

For example, if a spring of steady $0.50\ \mathrm{m^3/s}$ shows a mean concentration of $2.0\ \mathrm{\mu g/L}$ above the background for $20\ \mathrm{h}$, the volume is $3.6\times10^4\ \mathrm{m^3}$ and the mass is $72\ \mathrm{g}$. If $200\ \mathrm{g}$ were injected, $36\%$ has been recovered. The rest may have reached other springs, stayed in slow parts, or been adsorbed or degraded.

Tests often show that underground basins do not follow the surface watersheds, and that a connection seen at high water is absent at low water. A single test describes one state of the system. A negative result does not prove that there is no connection: the dye may have been too diluted, or the sampling too short.

## Vulnerability

Karst supplies a large share of drinking water, about a quarter of the world demand according to an estimate reported for 2007 (estimates of this kind vary with the definition). It is also easily polluted. In sand, slow flow gives time for filtering, adsorption and the death of microbes. In a conduit, water from a farmyard or a leaking sewer can reach a spring in days, almost unchanged except for dilution. Sinkholes used as dumps are direct entrances.

Two habits of thought must be corrected. Clear water is not necessarily clean, and one good analysis in dry weather says little, because pollution often arrives in pulses after storms. Moreover, fast flushing does not mean fast recovery: a substance that has entered the matrix or the sediments of the conduits can return slowly for years. The general laws of [contaminant transport](contaminant-transport-in-groundwater.md) still hold, but a single velocity and a single dispersion coefficient rarely describe the whole aquifer.

For the same reasons the area to protect around a spring is chosen from travel times and tracer tests more than from distance. Exchange with rivers, which can sink and reappear several times, is the extreme case of [groundwater and surface water interaction](groundwater-surface-water-interaction.md).
