---
id: meteorology/observation-and-forecasting/weather-radar
title: "Weather radar"
summary: "Reflectivity and rainfall rate, Doppler velocity, dual polarisation, and how radar detects storms and rotation."
prerequisites: [signals-and-systems/communications/radar, meteorology/clouds-and-precipitation/precipitation-processes]
tags: [meteorology, radar, reflectivity, doppler, precipitation]
aliases: ["radar meteorologico", "radar Doppler meteorologico", "riflettività radar"]
references:
  - title: "Weather radar"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Weather_radar
    license: CC-BY-SA-4.0
    note: "Checked: volume radar equation, beam height with 4/3 Earth radius, Nyquist velocity, dual-polarisation variables, bright band, attenuation, history (1973 tornado, NEXRAD 1988 and 2013)."
  - title: "DBZ (meteorology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/DBZ_(meteorology)
    license: CC-BY-SA-4.0
    note: "Checked: definition of dBZ, Marshall-Palmer relation with 200 and exponent 8/5, table of rain rates, which was recomputed."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

During the Second World War, radar operators looking for aircraft found their screens clouded by unwanted echoes. The echoes were rain and snow. What was noise for them became, a few years later, the best tool for seeing inside a storm. A weather radar scans the whole sky around it within about five to ten minutes and answers three questions at thousands of points: how much is falling, how fast it moves towards or away from the antenna, and, in modern radars, what shape the particles have.

The basic principles (range from delay, speed from phase, the power budget) are on the page about [radar](../../signals-and-systems/communications/radar.md). Here the target is not one aircraft but billions of drops.

## From echo to reflectivity

Most weather radars use wavelengths $\lambda$ of $10$, $5$ or $3\unit{cm}$, known as the S, C and X bands. Raindrops are a few millimetres wide at most. When a drop is much smaller than the wavelength, it scatters as described on the page about [Rayleigh scattering](../../electromagnetism/radiation/rayleigh-scattering.md). A sphere of diameter $D$ then has the radar cross-section

$$
\sigma = \frac{\pi^5|K|^2D^6}{\lambda^4},
$$

where $|K|^2$ depends on the material: about $0.93$ for liquid water and $0.18$ for solid ice. The *sixth* power is the key to everything that follows.

The beam lights up many drops at once. Their echoes add with random phases, so on average their *powers* add. The **reflectivity factor** collects the drops in a unit volume,

$$
Z = \frac{1}{V}\sum_i D_i^6,
$$

in $\mathrm{mm^6/m^3}$. Its range is so large that it is given in decibels relative to $1\unit{mm^6/m^3}$, as **dBZ**: $L_Z = 10\log_{10}(Z/Z_0)$.

**Why the echo falls as $R^{-2}$.** For a single target the received power falls as $R^{-4}$. Rain usually fills the beam. The volume that contributes at one instant is a disc of the beam's width and of depth $c\tau/2$, with $\tau$ the pulse length and $\theta$ the beam width in radians:

$$
V = \frac{\pi R^2\theta^2}{4}\,\frac{c\tau}{2}.
$$

It grows as $R^2$, so the power is $P_r = C\,|K|^2Z/R^2$, where $C$ depends only on the radar. The computer multiplies by $R^2$ and displays $Z$.

## From reflectivity to rain

One drop of $3\unit{mm}$ in each cubic metre gives $Z = 3^6 = 729\unit{mm^6/m^3}$, or $28.6\unit{dBZ}$. So do $729$ drops of $1\unit{mm}$. Yet the second case holds $27$ times more water. Reflectivity alone cannot tell the rain rate: the *sizes* of the drops must be known or assumed.

In practice one uses an empirical relation. The classic one, from the work of Marshall and Palmer in Canada, is

$$
Z = 200\,R_r^{1.6}, \qquad R_r = \left(\frac{Z}{200}\right)^{5/8},
$$

with $R_r$ the rain rate in $\mathrm{mm/h}$ and $Z$ in $\mathrm{mm^6/m^3}$. The exponent is above $1$ because heavier rain has larger drops as well as more of them.

| Reflectivity | Rain rate from the formula | Meaning |
|---|---|---|
| $20\unit{dBZ}$ | $0.65\unit{mm/h}$ | light rain |
| $30\unit{dBZ}$ | $2.7\unit{mm/h}$ | light to moderate |
| $40\unit{dBZ}$ | $11.5\unit{mm/h}$ | moderate to heavy |
| $50\unit{dBZ}$ | $49\unit{mm/h}$ | heavy, perhaps some hail |

Above about $55\unit{dBZ}$ hail is often mixed in, and the formula no longer gives a trustworthy rain rate. Even in plain rain, a calibration error of $3\unit{dB}$ changes the rate by a factor $10^{0.3\times5/8} = 1.54$. The constants also differ between steady rain, showers and snow. For this reason radar totals are usually corrected with [rain gauges](surface-weather-observations.md).

## Where the beam looks

The beam rises above the ground for two reasons: it is tilted, and the Earth curves away beneath it. Air bends it slightly downwards, since the refractive index falls with height. In a standard atmosphere this is equivalent to a straight beam over an Earth of radius $\frac43a$, with $a = 6371\unit{km}$. For a small elevation angle $\epsilon$, the height above the antenna at range $R$ is

$$
H \approx R\sin\epsilon + \frac{R^2}{2\cdot\frac43a}.
$$

