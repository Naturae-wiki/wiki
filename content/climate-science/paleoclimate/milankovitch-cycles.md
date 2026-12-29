---
id: climate-science/paleoclimate/milankovitch-cycles
title: "Milankovitch cycles"
summary: "Eccentricity, obliquity and precession of Earth's orbit, their periods, and how they change the seasonal distribution of sunlight."
prerequisites: [mechanics/gravitation-and-central-forces/keplers-laws, aerospace-engineering/spaceflight/orbital-perturbations]
tags: [paleoclimate, orbital-forcing, insolation, ice-ages]
aliases: [cicli di Milanković, forzante orbitale, variazioni orbitali della Terra]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Milankovitch cycles"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Milankovitch_cycles"
    license: "CC-BY-SA-4.0"
    note: "Ranges, present values and periods of the three quantities; dates of the obliquity extremes and of perihelion; 65 degrees north; history. Its 450 W/m2 is discussed in the text."
  - title: "100,000-year problem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/100,000-year_problem"
    license: "CC-BY-SA-4.0"
    note: "Eccentricity changes insolation much less than precession and obliquity; observed 100,000 and 41,000 year rhythms of the ice ages."
---

The Earth goes round the Sun once a year on an orbit that is almost, but not exactly, always the same. The other planets pull on it, and the Sun and Moon pull on the Earth's equatorial bulge, so over tens of thousands of years the ellipse becomes rounder or longer, the axis tilts a little more or less, and the season in which the Earth is closest to the Sun moves through the calendar. The yearly total of sunlight received by the whole planet hardly changes. What changes is how it is shared among seasons and latitudes, and by enough to matter: midsummer sunlight in the far north can vary by some tens of watts per square metre. These slow variations are called **Milankovitch cycles**, after Milutin Milanković, who worked out their effect on sunlight quantitatively in the 1920s.

## Three orbital quantities

