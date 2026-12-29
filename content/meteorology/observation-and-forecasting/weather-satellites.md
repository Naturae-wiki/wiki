---
id: meteorology/observation-and-forecasting/weather-satellites
title: "Weather satellites"
summary: "Geostationary and polar orbits, visible, infrared and water vapour imagery, and retrieval of temperature profiles."
prerequisites: [meteorology/observation-and-forecasting/surface-weather-observations, geophysics/climate-and-energy/earths-radiative-balance]
tags: [meteorology, satellites, remote-sensing, infrared, temperature-retrieval]
aliases: ["satelliti meteorologici", "immagini da satellite meteorologico"]
references:
  - title: "Weather satellite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Weather_satellite
    license: CC-BY-SA-4.0
    note: "Checked: two orbit classes, channels, 850 km polar altitude, Vanguard 2, TIROS-1, Nimbus 3, Meteosat-1 and the ten-minute imager. Its geostationary altitude of 35,880 km was not used."
  - title: "Geostationary orbit"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geostationary_orbit
    license: CC-BY-SA-4.0
    note: "Checked: radius 42,164 km, altitude 35,786 km, period of one sidereal day, visibility up to about 81 degrees of latitude."
  - title: "Sun-synchronous orbit"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sun-synchronous_orbit
    license: CC-BY-SA-4.0
    note: "Checked the relation cos i = -(a/12352 km)^(7/2), recomputed for 850 km, and the constant local solar time."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most of the Earth is ocean, desert or ice, where few people read thermometers. Before satellites, a tropical cyclone could cross half an ocean known only to the ships unlucky enough to meet it. A satellite sees all of it. But it touches nothing: its only information is the radiation that reaches it from below. Two questions therefore organise the subject. From which orbit do you look? And how do you turn light and heat into cloud, temperature and moisture?

The first weather satellite, Vanguard 2 (17 February 1959), wobbled and returned little useful data. TIROS-1, launched on 1 April 1960, worked for $78$ days and showed cloud systems from above on television pictures.

## Two orbits

**Geostationary.** A satellite above the equator that takes one sidereal day ($86164\unit{s}$) to go round stays over the same place. [Circular orbits](../../mechanics/gravitation-and-central-forces/circular-orbits.md) of period $T$ have radius $a = (\mu T^2/4\pi^2)^{1/3}$, with $\mu = 3.986\times10^{14}\unit{m^3/s^2}$ for the Earth. This gives $a = 42164\unit{km}$, an altitude of $35786\unit{km}$. From there almost half of the globe is visible all the time, and images can follow each other every ten minutes or less, so clouds can be filmed as they grow and drift.

The price is distance and angle. The line of sight just touches the Earth at a latitude $\arccos(6378/42164) = 81.3^\circ$, so the poles are never seen. At $60^\circ$ the satellite stands only $22^\circ$ above the horizon even on its own meridian, and pixels are strongly stretched.

**Polar, Sun-synchronous.** At about $850\unit{km}$, $a = 7228\unit{km}$ and the period is $102$ minutes, or $14.1$ orbits a day. While the satellite completes one turn the Earth rotates by $25.5^\circ$, so the next track crosses the equator $2840\unit{km}$ further west. Strip by strip, it covers the whole planet, poles included. A single satellite passes over most places only about twice a day.

The orbit is not exactly polar. The Earth's equatorial bulge makes the orbital plane [turn slowly](../../aerospace-engineering/spaceflight/orbital-perturbations.md). If it turns by $360^\circ$ per year eastwards, it keeps pace with the Sun, and each crossing of the equator happens at the same local solar time. For a circular orbit this requires

$$
\cos i = -\left(\frac{a}{12352\unit{km}}\right)^{7/2},
$$

so $i = 98.8^\circ$ at this height. Images from different days then have similar lighting and can be compared.

**Why not use one kind only?** The geostationary satellite is $35786/850 = 42$ times farther away. With the same telescope, its pixels are $42$ times wider. Geostationary satellites give the film, and polar ones the detail, the poles and most of the soundings.

## Three kinds of image

**Visible** (near $0.6\unit{\mu m}$). The sensor sees reflected sunlight. Thick cloud and fresh snow are bright, sea is dark. Texture and shadows show the shape of cloud tops, but there is no picture at night.

**Infrared window** (near $11\unit{\mu m}$). In this band a clear atmosphere is fairly transparent, and the sensor receives [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) from the ground or from the top of a thick cloud, day and night. The measured radiance is converted into a **brightness temperature** $T_b$, the temperature of a black body that would emit the same radiance at that wavelength. From the Planck law $B_\lambda(T) = (2hc^2/\lambda^5)/(e^{hc/\lambda k_BT} - 1)$,

$$
T_b = \frac{hc}{\lambda k_B\,\ln\!\left(1 + \dfrac{2hc^2}{\lambda^5I_\lambda}\right)}.
$$

High cloud tops are cold and emit little. By convention, infrared images are shown inverted, so cold tops appear white.

