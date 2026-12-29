---
id: hydrology/water-cycle/areal-precipitation-and-design-storms
title: "Areal precipitation and design storms"
summary: "Averaging rainfall over a basin with Thiessen polygons and isohyets, intensity-duration-frequency curves and design storms."
prerequisites: [hydrology/water-cycle/precipitation-measurement]
tags: [hydrology, precipitation, extreme-events]
aliases: [afflusso meteorico ragguagliato, topoieti o poligoni di Thiessen, curve di possibilità pluviometrica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Voronoi diagram"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Voronoi_diagram"
    license: "CC-BY-SA-4.0"
    note: "Thiessen polygons, their construction with perpendicular bisectors, the area-weighted mean and the 1911 origin."
  - title: "Contour line"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Contour_line"
    license: "CC-BY-SA-4.0"
    note: "Definition of isohyet and isohyetal map, drawn by interpolation between stations."
  - title: "Intensity-duration-frequency curve"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Intensity-duration-frequency_curve"
    license: "CC-BY-SA-4.0"
    note: "Sherman's formula, power law, and the link between depth, return period and distribution function."
  - title: "Hyetograph"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyetograph"
    license: "CC-BY-SA-4.0"
    note: "Definition of hyetograph, and the warning that design distributions are not actual storms."
---

A river responds to all the rain that falls on its basin, but gauges report the rain at a few points. The first task of this page is to pass from points to an average over an area. The second is to pass from past storms to a future one. An engineer sizing a culvert does not ask how much it rained last Tuesday, but how much rain the culvert should be able to face. The answer is a **design storm**: an artificial storm with a chosen duration and rarity, built from the statistics of the record. Both are models, and both are used so routinely that their assumptions are easily forgotten.

## From points to an average

Let $P(x,y)$ be the depth of rain in a given period at each point of a basin of area $A$. The **areal precipitation** is

$$
\bar P = \frac1A\iint_A P(x,y)\,\dd x\,\dd y .
$$

Gauges give $P_i = P(x_i,y_i)$ at $n$ points, from [measurements](precipitation-measurement.md) already corrected for known errors. Nearly every method approximates the integral by a weighted sum, $\bar P \approx \sum_i w_iP_i$ with $\sum_i w_i = 1$. The condition on the weights guarantees that uniform rain gives the right answer. The simplest choice, $w_i = 1/n$, is the arithmetic mean. It works when gauges are evenly spread over flat ground.

## Thiessen polygons

If gauges are clustered, equal weights count the crowded part of the basin too often. Alfred Thiessen proposed in 1911 to give each point of the basin the rainfall of its *nearest* gauge. The set of points closest to gauge $i$ is a polygon, bounded by perpendicular bisectors of the segments joining neighbouring gauges and by the divide. This is the [Voronoi diagram](../../algorithms-and-data-structures/computational-geometry/voronoi-diagrams-and-delaunay-triangulation.md) of the gauges. With $P$ constant on each polygon of area $A_i$, the integral becomes a sum:

$$
\bar P = \frac{\sum_i A_iP_i}{\sum_i A_i} .
$$

**Worked example.** An invented basin of $53\unit{km^2}$, drawn in the figure, has one gauge in its lower part and three in its hills. The areas were computed from the coordinates.

| Gauge | $P_i$ (mm) | $A_i$ ($\mathrm{km^2}$) | $A_iP_i$ ($\mathrm{mm\,km^2}$) |
|---|---|---|---|
| 1 | $38$ | $20.17$ | $766$ |
| 2 | $62$ | $9.96$ | $617$ |
| 3 | $74$ | $8.31$ | $615$ |
| 4 | $66$ | $14.56$ | $961$ |
| sum | | $53.00$ | $2960$ |

So $\bar P = 2960/53.00 = 55.8\unit{mm}$, against an arithmetic mean of $60.0\unit{mm}$. The crowded wet gauges had pulled the simple mean up. The volume is $2960\unit{mm\,km^2}$, or $2.96\times10^6\unit{m^3}$. **Check:** the result lies between the smallest and the largest reading, as any mean with positive weights must.

![Left: the invented basin with its four gauges, their Thiessen polygons and the depths in millimetres. Right: a design storm of one hour in six blocks, built with the alternating block method from the curve in the text.](../../../figures/hydrology/water-cycle/thiessen-and-design-storm.svg)

The weights depend only on geometry, so they are computed once. That is convenient, but it also means that the method knows nothing about mountains or the storm, and it makes rainfall jump at the polygon edges.

## Isohyets and interpolation

An **isohyet** is a line of equal rainfall. The analyst draws isohyets by interpolating between gauges, guided by relief and by knowledge of the storm. If $a_j$ is the area between two successive isohyets and $\bar P_j$ the mean depth there, usually taken as halfway between them, then $\bar P = \sum_j a_j\bar P_j/A$. The method can include [orographic effects](../../meteorology/clouds-and-precipitation/orographic-precipitation.md), and a good analyst can beat the polygons. But the map must be redrawn for each storm, and two analysts will draw two maps.

Computers now interpolate on a grid, with weights that decrease with distance or are derived from the spatial correlation of the rain (*kriging*). A useful limiting case tests any scheme. If rainfall varies linearly, $P = c_0 + c_xx + c_yy$, the integral gives exactly $\bar P = c_0 + c_xx_c + c_yy_c$: the areal mean equals the rainfall at the basin's centroid $(x_c, y_c)$.

## Intensity, duration and frequency

Now turn to extremes. For a duration $t$, take from each year of the record the largest depth that fell in any interval of that length. The **return period** $T$ of a depth $x$ is $T = 1/[1 - F(x)]$, where $F$ is the probability that the maximum of a year does not exceed $x$. The statistics are those of [flood frequency analysis](../surface-water/flood-frequency-analysis.md). With a Gumbel distribution, $F = \exp[-e^{-(x-\mu)/\beta}]$, solving for $x$ gives

$$
x_T = \mu - \beta\ln\left[-\ln\left(1 - \frac1T\right)\right],
\qquad
\beta = \frac{\sqrt6}{\pi}\,s, \quad \mu = \bar x - 0.577\,\beta ,
$$

with $\bar x$ and $s$ the mean and standard deviation of the annual maxima.

**Example.** Suppose the annual maxima of one-hour rainfall have mean $28\unit{mm}$ and standard deviation $9\unit{mm}$. Then $\beta = 7.02\unit{mm}$, $\mu = 23.9\unit{mm}$, and $x_{10} = 23.9 + 7.02\times2.25 = 39.7\unit{mm}$. The mean intensity of the ten-year hour is about $40\unit{mm/h}$.

Repeating this for many durations gives, for each $T$, a curve of mean intensity $i$ against duration: an **intensity-duration-frequency (IDF) curve**. A common fit is Sherman's formula,

$$
i(t) = \frac{a}{(t + c)^{m}} ,
$$

with $a$, $c$ and $m$ fitted for each return period. Intensity falls with duration, because an average over a longer time includes weaker rain. The depth $i\,t$, however, must not decrease with $t$, since a longer window contains the shorter one. From $\dd(it)/\dd t \propto t + c - mt \ge 0$ for all $t$, this requires $m \le 1$.

## Building a design storm

An IDF curve gives an average intensity for each duration, not the course of a storm. A graph of intensity against time is a **hyetograph**. One way to construct it is the *alternating block method*:

1. Choose the return period, the total duration and a time step $\Delta t$.
2. Compute the cumulative depths $D_k = i(k\Delta t)\,k\Delta t$ from the IDF curve.
3. Take the increments $D_k - D_{k-1}$, which decrease with $k$.
4. Place the largest in the middle and the others alternately after and before it.

**Example.** For $T = 10\unit{yr}$ let $i = 1200/(t+10)^{0.8}$, with $t$ in minutes and $i$ in $\mathrm{mm/h}$. This gives $i(60) = 40.1\unit{mm/h}$, consistent with the previous example. With $\Delta t = 10\unit{min}$ the depths are $18.2$, $26.3$, $31.4$, $35.0$, $37.8$ and $40.1\unit{mm}$, so the increments are $18.2$, $8.1$, $5.0$, $3.6$, $2.8$ and $2.3\unit{mm}$. The central block has an intensity of $109\unit{mm/h}$. The blocks add up to $40.1\unit{mm}$, as they should.

By construction, the central ten, twenty, thirty minutes *each* carry their own ten-year depth. Real storms seldom do that, so this storm is severe for its nominal return period.

A last correction concerns area. An IDF curve refers to a point. A whole basin rarely receives the point extreme everywhere at once, so the depth is multiplied by an **areal reduction factor**, which is at most about $1$, decreases with area and is smallest for short storms. The hyetograph then feeds a runoff model, such as the [unit hydrograph](../surface-water/unit-hydrograph.md).

## Common mistakes

- **"The ten-year storm comes every ten years."** Its probability is $10\%$ in each year. If years are independent, at least one occurs in ten years with probability $1 - 0.9^{10} = 65\%$.
- **Equating the return periods of rain and flood.** Wet soil turns an ordinary storm into a rare flood, and dry soil does the reverse.
- **Extrapolating far beyond the record.** Thirty years of data say little about the 500-year depth.
- **Assuming that the climate is stationary.** Heavy rainfall is changing in many regions, as discussed in [extreme events in a warming climate](../../climate-science/observed-and-projected-change/extreme-events-in-a-warming-climate.md), so old curves need revision.
