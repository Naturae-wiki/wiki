---
id: observational-astronomy/spherical-astronomy/sidereal-time
title: Sidereal and solar time
summary: Why a day measured against the stars is about four minutes shorter than a day measured against the Sun, how local sidereal time is defined and estimated, and how it tells a telescope where every star is.
prerequisites: [observational-astronomy/spherical-astronomy/diurnal-motion, observational-astronomy/spherical-astronomy/ecliptic-and-the-annual-motion-of-the-sun]
tags: [astronomy, spherical-astronomy, timekeeping]
aliases: [tempo siderale, tempo solare, giorno siderale]
references:
  - title: "Astronomy 2e, 4.3 Keeping Time"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59786/index.cnxml
    license: CC-BY-4.0
    note: Checked the definitions of solar and sidereal day, the 4 minute difference and its cause, apparent and mean solar time, and standard time zones.
  - title: "Astronomy 2e, 4.4 The Calendar"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59787/index.cnxml
    license: CC-BY-4.0
    note: Took the length of the tropical year, 365.2422 days.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A clock can be set by the Sun or by the stars, and the two disagree by about four minutes a day. The reason is that Earth does two things at once: it spins, and it moves along its orbit. After one full turn relative to the distant stars, Earth has also moved about a degree round the Sun, so the Sun is not yet back on the meridian and the planet must turn a little further. Daily life runs on the Sun, so civil clocks keep solar time. Astronomers also keep sidereal time, star time, because it says at a glance which part of the sky is on the meridian: the local sidereal time is simply the right ascension of the stars that are culminating at that moment. This page shows where the four minutes come from, defines sidereal time precisely, and uses it to point a telescope.

## Two ways of counting a day

The **solar day** is the interval between two successive passages of the Sun across the local meridian. The **sidereal day** is the interval between two successive passages of the vernal equinox, the zero point of right ascension, which for most purposes is the same as the interval between two passages of a given star. Because the Sun drifts eastward among the stars along the [ecliptic](ecliptic-and-the-annual-motion-of-the-sun.md), completing one circuit per year, the solar day is the longer of the two.

The size of the difference follows from counting turns. Let a tropical year contain $N$ solar days. In that time the Sun has gone once round the sky in the same sense as Earth's rotation, so relative to the stars Earth has turned once more than relative to the Sun: $N + 1$ sidereal days fit into the same interval. Therefore

$$
\frac{t_\text{sol}}{t_\text{sid}} = \frac{N+1}{N}.
$$

With $N = 365.2422$ this ratio is $1.0027379$, and since the mean solar day is $24\unit{h}$ by definition, $t_\text{sid} = 24\unit{h}\times N/(N+1) = 23.9345\unit{h}$, which is $23\unit{h}\ 56\unit{min}\ 4.1\unit{s}$. The difference, $3.94$ minutes, is the time Earth takes to turn through the roughly $360^\circ/N \approx 0.986^\circ$ that it has moved along its orbit in a day.

![Top view of Earth on two successive days. On day 1 the Sun and a distant star lie in the same direction. On day 2, after one full turn relative to the star, the star is again in the same direction (dashed arrows are parallel) but the Sun is not: Earth must turn through the small angle between the two arrows, equal to its orbital advance, before the Sun returns to the meridian.](../../../figures/observational-astronomy/spherical-astronomy/sidereal-solar-day.svg)

## Apparent and mean solar time

Time told by the real Sun, as on a sundial, is **apparent solar time**. Its days are not all equal, because Earth moves faster near perihelion and because the Sun moves along the tilted ecliptic, so its eastward progress in right ascension is uneven through the year. Clocks therefore keep **mean solar time**, set by a fictitious mean Sun that moves along the celestial equator at a uniform rate of $24\unit{h}$ of right ascension per tropical year. The difference between apparent and mean time is the subject of the page on the *equation of time*. For civil use, mean time is further standardised into time zones, each keeping the mean time of a reference meridian, so that clocks change by whole hours (or occasionally half or quarter hours) rather than continuously with longitude.

## Local sidereal time and the hour angle

The **local sidereal time** (LST) is the hour angle of the vernal equinox. Since right ascension $\alpha$ is measured eastward from the equinox and hour angle $H$ westward from the meridian, any object satisfies

$$
H = \text{LST} - \alpha .
$$

An object culminates when $H = 0$, that is when $\text{LST} = \alpha$. This is what makes sidereal time useful: a sidereal clock reading $6\unit{h}\ 30\unit{min}$ means that the stars with right ascension $6\unit{h}\ 30\unit{min}$ are on the meridian, whatever the date. The same star crosses the meridian at the same sidereal time every day, while in solar time it arrives $3.94$ minutes earlier each day, about two hours earlier per month.

Sidereal time depends on longitude in the same way as solar time. Two observers a longitude $\Delta\lambda$ apart see the equinox at hour angles differing by $\Delta\lambda$, so $\text{LST} = \text{GST} + \lambda$, where GST is the sidereal time at the Greenwich meridian and $\lambda$ is the east longitude converted at $15^\circ$ per hour.

