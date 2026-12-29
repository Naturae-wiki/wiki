---
id: hydrology/groundwater/groundwater-recharge
title: "Groundwater recharge"
summary: "Diffuse and focused recharge, methods to estimate it from water balance, tracers and water-table fluctuations."
prerequisites: [hydrology/groundwater/regional-groundwater-flow, hydrology/surface-water/infiltration]
tags: [groundwater, recharge, water-balance, tracers]
aliases: [Ricarica delle falde, Infiltrazione efficace]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Groundwater recharge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Groundwater_recharge"
    license: "CC-BY-SA-4.0"
    note: "Definition, diffuse and focused recharge, list of estimation methods, urban and climate effects, global order of magnitude."
  - title: "Specific storage"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Specific_storage"
    license: "CC-BY-SA-4.0"
    note: "Table of specific yields: fine sand 10-28%, average 21%; silt 3-19%, average 8%."
  - title: "Baseflow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Baseflow"
    license: "CC-BY-SA-4.0"
    note: "Baseflow as delayed supply to streams between rainfall events; effects of leaking urban pipes and of irrigation."
---

Rain that soaks into the ground does not all reach the groundwater. Most of it is held by the soil, taken up by roots and returned to the air. The part that escapes the roots and arrives at the water table is **groundwater recharge**. It is the income of an aquifer: in the long run, what leaves through springs, rivers and wells must be balanced by it, or the stored volume falls. Recharge is also one of the hardest terms of the water cycle to know, because it takes place out of sight, varies from field to field and is often a small difference between large quantities.

## What is counted, and in which units

Recharge $R$ is a volume of water per unit area and unit time that crosses the water table downwards. It is usually given as a depth per year: $1\ \mathrm{mm/yr}$ is one litre per square metre per year, or $1000\ \mathrm{m^3}$ per square kilometre per year.

Three quantities should be kept apart:

- [infiltration](../surface-water/infiltration.md) is the water that enters the soil surface;
- *deep drainage* (or potential recharge) is the water that passes below the roots;
- recharge is the water that reaches the water table. It can arrive much later than the drainage, if the unsaturated zone is thick, and it can be less, if a layer of clay diverts the water sideways.

As an order of magnitude, the source used here states that the direct redistribution of water by people, about $24\,000\ \mathrm{km^3}$ per year, is roughly twice the global recharge. This puts global recharge near $12\,000\ \mathrm{km^3}$ per year. Such totals come largely from global hydrological models, not from direct measurement, and are uncertain.

## Diffuse and focused recharge

**Diffuse recharge** comes from rain or melting snow that infiltrates over wide areas and percolates through the soil. **Focused recharge** comes from places where water collects: river beds, lakes, wadis, wetlands and small depressions of the ground. Focused recharge generally becomes more important as the climate becomes drier.

The reason is a threshold. Soil holds water against gravity up to its *field capacity*, and drainage becomes appreciable when that store is full ([soil moisture](../surface-water/soil-moisture-and-the-unsaturated-zone.md)). A simple calculation shows the effect. Suppose that the soil can still take up $50\ \mathrm{mm}$, and that $30\ \mathrm{mm}$ of rain falls.

- If the rain infiltrates where it falls, the store is not filled and the drainage is zero.
- If one third of the rain runs off from $90\%$ of the area and collects on the remaining $10\%$, the low ground receives $30+10\times0.9/0.1=120\ \mathrm{mm}$. After filling the store, $70\ \mathrm{mm}$ drain there. Averaged over the whole area this is $7\ \mathrm{mm}$.

The same rain gives nothing or something, depending on how it is distributed. For this reason an average rainfall and an average soil can predict zero recharge where recharge does occur. The threshold also favours intense or long wet periods and cool seasons, when plants use little water.

People change recharge in both directions. Paving reduces infiltration, but leaking water pipes and sewers add water, so recharge under a city can exceed that of the countryside around it. Irrigation can add recharge below the fields. In *managed aquifer recharge*, water is put underground on purpose, through basins, modified river beds or wells.

## The water balance and its weakness

For the root zone, conservation of water over a chosen period reads

$$
R=P-ET-Q_s-\Delta S_w ,
$$

where $P$ is precipitation, $ET$ [evapotranspiration](../water-cycle/evapotranspiration.md), $Q_s$ surface runoff and $\Delta S_w$ the increase of the water stored in the soil, all in millimetres. The equation is exact if no other flows exist and if the drainage below the roots reaches the water table. The difficulty is the error. If the terms are independent, their standard uncertainties add in squares.

Take a dry site with $P=400\pm20\ \mathrm{mm}$, $ET=370\pm37\ \mathrm{mm}$, and negligible runoff and change of storage. Then