**Water vapour** (about $6$ to $7\unit{\mu m}$). Vapour absorbs strongly here, so radiation from the ground does not get out. What escapes comes mostly from the upper and middle troposphere. Moist air at height looks cold and white, and dry sinking air lets the view reach deeper, warmer levels and looks dark. The swirls trace [jet streams](../general-circulation/jet-streams.md) and lows even where there is no cloud.

![(a) The two orbits to scale, seen from the side, with the equatorial plane dashed. (b) Black-body radiance in watts per square metre, steradian and micrometre at 288 K and 220 K, with the two infrared bands shaded. (c) Simplified weighting functions for three channels of growing total optical depth: the more opaque the channel, the higher the layer it sees](../../../figures/meteorology/observation-and-forecasting/satellite-orbits-channels-weighting-functions.svg)

**Example: how high is that cloud?** A thunderstorm top has $T_b = 220\unit{K}$, and clear ground nearby $288\unit{K}$. With an average lapse rate of $6.5\unit{K/km}$, the top is at about $(288 - 220)/6.5 = 10.5\unit{km}$. At $11\unit{\mu m}$ the ground radiance is $7.97$ and the cloud radiance $1.94\unit{W\,m^{-2}\,sr^{-1}\,\mu m^{-1}}$, a ratio of $4.1$.

Now let small storms fill half of the pixel. The mean radiance is $4.96$ in the same units, which corresponds to $T_b = 261\unit{K}$. The formula would report a uniform cloud at $4\unit{km}$, which does not exist. The result is not even the mean temperature, $254\unit{K}$, because radiance grows faster than linearly with $T$.

## Temperature profiles from space

A **sounder** measures radiance in many narrow channels, some transparent and some opaque, usually around absorption bands of carbon dioxide (infrared) or oxygen (microwave), gases whose concentration is well known.

Let $\tau$ be the [optical depth](../../astrophysics/radiative-processes/radiative-transfer.md) from space down to pressure $p$, and $p_s$ the surface pressure, where $\tau = \tau_s$. For a surface that emits as a black body, the radiance arriving vertically at the top is

$$
I = B(T_s)\,e^{-\tau_s} + \int_0^{\tau_s} B(T)\,e^{-\tau}\,\dd\tau.
$$

Each layer contributes its own emission, weakened by the gas above it. Written as an integral over $\ln p$, the factor that multiplies $B$ is the **weighting function** $W = e^{-\tau}\,\dd\tau/\dd\ln p$. Take a well-mixed gas whose absorption lines are broadened by collisions. In the wings of a line, absorption per unit mass is proportional to pressure, so $\dd\tau \propto p\,\dd p$ and $\tau = \tau_s(p/p_s)^2$. Then

$$
W = 2\tau e^{-\tau}.
$$

This is largest at $\tau = 1$, that is at $p = p_s/\sqrt{\tau_s}$. With $p_s = 1000\unit{hPa}$, channels with $\tau_s = 1$, $4$ and $25$ see mainly the levels near $1000$, $500$ and $200\unit{hPa}$. The reason is easy to picture. Above that level there is too little gas to emit much, and below it the radiation is absorbed on its way out.

**Recovering $T(p)$** from the radiances is the **retrieval**. It is difficult because the curves are broad. The half-height width of $W$ spans a factor $3.4$ in pressure, about $9\unit{km}$ in height, so channels overlap and quite different profiles give nearly the same radiances. Solving the equations directly would amplify small measurement errors enormously. The problem needs extra information, usually a short forecast, which is then adjusted just enough to agree with the data. Many forecast centres skip the separate retrieval and feed radiances directly into [data assimilation](data-assimilation.md).

The first temperature profiles from orbit came from Nimbus 3 in 1969 and brought clear improvements to forecasts.

## Common mistakes and limits

- **White means different things.** In visible images it means reflective, in infrared images cold. Fog is bright in the first and almost invisible in the second, because its top is nearly as warm as the ground. Comparing the two is a standard way to find it.
- **Water vapour images do not show surface humidity.** They normally show the upper and middle troposphere.
- **Thin cirrus.** Warm radiation from below leaks through, so it looks warmer, and therefore lower, than it is.
- **Cloud top is not rain.** Cold tops suggest deep cloud, but the rain rate must come from [radar](weather-radar.md), gauges or microwave sensors.
- **"Geostationary satellites hover."** They move at $3.07\unit{km/s}$ and fall around the Earth at the rate at which it turns.
- **Satellites replace ground stations.** Their calibration and retrievals are checked against [surface reports](surface-weather-observations.md) and [radiosondes](radiosondes-and-upper-air-observations.md).

## Connections

The infrared radiance seen here is the outgoing half of the [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md), split by wavelength. Following clouds from image to image gives winds over the oceans, and infrared cloud patterns are used to estimate the strength of [tropical cyclones](../weather-systems/tropical-cyclones.md). Similar sensors measure [ocean colour and temperature](../../oceanography/observing-and-climate/satellite-ocean-colour-and-temperature.md).
