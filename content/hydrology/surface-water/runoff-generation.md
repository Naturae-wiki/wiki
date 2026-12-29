---
id: hydrology/surface-water/runoff-generation
title: "Runoff generation"
summary: "Infiltration-excess and saturation-excess overland flow, subsurface stormflow, and variable source areas."
prerequisites: [hydrology/surface-water/infiltration]
tags: [hydrology, runoff, overland-flow, hillslope-hydrology]
aliases: [formazione dei deflussi, deflusso superficiale, aree sorgenti variabili]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Surface runoff"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Surface_runoff"
    license: "CC-BY-SA-4.0"
    note: "Infiltration excess (Hortonian) and saturation excess (Dunne) overland flow, where each is common, antecedent moisture, subsurface return flow, urban areas."
---
Walk through a forest in steady rain and you will probably see no water running over the ground. Yet the stream at the bottom of the slope is rising. Walk across a car park in the same rain and sheets of water flow to the drains. The rain is the same; the paths differ. **Runoff generation** is the study of these paths: which parts of the land feed the stream during a storm, by which route, and how fast.

## Three routes to the stream

**Infiltration-excess overland flow** occurs when rain falls faster than the soil can absorb it. The surface ponds, small hollows fill, and the rest runs downhill over soil that may still be dry a little way below. It is also called *Hortonian* flow, after Robert Horton.

**Saturation-excess overland flow** occurs where the soil is already full. The water table has risen to the surface, no space is left, and rain runs off even if it is gentle. It is also called *Dunne* runoff. It often mixes with **return flow**, water that infiltrated higher up, moved through the soil and comes out again near the foot of the slope.

**Subsurface stormflow** moves sideways within the soil, often above a less permeable layer, quickly enough to contribute to the rise of the stream. A fourth supply, slower groundwater discharge, sustains the stream between storms.

The first two are easily confused, since both look like water on the ground. The test is what limits the entry of water: the *rate* at which the surface conducts it in the first case, the *space* left in the soil in the second.

## Where each one dominates

Infiltration excess needs intense rain or a poor surface. It is common in arid and semi-arid regions, where storms are intense and the ground is often sealed by a crust, and on paved, compacted or some burnt land.

In humid regions with dense vegetation, infiltration capacity usually exceeds ordinary rain intensities. Runoff then comes mainly from saturated ground near streams and in hollows, and from flow below the surface. This is a tendency, not a law. One hillside can switch from one mechanism to another between seasons, or within a single extreme storm.

## Deriving the saturated area

Why does the foot of a slope saturate first? Consider a strip of hillside $1\ \mathrm{m}$ wide, with distance $x$ measured from the divide. Soil of thickness $D$ lies on impermeable rock. Assume that

1. water percolates to the base of the soil at a steady, uniform rate $R$ (a depth per unit time);
2. it then flows downslope as a layer parallel to the ground, so the hydraulic gradient equals the ground slope $\tan\beta$;
3. the lateral saturated conductivity $K$ is uniform.

In the steady state, the water crossing a section at $x$ is all that entered above it. Per unit width the flow is

$$
q(x) = R\,x .
$$

