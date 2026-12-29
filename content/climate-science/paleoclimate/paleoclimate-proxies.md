---
id: climate-science/paleoclimate/paleoclimate-proxies
title: "Paleoclimate proxies"
summary: "How past climate is reconstructed from natural archives, calibration of proxies, dating and uncertainty."
prerequisites: [geology/stratigraphy-and-dating/radiometric-dating-principles]
tags: [paleoclimate, proxies, calibration, dating]
aliases: [proxy climatici, indicatori paleoclimatici, archivi naturali del clima]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Proxy (climate)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Proxy_(climate)"
    license: "CC-BY-SA-4.0"
    note: "Types of proxy, calibration in the overlap period, borehole depths and loss of resolution, Greenland isotope slopes 0.67 and 0.33 per mil per degree, pseudoproxy tests."
  - title: "Dendroclimatology"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dendroclimatology"
    license: "CC-BY-SA-4.0"
    note: "Several factors act on ring width, choice of limiting stands, divergence problem since the 1950s."
---

Thermometers have covered enough of the globe for a reliable world average only since about 1880. For anything older, climate must be read from things that happened to be affected by it and happened to survive: the width of a tree ring, the chemistry of a shell, the air in a bubble of ice. Such a stand-in is called a **proxy**. The word is honest, because a tree does not measure temperature; it grows, and temperature is one of several things that influence growth. Turning the tree into a thermometer takes three steps: understanding the mechanism, calibrating the response, and dating the sample. Each step adds an uncertainty that belongs in the result.

## Archive, sensor, observation

It helps to separate three things. The **archive** is the material that stores the signal in layers: ice, lake or ocean mud, wood, coral, cave deposits. The **sensor** is the process that responds to climate, such as growth, isotope fractionation or the mix of species. The **observation** is what is measured in the laboratory. One archive can hold many proxies.

| Archive | Observation | Mainly responds to | Typical layering |
|---|---|---|---|
| Trees | ring width, wood density | growing-season warmth or moisture | annual |
| Ice sheets | water isotopes, gases, dust | temperature at snowfall, composition of the air | annual to centuries |
| Ocean mud | shells: isotopes, species | water temperature, ice volume | centuries or longer |
| Lake mud | varves, pollen | melt, rainfall, vegetation | annual to centuries |
| Corals | isotopes in the skeleton | surface temperature, salinity | annual |
| Rock boreholes | temperature profile | ground surface temperature | smoothed |

The middle column always lists influences, not a single cause. Many proxies are also seasonal: a tree on a cold mountain records summers and is nearly silent about winters. Researchers therefore look for *limiting* sites, where one factor dominates, for example trees at the upper timberline for temperature or at a dry margin for rain. Individual archives have their own pages: [ice cores](ice-cores.md), [marine sediment cores](marine-sediment-cores.md), and [tree rings, corals and speleothems](tree-rings-corals-and-speleothems.md).

## Calibration

During the years in which proxy and thermometer overlap, a relation is fitted, usually a straight line. Let $T$ and $p$ be departures from their means over that period, and suppose the proxy obeys

$$
p=b\,T+\varepsilon ,
$$

where $b$ is the sensitivity and $\varepsilon$ is noise independent of $T$, with standard deviation $\sigma_\varepsilon$. Let $\sigma_T$ be the standard deviation of $T$. Then $\langle pT\rangle=b\sigma_T^2$ and $\langle p^2\rangle=b^2\sigma_T^2+\sigma_\varepsilon^2$, and the squared correlation is

$$
r^2=\frac{\langle pT\rangle^2}{\langle p^2\rangle\langle T^2\rangle}=\frac{b^2\sigma_T^2}{b^2\sigma_T^2+\sigma_\varepsilon^2}.
$$

To get $T$ from $p$ there are two choices.

**Inverting the forward model** gives $\hat T=p/b=T+\varepsilon/b$. It is right on average, with an error $\sigma_\varepsilon/|b|$ for each year.

**Regressing temperature on the proxy** by [least squares](../../experimental-methods/statistics-for-physics/least-squares-fitting.md) gives the slope $\langle pT\rangle/\langle p^2\rangle=r^2/b$, so

$$
\hat T=\frac{r^2}{b}\,p=r^2T+\frac{r^2}{b}\,\varepsilon .
$$

The error within the calibration period is smaller, $\sigma_T\sqrt{1-r^2}$, but a lasting past anomaly comes back, on average, shrunk by the factor $r^2$. This loss of amplitude is a systematic bias, not random scatter, so longer averaging does not remove it.

## Worked example: an anomaly half a degree cold

Take an invented tree with $b=0.10\unit{mm}$ of ring width per degree, noise $\sigma_\varepsilon=0.04\unit{mm}$, and a calibration period with $\sigma_T=0.30\,^\circ\mathrm{C}$. The signal has standard deviation $0.03\unit{mm}$, so

$$
r^2=\frac{0.03^2}{0.03^2+0.04^2}=0.36,\qquad r=0.6 .
$$

