---
id: hydrology/groundwater/aquifers-and-aquitards
title: "Aquifers and aquitards"
summary: "Confined and unconfined aquifers, perched water, the water table, and the rocks and sediments that make good aquifers."
prerequisites: [hydrology/water-cycle/hydrological-cycle, geology/weathering-and-sedimentary-rocks/clastic-sedimentary-rocks]
tags: [groundwater, aquifer, water-table, hydrogeology]
aliases: [acquiferi e acquitardi, falda freatica, falda artesiana]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Aquifer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aquifer"
    license: "CC-BY-SA-4.0"
    note: "Definitions, perched water, water table and capillary fringe, storativities, Deccan basalt and Chalk, flow rates, Guarani and Great Artesian Basin figures."
  - title: "Hydraulic conductivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydraulic_conductivity"
    license: "CC-BY-SA-4.0"
    note: "Range table (after Bear 1972) supporting the conductivities chosen for sand and clay; vertical flow through semi-confining layers."
---

Groundwater rarely fills great caves or runs in underground rivers. Mostly it fills the small spaces between grains of sand, or the cracks of a rock, as water fills a sponge. Two questions decide whether such a body of rock is useful: how much water it holds, and how easily it lets the water go. A layer that yields water readily to a well or a spring is an aquifer. A layer that holds water but passes it on with great reluctance is an aquitard. The way the two are stacked determines where the water stands in a well, how fast a well field runs into trouble, and how exposed the water is to pollution from above.

## The water table

Rain that escapes evaporation and the roots moves down through the ground, as one branch of the [hydrological cycle](../water-cycle/hydrological-cycle.md). Near the surface the pores contain both water and air. This is the **unsaturated zone**, or vadose zone. Below some depth the pores are full: this is the **saturated zone**, or phreatic zone.

The **water table** is the surface on which the pressure of the pore water equals that of the atmosphere, so that its gauge pressure $u$ is zero. Below it $u>0$, and water flows into an open hole. Above it $u<0$: the water is held by capillary suction and does not flow into a hole. The water table is not exactly the top of the full pores. Capillary forces keep a thin layer above it saturated too, the **capillary fringe**, which is thicker in fine sediments ([capillarity](../../fluid-dynamics/fluid-statics/capillarity.md)).

The energy of the water per unit weight is the hydraulic head

$$
h=z+\frac{u}{\gamma_w},
$$

in metres, where $z$ is the elevation and $\gamma_w=9.81\unit{kN/m^3}$ the unit weight of water. It is the level to which water rises in a pipe open at the point considered. At the water table $u=0$, so there $h=z$: the elevation of the water table is itself the head.

## Aquifer, aquitard, aquiclude

An **aquifer** is a saturated body of rock or sediment that yields a useful quantity of water to wells and springs. The definition is partly economic, since what is useful depends on the need. An **aquitard** is a layer of low hydraulic conductivity, such as clay or unfractured rock, which slows the flow between aquifers. If it were completely impermeable it would be called an **aquiclude**. This is an idealisation, a good one when the leakage is negligible over the time of interest.

Why does water run *along* aquifers and *across* aquitards? Let a flow line cross the boundary between layers of conductivity $K_1$ and $K_2$, making angles $\theta_1$ and $\theta_2$ with the normal. By [Darcy's law](../../structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils.md) the flux is $q=-K\,\nabla h$ in each layer. Two conditions hold on the boundary:

- no water is created there, so the normal flux is continuous: $K_1\,\partial_n h_1=K_2\,\partial_n h_2$;
- the head is continuous, so its derivative along the boundary is too: $\partial_s h_1=\partial_s h_2$.

In isotropic layers the flow is parallel to the gradient, so $\tan\theta=\partial_s h/\partial_n h$. We divide the second condition by the first:

$$
\frac{\tan\theta_1}{K_1}=\frac{\tan\theta_2}{K_2}
\quad\Longrightarrow\quad
\frac{\tan\theta_1}{\tan\theta_2}=\frac{K_1}{K_2}.
$$

Take sand with $K_1=10^{-4}\unit{m/s}$ over clay with $K_2=10^{-9}\unit{m/s}$. A flow line that runs in the sand only $1^\circ$ away from the horizontal boundary, $\theta_1=89^\circ$, enters the clay with $\tan\theta_2=10^{-5}\tan 89^\circ$, that is $\theta_2=0.03^\circ$: practically vertical.

## Confined, unconfined and perched

An **unconfined aquifer** has no confining layer above it. Its upper limit is the water table, which rises and falls as water is added or removed. The shallowest aquifer of a region is usually of this type.

A **confined aquifer** lies beneath a confining layer and is full to the top, with $u>0$ there. Water in a well rises *above* the top of the aquifer, to the **potentiometric surface**, the surface that maps the head. It is not a surface of water: nothing is found there until somebody drills. If it stands above the ground, the well flows without a pump. Wells in confined aquifers are called *artesian*. The pressure usually comes from an outcrop, where the same layer reaches the surface at higher ground, is unconfined and receives recharge.

![Schematic section, not to scale. The dashed line is the potentiometric surface of the confined aquifer, the thin blue line the water table. Well A taps the unconfined aquifer, wells B and C the confined one; C flows at the surface. A small clay lens carries perched water.](../../../figures/hydrology/groundwater/confined-unconfined-section.svg)

For example, let the top of a confined aquifer be $60\unit{m}$ below ground and its potentiometric surface $5\unit{m}$ above ground. The pore pressure at the top is $u=9.81\times65=638\unit{kPa}$, against $9.81\times60=589\unit{kPa}$ for water standing at ground level. The extra $49\unit{kPa}$ is what makes the well flow.

The two types also release water differently. When the head falls, an unconfined aquifer drains its pores, and yields more than about $1\%$ of the volume drained. A confined aquifer remains full: it yields only what comes from the expansion of the water and the squeezing of the grain skeleton. Its [storativity](porosity-and-storage-in-aquifers.md) is much less than $0.01$, down to about $10^{-5}$.

**Perched water** is a small saturated body above the main water table, held up by a lens of clay. It forms if water arrives faster than the lens can pass it. Let recharge $R$ fall on a lens of thickness $d$ and conductivity $K'$, with ponded water of depth $H$ on top and air at atmospheric pressure below. The head falls by $H+d$ across $d$, so in a steady state

$$
R=K'\,\frac{H+d}{d}\quad\Longrightarrow\quad H=d\left(\frac{R}{K'}-1\right).
$$

