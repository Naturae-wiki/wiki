---
id: planetary-science/exploration-methods/in-situ-planetary-instruments
title: "In situ instruments: spectrometers, seismometers and rovers"
summary: How landers, probes and rovers analyse a planet where they stand, from sample chains that feed mass spectrometers to contact sensors, seismometers and heat-flow probes, and what single-site measurements can and cannot tell us.
prerequisites: [planetary-science/exploration-methods/spacecraft-mission-architectures, analytical-chemistry/spectroscopic-analysis/mass-spectrometry]
tags: [planetary-science, instrumentation, space-exploration, mars]
aliases: [strumenti in situ, rover planetari, sismometro planetario]
references:
  - title: "Astronomy 2e, 10.5 Water and Life on Mars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59856/index.cnxml
    license: CC-BY-4.0
    note: Checked the Viking biology and organic-analysis experiments and their results, Curiosity in Gale crater and Perseverance in the 45 km Jezero crater.
  - title: "Astronomy 2e, 10.4 The Geology of Mars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59843/index.cnxml
    license: CC-BY-4.0
    note: Checked the Viking landing dates and sites, Sojourner in 1997, InSight in 2018 and Perseverance's drilling and caching of samples for return.
  - title: "Astronomy 2e, 10.2 The Geology of Venus"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59838/index.cnxml
    license: CC-BY-4.0
    note: Checked Venera 7 as the first probe to transmit from the surface of Venus in 1970 and the 90 bar surface pressure faced by later landers.
  - title: "Astronomy 2e, 9.1 General Properties of the Moon"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59831/index.cnxml
    license: CC-BY-4.0
    note: Checked that Apollo seismometers confirmed the absence of a large metal core in the Moon.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

An orbiter sees a whole planet, but only through the light and particles that reach it. Some questions need the instrument to be in the place itself: what minerals and isotopes a rock contains, whether organic molecules are present, what the air is made of at the surface, how the interior shakes and how much heat leaks out of it. Instruments that make such measurements on the spot are called in situ instruments. They trade global coverage for direct contact, and their design is dominated by the problem of bringing a laboratory's worth of analysis to a distant site with a few tens of kilograms, a few tens of watts and no technician.

## Three ways to measure on the spot

In situ instruments fall into three broad families, sorted by how the material and the sensor meet.

In the first, the sample is brought to the instrument. A drill, scoop or gas inlet acquires material; a processing stage sieves it, portions it, heats it in an oven or dissolves it; an analytical instrument such as a [mass spectrometer](../../analytical-chemistry/spectroscopic-analysis/mass-spectrometry.md) or an X-ray diffractometer measures the result. Gases released on heating can be separated in a gas chromatograph before entering the spectrometer, so that compounds that would overlap in the mass spectrum arrive at different times. This chain gives the richest chemical information but is the most complex, because every moving part between the ground and the detector can jam or contaminate the sample.

In the second, the instrument goes to the rock. Sensors on a robotic arm are pressed against a surface to measure the X-rays or gamma rays it emits under irradiation, or to image it at hand-lens scale; instruments on a mast analyse targets several metres away, for example by vaporising a tiny spot with a laser and recording the emission spectrum of the plasma. These need no sample handling and can survey many targets quickly, but they see only the outer surface, often coated by dust or weathering rinds.

In the third, the planet is the sample. A seismometer records ground motion from quakes and impacts; a heat-flow probe measures the temperature gradient in the regolith; meteorological sensors record pressure, temperature and wind; precise radio tracking of a lander reveals tiny wobbles of the planet's rotation. These measurements reach deep into the interior from a single point.

![Block diagram of in situ instrument families. The sample chain runs from a drill, scoop or gas inlet through sieving, heating or dissolving and a separation step to an analyser such as a mass spectrometer. Contact and stand-off instruments read rock surfaces directly from an arm or a mast. Geophysical sensors such as seismometers, heat-flow probes and weather and radio instruments sense the interior and atmosphere from one spot.](../../../figures/planetary-science/exploration-methods/in-situ-measurement-chain.svg)

## The physics behind the measurements

A mass spectrometer on a lander works on the same principles as on Earth: ionise, separate by mass-to-charge ratio, count. A time-of-flight analyser is attractive for spaceflight because it needs no magnet and records a whole spectrum per pulse. An ion of mass $m$ and charge $q$ accelerated through a potential difference $V$ gains kinetic energy $qV = \tfrac12 m v^2$, so $v = \sqrt{2qV/m}$ and the time to cross a drift length $L$ is

$$
t = L\sqrt{\frac{m}{2qV}} .
$$

The flight time grows as the square root of the mass. Over the full drift a mass difference $\Delta m$ produces a time difference $\Delta t \approx \tfrac12 t\,\Delta m/m$, so the resolving power $m/\Delta m = t/(2\Delta t)$ is limited by how sharply the ion pulse is timed.

A seismometer measures ground motion relative to an inertial reference mass on a spring. Compressional P waves travel faster than shear S waves, with speeds $v_P$ and $v_S$. For a source at distance $d$ along a path of roughly uniform speed, the two arrivals are separated by

