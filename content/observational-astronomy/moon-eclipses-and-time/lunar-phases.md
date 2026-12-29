---
id: observational-astronomy/moon-eclipses-and-time/lunar-phases
title: Lunar phases and the synodic month
summary: Why the Moon shows phases as the Sun-Earth-Moon angle changes, why the cycle of phases (synodic month) is about two days longer than the Moon's orbit relative to the stars (sidereal month), and why moonrise comes about 50 minutes later each day.
prerequisites: [observational-astronomy/spherical-astronomy/ecliptic-and-the-annual-motion-of-the-sun]
tags: [astronomy, moon, spherical-astronomy, time]
aliases: [fasi lunari, mese sinodico, lunazione]
references:
  - title: "Astronomy 2e, Phases and Motions of the Moon"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59788/index.cnxml
    license: CC-BY-4.0
    note: Checked the cause of the phases, rising and setting times by phase, the sidereal (27.3217 d) and synodic (29.5306 d) months and the average 50-minute moonrise delay.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Moon gives off no light of its own; it is a sphere half lit by the Sun at every moment. What changes through the month is how much of that lit half is turned towards us. When the Moon lies roughly in the Sun's direction we face its dark hemisphere, when it lies opposite the Sun we face the lit one, and in between we see a crescent, a half disc or a gibbous shape. The phase is therefore a direct readout of the angle between the Sun and the Moon as seen from Earth, and the time the Moon takes to come back to the same phase is set by its motion relative to the Sun, not relative to the stars. That distinction between two kinds of month, and the daily delay of moonrise that follows from it, are the subject of this page.

## The phase as an angle

Picture the Sun, Earth and Moon from far above the plane of the lunar orbit. The Sun is hundreds of times farther away than the Moon, so its rays arrive essentially parallel at both bodies, so the terminator, the boundary between day and night on the Moon, always lies in the plane perpendicular to the Sun's direction. The quantity that sets the appearance is the *elongation* $\varepsilon$, the angle Sun-Earth-Moon measured on the sky, or equivalently the *phase angle* $i$, the angle Sun-Moon-Earth measured at the Moon. Because the Sun is so far away the two are supplementary to good accuracy, $i \approx 180^\circ - \varepsilon$.

The phases are named by the elongation. New moon is at $\varepsilon \approx 0^\circ$, when the Moon is in the Sun's direction and we see its night side. First quarter is at $\varepsilon = 90^\circ$ east of the Sun, full moon at $180^\circ$, third (or last) quarter at $90^\circ$ west. Between new and full the lit part grows, the Moon is *waxing*; after full it shrinks, the Moon is *waning*. The quarters are named after the fraction of the orbit completed, not the fraction of the disc that is lit, which at a quarter is one half.

## How much of the disc is lit

The illuminated fraction follows from projecting the lit hemisphere onto the plane of the sky. Seen from Earth, the Moon's outline is a circle of radius $R$. One edge of the lit region is always half of that outline (the limb on the Sun's side). The other edge is the terminator, a great circle seen obliquely: a circle tilted by the phase angle $i$ to the line of sight projects as half of an ellipse whose semi-major axis is $R$ and whose semi-minor axis is $R\,|\cos i|$. The lit area is a half disc plus or minus that half ellipse:

$$
A_\text{lit} = \frac{\pi R^2}{2} + \frac{\pi R \,(R\cos i)}{2} ,
$$

where the sign of $\cos i$ automatically adds the half ellipse when the Moon is gibbous ($i < 90^\circ$) and subtracts it when it is a crescent ($i > 90^\circ$). Dividing by the full disc area $\pi R^2$ gives the illuminated fraction

$$
k = \frac{1 + \cos i}{2} .
$$

The check is in the limits: $i = 0^\circ$ (full) gives $k = 1$, $i = 180^\circ$ (new) gives $k = 0$, and $i = 90^\circ$ (quarter) gives $k = 1/2$. Because $\cos i$ changes slowly near $0^\circ$ and $180^\circ$ and quickly near $90^\circ$, the Moon looks nearly full for several days around full moon, while the lit fraction changes fastest around the quarters, as the right panel of the figure shows. The fraction $k$ is not the Moon's brightness, which also depends on how its rough surface scatters light at each angle.

## Sidereal and synodic months

Two periods describe the Moon's orbit. The *sidereal month* $P_\text{sid}$ is the time to complete one revolution relative to the distant stars, 27.3217 days. The *synodic month* $P_\text{syn}$ is the time from one new moon to the next, 29.5306 days on average. The synodic month is longer because Earth is moving along its orbit around the Sun in the same sense as the Moon goes round Earth. After one sidereal month the Moon is back in front of the same stars, but the Sun has moved eastward along the [ecliptic](../spherical-astronomy/ecliptic-and-the-annual-motion-of-the-sun.md) by close to $27^\circ$, so the Moon must travel that much farther to catch it up.

