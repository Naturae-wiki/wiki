---
id: geology/igneous-rocks-and-volcanism/pyroclastic-deposits
title: "Pyroclastic flows, falls and deposits"
summary: "Tephra, ash fall, pyroclastic density currents and ignimbrites: how they are transported and what their deposits look like."
prerequisites: [geology/igneous-rocks-and-volcanism/volcanic-eruption-styles]
tags: [volcanism, tephra, pyroclastic-flow, ignimbrite, ash-fall]
aliases: ["depositi piroclastici", "colate piroclastiche", "ignimbriti"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pyroclastic rock"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pyroclastic_rock
    license: CC-BY-SA-4.0
    note: "Checked: size classes and rock names, fall layers drape relief while density currents thicken in valleys, welding, sizes of large ignimbrites."
  - title: "Pyroclastic flow"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pyroclastic_flow
    license: CC-BY-SA-4.0
    note: "Checked: origins (column collapse, dome collapse, lateral blast), speeds, temperatures, volumes, flow against surge, Saint-Pierre 1902."
  - title: "Ignimbrite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ignimbrite
    license: CC-BY-SA-4.0
    note: "Checked: composition and poor sorting, origin of the name, en masse and progressive aggradation models, welding and fiamme."
  - title: "Tephra"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Tephra
    license: CC-BY-SA-4.0
    note: "Checked: definition of tephra, sizes of ash, lapilli and blocks, sorting with distance, tephra layers as time markers."
---

An explosive eruption turns magma into fragments. What happens next depends on a simple comparison: is the mixture of gas and fragments lighter or heavier than the surrounding air? If it is lighter, it climbs, drifts with the wind and lets its particles rain down like dirty snow. If it is heavier, it falls back and rushes along the ground like an avalanche. The first case gives a **fall** deposit, the second the deposit of a **pyroclastic density current**. The two look different, and a geologist who can tell them apart can read an eruption that nobody saw.

## Fragments and their names

**Pyroclasts** are fragments produced by explosive volcanic activity. **Tephra** is the loose material, whatever its composition or manner of transport. It is classed by size:

| Diameter | Fragment | Rock when consolidated |
|---|---|---|
| over $64\unit{mm}$ | block (angular) or bomb (shaped while soft) | pyroclastic breccia, agglomerate |
| $2$ to $64\unit{mm}$ | lapilli | lapillistone |
| $0.063$ to $2\unit{mm}$ | coarse ash | coarse tuff |
| below $0.063\unit{mm}$ | fine ash | fine tuff |

By origin, fragments are *juvenile* if they are chilled new magma, such as glass shards and frothy **pumice**, and *accidental* if they are pieces of older rock torn from the conduit walls or picked up on the way. Crystals that had grown in the magma are found loose, often broken. "Ash" is therefore powdered rock and glass, not a product of burning.

## Rise or collapse?

The mixture leaving the vent is denser than air. Take the magma of [eruption styles](volcanic-eruption-styles.md), with a mass fraction $n = 0.04$ of steam at $T = 1123\unit{K}$. At atmospheric pressure $p = 10^5\unit{Pa}$ almost the whole volume is gas, so with $R_v = 461.5\unit{J/(kg\,K)}$ the density of the mixture is

$$
\rho = \frac{p}{nR_vT} = 4.8\unit{kg/m^3},
$$

four times that of air at $288\unit{K}$, $1.21\unit{kg/m^3}$. Only its speed carries it upwards. But the jet is turbulent and swallows air, which the hot fragments heat. Suppose each kilogram of mixture takes in $x$ kilograms of air with gas constant $R_a = 287\unit{J/(kg\,K)}$ and temperature $T_a$. Mixing at constant pressure gives

$$
T_x = \frac{c_mT + x\,c_aT_a}{c_m + x\,c_a},\qquad
\rho_x = \frac{(1 + x)\,p}{(nR_v + xR_a)\,T_x},
$$

with $c_m \approx 1100$ and $c_a \approx 1005\unit{J/(kg\,K)}$ the specific heats. For $x = 0.2$ the density is $1.6\unit{kg/m^3}$, still too heavy. For $x = 0.4$ it is $1.17\unit{kg/m^3}$, lighter than air, although the mixture is still above $600\unit{^\circ C}$. The column must absorb nearly $40\%$ of its own mass in air before the jet runs out of upward speed. If it does, it becomes a buoyant plume that can reach the stratosphere. If it does not, it collapses. A wide vent favours collapse, because air reaches the centre of the jet too slowly.

## Fall deposits

A particle in the plume sinks at a speed $v$ for which drag balances weight, while the wind $u$ carries it sideways. From a height $H$ it lands at a distance of about $uH/v$. For fine ash with diameter $d = 30\unit{\mu m}$ and density $\rho_p = 2500\unit{kg/m^3}$, Stokes' law with the viscosity of air $\eta = 1.5\times10^{-5}\unit{Pa\,s}$ gives

$$
v = \frac{\rho_pgd^2}{18\eta} = 0.08\unit{m/s}.
$$

From $20\unit{km}$ it needs almost three days, and a $15\unit{m/s}$ wind takes it $3700\unit{km}$ away. A $1\unit{cm}$ pumice falls through turbulent air at about $10\unit{m/s}$ and lands after about half an hour, some $30\unit{km}$ downwind. Fine ash in fact often falls sooner, because grains stick together.

The deposit carries the signature of this process:

- It **drapes** the ground with nearly the same thickness on hills and in valleys.
- It is **well sorted**: at one place the grains have similar fall speeds.
- Both thickness and grain size decrease away from the vent, mostly along the wind.

**Measuring an eruption that nobody saw.** Geologists measure the thickness $h$ at many points and draw contours of equal thickness, *isopachs*. In many deposits $h$ decreases exponentially with the square root of the area $A$ inside the contour, $h = h_0e^{-k\sqrt A}$. Summing the volume with $r = \sqrt A$, $\dd A = 2r\,\dd r$,

$$
V = \int_0^\infty h\,\dd A = \int_0^\infty 2r\,h_0e^{-kr}\,\dd r = \frac{2h_0}{k^2}.
$$

As an illustration, let the $30\unit{cm}$ isopach enclose $400\unit{km^2}$ and the $3\unit{cm}$ one $4900\unit{km^2}$, so $r = 20$ and $70\unit{km}$. Then $k = \ln10/50 = 0.046\unit{km^{-1}}$, $h_0 = 0.30\,e^{20k} = 0.75\unit{m}$, and $V = 0.71\unit{km^3}$. The volcanic explosivity index is $4$. The weak point is the thin distal ash, which is easily eroded and may follow a gentler curve: volumes found in this way tend to be too low.

![Fall, flow and surge deposits on the same hills and valleys, as a sketch with exaggerated thickness: a fall drapes everything evenly, a flow fills the valleys with a nearly flat top, and a surge is thicker in valleys but also covers the ridges. Lower right: the invented fall deposit of the worked example, whose thickness on a logarithmic scale is a straight line against the square root of the area inside each contour](../../../figures/geology/igneous-rocks-and-volcanism/pyroclastic-fall-flow-surge.svg)

## Pyroclastic density currents

A **pyroclastic density current** is a hot mixture of gas and fragments that moves along the ground because it is denser than air. Currents start when an eruption column collapses, when a steep lava dome breaks up, or when a volcano's flank gives way and releases a sideways blast, as at Mount St. Helens in 1980. Typical speeds are around $100\unit{km/h}$ and the highest near $700\unit{km/h}$. Temperatures are mostly between $200$ and $700\unit{^\circ C}$.

There is a continuous range between two extremes:

- A **pyroclastic flow** is concentrated. Particles touch and collide, and gas trapped between them reduces friction. It follows valleys.
- A **pyroclastic surge** is dilute and turbulent. It can cross ridges and even water. In 1902 a dilute current from Mount Pelée destroyed Saint-Pierre in Martinique, where nearly $30\,000$ people died.

A single current often has a dense base and a dilute cloud above, and the cloud can detach and go its own way.

**Why they travel far.** Treat the flow as a sliding mass with an effective friction coefficient $\mu$. After descending a height $h$ over a horizontal distance $L$, energy conservation gives $\tfrac12v^2 = g(h - \mu L)$. With $\mu = 0.2$, a flow that has descended $1000\unit{m}$ over $3\unit{km}$ moves at $\sqrt{2g(400\unit{m})} = 89\unit{m/s}$, about $320\unit{km/h}$, and on flat ground beyond it would stop $5\unit{km}$ from the source. Dry rock debris normally has $\mu \approx 0.6$ and would stop within $1.7\unit{km}$. The low value reflects the trapped gas; its exact origin is still studied. The mass cancels, so the estimate says nothing about why larger flows tend to go farther.

## Deposits of density currents: ignimbrites

An **ignimbrite** is the deposit of a pyroclastic density current rich in pumice. The New Zealand geologist Patrick Marshall coined the name from the Latin for fire and rain. It is typically a massive, **poorly sorted** mixture of ash, pumice lapilli and rock fragments, thick in valleys and thin or absent on heights. Dilute surges leave thinner beds, often with cross-bedding and low dunes. The largest ignimbrites exceed $1000\unit{km^3}$ and can be more than a kilometre thick where they pond inside a caldera.

If the material is still hot enough on arrival, the glass is soft. Shards stick together and the weight above squeezes the pumice into dark lenses called **fiamme**: the rock is a **welded tuff**. There is time for this, because a thick deposit cools slowly. By conduction alone a sheet $20\unit{m}$ thick needs of the order of $(10\unit{m})^2/\kappa \approx 5$ years, with $\kappa = 7\times10^{-7}\unit{m^2/s}$. How far welding depends on temperature, load, composition and water content is debated.

How the sheet is laid down is also discussed. In the *en masse* model the current stops all at once, like a debris flow. In the *progressive aggradation* model the deposit builds up from its base while the current continues to pass. Vertical changes of chemical composition within single units fit the second model better, since they record magma that changed during the eruption. The thickness of an ignimbrite is then not the thickness of the current.

## Common mistakes and limits

- **Calling every current a lava flow.** Lava is a coherent liquid. A pyroclastic current is gas with solid or soft fragments, and moves far faster.
- **Naming a deposit from grain size alone.** "Tuff" gives the size, not the process. Look at draping, sorting and bedding.
- **Expecting a single process.** One eruption commonly leaves fall layers, then surge and flow deposits.
- **Forgetting water.** Rain reworks loose tephra into mudflow deposits, which contain rounded pebbles or mud and were usually cooler.

## Connections

The fragments come from the processes described in [volcanic eruption styles](volcanic-eruption-styles.md), and thick ignimbrites go with [calderas](volcano-types-and-landforms.md). The dangers are treated in [volcanic hazards and monitoring](volcanic-hazards-and-monitoring.md). A tephra layer is laid down almost instantly over a wide area, which makes it an ideal marker for [stratigraphic correlation](../stratigraphy-and-dating/stratigraphic-correlation.md), and its crystals can often be dated by [argon methods](../stratigraphy-and-dating/potassium-argon-and-argon-argon-dating.md).