$$
\Delta T = \frac{d}{v_S} - \frac{d}{v_P}\quad\Longrightarrow\quad d = \frac{\Delta T}{1/v_S - 1/v_P}.
$$

On Earth many stations triangulate a source; on another planet there may be only one, so the direction must come from the polarisation of the P wave, recorded on three perpendicular components, and the distance from $\Delta T$ with a model of the wave speeds. The details of wave types and speeds are on the page on [seismic waves](../../geophysics/solid-earth/seismic-waves.md).

## Worked examples

Take, as an illustrative design, a time-of-flight spectrometer with drift length $L = 0.30\ \mathrm{m}$ and acceleration potential $V = 1000\ \mathrm{V}$, measuring singly charged ions of argon-36 and argon-40. With $m = 36\,u$ and $u = 1.661\times10^{-27}\ \mathrm{kg}$, $e = 1.602\times10^{-19}\ \mathrm{C}$:

$$
t_{36} = 0.30\sqrt{\frac{36\times1.661\times10^{-27}}{2\times1.602\times10^{-19}\times1000}}\ \mathrm{s} = 4.10\ \mathrm{\mu s},
$$

and in the same way $t_{40} = 4.32\ \mathrm{\mu s}$. The ions arrive $0.22\ \mathrm{\mu s}$ apart, so a detector timed to a few nanoseconds separates them easily; separating ions whose masses differ by a few thousandths of a mass unit, however, demands far better timing or a longer path.

For a seismic example, suppose a lander's seismometer records an S wave $\Delta T = 100\ \mathrm{s}$ after the P wave, and assume crustal speeds of $v_P = 6.0\ \mathrm{km/s}$ and $v_S = 3.5\ \mathrm{km/s}$ (values chosen for illustration). Then $1/v_S - 1/v_P = 0.2857 - 0.1667 = 0.1190\ \mathrm{s/km}$ and $d = 100/0.1190 = 840\ \mathrm{km}$. A ten per cent error in the assumed $v_S$ shifts this by about $200\ \mathrm{km}$ (to $663$ or $1074\ \mathrm{km}$), which is why single-station distances are only as good as the velocity model.

```python
import numpy as np
u, e = 1.661e-27, 1.602e-19
L, V = 0.30, 1000.0
for A in (36, 40):
    print(f"m = {A} u: t = {L * np.sqrt(A * u / (2 * e * V)) * 1e6:.2f} microseconds")
vp, vs, dT = 6.0, 3.5, 100.0
print(f"distance = {dT / (1/vs - 1/vp):.0f} km")
```

```output
m = 36 u: t = 4.10 microseconds
m = 40 u: t = 4.32 microseconds
distance = 840 km
```

## Checks

The flight time has units of $\mathrm{m}\sqrt{\mathrm{kg}/(\mathrm{C\,V})} = \mathrm{m}\sqrt{\mathrm{kg}/\mathrm{J}} = \mathrm{m}/(\mathrm{m/s}) = \mathrm{s}$, as it should. Doubling $V$ shortens every time by $\sqrt2$ but leaves the ratio $t_{40}/t_{36} = \sqrt{40/36} = 1.054$ unchanged, so mass identification depends only on relative timing. In the seismic formula, if $v_S \to v_P$ the denominator vanishes and the distance becomes undetermined: two waves at the same speed carry no range information. At zero distance both waves arrive together, $\Delta T = 0$.

## What in situ missions have shown, and their limits

The history of landers shows both the power and the limits of the approach. The Viking landers of 1976 placed scooped martian soil in chambers to look for respiration, nutrient uptake and gas exchange, and a fourth instrument heated soil to search for organic compounds. The chemistry experiments found the soil unusually reactive, and the organic analysis found no trace of organic material, a result attributed to destruction by solar ultraviolet light. Later rovers such as Curiosity in Gale crater examined cracked mudstones and cross-bedded sandstones that geologists interpret as the work of standing and flowing water, while Perseverance, in the 45 km Jezero crater, drills and seals rock cores intended for return to Earth by a later mission. On Venus, Venera 7 transmitted from the surface in 1970, and later Venera landers analysed soil under a pressure of about 90 bar before their electronics failed. Seismometers left on the Moon by Apollo astronauts showed that the Moon lacks a large metal core, and InSight carried a seismometer and other geophysical instruments to Mars in 2018.

A common misconception is that an in situ result describes a whole planet. It describes one site, and the choice of site biases what is found; that is why landing sites are chosen with orbital data and why rovers drive. A second is that a negative result settles a question: the Viking organics result reflects what that instrument could detect at that depth, not proof of absence everywhere. A third is that in situ analysis replaces sample return. Terrestrial laboratories can apply techniques too heavy, power-hungry or delicate to fly, which is why caching samples matters.

## Connections

This page assumes the mission types in [flybys, orbiters, landers and sample return](spacecraft-mission-architectures.md) and the principles of mass spectrometry. Its seismic examples rely on [seismic waves](../../geophysics/solid-earth/seismic-waves.md) and connect to [Earth's internal structure](../../geophysics/solid-earth/earths-internal-structure.md); remote counterparts include [planetary radar](planetary-radar.md) and *radio science and gravity mapping*, which constrain interiors from orbit and Earth.
