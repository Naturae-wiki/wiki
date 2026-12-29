---
id: climate-science/observed-and-projected-change/instrumental-temperature-record
title: "The instrumental temperature record"
summary: "Building global temperature from stations and ships, homogenisation, coverage, and the major global datasets."
prerequisites: [climate-science/climate-system-and-forcing/weather-and-climate-statistics]
tags: [global-temperature, homogenisation, temperature-anomaly, climate-data, sea-surface-temperature]
aliases: [serie strumentale delle temperature, temperatura media globale, anomalia di temperatura]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Global surface temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Global_surface_temperature"
    license: "CC-BY-SA-4.0"
    note: "Definitions, warming of globe, land and sea to 2011-2020 with ranges, trends, datasets, correlation of anomalies over 1000 km, absolute mean, urban effect."
  - title: "Sea surface temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_surface_temperature"
    license: "CC-BY-SA-4.0"
    note: "Buckets, engine intakes with a warm bias of about 0.6 C, buoys, change of practice around 1940-41."
  - title: "Global warming hiatus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Global_warming_hiatus"
    license: "CC-BY-SA-4.0"
    note: "Section on dataset coverage and homogenisation: reasons for adjustments, change from ship intakes to buoys, effect of missing Arctic data."
  - title: "Temperature anomaly"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Temperature_anomaly"
    license: "CC-BY-SA-4.0"
    note: "Definition of anomaly, base periods used by the main datasets, effect of the choice of base period."
---
No thermometer measures the temperature of the Earth. What exists is a very large pile of local readings: a thermometer in a white box behind a village school, a bucket of sea water hauled onto a deck, a buoy drifting in the Pacific. They were taken for weather reports and navigation, with instruments and habits that changed over 170 years. The global temperature record is the result of turning that pile into one number per month, with an honest error bar.

The task looks hopeless if one thinks about absolute temperatures and quite feasible if one thinks about *changes*. This page explains why, and what has to be corrected on the way.

## What is averaged

Two definitions are in use. **Global mean surface temperature** (GMST) combines air temperature near the ground over land and sea ice with the temperature of the water, the **sea surface temperature**, over open ocean. **Global mean surface air temperature** (GSAT) uses air temperature everywhere and is the natural output of climate models. The two differ slightly, and comparisons should not mix them.

On land, thermometers sit in ventilated shelters such as the Stevenson screen, which keep off direct sunlight; the page on [air temperature and its measurement](../../meteorology/atmosphere/air-temperature-and-its-measurement.md) gives the details. At sea, readings came from buckets, later from the cooling-water intakes of engines and sensors on the hull, and more recently from moored and drifting buoys.

The longest single series, for central England, begins in 1659. Coverage sufficient for a nearly global estimate begins around 1850. Before that, the records are concentrated in the Northern Hemisphere.

## Why anomalies

An **anomaly** is the difference between a temperature and the mean for the same place and calendar month over a base period, usually 30 years:

$$
a_i(t)=T_i(t)-\overline{T}_i .
$$

Consider a valley station with a mean of $12\,^\circ\mathrm{C}$ and a mountain station with $2\,^\circ\mathrm{C}$. In a certain year both are $0.5\,^\circ\mathrm{C}$ warmer than normal. The average of the absolute values is $7.5\,^\circ\mathrm{C}$. If the mountain station closes, the average becomes $12.5\,^\circ\mathrm{C}$, a jump of $5$ degrees that no climate produced. The average anomaly is $0.5\,^\circ\mathrm{C}$ with one station or with two.

There is a second reason. Absolute temperature changes within a few kilometres, with height and distance from the sea, but anomalies are correlated over distances of the order of $1000\unit{km}$. A cold month is cold over a whole region, so a sparse network can sample it.

The choice of base period shifts the curve up or down and leaves its shape and trend unchanged. The absolute global mean is known less well, $14\,^\circ\mathrm{C}$ for 1961-1990 to within about $0.5\,^\circ\mathrm{C}$, which is much worse than the uncertainty of a modern annual anomaly.

## From stations to a global mean

Divide the globe into cells bounded by lines of latitude and longitude. The area of a cell between latitudes $\phi_1$ and $\phi_2$, of width $\Delta\Lambda$ in longitude (in radians), on a sphere of radius $R$, is

$$
A_k=\int_{\phi_1}^{\phi_2}R\cos\phi\,\Delta\Lambda\,R\,\dd\phi=R^2\Delta\Lambda\,(\sin\phi_2-\sin\phi_1).
$$

The global anomaly is the average of the cell anomalies weighted by area,

$$
\bar a=\frac{\sum_kA_ka_k}{\sum_kA_k}.
$$

Averaging first within cells stops Europe, full of stations, from outvoting the Pacific.

**How many stations are needed?** If anomalies are coherent within a circle of radius $1000\unit{km}$, the Earth's $5.1\times10^{14}\unit{m^2}$ contain about $5.1\times10^{14}/(3.14\times10^{12})\approx160$ independent regions. Suppose the annual anomaly of a region scatters by $\sigma=0.5\unit{K}$, an illustrative value. The sampling error of a mean over $N$ independent regions is $\sigma/\sqrt N=0.5/\sqrt{160}=0.04\unit{K}$. A few hundred well-placed stations would therefore do. The assumption of independence is generous, as patterns such as El Niño link distant regions, but the estimate explains why independent groups agree so well.

