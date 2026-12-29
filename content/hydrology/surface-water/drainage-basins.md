---
id: hydrology/surface-water/drainage-basins
title: "Drainage basins and their morphometry"
summary: "Watersheds and divides, stream ordering, drainage density, basin shape and how they influence runoff."
prerequisites: [hydrology/water-cycle/hydrological-cycle]
tags: [hydrology, drainage-basin, stream-order, drainage-density, morphometry]
aliases: [bacino idrografico, bacino imbrifero, morfometria dei bacini]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Drainage basin"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Drainage_basin"
    license: "CC-BY-SA-4.0"
    note: "Definition, divides and endorheic basins, areas of the Amazon and Congo basins, effect of shape and size on runoff."
  - title: "Strahler number"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Strahler_number"
    license: "CC-BY-SA-4.0"
    note: "Ordering rule, minimum number of sources, orders of the Amazon and Mississippi, bifurcation ratio 3-5 for British rivers, Shreve's remark on random networks."
  - title: "Drainage density"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Drainage_density"
    license: "CC-BY-SA-4.0"
    note: "Definition, length of overland flow 1/(2D), dependence on permeability, relief and climate, ephemeral channels."
---

Stand at any point on a river and ask where its water fell as rain. The answer is a patch of land with a definite outline: inside it the ground slopes, step by step, towards your point; outside it the ground leads the water somewhere else. That patch is the **drainage basin** of the point. It is the natural unit of hydrology, because rain enters it over a known area while the river leaves it through a single narrow section. The size of the patch, its outline and the pattern of channels inside it can all be measured on a map, and they say a good deal about how the river will answer a storm.

## Basins and divides

The drainage basin, or **catchment**, of a point on a stream is the set of places from which surface water flows to that point. The line that encloses it is the **drainage divide**, which runs along ridges and hills. In North America *watershed* means the basin; elsewhere in English it traditionally means the divide.

Two consequences follow. First, a basin belongs to its outlet: move the outlet downstream and the basin grows. Secondly, basins are nested. The basin of a tributary lies wholly inside that of the main river, so the area $A$ increases along the channel and jumps at each confluence.

Areas span many orders of magnitude, from a hillside hollow of a hectare to the Amazon basin, about 7 million km², and the Congo basin, about 4 million km². Some basins are **endorheic**: they do not reach the ocean, and their water leaves by evaporation or by sinking into the ground, as around the Caspian Sea.

The divide drawn from a map is topographic. Groundwater follows the water table instead, and its divide may lie elsewhere, notably in [karst](../../geology/geomorphology/karst-and-caves.md). The [water balance](../water-cycle/water-balance.md) of a small permeable basin can fail to close for this reason.

## Ordering the streams

A channel network without loops is a tree, with its root at the outlet. The **Strahler order** ranks its branches:

- a stream with no tributaries has order 1;
- where two streams of equal order $\omega$ meet, the stream below has order $\omega + 1$;
- where streams of different order meet, the higher order continues unchanged.

A stream of order $\omega$ therefore needs at least two of order $\omega-1$, four of order $\omega-2$, and so on: at least $2^{\omega-1}$ sources. The Amazon at its mouth has order 12, the Mississippi order 10.

If $N_\omega$ is the number of streams of order $\omega$, the **bifurcation ratio** is

$$
R_B = \frac{N_\omega}{N_{\omega+1}} .
$$

It is at least 2, and is between 3 and 5 for most British rivers. In many networks it varies little from order to order. If it is constant and the outlet stream has order $\Omega$, then $N_\Omega = 1$, $N_{\Omega-1} = R_B$, and in general $N_\omega = R_B^{\,\Omega-\omega}$, which is Horton's law of stream numbers. For $\Omega = 12$ and $R_B = 4$ this gives $4^{11} \approx 4$ million first-order streams, against the minimum of $2^{11} = 2048$.

The regularity is less informative than it looks. Shreve pointed out that such laws are to be expected in any topologically random network, so finding them does not reveal how the network formed.

![Left: a schematic network with Strahler orders 1 (thin), 2 (medium) and 3 (thick). Right: share of the area reached in each hour of travel at 1 m/s, for a round basin and for one four times longer than wide, both of 100 km² and with straight-line paths to the outlet.](../../../figures/hydrology/surface-water/stream-order-and-basin-shape.svg)

