---
id: solar-physics/solar-activity-and-heliosphere/space-weather
title: Space weather
summary: How solar flares, energetic particles and plasma clouds affect power grids, satellites, radio links and astronauts, with the size of each effect worked out, and how far ahead such events can be forecast.
prerequisites: [solar-physics/solar-activity-and-heliosphere/geomagnetic-storms, solar-physics/solar-activity-and-heliosphere/solar-energetic-particles]
tags: [solar-physics, space-weather, geomagnetically-induced-currents, satellite-drag, ionosphere, forecasting]
aliases: [meteorologia spaziale, tempo meteorologico spaziale, clima spaziale]
references:
  - title: "Space Weather: From Solar Origins to Risks and Hazards Evolving in Time"
    author: "Buzulukova, N., Tsurutani, B."
    url: https://arxiv.org/abs/2212.11504
    license: CC-BY-4.0
    note: "Checked induced currents, charging and single-event effects, radiation risk and August 1972, ionospheric effects, drag and the lost satellites of 1989."
  - title: "First observations of a geomagnetic superstorm with a sub-L1 monitor"
    author: "Weiler, E., Möstl, C., Davies, E. E., et al."
    url: https://arxiv.org/abs/2411.12490
    license: CC-BY-4.0
    note: "Checked the 10 to 60 minutes of warning from L1, the 7 hour error window of arrival models, and the May 2024 test with STEREO-A."
  - title: "NOAA Space Weather Scales"
    author: "NOAA Space Weather Prediction Center"
    url: https://www.spaceweather.gov/noaa-scales-explanation
    license: public-domain
    note: "Checked the physical measures of the R, S and G scales and the frequencies per solar cycle."
  - title: "Review of the August 1972 and March 1989 Space Weather Events: Can We Learn Anything New From Them?"
    author: "Tsurutani, B. T., et al."
    url: https://arxiv.org/abs/2409.00452
    license: CC-BY-4.0
    note: "Checked the Hydro-Québec collapse (harmonics, tripped compensators, about 9 hours without power) and the Dst of the August 1972 storms."
  - title: "Extreme solar events"
    author: "Cliver, E. W., Schrijver, C. J., Shibata, K., Usoskin, I. G."
    url: https://arxiv.org/abs/2205.09265
    license: CC-BY-4.0
    note: "Checked the waiting times for storms of the 1989 class and the largest pipeline current in Finland in cycle 23."
  - title: "Extreme Solar Eruptions and their Space Weather Consequences"
    author: "Gopalswamy, N."
    url: https://arxiv.org/abs/1709.03165
    license: CC0-1.0
    note: "Checked the source positions of eruptions that cause intense storms and the CME speed range."
  - title: "Unveiling the combined effects of neutral dynamics and electrodynamic forcing on dayside ionosphere during the 3-4 February 2022 SpaceX geomagnetic storms"
    author: "Kakoti, G., et al."
    url: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10622547/
    license: CC-BY-4.0
    note: "Checked the loss of 38 of 49 satellites, the 210 km orbit, the rise in drag of more than 50 per cent and the G1 class."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In March 1989 a magnetic storm put the Canadian province of Québec in the dark for about nine hours. No wire had been cut and nothing had fallen from the sky. A cloud of plasma from the Sun had shaken the Earth's magnetic field, the changing field had driven currents through the ground, and the currents had found their way into the power lines.

**Space weather** is the changing state of the Sun, the solar wind, the magnetosphere and the upper atmosphere, seen from the point of view of the things it can harm. Like ordinary weather it has quiet days, storms and forecasts. The comparison ends there: the physics is that of plasmas, currents and radiation, and space weather has little to do with rain or wind at the ground.

## Three messengers and three delays

An eruption can send three things towards the Earth, each with its own speed and its own victims.

**Light.** The X-rays and extreme ultraviolet of a [solar flare](solar-flares.md) arrive after $1.496\times10^{11}\unit{m}/c=8.3$ minutes, which is also when the flare is first seen. There can be no warning unless the flare itself is predicted.

**Energetic particles.** [Solar energetic protons](solar-energetic-particles.md) follow the spiral magnetic field, $1.17\unit{au}$ of path in a wind of $400\unit{km/s}$. A $100\unit{MeV}$ proton moves at $0.43\,c$ and needs 23 minutes; one of $10\unit{MeV}$, at $0.14\,c$, needs 67. Acceleration near the Sun takes extra time.

