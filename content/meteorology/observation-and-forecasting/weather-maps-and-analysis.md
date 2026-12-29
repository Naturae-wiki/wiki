---
id: meteorology/observation-and-forecasting/weather-maps-and-analysis
title: "Weather maps and synoptic analysis"
summary: "Drawing isobars and fronts, upper-level charts at 500 hPa, and reading the weather from a synoptic chart."
prerequisites: [meteorology/observation-and-forecasting/surface-weather-observations, meteorology/weather-systems/fronts]
tags: [meteorology, weather-map, isobars, fronts, synoptic-analysis]
aliases: ["carte del tempo", "carta sinottica", "analisi sinottica"]
references:
  - title: "Surface weather analysis"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Surface_weather_analysis
    license: CC-BY-SA-4.0
    note: "Checked: front symbols, weather near highs and lows, position of the front on the warm edge of the gradient, history of the telegraph networks and of frontal analysis."
  - title: "Weather map"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Weather_map
    license: CC-BY-SA-4.0
    note: "Checked: Galton's map of October 1861, constant-pressure charts and their uses, 500 hPa at about 5520 m, streamlines in the tropics."
  - title: "Geopotential height"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geopotential_height
    license: CC-BY-SA-4.0
    note: "Checked the definition of geopotential height and its use on upper-air charts, where it shows troughs and ridges."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sheet of plotted station reports is a crowd of numbers. Draw a few smooth lines through it and a shape appears: a low here, a ridge there, a sharp line where the wind turns and the temperature drops. This step from numbers to shapes is **analysis**, and a map drawn for one moment from observations made together is a **synoptic chart**. The shapes are useful because weather goes with them. Cloud and rain gather near lows and fronts, clear skies are common near highs, and the spacing of the lines gives the wind. The systems also last for days and move steadily enough that yesterday's map and today's together say something about tomorrow.

The idea had to wait for fast communication. Maps drawn weeks after a storm could support a theory, but not a warning. The electric telegraph, from the 1840s, made it possible to collect distant reports while they were still true.

## Drawing isobars

An **isobar** joins places with the same sea-level pressure. The input is the set of [station reports](surface-weather-observations.md), each already reduced to sea level. Isobars are commonly drawn every $4\unit{hPa}$: 1000, 1004, 1008 and so on.

Stations almost never report a round value, so the analyst interpolates. Suppose station P reports $1002.6\unit{hPa}$ and station Q, $260\unit{km}$ away, $1009.1\unit{hPa}$. If the pressure changes evenly between them, the 1004 isobar crosses the line PQ at

$$
\frac{1004 - 1002.6}{1009.1 - 1002.6}\times260\unit{km} = 56\unit{km}
$$

from P, and the 1008 isobar at $216\unit{km}$. Repeating this for each pair of neighbours gives points, and a smooth curve joins them. Three rules follow from the fact that pressure has a single value at each place:

1. isobars of different values never cross or touch;
2. an isobar does not simply end inside the map: it closes on itself or runs off the edge;
3. each line separates higher values on one side from lower values on the other, all along its length.

The wind reports help. Above the friction layer the wind follows the isobars, with low pressure on its left in the northern hemisphere (see [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md)). At the surface it slants somewhat towards the low, as explained under [surface winds](../winds/surface-winds-and-friction.md). A single report that breaks the pattern is more often a faulty instrument than a new weather system, but it should be checked and not just dropped.

Innermost closed isobars mark a **low** (L) or a **high** (H). An elongated region of low pressure is a **trough**, and an elongated region of high pressure is a **ridge**.

**Wind from spacing.** For $p$ rising by $\Delta p$ over a distance $\Delta n$ at right angles to the isobars, the geostrophic wind is

$$
V_g = \frac{1}{\rho f}\,\frac{\Delta p}{\Delta n}.
$$

If PQ is at right angles to the isobars at latitude $50^\circ$, with Coriolis parameter $f = 1.12\times10^{-4}\unit{s^{-1}}$ and air density $\rho = 1.25\unit{kg/m^3}$, then $V_g = 650\unit{Pa}/(2.6\times10^5\unit{m}\times\rho f) = 17.9\unit{m/s}$. Lines twice as close mean twice the wind.

## Placing the fronts

A [front](../weather-systems/fronts.md) is the boundary between two air masses. On the map it is placed at the *warm* edge of the zone where temperature changes quickly. No single number reveals it, so several clues are combined: a jump of temperature and dew point, a shift of the wind, a kink in the isobars (fronts lie in troughs), falling pressure ahead and rising pressure behind, and a band of cloud or rain.

| Front | Symbol along the line | Motion |
|---|---|---|
| Cold | blue triangles | towards the side with the triangles |
| Warm | red half circles | towards the side with the half circles |
| Occluded | purple, triangles and half circles on the same side | towards that side |
| Stationary | red half circles and blue triangles on opposite sides | little or none |

