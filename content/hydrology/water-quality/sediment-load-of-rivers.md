---
id: hydrology/water-quality/sediment-load-of-rivers
title: "Sediment load of rivers"
summary: "Suspended and bed load measurement, sediment rating curves, sediment yield of basins and its controls."
prerequisites: [hydrology/surface-water/river-discharge-measurement, geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport]
tags: [sediment, rivers, erosion]
aliases: [Trasporto solido dei fiumi, Portata solida, Torbida fluviale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Sediment transport"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sediment_transport"
    license: "CC-BY-SA-4.0"
    note: "Bed, suspended, wash and dissolved load, table of Rouse numbers, bed load generally 5-10% of the total."
  - title: "Sediment transport in the Yankee Fork of the Salmon River, Idaho, water years 2012-19 (SIR 2021-5111)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/publication/sir20215111/full"
    license: "public-domain"
    note: "Samplers, log-log rating curves and bias correction, exponents of bed load, annual loads and yields at Clayton, share of bed load."
  - title: "Fluvial-Sediment Discharge to the Oceans from the Conterminous United States (Circular 670, 1973)"
    author: "W. F. Curtis, J. K. Culbertson and E. B. Chase, U.S. Geological Survey"
    url: "https://pubs.usgs.gov/circ/1973/0670/report.pdf"
    license: "public-domain"
    note: "Yields in the 1950s-60s of the Eel River and Atlantic drainage, Colorado River at Yuma 1911-16 and 1965-67, trapping by reservoirs."
  - title: "Estimation of suspended-sediment rating curves and mean suspended-sediment loads"
    author: "U.S. Geological Survey (C. G. Crawford)"
    url: "https://www.usgs.gov/publications/estimation-suspended-sediment-rating-curves-and-mean-suspended-sediment-loads"
    license: "public-domain"
    note: "Summary of the 1991 paper: power-law rating curve, need for a correction of the transformation bias."
---

A river in flood is brown because it is carrying its valley to the sea. Mud travels with the water, pebbles knock along the bed, and a mountain range is slowly taken apart. How much passes a bridge in a year is surprisingly difficult to say. The amount depends far more than proportionally on the flow, so a few days of flood can carry more than all the quiet months together, and those are the days when measuring is hardest. The sediment load is found by combining a limited number of samples with a continuous record of discharge, and most of this page is about doing so without fooling ourselves.

## Kinds of load

The **sediment load** is the mass of solid particles that passes a cross-section per unit time, in $\mathrm{kg/s}$ or $\mathrm{t/d}$. It is divided by the way in which grains move:

- **bed load** rolls, slides or hops along the bed, much more slowly than the water;
- **suspended load** is held up by turbulent eddies and travels at almost the speed of the flow;
- **wash load** is the finest part of the suspension. It hardly settles at all and depends on what the slopes supply, not on what the river could carry.

Dissolved salts are a separate *dissolved load* and are not sediment.

Which of these applies to a grain depends on a competition. The grain sinks with settling velocity $w_s$; the eddies lift it with a speed comparable to the shear velocity $u_*=\sqrt{\tau_b/\rho}$, where $\tau_b$ is the shear stress on the bed. Their ratio is the **Rouse number**

$$
P=\frac{w_s}{\kappa u_*},\qquad \kappa\approx0.4 .
$$

Above about $2.5$ grains stay near the bed, between about $0.8$ and $2.5$ they are partly or fully suspended, and below $0.8$ they are wash load. In a river $2\ \mathrm{m}$ deep with slope $5\times10^{-4}$, the force balance along the slope gives $u_*=\sqrt{gHS}=\sqrt{9.81\times2\times5\times10^{-4}}=0.10\ \mathrm{m/s}$. Grains that settle faster than $2.5\times0.4\times0.10=0.10\ \mathrm{m/s}$ remain bed load. Silt of $0.03\ \mathrm{mm}$ settles at about $0.8\ \mathrm{mm/s}$ by [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md) and is far inside the wash load.

## Measuring the load

If $c$ is the discharge-weighted mean concentration of the cross-section and $Q$ the water discharge, the suspended load is

$$
Q_s=c\,Q .
$$

In practical units, $1\ \mathrm{mg/L}$ is $1\ \mathrm{g/m^3}$, so $1\ \mathrm{mg/L}$ at $1\ \mathrm{m^3/s}$ is $1\ \mathrm{g/s}$, or $0.0864\ \mathrm{t/d}$. Hence $Q_s[\mathrm{t/d}]=0.0864\,c[\mathrm{mg/L}]\,Q[\mathrm{m^3/s}]$.

Concentration grows towards the bed, especially for sand, so a bucket filled at the surface underestimates it. Samplers for suspended sediment are *isokinetic*: the water enters the nozzle at the speed of the surrounding flow, because otherwise heavy grains would not follow the bending streamlines and would be over- or under-collected. The sampler is lowered and raised at several verticals across the river. Turbidity or acoustic sensors then fill the time between samples, after calibration.

Bed load is caught in a basket-shaped sampler standing on the bed for a measured time, typically about a minute at each of many positions. It moves in irregular pulses, and the sampler itself disturbs the flow, so its uncertainty is much larger. Traps and repeated surveys of a reservoir or delta offer independent checks. Bed load is often quoted as 5-10% of the total, but it may be more in steep gravel rivers: on the Yankee Fork in Idaho, measurements in 2016-19 gave about 10% at two stations and 20% at a third.

## The rating curve and its bias

A plot of concentration against discharge on logarithmic axes often shows a rough straight line. The **sediment rating curve** is the corresponding power law,

$$
c=aQ^b\quad\Longrightarrow\quad Q_s=aQ^{b+1}.
$$

The coefficients come from a [linear regression](../../machine-learning/classical-models/linear-regression.md) of $\ln c$ on $\ln Q$. Going back from logarithms introduces a bias. Suppose that the data obey $\ln c=\ln a+b\ln Q+\varepsilon$, with $\varepsilon$ normally distributed, of mean zero and variance $\sigma^2$. The mean concentration at a given discharge is then

$$
\langle c\rangle=aQ^b\,\langle e^{\varepsilon}\rangle,\qquad
\langle e^{\varepsilon}\rangle=\int_{-\infty}^{\infty}\frac{e^{\varepsilon-\varepsilon^2/2\sigma^2}}{\sigma\sqrt{2\pi}}\,\dd\varepsilon .
$$

Completing the square, $\varepsilon-\varepsilon^2/2\sigma^2=\sigma^2/2-(\varepsilon-\sigma^2)^2/2\sigma^2$, and the remaining Gaussian integral is 1. So

$$
\langle c\rangle=aQ^b\,e^{\sigma^2/2}.
$$

The fitted curve passes through the median and not the mean; without the factor $e^{\sigma^2/2}$ the load is underestimated. For $\sigma=0.5$ it is $1.13$, for $\sigma=1$ already $1.65$. When $\sigma$ is itself estimated from few samples, more refined corrections are used.

## Worked example

Samples in a river with a basin of $1500\ \mathrm{km^2}$ give $c=2\,Q^{1.2}$ ($c$ in $\mathrm{mg/L}$, $Q$ in $\mathrm{m^3/s}$) with $\sigma=0.5$. We simplify the year to three flows:

| $Q$ ($\mathrm{m^3/s}$) | days | $c$ ($\mathrm{mg/L}$) | $Q_s$ ($\mathrm{t/d}$) | load ($\mathrm{t}$) |
|---|---|---|---|---|
| 10 | 300 | 32 | 27 | 8 200 |
| 60 | 60 | 272 | 1 411 | 84 700 |
| 300 | 5 | 1 877 | 48 700 | 243 300 |

The sum is $3.36\times10^5\ \mathrm{t}$; multiplied by $1.133$ it becomes $3.8\times10^5\ \mathrm{t}$. Five days of flood carry $72\%$ of the sediment but only $19\%$ of the water.

*The tempting shortcut.* The mean discharge is $22.2\ \mathrm{m^3/s}$. Inserting it in the curve gives $5.8\times10^4\ \mathrm{t}$ for the year before the correction, almost six times too little. Because $Q^{b+1}$ is convex, the mean of the function is larger than the function of the mean.

*Comparison.* Such dominance of rare events is real. At the lowest station of the Yankee Fork, the single year 2017 supplied 55% of the suspended load of the eight years 2012-19.

![Share of the time, of the water and of the suspended sediment for the three flows of the worked example.](../../../figures/hydrology/water-quality/sediment-time-share.svg)

## Sediment yield of a basin

The **sediment yield** is the annual load divided by the area of the [drainage basin](../surface-water/drainage-basins.md), in $\mathrm{t\,km^{-2}\,yr^{-1}}$. Our example, with bed load added as 10% of the suspended load, gives $3.8\times10^5\times1.1/1500\approx280$. Dividing by the density of rock, $2650\ \mathrm{kg/m^3}$, turns it into an average lowering of $0.11\ \mathrm{mm}$ per year.

Observed values span orders of magnitude. In records of the 1950s and 1960s, the suspended yield of the Eel River in California was about $3300\ \mathrm{t\,km^{-2}\,yr^{-1}}$, over $1\ \mathrm{mm}$ of rock per year, while the rivers of the US Atlantic coast averaged about $17$. The main controls are:

- **relief and tectonics**: steep, rising land produces landslides and fast streams;
- **rock and soil**: loose silt or crushed rock erodes far more easily than granite;
- **climate and vegetation**: rain provides the energy, but plant cover protects the ground, so yield does not simply increase with rainfall;
- **basin size**: large basins tend to have smaller yields, since they contain more gentle land and more floodplains where sediment is stored;
- **people**: ploughing and clearing increase erosion, and dams hold back what arrives.

The last effect can outweigh the others. The suspended yield of the Colorado River at Yuma fell from about $340\ \mathrm{t\,km^{-2}\,yr^{-1}}$ in 1911-16 to $0.2$ in 1965-67, after large dams and diversions had been built upstream.

## Common mistakes

- **Taking yield for erosion.** Much of the soil removed from slopes is deposited at their foot, on floodplains or in [reservoirs](../surface-water/reservoirs.md). The ratio of yield to gross erosion, the *sediment delivery ratio*, is usually well below 1.
- **Extrapolating the curve beyond the sampled flows.** The largest floods dominate the total and are rarely sampled.
- **Treating the curve as a law.** The same discharge often carries more sediment while a flood rises than while it falls, because loose material is used up. The points form a loop, called *hysteresis*. Fires, dams or changes of land use shift the whole curve.
- **Quoting a short record as an average.** With one year supplying half of an eight-year load, the result depends on which years were observed.

The conditions under which grains start to move belong to [erosion and sediment transport](../../geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md). The frequency of the floods that do most of the work is the subject of [flood frequency analysis](../surface-water/flood-frequency-analysis.md).
