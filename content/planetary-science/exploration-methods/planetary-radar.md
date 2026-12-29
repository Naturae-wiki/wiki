---
id: planetary-science/exploration-methods/planetary-radar
title: Planetary radar
summary: How radar echoes from planets and asteroids, timed and analysed for their Doppler spread, reveal distances, rotation periods, shapes, surface roughness and polar ice, from the ground and from orbit.
prerequisites: [signals-and-systems/communications/radar]
tags: [planetary-science, radar, remote-sensing, solar-system]
aliases: [radar planetario, radarastronomia]
references:
  - title: "Cratered Worlds, Mercury"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59835/index.cnxml
    license: CC-BY-4.0
    note: Checked the 1960s radar result for Mercury's rotation by Doppler broadening, the 59 day period, and radar-bright polar ice later confirmed by MESSENGER.
  - title: "Earthlike Planets: Venus and Mars, The Geology of Venus"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59838/index.cnxml
    license: CC-BY-4.0
    note: Checked radar mapping of Venus by Pioneer Venus, Venera 15 and 16 and Magellan, the 100 m resolution, and bright radar features meaning rough terrain.
  - title: "Earthlike Planets: Venus and Mars, The Nearest Planets: An Overview"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59845/index.cnxml
    license: CC-BY-4.0
    note: Checked the Venus diameter of 12,102 km, orbit of 0.72 AU, the 243 day retrograde rotation found by radar in the early 1960s.
  - title: "Astronomical unit"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Astronomical_unit
    license: CC-BY-SA-4.0
    note: Checked that direct radar ranging of Venus and Mars began in the early 1960s and that radar timing fixes planetary distances.
  - title: "Radar astronomy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Radar_astronomy
    license: CC-BY-SA-4.0
    note: Checked the inverse fourth-power fall of the echo, transmitters up to a megawatt, the 1961 JPL detection of Venus, and radar shape and spin models of asteroids.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Most of what we know about distant worlds comes from light they reflect or emit on their own terms. Radar is different: the astronomer supplies the light. A powerful transmitter sends a carefully known radio signal towards a planet or asteroid, and a large antenna listens for the faint echo. Because the outgoing signal is known exactly, every change in the echo carries information. Its delay measures distance, its spread in delay measures the depth of the target, its spread in frequency measures how fast the surface is moving, and its strength and polarization say how rough or icy the surface is. Radar can map the surface of Venus through its clouds, which hide all surface detail at visible wavelengths, and it has measured rotation periods that optical astronomers had got wrong for decades.

## What radar measures

The basics come from the page on *radar*: a pulse travelling at $c$ and returning after a time $\tau$ comes from a range $r = c\tau/2$, and an echo from a target moving along the line of sight at speed $v$ is shifted in frequency by $\Delta f = 2v/\lambda$, where $\lambda$ is the radar wavelength. The factor of 2 appears in both because the signal makes a round trip.

A planet is not a point. Its near side returns the echo first, so the echo is spread in delay; and if it rotates, one limb approaches and the other recedes, so the echo is spread in frequency. These two spreads are what make radar a mapping tool and not just a range finder. Early radar ranging of Venus and Mars in the 1960s fixed the length of the astronomical unit in kilometres far more precisely than earlier methods, and radar timing remains part of how planetary distances are known.

## Doppler spread and rotation

Consider a sphere of radius $R$ rotating with angular velocity $\omega$ about an axis that makes an angle $\delta$ with the plane perpendicular to the line of sight; $\delta$ is the latitude of the sub-radar point, the point nearest the radar. A surface element at distance $x$ from the projected spin axis, measured across the disc, moves along the line of sight with speed $v = \omega x\cos\delta$. Its echo is shifted by

$$
\Delta f(x) = \frac{2\omega x\cos\delta}{\lambda}.
$$

The limbs are at $x = \pm R$, so the total spread in frequency, the **Doppler bandwidth**, is

$$
B = \frac{4\omega R\cos\delta}{\lambda} = \frac{8\pi R\cos\delta}{\lambda P},
$$

with $P = 2\pi/\omega$ the rotation period. Measuring $B$ and knowing $R$ gives $P$, up to the factor $\cos\delta$. This is how radar in the mid-1960s showed that Mercury does not keep one face to the Sun but rotates in $59$ days, two thirds of its orbital period, and how radar found that Venus rotates once in $243$ days, in the retrograde sense. The rotation measured this way is the apparent one, seen from the moving Earth, and has to be corrected for the changing viewing geometry.

## Delay-Doppler mapping

Points of equal delay lie on circles around the sub-radar point, since delay depends only on depth along the line of sight. Points of equal Doppler shift lie on strips parallel to the projected spin axis, since $\Delta f$ depends only on $x$. Sorting the echo by both delay and frequency therefore divides the disc into cells, the intersections of rings and strips, and the power in each cell becomes one pixel of an image.

