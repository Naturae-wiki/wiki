---
id: climate-science/variability-and-natural-forcing/solar-variability-and-climate
title: "Solar variability and climate"
summary: "The 11-year cycle, total solar irradiance measured from space, grand minima, and the small solar role in recent warming."
prerequisites: [climate-science/climate-system-and-forcing/radiative-forcing]
tags: [solar-cycle, total-solar-irradiance, natural-forcing, maunder-minimum, climate]
aliases: [variabilità solare e clima, ciclo solare e clima, irradianza solare totale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Solar cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Solar_cycle"
    license: "CC-BY-SA-4.0"
    note: "Irradiance amplitude 0.1%, spread of instruments 1355-1375 W/m2, ACRIM and PMOD trends, faculae against spots, UV and ozone, response 0.18 +- 0.08 K."
  - title: "Solar activity and climate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Solar_activity_and_climate"
    license: "CC-BY-SA-4.0"
    note: "No trend in irradiance since 1978, decline of cycles 19-24, cosmogenic isotopes, 0.3 C estimate for a new grand minimum, range of published solar contributions."
  - title: "Causes of climate change"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Causes_of_climate_change"
    license: "CC-BY-SA-4.0"
    note: "Solar forcing at most 0.12 W/m2 between 1750 and 2007, cooling of the stratosphere, assessed human and natural contributions to warming."
  - title: "Radiative forcing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radiative_forcing"
    license: "CC-BY-SA-4.0"
    note: "Mean irradiance 1361 W/m2, relation between irradiance change and forcing, annual cycle of 3.4%, human forcing 2.72 (1.96 to 3.48) W/m2 in 2019."
  - title: "Maunder Minimum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Maunder_Minimum"
    license: "CC-BY-SA-4.0"
    note: "Dates 1645-1715, fewer than 50 spots in 1672-1699, cooling that began before the minimum."
  - title: "Little Ice Age"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Little_Ice_Age"
    license: "CC-BY-SA-4.0"
    note: "Irradiance rise of 0.13% (1.8 W/m2) over 1650-1790 in a 1999 study, with a response of 0.3 C; cold European winters."
---
Nearly all the energy that drives the climate comes from the Sun, so it is natural to ask whether changes in the Sun explain changes in the climate. The question has two parts. How much does the Sun's output vary? And how much does the Earth's temperature respond? Both can now be answered with numbers. Over the decades in which satellites have watched it, the Sun has been a remarkably steady lamp: it flickers by about one part in a thousand, in step with the sunspots, with no upward trend that could account for the warming of the same period.

## The solar cycle and irradiance

The number of sunspots rises and falls with a period of about 11 years. The cause is magnetic: the Sun's large-scale field reverses near each maximum, so the full magnetic cycle lasts about 22 years.

The quantity that matters most for the energy balance is the **total solar irradiance** (TSI), $S$: the power of sunlight at all wavelengths, per square metre of a surface perpendicular to the rays, at the mean distance of the Earth from the Sun and above the atmosphere. Its unit is $\mathrm{W/m^2}$ and its mean value is about $1361\unit{W/m^2}$. The real distance changes during the year and makes the sunlight received vary by about $\pm3.4\,\%$. That variation is removed from $S$ by definition.

Between a minimum and a maximum of the cycle $S$ changes by about $0.1\,\%$, or $1.4\unit{W/m^2}$. It is *higher* at maximum, although spots are dark. Bright magnetic areas called faculae, and a bright network, also become more abundant and overcompensate for the spots. For a week or so, a large group of spots facing the Earth can still lower $S$ by up to $0.3\,\%$.

## From irradiance to forcing

Let $\Delta S$ be a change of irradiance, small and uniform in wavelength. The Earth, of radius $R$, intercepts the additional power $\pi R^2\Delta S$ and reflects the fraction $\alpha\approx0.30$, its albedo. The remainder is shared over the whole surface $4\pi R^2$. The [radiative forcing](../climate-system-and-forcing/radiative-forcing.md) is therefore

$$
\Delta F=\frac{\pi R^2(1-\alpha)\,\Delta S}{4\pi R^2}=\frac{1-\alpha}{4}\,\Delta S\approx0.175\,\Delta S .
$$

A change of one watt per square metre in irradiance is thus less than a fifth of a watt per square metre of forcing. Forgetting this factor is a classic error. For a full cycle, $\Delta F=0.175\times1.36=0.24\unit{W/m^2}$ from minimum to maximum.

**Response to a cycle.** Use the one-temperature model of [climate models](../../geophysics/climate-and-energy/climate-models.md), with the upper ocean also losing heat to the deep water, which is assumed not to warm:

$$
C\frac{\dd T}{\dd t}=F(t)-\lambda'T,\qquad\lambda'=\lambda+\gamma .
$$

For a sinusoidal forcing $F=F_0\sin\omega t$, try $T=T_0\sin(\omega t-\varphi)$. Writing both as the imaginary parts of complex exponentials turns the derivative into a factor $i\omega$, so that $(\lambda'+i\omega C)\,T_0e^{-i\varphi}=F_0$ and

$$
T_0=\frac{F_0}{\sqrt{\lambda'^2+\omega^2C^2}},\qquad\tan\varphi=\frac{\omega C}{\lambda'} .
$$

With the illustrative values of that page, $\lambda'=1.9\unit{W\,m^{-2}\,K^{-1}}$ and $C=2.03\times10^8\unit{J\,m^{-2}\,K^{-1}}$, and with $\omega=2\pi/(11\unit{yr})=1.8\times10^{-8}\unit{s^{-1}}$, one finds $\omega C\approx3.7\unit{W\,m^{-2}\,K^{-1}}$. The square root is $4.1$, and the peak-to-peak temperature change is $0.24/4.1\approx0.06\unit{K}$, about two years behind the Sun. A slow change of the same size would give $0.24/1.2=0.2\unit{K}$ in the end, with $\lambda=1.2\unit{W\,m^{-2}\,K^{-1}}$: the ocean smooths out the fast cycle.

![(a) Computed response of the one-temperature model to a sinusoidal solar cycle of 0.24 watts per square metre from minimum to maximum: the temperature lags and stays within a few hundredths of a kelvin. (b) Forcings on the same scale: solar cycle, upper bound for the long-term solar change from 1750 to 2007, and human forcing in 2019 relative to 1750 with its assessed range](../../../figures/climate-science/variability-and-natural-forcing/solar-cycle-response-and-forcings.svg)

**Comparison.** One published analysis of the observed record found $0.18\pm0.08\unit{K}$ between minimum and maximum, larger than this estimate. The difference is not settled by such a simple model. A shallower responding layer or additional mechanisms would raise the computed value. On the observational side, a few cycles are difficult to separate from eruptions and El Niño. Either way, the signal is of the order of a tenth of a kelvin, and it averages out over a cycle.

## Measuring a change of one in a thousand

Ground stations cannot see a variation of $0.1\,\%$ through a changing atmosphere. Continuous measurements began only with satellites, in 1978. The instruments are radiometers that compare the heating by sunlight with a known electrical heating.

Their *absolute* readings disagreed, between $1355$ and $1375\unit{W/m^2}$, by far more than the cycle. The *changes* seen by one instrument are much more reliable, so a long record is made by shifting successive series until they agree where they overlap. A gap around 1989-1991 between two instruments made this step contentious. One composite (ACRIM) had a trend of $+0.037\,\%$ per decade, another (PMOD) of $-0.008\,\%$ per decade. The difference of $0.045\,\%$ corresponds to $0.6\unit{W/m^2}$ of irradiance and $0.11\unit{W/m^2}$ of forcing per decade. Reconstructions based on the Sun's magnetic features favour the second.

Before 1978, irradiance is *reconstructed*, not measured: from sunspots since the early seventeenth century, and before that from isotopes such as carbon-14 and beryllium-10. Cosmic rays produce these in the atmosphere, and an active Sun shields the Earth from cosmic rays, so abundant isotopes indicate a quiet Sun.

## Grand minima

From about 1645 to 1715 sunspots almost disappeared. In the years 1672-1699 fewer than 50 were recorded, against tens of thousands in a modern interval of that length. This **Maunder Minimum** fell within the Little Ice Age, a cool period in Europe, and the coincidence is often presented as cause and effect. The evidence is less simple. The cooling began earlier, and volcanic activity is considered the more important cause, as explained in [volcanic eruptions and climate](volcanic-eruptions-and-climate.md). A solar contribution remains plausible, particularly to cold European winters.

An estimate shows the scale. A reconstruction published in 1999 gave an irradiance rise of $0.13\,\%$, or $1.8\unit{W/m^2}$, from 1650 to 1790. The forcing is $0.175\times1.8=0.32\unit{W/m^2}$ and the equilibrium response $0.32/1.2\approx0.3\unit{K}$. More recent work tends to find smaller long-term changes, and the size is still uncertain. A study published in 2010 likewise found that a new grand minimum lasting 90 years would lower the global mean temperature by about $0.3\,^\circ\mathrm{C}$.

## The Sun and recent warming

Three independent arguments limit the solar role.

- **Size.** Solar forcing rose by at most about $0.12\unit{W/m^2}$ between 1750 and 2007. Human forcing in 2019, relative to 1750, was $2.72\unit{W/m^2}$, with a range of $1.96$ to $3.48$. The ratio is about $4\,\%$.
- **Timing.** The peaks of the sunspot cycles have tended to decline since the 1960s, and irradiance shows no upward trend since 1978. Temperature has risen.
- **Pattern.** A brighter Sun would warm the stratosphere as well as the lower air. The stratosphere has cooled, as expected from added carbon dioxide and, in its lower part, from the loss of ozone. This is the basis of the fingerprints used in [detection and attribution](../observed-and-projected-change/detection-and-attribution.md).

The assessed contribution of *all* natural forcings, solar and volcanic together, to the change from 1850-1900 to 2010-2019 is within about $\pm0.1\,^\circ\mathrm{C}$, against an observed warming of $0.9$ to $1.2\,^\circ\mathrm{C}$. Some individual studies have claimed larger solar shares, using different irradiance histories or statistical correlations. They are not the assessed position.

Other mechanisms are studied. Ultraviolet light varies by a larger fraction than the total. It warms the stratosphere through [ozone](../../environmental-chemistry/atmosphere-and-climate/stratospheric-ozone.md) and can shift the winds below, which may matter for regional winters. An effect of cosmic rays on clouds has been proposed and is the least certain. Such effects follow solar activity, so they too lack the upward trend needed to explain recent decades.

## Common mistakes

- **Comparing $\Delta S$ directly with a greenhouse forcing.** Multiply by $(1-\alpha)/4$ first.
- **Assuming that more spots mean a dimmer Sun.** Over a cycle the bright faculae win.
- **Mixing time scales.** Orbital changes redistribute sunlight over tens of thousands of years ([Milankovitch cycles](../paleoclimate/milankovitch-cycles.md)), and the Sun brightens over billions of years. Neither is the solar cycle.
- **"The Sun has no influence."** Its variations are detectable and belong in every simulation of past climate. They are small compared with recent human forcing.
