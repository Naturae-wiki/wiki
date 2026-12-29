---
id: climate-science/variability-and-natural-forcing/internal-climate-variability
title: "Internal climate variability"
summary: "Variability that arises within the climate system without external forcing, modes of variability and their statistics."
prerequisites: [climate-science/climate-system-and-forcing/weather-and-climate-statistics]
tags: [climate-variability, red-noise, modes-of-variability, statistics]
aliases: [variabilità climatica interna, variabilità naturale interna, modi di variabilità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate variability and change"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_variability_and_change"
    license: "CC-BY-SA-4.0"
    note: "Internal variability, weather as random forcing, red noise, Hasselmann, list of modes with their time scales, annular modes explaining 20-30% of variability."
  - title: "Instrumental temperature record"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Instrumental_temperature_record"
    license: "CC-BY-SA-4.0"
    note: "Warming of 1.09 C (0.95 to 1.20) from 1850-1900 to 2011-2020, ENSO effect of 0.1 to 0.2 C on global temperature, slower warming in 1998-2012."
  - title: "Pacific decadal oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pacific_decadal_oscillation"
    license: "CC-BY-SA-4.0"
    note: "Stochastic climate model of Frankignoul and Hasselmann: equation, damping and spectrum of the response to white noise."
---
Suppose the Sun shone with perfect steadiness, no volcano erupted and the composition of the air never changed. One year would still differ from the next, and one decade from the next. The atmosphere and the ocean are fluids in turbulent motion that exchange heat, water and momentum, and their motion alone makes the climate wander. This wandering is **internal variability**.

It matters for two reasons. It limits how well the climate of a coming season or decade can be predicted, and it is the background against which any forced change has to be recognised. This page explains why random weather produces slow climate fluctuations, what a mode of variability is, and how slow fluctuations change the statistics.

## Internal and forced variability

An **external forcing** is a cause outside the climate system, or treated as outside it: a change in sunlight, a volcanic eruption, greenhouse gases and aerosols emitted by people. Internal variability is what remains when the forcings are constant. For a climate variable such as temperature $T$ we write

$$
T(t) = \overline{T} + T_\text{f}(t) + T_\text{i}(t),
$$

where $\overline T$ is a reference mean, $T_\text{f}$ the forced response and $T_\text{i}$ the internal part, all in kelvin. The separation assumes that the two parts add, which is a good approximation for small changes. Forcing can also alter the variability itself.

Only one history of the real climate exists, so $T_\text{i}$ is not observed directly. In a [climate model](../../geophysics/climate-and-energy/climate-models.md) it can be isolated. The same model is run many times with the same forcing and slightly different initial states. The runs diverge because the atmosphere is chaotic, as explained in [predictability and chaos](../../meteorology/observation-and-forecasting/predictability-and-chaos.md). The average over the runs estimates the forced part, and the spread around it estimates the internal part. The result depends on how well the model simulates the fluctuations.

## From weather noise to slow climate

Weather loses its memory within days to weeks. Why, then, do anomalies last for months or years? The answer proposed by Klaus Hasselmann, who shared half of the 2021 Nobel Prize in Physics, is that slow parts of the system add up the fast shocks.

Take the surface layer of the ocean, of depth $h$, with heat capacity per unit area $C = \rho c_p h$ in $\mathrm{J/(m^2\,K)}$. Let $T$ be its temperature anomaly and $F(t)$ the random heat flux due to passing weather, in $\mathrm{W/m^2}$. Assume that a warm anomaly loses heat to the air in proportion to its size, with a constant damping coefficient $\lambda$ in $\mathrm{W/(m^2\,K)}$, and that currents play no part. The energy balance is

$$
C\,\frac{\dd T}{\dd t} = F(t) - \lambda T .
$$

This is the same equation as the [Langevin equation](../../statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-equation.md) of a particle struck by molecules. The ocean layer plays the particle and storms play the molecules. Without forcing, an anomaly decays as $e^{-t/\tau}$ with memory $\tau = C/\lambda$.

To find the spectrum, take one Fourier component of angular frequency $\omega$. The derivative becomes a factor $i\omega$, so $(i\omega C + \lambda)\,\hat T = \hat F$. Taking the squared modulus gives the power spectra

$$
S_T(\omega) = \frac{S_F(\omega)}{\lambda^2 + \omega^2C^2} .
$$

If the weather is **white noise**, $S_F$ is the same at all the frequencies of interest. The response is not white. For $\omega\gg1/\tau$ it falls as $1/\omega^2$, so slow fluctuations are larger than fast ones. For $\omega\ll1/\tau$ it levels off at $S_F/\lambda^2$. By analogy with light, such a spectrum is called **red noise**. It has no peak: there are long swings without any cycle.

![A computed example: the same random shocks as white noise and after passing through a system with memory (left), and the theoretical spectra of the two (right). The red series shows long warm and cold spells although it contains no cycle.](../../../figures/climate-science/variability-and-natural-forcing/white-and-red-noise.svg)

**Worked example.** Take $h = 50\ \mathrm{m}$, $\rho = 1025\ \mathrm{kg/m^3}$, $c_p = 3990\ \mathrm{J/(kg\,K)}$ and, as an illustrative value, $\lambda = 20\ \mathrm{W/(m^2\,K)}$. Then $C = 2.04\times10^8\ \mathrm{J/(m^2\,K)}$ and

$$
\tau = \frac{2.04\times10^8}{20}\ \mathrm s = 1.02\times10^7\ \mathrm s \approx 118\ \text{days}.
$$

Let the flux have standard deviation $\sigma_F = 30\ \mathrm{W/m^2}$ and a memory $t_F$ of 5 days. If its autocorrelation is exponential, integrating the balance gives

$$
\sigma_T = \frac{\sigma_F}{\lambda}\sqrt{\frac{t_F}{t_F+\tau}} = 1.5\ \mathrm K\times\sqrt{\frac{5}{123}} \approx 0.30\ \mathrm K .
$$

Two limits check the formula. If the forcing were much slower than the ocean, $t_F\gg\tau$, the layer would stay in balance and $\sigma_T$ would reach $\sigma_F/\lambda = 1.5\ \mathrm K$. If the shocks were extremely short they would cancel, and $\sigma_T$ would tend to zero. Weather with a memory of a few days therefore produces anomalies of a few tenths of a kelvin that last for months.

## Modes of variability

Anomalies are not scattered at random in space. Pressure, wind and temperature are tied together over whole basins, and some patterns return again and again. A **mode of variability** is such a recurrent pattern together with an **index**, a time series that gives its sign and strength.

Two kinds of index are common. One is a simple difference or average over fixed regions. The other uses [principal component analysis](../../machine-learning/classical-models/principal-component-analysis.md), known in climate science as *empirical orthogonal functions* (EOFs). The first EOF is the spatial pattern that explains the largest share of the variance, and its index is the projection of each month's anomaly on that pattern.

| Mode | Where | Typical time scale |
|---|---|---|
| Madden–Julian oscillation | tropical rainfall | 30 to 60 days |
| Annular modes | middle and high latitudes | weeks to months |
| [El Niño and La Niña](../../oceanography/circulation/el-nino-and-la-nina.md) | tropical Pacific | 2 to 7 years |
| [Pacific decadal variability](pacific-decadal-variability.md) | Pacific basin | decades |
| [Atlantic multidecadal variability](atlantic-multidecadal-variability.md) | North Atlantic | several decades |

The word "oscillation" in many names is misleading. These modes are at best quasi-periodic, and their spectra lack sharp peaks. El Niño has a well-studied mechanism of ocean–atmosphere feedback. For the Atlantic, it is debated whether there is an oscillation at all. An EOF is a statistical object as well: a pattern that explains a large share of the variance need not correspond to one physical process.

## Fewer independent data than years

Memory reduces the information in a record. Sample red noise once a year and let $a$ be the correlation between one year and the next. After $k$ years the correlation is $a^k$. For a record of $N$ years, much longer than the memory, the variance of the mean is

$$
\operatorname{Var}(\overline T) \approx \frac{\sigma^2}{N}\Bigl(1 + 2\sum_{k=1}^{\infty}a^k\Bigr) = \frac{\sigma^2}{N}\,\frac{1+a}{1-a},
$$

because $\sum_{k\ge1} a^k = a/(1-a)$. The record is worth only

$$
N_\text{eff} = N\,\frac{1-a}{1+a}
$$

independent values. With $N = 150$ years and $a = 0.8$, $N_\text{eff}\approx 17$. The standard error of the mean is then three times larger than the formula for independent data gives. For $a = 0$ we recover $N_\text{eff} = N$, as we must. The same effect makes trends and correlations between smoothed series look more significant than they are.

## How large it is, and common mistakes

For global mean temperature, the clearest internal signal is that of El Niño. Strong El Niño years are typically 0.1 to 0.2 °C warmer than the years just before and after them, and strong La Niña years are cooler by a similar amount. The observed warming from 1850–1900 to 2011–2020 is 1.09 °C, with a range of 0.95 to 1.20 °C. The long-term change is thus several times larger than these year-to-year swings, but over ten or fifteen years the two can be comparable. Warming was slower between 1998 and 2012, and La Niña conditions late in that period contributed. How the forced part is separated formally is the subject of [detection and attribution](../observed-and-projected-change/detection-and-attribution.md).

- **Seeing cycles in red noise.** A few irregular swings in a short record do not prove a period. The null hypothesis to reject is red noise, not white noise.
- **Reading "internal" as "small".** The internal share grows as the region and the averaging time shrink. One European winter is dominated by it, a century of global mean temperature is not.
- **Treating natural and internal as synonyms.** Volcanic eruptions and solar changes are natural, but external.
- **Assuming that internal swings add no energy.** They mostly redistribute heat between ocean and atmosphere, but by changing clouds, water vapour and sea ice they can also alter the planet's energy budget for a while.