The same relation applied to the Sun gives a way to estimate LST without tables. For the mean Sun, $H_\odot = \text{LMT} - 12\unit{h}$, where LMT is local mean solar time, so

$$
\text{LST} = \text{LMT} - 12\unit{h} + \alpha_\odot ,
$$

and the mean Sun's right ascension grows from $0\unit{h}$ at the March equinox by $24\unit{h}/N = 3.94$ minutes per day. At local mean noon on the March equinox the LST is therefore close to $0\unit{h}$, and at local midnight in late September it is again close to $0\unit{h}$. For precise work the real offset between the mean and true Sun and the exact instant of the equinox matter, and observatories compute GST from standard formulae tied to Universal Time; the estimate here is good to roughly ten minutes.

## Worked example: when does a star transit?

Take an observer at local mean midnight on 21 December, which is 276 days after a March equinox on 20 March. The mean Sun's right ascension is $276 \times 3.943\unit{min} = 1088\unit{min} = 18.14\unit{h}$. At midnight $\text{LMT} = 24\unit{h}$, so

$$
\text{LST} = 24 - 12 + 18.14 = 30.14\unit{h} \equiv 6.14\unit{h}.
$$

Stars with right ascension near $6\unit{h}\ 08\unit{min}$ are on the meridian at midnight in late December. Now suppose the observer wants a star at $\alpha = 7\unit{h}\ 45\unit{min}$ (a value chosen for illustration). Its hour angle at midnight is $H = 6.14 - 7.75 = -1.61\unit{h}$, negative, so it is still east of the meridian and will transit after $1.61$ sidereal hours, which is $1.61 \times 0.99727 = 1.606$ hours of mean solar time, so it transits at about 01:36 local mean time. Adding the observer's offset from the time-zone meridian converts that to clock time. Three months later, on about 21 March, the same star transits about $90 \times 3.94\unit{min} = 5.9\unit{h}$ earlier by the clock, in the early evening.

The calculation in code:

```python
N = 365.2422
step = 24 * 60 / N                      # minutes of RA per day for the mean Sun
alpha_sun = 276 * step / 60             # hours, 276 days after the March equinox
lst = (24 - 12 + alpha_sun) % 24
H = lst - 7.75
print(f"mean Sun RA {alpha_sun:.2f} h, LST {lst:.2f} h, H {H:.2f} h")
print(f"sidereal rate {360 * 3600 / (24 * 3600 * N / (N + 1)):.3f} arcsec per second")
```

```output
mean Sun RA 18.14 h, LST 6.14 h, H -1.61 h
sidereal rate 15.041 arcsec per second
```

The last line is the tracking rate of an equatorial mount: to hold a star fixed, the polar axis must turn at $15.041$ seconds of arc per second of time, not $15$.

## Checks

The estimate can be checked against the December solstice, where the true Sun's right ascension is $18\unit{h}$ exactly, because the solstice is the point of the ecliptic at ecliptic longitude $270^\circ$. The mean-Sun estimate gives $18.14\unit{h}$, about eight minutes more. A discrepancy of this order is expected: anchoring the mean Sun to the March equinox ignores the difference between the true and mean Sun described by the equation of time, so the simple method is good to roughly ten minutes, which is enough to plan a night but not to point a telescope blind. And in the limit of a planet that does not orbit, $N \to \infty$, the ratio $(N+1)/N \to 1$ and the two days coincide. For a planet whose spin and orbit run in opposite senses the count changes sign, $N - 1$ rotations relative to the stars per orbit, and the solar day becomes the shorter one.

## Common mistakes

It is tempting to call the sidereal day "the true rotation period" without qualification. Strictly, the sidereal day is defined by the equinox, which itself drifts slowly westward because of [precession](precession-of-the-equinoxes.md); the rotation period relative to the fixed stars is longer by a small fraction of a second. A second mistake is to convert hour angles in sidereal hours into clock time without the factor $0.99727$; over a few hours this matters only at the level of tens of seconds, but over days it accumulates to minutes. A third is to confuse the time zone with local mean time: noon by the clock and the Sun's meridian passage differ by the observer's longitude offset from the zone meridian, by daylight saving time, and by the equation of time.

## Connections

Sidereal time is the bridge between the fixed equatorial coordinates of a catalogue and the rotating local sky described in [diurnal motion](diurnal-motion.md): it turns $\alpha$ into $H$, from which altitude and azimuth follow by the formulae of [transformations between celestial coordinate systems](coordinate-transformations-on-the-sky.md). The Sun's right ascension through the year comes from [the ecliptic and the Sun's annual motion](ecliptic-and-the-annual-motion-of-the-sun.md). The irregularity of apparent solar time is developed on the *equation of time* page, and the slow drift of the equinox that underlies the definition of sidereal time on the page on precession.