In the network of the figure there are 7 streams of order 1, 3 of order 2 and 1 of order 3, so the two bifurcation ratios are $7/3 \approx 2.3$ and $3/1 = 3$. Note that a stream keeps its identity when a smaller one joins it: the second-order stream on the right is one stream, not two.

## Drainage density

Water moves slowly over and through hillslopes and much faster in channels. How far it must go before finding a channel depends on the **drainage density**, the total channel length divided by the basin area:

$$
D = \frac{\sum L}{A} \qquad [\text{km}^{-1}] .
$$

Horton's estimate of the hillslope path follows from an idealised geometry. Suppose that channels are parallel, straight, and a distance $w$ apart.

1. A channel of length $L$ drains a strip of area $L\,w$, so $D = L/(L\,w) = 1/w$.
2. The strip lies half on each side, so the longest path to the channel is $w/2$.

Hence the length of overland flow is

$$
\ell_o = \frac{w}{2} = \frac{1}{2D} .
$$

This is the distance from divide to channel. With uniform rain, the average drop starts halfway along it, at $1/(4D)$. The derivation neglects the slope of the channel, which makes the real paths oblique and longer.

**Example.** A basin of 100 km² contains 250 km of channels. Then $D = 2.5\ \text{km}^{-1}$ and $\ell_o = 1/(2 \times 2.5) = 0.20$ km. The spacing between channels is 400 m, and 250 km of channel times 0.4 km returns the 100 km².

Impermeable or exposed rock and high relief favour a high density; permeable ground, where [infiltration](infiltration.md) wins over surface runoff, favours a low one. Climate matters too.

## Shape

Several dimensionless numbers compare a basin with a circle. Let $P$ be the perimeter and $L_b$ the length from the outlet to the farthest point.

| Index | Definition | Circle |
|---|---|---|
| Form factor | $A/L_b^2$ | $\pi/4 \approx 0.79$ |
| Circularity ratio | $4\pi A/P^2$ | 1 |
| Elongation ratio | $\sqrt{4A/\pi}\,/L_b$ | 1 |

Shape matters because it sets how arrival times are spread. Suppose that rain falls everywhere at once and travels at a uniform speed $v$ along a path of length $s$. Then the water from each place arrives after $t = s/v$, and the flow at the outlet in each hour is proportional to the area whose travel time falls in that hour.

**Example.** Compare two basins of 100 km² with $v = 1$ m/s and straight paths. The round one has a diameter of 11.3 km, so it drains within $11\,284\ \text{s} = 3.1$ h. An ellipse four times longer than wide is 22.6 km long, has a form factor of 0.20 and an elongation ratio of 0.50, and takes 6.3 h. Now let 10 mm of rain run off, a volume of $10^6$ m³. Integrating the area numerically, the largest share in one of the hourly intervals of the figure is 41% for the circle and 20% for the ellipse, so the peak hourly flows are

$$
\frac{0.41 \times 10^6}{3600} \approx 113\ \text{m}^3/\text{s}
\qquad\text{and}\qquad
\frac{0.20 \times 10^6}{3600} \approx 56\ \text{m}^3/\text{s} .
$$

The compact basin gives twice the peak in half the time, with the same volume. Real paths wind and speeds vary, so the times are too short, but the contrast survives. This is the seed of the [unit hydrograph](unit-hydrograph.md).

## Measuring a basin, and common mistakes

Today divides and networks are usually extracted from a digital elevation model. In the simplest scheme each cell sends its water to the neighbour in the direction of steepest descent, the cells upstream of every cell are counted, and those draining more than a chosen threshold area are declared channels.

- **Numbers without a scale.** A finer map or a smaller threshold shows more small streams. Orders, $R_B$ and above all $D$ then change, so only values obtained in the same way can be compared. The perimeter suffers as well, since a wiggly line lengthens with resolution, like a [fractal](../../mechanics/nonlinear-dynamics-and-chaos/fractals.md) coast.
- **Forgetting temporary channels.** Streams that run only after rain carry floods, and leaving them out underestimates $D$.
- **Order as discharge.** Two rivers of the same order can carry very different flows, because order counts branches and ignores rainfall.
- **Morphometry as destiny.** Shape and density act together with soil, land use and wetness, which decide how much rain runs off at all ([runoff generation](runoff-generation.md)).

These indices are used as predictors where no gauge exists, and as a starting point for reading the [hydrograph](hydrographs-and-baseflow.md) of a basin. How the network came to be is a question for [landscape evolution](../../geology/geomorphology/landscape-evolution.md).