By [Darcy's law](../../structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils.md) a saturated layer of thickness $y$ carries $q = K\,y\tan\beta$. The most that the soil can carry corresponds to $y = D$:

$$
q_{\max}(x) = T\tan\beta(x), \qquad T = KD ,
$$

where $T$ is the **transmissivity**, in $\mathrm{m^2/s}$ or $\mathrm{m^2/day}$. The soil is saturated to the surface wherever supply exceeds this limit:

$$
\boxed{\;\frac{R\,x}{T\tan\beta} \ge 1\;}
$$

*Dimensions:* $(\mathrm{m/day})(\mathrm{m})/(\mathrm{m^2/day})$ is a pure number. In a real valley, contour lines curve and the flow converges, so $x$ is replaced by the upslope area $a$ drained per unit length of contour. The condition then says that ground is likely to be saturated where $a/\tan\beta$ is large: at the foot of long slopes, in flat valley floors and in converging hollows. The logarithm $\ln(a/\tan\beta)$ is known as the **topographic wetness index**, and can be mapped from elevation data.

## Worked example: a source area that grows

Take a concave slope $100\ \mathrm{m}$ long, with $\tan\beta = 0.30-0.0026\,x$ ($x$ in metres), falling from $0.30$ at the divide to $0.04$ at the stream. Let the soil be $1\ \mathrm{m}$ thick with $K = 10\ \mathrm{m/day}$, about $1.2\times10^{-4}\ \mathrm{m/s}$, so $T = 10\ \mathrm{m^2/day}$. Saturation begins where $Rx = 10(0.30-0.0026x)$, that is, with $R$ in $\mathrm{m/day}$,

$$
x_s = \frac{3.0}{R+0.026} .
$$

| $R$ (mm/day) | $x_s$ (m) | Saturated part of the slope |
|---|---|---|
| 2 | beyond the stream | none |
| 5 | 97 | 3% |
| 10 | 83 | 17% |
| 20 | 65 | 35% |

![Computed for the worked example. The thick falling line is the greatest lateral flow that the soil can carry at each distance from the divide. The rising lines are the flows supplied by steady recharge of 5, 10 and 20 millimetres per day. Each marker shows where supply meets capacity; from there to the stream, at 100 metres, the soil is saturated to the surface](../../../figures/hydrology/surface-water/saturation-along-a-hillslope.svg)

The saturated strip expands uphill as the slope gets wetter and shrinks as it dries. This is the idea of the **variable source area**: at a given moment, a changing part of the basin produces the overland flow.

**Consequence for a storm.** Suppose $40\ \mathrm{mm}$ of gentle rain falls, all of which infiltrates outside the saturated strip and stays there for the duration of the storm. If the strip covers 3% of the slope, the direct runoff is about $1.3\ \mathrm{mm}$; if it covers 35%, it is $14\ \mathrm{mm}$. The same rain gives almost eleven times as much runoff on the wet slope. Antecedent moisture can thus matter as much as the rain itself, a point central to [flood risk](floods-and-flood-risk.md).

**Limits.** The steady state is a strong assumption. As computed below, water needs weeks to cross this slope, so a storm of a few hours cannot bring it to a steady state. $R$ should be read as the mean percolation of the previous weeks, which sets the strip's width at the start of the storm.

## How fast each route is

**Over the surface.** Let an excess of $20\ \mathrm{mm/h}$ form along $100\ \mathrm{m}$ of slope. At the bottom the flow per unit width is $q = (0.020/3600)\times100 = 5.6\times10^{-4}\ \mathrm{m^2/s}$. For a thin sheet, Manning's formula for the mean speed is $v = y^{2/3}\sqrt{\tan\beta}/n$ in SI units, with $n$ a roughness coefficient. Since $q = vy$,

$$
y = \left(\frac{q\,n}{\sqrt{\tan\beta}}\right)^{3/5} .
$$

With slope $0.10$ and an illustrative $n = 0.10$ for a rough surface, $y = 5.6\ \mathrm{mm}$ and $v = 0.10\ \mathrm{m/s}$. At that speed $100\ \mathrm{m}$ take about $17$ minutes.

**Through the soil.** The mean speed in the pores is $K\tan\beta/n_e$, with $n_e$ the porosity that takes part in the flow. For $K = 10\ \mathrm{m/day}$, $\tan\beta = 0.2$ and $n_e = 0.4$ it is $5\ \mathrm{m/day}$, and $100\ \mathrm{m}$ take $20$ days.

The second result seems to exclude any part for the soil in a storm. Two effects explain why it does contribute. First, root channels, animal burrows and cracks, together called **macropores**, can conduct much faster than the soil around them. Second, a rise of the water table travels faster than the water itself. Rain that enters a wet slope raises the pressure, and water already stored near the stream is pushed out. The stream rises at once, but with *old* water.

## Telling the paths apart

Tracers make this visible. Rain and stored water usually differ in isotopes or dissolved salts. If the stream carries a mixture, conservation of water and of tracer give the fraction of stored, pre-event water:

$$
X = \frac{C_\text{stream}-C_\text{rain}}{C_\text{stored}-C_\text{rain}} .
$$

As an invented example, values of $20$ in rain, $80$ in stored water and $62$ in the stream at its peak give $X = 42/60 = 0.70$. The method assumes two sources with constant, distinct compositions. It identifies the *age* of the water, not its path: old water may arrive as return flow over the surface.

Other evidence comes from walking the basin in the rain to map saturated ground, from shallow wells, and from the shape of the [hydrograph](hydrographs-and-baseflow.md).

## Common mistakes

- **"Runoff means that the rain exceeded the infiltration capacity."** On saturated ground it occurs in light rain, even on a very permeable soil.
- **"The whole basin contributes equally."** Often a small part supplies most of the overland flow. The outline of the [drainage basin](drainage-basins.md) shows where water *can* come from, not where it does.
- **"A rapid rise of the stream proves overland flow."** Pressure effects in wet soil can produce it too.
- **"Paving only adds volume."** It also replaces slow paths by fast ones, so the peak comes earlier and higher.

Adding the contributions of all paths over time gives the storm response of the river, described in [Streamflow hydrographs and baseflow](hydrographs-and-baseflow.md) and simplified in the [unit hydrograph](unit-hydrograph.md).