The relation is the same as for two runners on a circular track. Measured against the stars, the Moon gains angle at $360^\circ/P_\text{sid}$ per day and the Sun at $360^\circ/P_\text{yr}$ per day, where $P_\text{yr}$ is the sidereal year. The Moon laps the Sun once per synodic month, when its relative gain reaches $360^\circ$:

$$
\frac{1}{P_\text{syn}} = \frac{1}{P_\text{sid}} - \frac{1}{P_\text{yr}} .
$$

Each term has units of inverse time, as it must. The synodic month is the one that governs anything tied to sunlight on the Moon: the phases, the dates of eclipses, which need a new or full moon, and lunar calendars.

![Left: Earth moves along its orbit during one sidereal month, so when the Moon is again in the same direction relative to the stars it still has about 27 degrees to travel before it is again opposite the Sun at full moon; the same extra angle separates successive new moons. Right: the illuminated fraction of the lunar disc, (1 + cos i)/2, over one synodic month, nearly flat around full and new moon and steepest around the quarters.](../../../figures/observational-astronomy/moon-eclipses-and-time/synodic-month-geometry.svg)

## Worked example: the year and the delay of moonrise

The two measured months should give back the length of the year. Rearranging the relation above,

$$
\frac{1}{P_\text{yr}} = \frac{1}{27.3217\ \mathrm{d}} - \frac{1}{29.5306\ \mathrm{d}} = 0.0366009 - 0.0338632 = 0.0027377\ \mathrm{d^{-1}} ,
$$

so $P_\text{yr} = 365.26\ \mathrm{d}$, the sidereal year. In one sidereal month Earth therefore advances $360^\circ \times 27.3217/365.26 = 26.9^\circ$ around the Sun, which is the extra angle in the figure.

The same reasoning gives the daily delay of moonrise. Relative to the Sun, the Moon drifts eastward by $360^\circ/29.5306 = 12.19^\circ$ per day. A first guess divides this by the rate at which the sky turns relative to the Sun, $15^\circ$ per hour, giving $0.81$ hours or $49$ minutes. That slightly underestimates, because the Moon keeps moving while Earth turns to catch it. The exact statement is that the Moon returns to the same hour angle once per *lunar day*, the synodic analogue for an observer on the rotating Earth. Over one synodic month Earth turns $29.5306$ times relative to the Sun but only $28.5306$ times relative to the Moon, so

$$
P_\text{lunar day} = 24\ \mathrm{h} \times \frac{29.5306}{28.5306} = 24.841\ \mathrm{h} ,
$$

a delay of $0.841\ \mathrm{h} = 50.5$ minutes per day, in agreement with the average of about 50 minutes quoted in textbooks. Over a week the delay accumulates to about six hours, which is why the first-quarter Moon, a quarter of a day behind the Sun, rises around noon and sets around midnight, while the full Moon rises near sunset and sets near sunrise.

```python
P_sid, P_syn = 27.3217, 29.5306          # days
P_yr = 1 / (1 / P_sid - 1 / P_syn)
lunar_day_h = 24 * P_syn / (P_syn - 1)
print(f"sidereal year {P_yr:.2f} d, delay {60 * (lunar_day_h - 24):.1f} min/day")
```

```output
sidereal year 365.26 d, delay 50.5 min/day
```

## Limits of the average picture

The 50.5 minutes is a monthly average. The Moon's orbit is elliptical, so its speed varies and individual synodic months differ noticeably from the mean. More important for an observer, the delay of moonrise also depends on the angle at which the Moon's path, which stays within a few degrees of the ecliptic, meets the horizon. At middle and high latitudes, when that path is shallow, the Moon's eastward drift moves it mostly along the horizon and little downward, and successive moonrises come much less than 50 minutes apart; when the path is steep they come more than 50 minutes apart. In the northern hemisphere, near the September equinox, the full Moon happens to sit where the ecliptic meets the eastern horizon at a shallow angle, giving several evenings in a row of moonrise soon after sunset, the traditional harvest moon; in the southern hemisphere the same happens near the March equinox.

## Common misconceptions

The most widespread error is that the phases are caused by Earth's shadow. Earth's shadow falls on the Moon only during a lunar eclipse, which happens near full moon, the one phase when the shadow model would predict darkness rather than a full disc. A second error is to think the Moon is visible only at night: a quarter Moon is above the horizon for about half of the daylight hours. A third is to assume the phase cycle equals the orbital period; as shown above it is longer by more than two days. Finally, new moon does not mean the Moon passes in front of the Sun: its orbit is tilted to the ecliptic, so at most new moons it passes above or below the Sun and there is no eclipse.

## Where this fits

The page builds on the Sun's annual motion along the ecliptic, which supplies the extra $27^\circ$ the Moon must make up each month. Later pages use it directly. *The Moon's orbit, nodes and libration* explains the tilt that prevents an eclipse every month, *Lunar eclipses*, *Solar eclipses* and *Eclipse seasons and the saros cycle* add the condition that new or full moon must fall near a node, and *Calendars* takes up the awkward fact that a year holds about 12.37 synodic months, so no whole number of lunations fits it.