![The delay-Doppler grid on a rotating planet seen from the radar: circles of equal delay centred on the sub-radar point, dashed strips of equal Doppler shift parallel to the projected spin axis, and two points A and B, mirror images across the Doppler equator, that share the same delay and Doppler shift.](../../../figures/planetary-science/exploration-methods/delay-doppler-geometry.svg)

Each ring crosses each strip twice, once north and once south of the Doppler equator, so two points such as A and B in the figure return echoes with the same delay and the same frequency. This **north-south ambiguity** is removed by pointing a narrow beam at only one hemisphere, by combining two receiving antennas as an interferometer, or by observing when the geometry has changed. The resolution in range is set by the length or coding of the pulse, $\Delta r = c\,\Delta\tau/2$, and the resolution in frequency by the integration time $T$, $\Delta f \approx 1/T$. For asteroids, which are small and often irregular, sequences of delay-Doppler images taken as the body turns are inverted into three-dimensional shape models.

## The echo is faint

The radar equation for a monostatic radar, one antenna for transmitting and receiving, gives the received power

$$
P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 d^4},
$$

where $P_t$ is the transmitted power, $G$ the antenna gain, $\sigma$ the target's radar cross-section and $d$ its distance. The $d^{-4}$ law, one factor $d^{-2}$ for each leg, is the severe limit of ground-based radar. It is why the largest dishes and very powerful transmitters are needed, and why spacecraft carry their own radars to planets. Orbiting radars mapped Venus: Pioneer Venus in the late 1970s, Venera 15 and 16 in the early 1980s, and Magellan, whose imaging radar reached a resolution of about $100\unit{m}$.

## Worked example: echoes from Venus

Venus orbits at $0.72\unit{AU}$, so at inferior conjunction it is about $(1 - 0.72) \times 1.496\times10^{8}\unit{km} = 4.19\times10^{7}\unit{km}$ from Earth, treating both orbits as circles. The round-trip delay is

$$
\tau = \frac{2d}{c} = \frac{2 \times 4.19\times10^{10}\unit{m}}{2.998\times10^{8}\unit{m/s}} = 279\unit{s} \approx 4.7\ \text{min}.
$$

The transmitter must stop before the echo returns, which with a single antenna limits a run to a few minutes of transmission followed by the same of listening.

Venus has diameter $12\,102\unit{km}$, so $R = 6051\unit{km}$, and $P = 243$ days $= 2.10\times10^{7}\unit{s}$. Its equatorial surface speed is $v = 2\pi R/P = 1.81\unit{m/s}$, slower than a walking pace. For an illustrative radar wavelength of $\lambda = 12.6\unit{cm}$ and $\delta = 0$,

$$
B = \frac{4 \times 1.81\unit{m/s}}{0.126\unit{m}} = 57.5\unit{Hz}.
$$

The whole echo of a planet the size of the Earth fits into less than $60\unit{Hz}$ of a carrier of a few gigahertz, which shows how stable the transmitter's frequency must be. At superior conjunction, $1.72\unit{AU}$ away, the echo is weaker by $(1.72/0.28)^4 \approx 1400$, which is why Venus is studied near inferior conjunction.

## Checks

If the target does not rotate, $\omega = 0$ and $B = 0$: the echo stays a single line, broadened only in delay. If the spin axis points at the radar, $\delta = \pm 90^\circ$ and again $B = 0$, because no part of the surface moves along the line of sight; this is why a narrow echo does not by itself prove slow rotation. The $d^{-4}$ law can be checked against the radar equation's dimensions: $\mathrm{W} \times \mathrm{m^2} \times \mathrm{m^2}/\mathrm{m^4} = \mathrm{W}$, as required with $G$ dimensionless.

## Common misconceptions

Radar images are not photographs. Bright means strong backscatter, usually from surfaces that are rough at the scale of the wavelength or facing the radar, and dark means smooth or tilted away, as the Magellan maps of Venus show. Position in a delay-Doppler image is not latitude and longitude until the geometry has been solved. And radar-bright does not automatically mean ice: on Mercury, deposits in permanently shadowed polar craters were first found by radar and later confirmed as water ice by the MESSENGER spacecraft, but other rough surfaces can also be bright.

## Connections

The signal processing here builds on the general page on *radar*, and the rotation measurement uses the same Doppler broadening that reveals [stellar rotation](../../astrophysics/observational-foundations/astronomical-spectroscopy.md) in spectra. Related methods are treated in *radio science and gravity mapping*, which uses the spacecraft's own radio link, and *stellar occultations by solar system bodies*, another way to measure the sizes and shapes of distant objects. The rotation results feed into the pages on Mercury's spin-orbit resonance and the geology of Venus.