There is perching only if $R>K'$. For $R=300\unit{mm/yr}=9.5\times10^{-9}\unit{m/s}$, $K'=10^{-9}\unit{m/s}$ and $d=1\unit{m}$ we get $H=8.5\unit{m}$. A lens of limited width will not hold so much, and most of the water spills over its edges.

## What makes a good aquifer

Porosity alone is not enough: the pores must be large and connected.

- **Sand and gravel**, left by rivers, coasts and wind, are the classic porous aquifers. In [clastic rocks](../../geology/weathering-and-sedimentary-rocks/clastic-sedimentary-rocks.md) good sorting helps, while cement and thin layers of shale hinder the flow.
- **Clay** has many pores, but tiny ones. It is the typical aquitard.
- **Fractured rocks** carry water in cracks. The Chalk of south-east England has a fair porosity but passes little water between its grains. Its good wells owe their yield mainly to fissures. Parts of the Deccan basalts of India are porous yet poorly permeable, and make poor aquifers.
- **Limestone** dissolves along its cracks and can develop conduits ([karst](karst-hydrogeology.md)). In the Barton Springs part of the Edwards aquifer of Texas, dyes have travelled $0.8$ to $11.3\unit{km}$ in a day, whereas $0.3\unit{m}$ per day is already fast in a porous aquifer.

The volumes are large. The Guarani aquifer of South America covers about $1.2$ million $\mathrm{km^2}$ and holds about $40\,000\unit{km^3}$ of water. This is a layer of water $40\,000/1.2\times10^6\unit{km}=33\unit{m}$ thick, which is reasonable for a system whose thickness is given as $50$ to $800\unit{m}$.

## A worked example: how much does an aquitard leak?

A sand aquifer has $K=10^{-4}\unit{m/s}$, thickness $30\unit{m}$, porosity $0.25$ and a horizontal gradient of $0.002$. Above it lie $10\unit{m}$ of clay with $K'=10^{-9}\unit{m/s}$, and then an upper aquifer whose head is $5\unit{m}$ higher. Consider a square of side $10\unit{km}$.

**Along the aquifer.** The discharge is $Q=10^{-4}\times0.002\times30\times10^4=0.060\unit{m^3/s}$, or $1.9$ million $\mathrm{m^3}$ per year.

**Across the clay.** The flux is $q=10^{-9}\times5/10=5\times10^{-10}\unit{m/s}$, only $16\unit{mm}$ per year. Over $10^8\unit{m^2}$ it is $0.050\unit{m^3/s}$, or $1.6$ million $\mathrm{m^3}$ per year.

The two are comparable: a tiny flux acts on an enormous area. On a regional scale "impermeable" clay may supply much of the water of the aquifer beneath it. As a check, the water in the sand moves at $10^{-4}\times0.002/0.25=8\times10^{-7}\unit{m/s}$, or $0.07\unit{m}$ per day, below the $0.3\unit{m}$ per day regarded as high.

## Common mistakes and where this leads

- **Treating the potentiometric surface as a water table.** Drilling down to that level does not reach the water of the confined aquifer. One must drill through the confining layer.
- **Comparing levels of wells in different aquifers.** Each layer has its own head, and a map must use wells that tap the same one.
- **Reading "confined" as "isolated".** The layer may leak, may have gaps, and is absent at the outcrop. The same formation can be confined in one place and unconfined in another.
- **Assuming that confined water is always better protected and renewed.** Slow renewal is the other side of protection.

The next steps are to measure how much water is held and released ([porosity and storage](porosity-and-storage-in-aquifers.md)) and how easily it moves ([hydraulic conductivity](hydraulic-conductivity.md)).