**Eccentricity** $e$ measures how elongated the orbit is ([Kepler's laws](../../mechanics/gravitation-and-central-forces/keplers-laws.md)). It is $0.0167$ now and decreasing; the largest value of the last 250 million years was $0.0679$. Its main components have periods of about 405,000, 95,000 and 124,000 years, the last two loosely combining into a cycle near 100,000 years. The cause is the pull of the other planets, mainly Jupiter and Saturn, a case of [orbital perturbations](../../aerospace-engineering/spaceflight/orbital-perturbations.md). The semi-major axis $a$, and with it the length of the year, stays practically constant.

**Obliquity** $\varepsilon$ is the angle between the Earth's axis and the perpendicular to the orbital plane. It varies between about $22.1^\circ$ and $24.5^\circ$ with a period near 41,000 years, and is now $23.44^\circ$ and decreasing. The last maximum was about 8700 BCE and the next minimum will be about 11,800 CE; the interval, 20,500 years, is half a period, as it should be.

**Precession** has two parts. The axis describes a cone relative to the stars in about 25,700 years, because the Sun and Moon exert a torque on the equatorial bulge ([precession and nutation](../../mechanics/rigid-body/precession-and-nutation.md)). Meanwhile the ellipse itself turns in the opposite sense to the drift of the seasons, once in about 112,000 years. Climate depends on the angle between the two, so the rates add:

$$
\frac{1}{P} = \frac{1}{25.7} + \frac{1}{112}
\quad\Longrightarrow\quad P\approx 20.9\ \text{thousand years}.
$$

Neither rate is constant, and the effective period has varied between about 21,000 and 29,000 years, with an older estimate of 23,000 for the average over the last 300,000 years. Today perihelion falls around 3 January, near the December solstice.

## From orbit to sunlight

Let $S$ be the solar flux at distance $a$; this page uses $S=1361\unit{W/m^2}$. At distance $r$ the flux is $S(a/r)^2$. The ellipse gives $r=a(1-e^2)/(1+e\cos\nu)$, where $\nu$ is the angle from perihelion.

At latitude $\varphi$ the Sun's elevation $h$ satisfies $\sin h=\sin\varphi\sin\delta+\cos\varphi\cos\delta\cos H$, where $\delta$ is the solar declination and $H$ the hour angle, zero at noon. Sunset is at $\cos H_0=-\tan\varphi\tan\delta$. Averaging the vertical component of the flux over a day of $2\pi$ in hour angle, with sunlight between $-H_0$ and $H_0$, gives

$$
Q=\frac{S}{2\pi}\left(\frac{a}{r}\right)^2\int_{-H_0}^{H_0}\sin h\,\dd H
=\frac{S}{\pi}\left(\frac{a}{r}\right)^2\left(H_0\sin\varphi\sin\delta+\cos\varphi\cos\delta\sin H_0\right).
$$

This is the daily mean insolation at the top of the atmosphere. It neglects changes of $r$ and $\delta$ within the day. (In polar day $H_0=\pi$.)

At the June solstice $\delta=\varepsilon$. Let $\varpi$ be the position of the Sun along its apparent yearly path at the moment of perihelion, counted from the March equinox: about $283^\circ$ today, some 13 days past the December solstice at $270^\circ$. In June the Sun is at $90^\circ$, so $\cos\nu=\cos(90^\circ-\varpi)=\sin\varpi$ and

$$
\left(\frac{a}{r}\right)^2=\frac{(1+e\sin\varpi)^2}{(1-e^2)^2}\approx 1+2e\sin\varpi .
$$

The combination $e\sin\varpi$ is the **precession index**. It shows that precession acts only through eccentricity: on a circular orbit there is no nearest point, and the timing of perihelion has no meaning. Eccentricity sets the size of the precession swing.

## What each cycle does

**The annual global mean depends on $e$ alone.** By the law of areas $r^2\,\dd\nu/\dd t=2\pi a^2\sqrt{1-e^2}/T$, so $\dd t/r^2$ is proportional to $\dd\nu$, and the average over a year $T$ is

$$
\frac{1}{T}\int_0^T\left(\frac{a}{r}\right)^2\dd t=\frac{1}{\sqrt{1-e^2}},
\qquad
\bar Q=\frac{S}{4\sqrt{1-e^2}} .
$$

Going from a circle to the extreme $e=0.0679$ raises $\bar Q$ from $340.25$ to $341.04\unit{W/m^2}$, a mere $0.8\unit{W/m^2}$ before reflection, the largest change that the orbit has produced in 250 million years.

**Precession moves sunlight between seasons.** The same argument shows that the sunlight received between two fixed positions on the orbit does not depend on where perihelion is: a summer near perihelion is more intense but shorter, by exact compensation. Its effect has opposite signs in the two hemispheres' summers.

**Obliquity changes latitude as well as season.** A larger tilt strengthens summers at middle and high latitudes in both hemispheres and sends more yearly sunlight to high latitudes, less to low ones. From the formula above, going from $22.1^\circ$ to $24.5^\circ$ changes the yearly mean by about $+17\unit{W/m^2}$ at the poles, $+7\unit{W/m^2}$ at $65^\circ$ and $-3.5\unit{W/m^2}$ at the equator.

![(a) Computed change in daily mean insolation at the June solstice against latitude: tilt raised from 22.1 to 24.5 degrees on a circular orbit, and perihelion moved from the December to the June solstice at $e=0.0167$. (b) Change of the annual mean for the same increase of tilt.](../../../figures/climate-science/paleoclimate/orbital-insolation-changes.svg)

## Worked example: midsummer at 65° north

Milanković singled out $65^\circ$ N because so much land lies there, on which ice sheets can grow. Take the present orbit, $\varphi=65^\circ$ and $\delta=23.44^\circ$.

1. $\cos H_0=-\tan65^\circ\tan23.44^\circ=-0.930$, so $H_0=158.4^\circ=2.765\unit{rad}$: a day of 21.1 hours.
2. The bracket is $2.765\times0.9063\times0.3978+0.4226\times0.9175\times0.3681=1.139$.
3. On a circular orbit $Q=(1361/\pi)\times1.139=494\unit{W/m^2}$.
4. Now $e\sin\varpi=0.0167\times\sin283^\circ=-0.0163$, so $(a/r)^2=0.968$ and $Q=478\unit{W/m^2}$.

The same calculation for $65^\circ$ S at the December solstice gives $510\unit{W/m^2}$: at midsummer the south now receives about 7% more, as expected from the ratio of the fluxes at perihelion and aphelion, $(1+e)^2/(1-e)^2=1.069$.

**Why some sources quote about $450\unit{W/m^2}$.** The article cited below gives $450\unit{W/m^2}$ as the present insolation at $65^\circ$ N, without defining the averaging period. That cannot be the 24-hour mean on the solstice itself: with the present orbit it would need a solar constant near $1280\unit{W/m^2}$. The value falls quickly away from the solstice, however, so an average over more days is lower. The same formula gives $474\unit{W/m^2}$ for the 30 days centred on the solstice, $461$ for 62 days and $451$ for 80 days. A longer averaging period is thus a possible explanation, though the article does not confirm it. Insolation values should be compared only when they refer to the same day or period.

Compare the possible swings at $65^\circ$ N:

- tilt from $22.1^\circ$ to $24.5^\circ$, circular orbit: $472$ to $512\unit{W/m^2}$;
- perihelion from December to June, $e=0.0167$: $478$ to $511\unit{W/m^2}$;
- the same with $e=0.05$: $448$ to $547\unit{W/m^2}$.

These are changes of about 7 to 22%, against 0.2% at most for the global annual mean.

## Evidence, limits and common mistakes

The link with climate is the idea that cool northern summers let winter snow survive and ice sheets grow. The strongest early support came in 1976, when Hays, Imbrie and Shackleton found the orbital periods in [marine sediment cores](marine-sediment-cores.md). That orbital changes pace the ice ages is now well established. How they do so is less settled: the last million years are dominated by a rhythm near 100,000 years, where the direct change in sunlight is weakest, as discussed in [glacial-interglacial cycles](glacial-interglacial-cycles.md).

- **"Ice ages come when the Earth is farther from the Sun."** The yearly mean barely changes; what matters is the seasonal and latitudinal pattern, amplified by feedbacks.
- **Confusing 26,000 with 21,000 years.** The first is the turning of the axis relative to the stars, the second its turning relative to perihelion, which is the one that matters for climate.
- **Treating the cycles as pure sine waves.** Each is a sum of several periods, and beats occur: components of 95,000 and 124,000 years beat with a period $1/(1/95-1/124)\approx406$ thousand years, close to the long eccentricity cycle.
- **Invoking them for recent warming.** The changes take thousands of years, and the present decrease of tilt favours, by itself, slow cooling at high latitudes. Compare [radiative forcing](../climate-system-and-forcing/radiative-forcing.md).