**Example.** At $\epsilon = 0.5^\circ$ and $R = 100\unit{km}$, $H = 0.87 + 0.59 = 1.46\unit{km}$. At $200\unit{km}$ it is $4.1\unit{km}$. A beam $1^\circ$ wide is by then $3.5\unit{km}$ across. With $\tau = 1\unit{\mu s}$ the sampled volume is $0.36\unit{km^3}$ at $100\unit{km}$ and $1.4\unit{km^3}$ at $200\unit{km}$. Far from the radar one pixel mixes many different things, and shallow rain or snow may pass unseen below the beam.

![(a) Height of the beam axis for two elevation angles, with a shaded beam one degree wide, for standard refraction; the melting level at 3 km is an example. (b) Radial velocity around one scan for a uniform wind; positive means away from the radar. Dots show the false values measured where the true speed exceeds a Nyquist velocity of 25 m/s](../../../figures/meteorology/observation-and-forecasting/radar-beam-height-and-radial-velocity.svg)

**The bright band.** Where the beam crosses the melting level it meets snowflakes coated with water. They are as large as snow but reflect like water, so $Z$ rises sharply. Above, dry ice reflects weakly. Below, flakes have collapsed into small drops that fall faster and are farther apart. On a scan at one angle this layer appears as a ring of false heavy rain. In the figure, the axis of the $0.5^\circ$ beam meets a $3\unit{km}$ melting level at about $163\unit{km}$.

## Doppler velocity and rotation

Between one pulse and the next, a time $T_p$ later, drops moving at radial speed $v_r$ change the phase of the echo by $4\pi v_rT_p/\lambda$. The phase is known only between $-\pi$ and $\pi$, so speeds are measured correctly only up to the **Nyquist velocity** $v_N = \lambda/(4T_p)$. The unambiguous range is $R_u = cT_p/2$. Raising one lowers the other, since $v_NR_u = c\lambda/8$: this is the **Doppler dilemma**. A $10\unit{cm}$ radar set for $150\unit{km}$ has $T_p = 1.0\unit{ms}$ and $v_N = 25\unit{m/s}$. A $5\unit{cm}$ radar has half as much. A faster wind is *folded*: $+30\unit{m/s}$ appears as $30 - 50 = -20\unit{m/s}$. Alternating two pulse rates resolves most cases.

The radar sees only the component of motion along the beam. In a uniform wind this varies as a cosine around the circle, positive downwind, negative upwind, and zero where the beam is at right angles to the wind (panel b). Fitting the cosine at each height gives a wind profile above the radar. Weather services usually count motion *away* as positive, the opposite of the convention on the [radar](../../signals-and-systems/communications/radar.md) page.

**Rotation.** In a rotating updraught, a [mesocyclone](../weather-systems/supercells-and-tornadoes.md), one side moves towards the radar and the other away, side by side at the same range. Suppose $+20$ and $-20\unit{m/s}$ are found $5\unit{km}$ apart. For solid rotation the vorticity is $2v/r = 2\times20/2500 = 0.016\unit{s^{-1}}$, about $190$ times the Coriolis parameter at $35^\circ$. If the pair persists at several elevation angles, the software raises an alarm. A pair along the same beam, one behind the other, means instead that air is spreading or converging, as below a downburst.

In May 1973 a research radar in Oklahoma followed the whole life of a tornado and found rotation in the cloud before the funnel reached the ground. The result helped to justify the United States network of $10\unit{cm}$ Doppler radars, begun in 1988.

## Dual polarisation

A **dual-polarisation** radar sends and receives waves polarised both horizontally and vertically (see [polarisation](../../optics/wave-optics/polarization-of-light.md)). Large raindrops are flattened by the air as they fall, so the two echoes differ.

- **Differential reflectivity** $Z_{DR} = 10\log_{10}(Z_H/Z_V)$, in $\mathrm{dB}$, is near zero for small round drops and clearly positive for big flat ones. It adds the missing information on size. Tumbling hailstones look round on average, so high $Z$ with $Z_{DR}$ near zero suggests hail.
- **Correlation coefficient** $\rho_{hv}$ is close to $1$ when all particles are alike. It drops in mixtures of rain and snow, in some hail, and strongly in debris lifted by a tornado.
- **Specific differential phase** $K_{DP}$ is the rate at which the horizontal wave falls behind the vertical one along the path. It grows with the amount of flattened water. Being a phase, it is unaffected by attenuation or by a calibration error.

## Common mistakes and limits

- **"The radar measures rain at the ground."** It measures echoes aloft. Rain can evaporate on the way down, or grow below the beam.
- **"No echo, no rain."** Drizzle has tiny $D^6$, hills block the beam, and at $5$ or $3\unit{cm}$ a heavy storm can hide another one behind it by attenuation. At $10\unit{cm}$ attenuation in rain is very small.
- **"Every echo is weather."** Birds, insects, wind turbines and the ground return echoes. During an inversion the beam may bend down and hit the ground. The Doppler and polarisation data help to remove these.
- **Reading radial velocity as wind.** Zero radial velocity can mean a strong wind across the beam.
- **Seeing a tornado in one pixel.** At $100\unit{km}$ a $1^\circ$ beam is $1.7\unit{km}$ wide, wider than most tornadoes. The radar usually detects the parent circulation.

## Connections

The drop sizes behind $Z$ come from [precipitation processes](../clouds-and-precipitation/precipitation-processes.md). Radar is the main tool for following [thunderstorms](../weather-systems/thunderstorms.md) over the next hour or two, and its data enter forecast models through [data assimilation](data-assimilation.md). [Weather satellites](weather-satellites.md) complete the picture where no radar reaches.