Fronts are partly a matter of judgement. Two experienced analysts can draw the same front in different places, or disagree about whether a weak one deserves a line.

## The upper-level chart

Surface maps are half the picture. Upper charts are drawn on a surface of constant pressure instead of constant height. The 500 hPa chart is the best known: about half of the mass of the atmosphere lies above it and half below. It shows contours of **geopotential height** $Z$, the height corrected for small changes in gravity, typically every $60\unit{m}$. A usual mid-latitude value is near $5500\unit{m}$.

On this chart $V_g = (g/f)\,\Delta Z/\Delta n$, without the density. Contours $60\unit{m}$ apart in height and $300\unit{km}$ apart on the map give $17.6\unit{m/s}$ at $50^\circ$.

**What the height means.** By the [hypsometric equation](../atmosphere/hypsometric-equation.md), the thickness of the layer between $1000$ and $500\unit{hPa}$ is $(R_d\bar T/g)\ln 2$, with $\bar T$ its mean temperature. A thickness of $5520\unit{m}$ corresponds to $\bar T = 272\unit{K}$, and each $60\unit{m}$ to $3.0\unit{K}$. Low heights therefore generally mean cold air below, so the heights fall towards the pole and the flow is mainly westerly. It meanders through troughs and ridges, seldom with the many closed circles of the surface map.

![Invented charts for the same moment in the northern hemisphere. Left: isobars every 4 hPa around a low, with a cold front (triangles) and a warm front (half circles) lying in troughs. Right: height of the 500 hPa surface every 60 m; the trough aloft lies west of the surface low](../../../figures/meteorology/observation-and-forecasting/synoptic-chart-surface-and-500-hpa.svg)

The two levels work together. The trough aloft usually lies *west* of a developing surface low. Air flowing out of the trough on its eastern side tends to spread apart, which draws air up from below and lets the surface pressure fall. When the trough comes to stand directly over the low, the system usually stops deepening. The reasons are on the page about [extratropical cyclones](../weather-systems/extratropical-cyclones.md).

Other levels have other uses: 850 and 700 hPa show where warm or cold air is being carried, and 300 or 250 hPa show the [jet stream](../general-circulation/jet-streams.md).

## Reading the chart: three towns

Use the figure, and let the whole pattern move east.

- **C**, ahead of the warm front (about $1019\unit{hPa}$). The wind is from between south and southeast and the pressure is falling. High cloud has thickened, and steady rain is likely as the front approaches.
- **B**, in the warm sector between the fronts (about $1013\unit{hPa}$). The wind is southwesterly and the air is mild and moist, often with low cloud.
- **A**, well behind the cold front (about $1019\unit{hPa}$). The wind is from the northwest, the air is colder and drier, pressure is rising, and showers are giving way to clearer skies.

So C can expect the weather of B, and then that of A. **When?** If the cold front is $400\unit{km}$ from a town and moves towards it at $12\unit{m/s}$, it arrives after $4.0\times10^5/12\unit{s}$, about $9$ hours. A barometer sees the same motion. If the pressure rises by $5\times10^{-3}\unit{Pa/m}$ away from a low, and the low moves straight towards you at $12\unit{m/s}$, your pressure falls by $0.06\unit{Pa/s}$. That is $6.5\unit{hPa}$ in three hours, a strong warning of wind.

This simple shifting of the pattern, or *extrapolation*, serves for some hours. It fails when systems turn, deepen or decay, which is why forecasts rest on [numerical models](numerical-weather-prediction.md).

## Common mistakes and limits

- **"A low is below a fixed pressure."** A low is a minimum *relative to its surroundings*. A centre of $1012\unit{hPa}$ can be a low, and $1008\unit{hPa}$ can lie inside a ridge.
- **Same spacing, same wind.** The formula contains $f$. At $25^\circ$ equally spaced isobars formally give $1.8$ times the wind of $50^\circ$, and near the equator the balance fails. In the tropics analysts prefer streamlines drawn from the winds themselves.
- **Wind blowing straight from high to low.** It blows mostly along the isobars, except near the equator and in small systems such as sea breezes.
- **Believing isobars over high mountains.** Pressures reduced to sea level through thick rock are partly fictional. There the 850 or 700 hPa chart is safer.
- **Taking a forecast chart for an analysis.** An analysis shows what was observed. A *prognostic* chart shows what is expected. The valid time in the margin tells them apart.

## Connections

Francis Galton plotted British reports for October 1861, noticed the clockwise circulation around highs and coined the word *anticyclone*. Fronts entered the maps in the late 1910s with the Norwegian school. Today computers draw the isobars, usually from a short forecast corrected by observations, which is [data assimilation](data-assimilation.md). [Satellite](weather-satellites.md) and [radar](weather-radar.md) images are laid over the result, and people still draw or check many of the fronts.