$$
R=30\ \mathrm{mm},\qquad \sigma_R=\sqrt{20^2+37^2}\ \mathrm{mm}=42\ \mathrm{mm}.
$$

Good data, with errors of $5\%$ and $10\%$, leave the recharge unknown even in sign. In a wet climate, where $R$ is a large part of $P$, the same method is useful. This is why dry regions need tracers.

## The chloride method

Chloride arrives with rain and dry dust, dissolves easily, and is hardly used by plants or bound by most soils. Evaporation and roots remove water and leave the chloride behind, so the water that drains is saltier than rain. The ratio of the two concentrations measures the loss of water.

Assume that the atmosphere is the only source of chloride, that none leaves with surface runoff, and that the system is steady over the time the water takes to travel. The mass that enters per unit area and year equals the mass that drains:

$$
P\,C_P=R\,C_R\quad\Longrightarrow\quad R=P\,\frac{C_P}{C_R},
$$

where $C_P$ is the mean concentration in precipitation, with the dry deposit included, and $C_R$ that in the draining water.

**Example.** With $P=400\ \mathrm{mm/yr}$, $C_P=2\ \mathrm{mg/L}$ and $C_R=40\ \mathrm{mg/L}$, the recharge is $R=400\times2/40=20\ \mathrm{mm/yr}$, or $5\%$ of the rain. An error of $20\%$ in $C_P$ gives an error of $20\%$ in $R$, that is $4\ \mathrm{mm/yr}$: relative errors do not grow, unlike in the balance above. The main dangers are hidden sources of chloride, such as old marine salts, fertilisers or road salt. They raise $C_R$ and make $R$ too small.

A tracer can also date the water. If a labelled layer of water sinks through soil of volumetric water content $\theta$ and pushes the older water ahead of it, its velocity is $R/\theta$. With $R=20\ \mathrm{mm/yr}$ and $\theta=0.10$ it moves $0.2\ \mathrm{m}$ per year, and needs a century to cross $20\ \mathrm{m}$. In thick dry soils the water arriving today may record the climate of the past.

## The water-table fluctuation method

In an unconfined aquifer, water that arrives at the water table raises it. A depth $R$ of water fills the drainable pores of a layer of thickness $R/S_y$, where $S_y$ is the *specific yield* ([porosity and storage](porosity-and-storage-in-aquifers.md)). Meanwhile the aquifer keeps draining towards streams, so the level would have fallen without recharge. If $\Delta h$ is the height of the peak above the *extrapolated recession*, and not above the previous minimum,

$$
R=S_y\,\Delta h .
$$

![Computed water table with two recharge events of 40 and 20 mm, a specific yield of 0.20 and an exponential recession. The rise is measured from the extended recession (dashed).](../../../figures/hydrology/groundwater/water-table-fluctuation.svg)

In the computed record of the figure the first rise is $0.20\ \mathrm{m}$ above the dashed curve, so that $R=0.20\times0.20\ \mathrm{m}=40\ \mathrm{mm}$, the amount that was put in. In reality the weak point is $S_y$. For fine sand, tabulated values range from $0.10$ to $0.28$, so the same rise could mean $20$ to $56\ \mathrm{mm}$. The method works best for shallow water tables that react sharply. It sees the events, but not a constant recharge balanced by constant drainage, which leaves the level unchanged. Changes of air pressure, pumping nearby and air trapped by the wetting front can also move the level.

## The view from the stream

If all the recharge of a basin comes out in its stream, the mean [baseflow](../surface-water/hydrographs-and-baseflow.md) divided by the area is the mean recharge. A baseflow of $0.50\ \mathrm{m^3/s}$ from $100\ \mathrm{km^2}$ gives

$$
R=\frac{0.50\times3.156\times10^{7}\ \mathrm{m^3/yr}}{1.0\times10^{8}\ \mathrm{m^2}}=0.158\ \mathrm{m/yr}\approx160\ \mathrm{mm/yr}.
$$

It is a lower limit if plants near the stream or wells take groundwater before it arrives, or if groundwater leaves below the stream towards [another flow system](regional-groundwater-flow.md).

Each method averages over its own area and time: a well records one place and one storm, chloride the years or centuries of travel, baseflow a whole basin. Different results are therefore not necessarily contradictory, and it is good practice to compare several.

One common mistake is to treat recharge as the amount that can be pumped without effects. Before pumping, recharge was already balanced by natural discharge. A new withdrawal must come from storage, from more recharge or from less discharge to [streams and wetlands](groundwater-surface-water-interaction.md), even when it is smaller than the recharge. As for the future, more intense rainfall may increase recharge in many places, while longer droughts and higher evapotranspiration may reduce it; the balance of these effects is still under study.