**Plasma.** A [coronal mass ejection](coronal-mass-ejections.md) covers the distance in 83 hours at a steady $500\unit{km/s}$, and in 14 hours at $3000\unit{km/s}$, close to the fastest observed. If its field points south it starts a [geomagnetic storm](geomagnetic-storms.md).

![Arrival times of the three messengers of a solar eruption, on a logarithmic scale, with the systems each affects. The proton times assume a path of 1.17 au, and the plasma times a constant speed. A monitor at the point L1, where the magnetic field of the cloud is measured, gives only the last 10 to 60 minutes of warning.](../../../figures/solar-physics/solar-activity-and-heliosphere/space-weather-arrival-times.svg)

The three need not come together. In August 1972 the particle radiation was among the most intense of the space age and the cloud was very fast, but its field pointed north. The deepest of the magnetic storms of those days reached a Dst of $-154\unit{nT}$, about a quarter of the depth of March 1989.

The American agency NOAA grades the three separately, from 1 to 5:

| Scale | Measured by | Level 1 | Level 5 |
|---|---|---|---|
| R, radio blackout | X-ray flux of the flare | $10^{-5}\unit{W/m^2}$ (class M1) | $2\times10^{-3}\unit{W/m^2}$ (X20) |
| S, radiation storm | flux of protons above $10\unit{MeV}$, per $\mathrm{cm^2\,s\,sr}$ | $10$ | $10^5$ |
| G, geomagnetic storm | Kp index | 5 | 9 |

By NOAA's averages, G1 conditions occur some 1700 times in a solar cycle and G5 about four times.

## Power grids: a current from the ground