Suppose a past period was truly $0.50\,^\circ\mathrm{C}$ colder. Its mean ring anomaly is $-0.05\unit{mm}$.

- Inversion: $-0.05/0.10=-0.50\,^\circ\mathrm{C}$, with an error of $0.04/0.10=0.40\,^\circ\mathrm{C}$ for a single year. Averaging 30 years with independent noise brings it to $0.40/\sqrt{30}=0.07\,^\circ\mathrm{C}$.
- Regression: slope $0.36/0.10=3.6\,^\circ\mathrm{C}$ per mm, hence $-0.18\,^\circ\mathrm{C}$. The cold spell looks almost three times weaker than it was.

The check is the limit of a perfect proxy: for $\sigma_\varepsilon=0$, $r^2=1$ and the methods agree. Combining ten trees with independent noise replaces $\sigma_\varepsilon^2$ by $\sigma_\varepsilon^2/10$ and raises $r^2$ to $0.0009/0.00106=0.85$. This is one reason why replication matters. Noise shared by all the trees, such as a pest or a change in light, does not average out.

![(a) Synthetic calibration data for the example in the text, with the true line and the two ways of drawing the calibration. (b) The same calibration applied to a synthetic history containing a cold spell of half a degree, 11-year running means: inversion is noisier but recovers the depth, regression shrinks it. All data are simulated.](../../../figures/climate-science/paleoclimate/proxy-calibration-and-shrinkage.svg)

Methods are tested in several ways. Part of the thermometer record is held back and predicted. Algorithms are also run on **pseudoproxies**, made by sampling a climate model at the proxy sites and adding noise, so that the true answer is known.

## The assumption that the relation stays the same

Calibration over a century is applied to millennia on the assumption that the sensor worked in the same way. This can fail. The slope of $\delta^{18}\mathrm{O}$ against temperature found by comparing different places on the Greenland ice sheet is about $0.67$‰ per degree. The temperature still stored deep in the ice, an independent thermometer, requires only $0.33$‰ per degree for glacial to interglacial changes. The temperature swings had therefore been underestimated by about a factor of two. The reasons belong to the page on [stable isotopes in paleoclimate](stable-isotopes-in-paleoclimate.md).

A second case is the *divergence problem*: at many northern timberline sites, ring width or density has not followed the measured warming since the 1950s. It does not occur everywhere, and its causes are still studied, but affected series cannot be calibrated blindly on recent decades.

## Dating and its effect on the signal

An undated anomaly says little. Layers can be counted where they are annual. Otherwise, a few horizons are dated and ages between them are interpolated, assuming a smooth accumulation rate. [Radiometric dating](../../geology/stratigraphy-and-dating/radiometric-dating-principles.md) supplies many of the fixed points. For radiocarbon, with a half-life of 5700 years, a sample keeping a quarter of its initial activity has an age of $2\times5700=11\,400$ years. Since $t=\tau\ln(A_0/A)$ with $\tau=5700/\ln2=8223$ years, a relative error of 0.5% in the activity shifts the age by $8223\times0.005\approx41$ years. In addition, the initial activity varied in the past, and laboratories by convention quote ages computed with an older half-life of 5568 years, so radiocarbon ages must be converted with a calibration curve.

Age errors do more than shift a curve. If many records with independent, Gaussian age errors of standard deviation $\sigma_t$ are averaged, a cycle of period $P$ is reduced by

$$
\left\langle\cos\frac{2\pi(t+\epsilon)}{P}\right\rangle=e^{-2\pi^2\sigma_t^2/P^2}\cos\frac{2\pi t}{P}.
$$

For $\sigma_t=100$ years, a 1000-year cycle keeps 82% of its amplitude and a 200-year one under 1%. Boreholes show another kind of smoothing. Heat diffuses, so depth grows as the square root of time: about 150 m reaches back 100 years, and a thousand years needs about $150\sqrt{10}\approx470\unit{m}$, near the 500 m usually quoted. Detail from that depth has been blurred away for good, as the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) implies.

A consequence deserves attention when a proxy curve is joined to thermometer data. A record that resolves only centuries cannot show whether a rapid change lasting a few decades occurred before; its smoothness is a property of the archive.

## Common mistakes

- **Reading the vertical axis as measured temperature.** It is an estimate, through a calibration with its own error band.
- **Quoting calibration error alone.** Dating, seasonality, spatial coverage and changing sensitivity all contribute, and [systematic errors](../../experimental-methods/measurement-and-uncertainty/random-and-systematic-errors.md) do not shrink with more samples.
- **Taking one site for the globe.** Local records contain local weather; coverage is uneven, with more sites in the Northern Hemisphere.
- **Matching wiggles by eye.** Aligning two uncertain time scales until they agree builds in the synchrony one may later claim to discover.

Confidence grows when proxies with different mechanisms and different faults agree. That agreement underlies the page on [Holocene climate](holocene-climate.md).