**Check with published values.** From 1850-1900 to 2011-2020 land warmed by $1.59\,^\circ\mathrm{C}$ and the sea surface by $0.88\,^\circ\mathrm{C}$. With $29\,\%$ of the surface as land and $71\,\%$ as sea, the area-weighted mean is $0.29\times1.59+0.71\times0.88=1.09\,^\circ\mathrm{C}$. That is exactly the published global value, whose assessed range is $0.95$ to $1.20\,^\circ\mathrm{C}$.

## Homogenisation

A station moves from a roof to an airfield, a thermometer is replaced, the hour of reading changes. Each leaves a step in the series that has nothing to do with climate. **Homogenisation** finds and removes such steps.

The key is comparison with neighbours. Let station A have a step $\delta$ at time $t_0$ and let a nearby reference B be sound. Both feel the same regional climate, so in the difference

$$
d(t)=T_A(t)-T_B(t)
$$

the climate signal cancels, and what remains is a constant, a small local noise and the step. If the noise has standard deviation $\sigma_d$ and there are $n$ independent years before and after, the step is estimated by $\hat\delta=\bar d_\text{after}-\bar d_\text{before}$, with standard error $\sigma_d\sqrt{2/n}$.

**Example.** For $\sigma_d=0.3\unit{K}$ and $n=20$ years, the standard error is $0.3\sqrt{0.1}=0.095\unit{K}$. A step of $0.6\unit{K}$ is more than six standard errors and stands out clearly in $d$, while in the raw series it is hidden by year-to-year weather. A step of $0.1\unit{K}$ would not be found, which is one source of the remaining uncertainty.

![(a) Two synthetic station series with the same regional climate; station A has an artificial step of 0.6 kelvin at year 20, hard to see in the raw data. (b) Their difference, in which the shared climate cancels and the step stands out, with the means before and after](../../../figures/climate-science/observed-and-projected-change/homogenisation-by-difference.svg)

**At sea** the problem is a change of method across a whole fleet. Water in a canvas bucket cools by evaporation before it is read. Water at an engine intake reads about $0.6\,^\circ\mathrm{C}$ too warm because of the heat of the engine room. If the share of intake readings rose from zero to one half, the ocean mean would show a false warming of $0.3\,^\circ\mathrm{C}$, or $0.71\times0.3=0.21\,^\circ\mathrm{C}$ in the global mean. An abrupt change of practice around 1940-41 did leave a visible jump. The later move from intakes to buoys acts in the opposite sense and, uncorrected, hides some warming.

**Cities** are warmer than their surroundings, and stations can be overtaken by growing towns. Comparisons of rural and urban stations give consistent trends once this is treated. The assessed conclusion is that uncorrected urban and land-use effects are unlikely to exceed $10\,\%$ of the warming over land, although they are larger in some fast-growing regions; the mechanism is described in [urban climate](../../meteorology/applied-meteorology/urban-climate-and-microclimates.md).

## Coverage and the major datasets

Observations are sparse near the poles, in deserts and in parts of Africa and South America. Leaving a cell empty amounts to assuming that it behaves like the average. North of latitude $70^\circ$ lies $(1-\sin70^\circ)/2=3.0\,\%$ of the globe. If that cap warmed by $3\unit{K}$ while the rest warmed by $1\unit{K}$ (an illustration), omitting it would lower the global result by $0.03\times2=0.06\unit{K}$. Small, but comparable with a third of a decade's warming at the recent rate. Interpolating into the Arctic, with [reanalysis](../../meteorology/observation-and-forecasting/data-assimilation.md) as an alternative, reduced the apparent slowdown of 1998-2012.

The principal datasets are HadCRUT (Hadley Centre and University of East Anglia), GISTEMP (NASA), the NOAA dataset, and Berkeley Earth. They share much of the raw data and differ in station selection, sea corrections and interpolation. The annual values since 1880 of the four longer series are correlated at $99\,\%$ or better. Their linear trends for 1980-2020 lie between $0.18$ and $0.20\,^\circ\mathrm{C}$ per decade. Every year from 2015 to 2025 is among the eleven warmest since 1850.

Agreement among datasets does not exclude an error that they share. That is why independent evidence matters: ocean heat, sea level, ice and satellite temperatures, discussed in [observed changes in the climate system](observed-changes-in-the-climate-system.md).

## Common mistakes

- **Comparing anomalies with different base periods.** Shift them to a common one first. The Hadley, NASA and NOAA series use 1961-1990, 1951-1980 and 1901-2000.
- **Taking adjustments as evidence of manipulation, or as arbitrary.** They correct documented or detectable breaks, and the ocean corrections go in both directions.
- **Reading a trend from a few years.** [Internal variability](../variability-and-natural-forcing/internal-climate-variability.md) moves single years by a tenth of a degree or more.
- **Adding an anomaly to $14\,^\circ\mathrm{C}$ and quoting hundredths.** The sum inherits the uncertainty of the absolute value.