The auroral electrojets, about $100\unit{km}$ up, can carry a million amperes. When they change, [Faraday's law](../../electromagnetism/induction/faradays-law.md) requires an electric field in the ground. To estimate it, treat the ground as a uniform conductor of conductivity $\sigma$ and the disturbance as an oscillation of amplitude $B$ and angular frequency $\omega$ entering from above. Inside [a good conductor](../../electromagnetism/electromagnetic-waves/waves-in-conductors.md) the fields vary with depth as $e^{-kz}$ with $|k|=\sqrt{\omega\mu_0\sigma}$. Faraday's law for horizontal fields then reads $|k|E=\omega B$, so at the surface

$$
E=\sqrt{\frac{\omega}{\mu_0\sigma}}\;B .
$$

The field is larger for rapid changes and over *poorly* conducting rock.

**Worked example.** Take $B=500\unit{nT}$ with a period of 10 minutes, so that $\omega=0.0105\unit{s^{-1}}$. The fastest change is $\omega B=310\unit{nT}$ per minute, a severe disturbance. Over resistive ancient rock, with $\sigma=10^{-3}\unit{S/m}$,

$$
E=\sqrt{\frac{0.0105}{4\pi\times10^{-7}\times10^{-3}}}\times5\times10^{-7}\unit{T}=1.4\times10^{-3}\unit{V/m}=1.4\unit{V/km}.
$$

A line $200\unit{km}$ long along the field, earthed at both ends, sees nearly $290\unit V$. If the circuit has a resistance of $5\unit\Omega$ (an illustrative value), $58\unit A$ flow. The largest such current recorded in Finland's gas pipelines in solar cycle 23 was $57\unit A$.

These are **geomagnetically induced currents**. They seem tiny beside the kiloamperes of a power line, but they vary over minutes, so for a [transformer](../../electrical-engineering/electrical-machines/power-transformers.md) working at 50 or 60 hertz they are direct current. They shift the magnetisation of the core until it saturates in one half of every cycle. The transformer then heats, draws reactive power and emits harmonics. In Québec, harmonics tripped the equipment that stabilised the voltage, and the network collapsed.

## Satellites: drag, charge and single particles

**Drag.** Storm currents heat the upper atmosphere, which swells, so the density at a given height rises. Under the assumptions of [orbital perturbations](../../aerospace-engineering/spaceflight/orbital-perturbations.md), a satellite at $400\unit{km}$ sinks by $135\unit m$ a day. With 50 per cent more density it sinks by $68\unit m$ a day more. That sounds harmless, but a lower orbit is a faster one. The mean motion $n=\sqrt{GM/a^3}$ changes by $\Delta n=-\tfrac32n\,\Delta a/a$. If the unexpected descent grows as $\Delta a=-st$, the satellite runs ahead of its prediction by

$$
\Delta x=\int_0^t a\,\Delta n\,\dd t'=\tfrac34\,n\,s\,t^2 .
$$

With $n=1.13\times10^{-3}\unit{s^{-1}}$ and $s=68\unit m$ per day $=7.8\times10^{-4}\unit{m/s}$, it is $5\unit{km}$ ahead after one day, and four times as much after two. In March 1989 trackers lost about a thousand satellites for days. In February 2022 a storm of class G1 was enough to destroy 38 of 49 Starlink satellites just released at about $210\unit{km}$, where drag rose by more than half, according to the operator.

**Charging.** Electrons below about $50\unit{keV}$ charge the surface of a spacecraft, sometimes by kilovolts, until it arcs. Those of an MeV or more, which multiply in the outer radiation belt after fast wind streams, lodge inside insulators and discharge there days later.

**Single particles.** One fast ion crossing a chip can leave enough charge to flip a bit.

## People and radio links

Outside the magnetosphere, astronauts have only their shielding against protons. Estimates suggest that the event of August 1972, a few months before Apollo 17, could have been lethal to someone on the lunar surface. On long voyages the steady dose of galactic cosmic rays may matter more. At airline altitudes the atmosphere removes most of the solar protons, and only those of several hundred MeV contribute much.

Short-wave radio relies on the ionosphere. Flare X-rays add electrons at $60$ to $90\unit{km}$, where collisions with the air turn the wave's energy into heat, and the sunlit side goes silent. Protons do the same over the poles.

Satellite navigation suffers from delay. In a plasma of [plasma frequency](../../plasma-physics/basic-concepts/plasma-frequency.md) $f_p$, a signal of frequency $f\gg f_p$ travels at $c\,(1-f_p^2/2f^2)$. Since $f_p^2=80.6\,n_e$ in SI units, the apparent extra path is

$$
\Delta\ell=\frac{40.3}{f^2}\int n_e\,\dd s .
$$

For $10^{18}$ electrons per square metre, a high but not extreme value, and $f=1.575\unit{GHz}$, $\Delta\ell=16\unit m$. A receiver using two frequencies can cancel this term, because it depends on $f$. It cannot cancel *scintillation*, the flicker caused by small irregularities, which may break the lock on the signal.

## How far ahead can we see?

- **Days before.** Sunspot groups with complicated magnetic fields are more likely to flare. Such forecasts are probabilities.
- **One to three days.** A coronagraph sees the ejection leave. Models give the arrival, with an error window of about $\pm7$ hours in one recent example. Position matters: from 1996 to 2016, no storm of $-300\unit{nT}$ or deeper came from an eruption more than about $20^\circ$ from the central meridian of the Sun.
- **Under an hour.** The decisive quantity, the southward field inside the cloud, is measured by spacecraft near L1, $0.01\unit{au}$ sunward of the Earth. At $710\unit{km/s}$ the remaining $1.5$ million kilometres take 35 minutes.

The gap in the middle is the main weakness of forecasting. In May 2024 the STEREO-A probe happened to be $0.043\unit{au}$ further upstream than L1 and saw the shock $2.57$ hours earlier. A model fed with its data gave the depth of the storm within 8 per cent, but its timing five hours too early.

**The rare storm.** Studies put the average wait for a storm like that of 1989 between 25 and 60 years. If such storms strike at random, the chance of at least one in ten years is $1-e^{-10/T}$: 33 per cent for $T=25$ and 15 per cent for $T=60$.

## Common mistakes

- **"Only great storms matter."** The Starlink loss came in a minor one.
- **"A big flare means a big magnetic storm."** The cloud may miss, or carry northward field.
- **"The magnetic storm irradiates people on the ground."** The atmosphere protects them; the danger at ground level is to technology.
- **"The voltage is induced in the wire by the Sun's particles."** It comes from the changing magnetic field of currents about $100\unit{km}$ overhead.

## Connections

This page puts to use the results on [geomagnetic storms](geomagnetic-storms.md) and [energetic particles](solar-energetic-particles.md). The same activity around other stars, often far stronger, bears on whether their planets can keep an atmosphere.
