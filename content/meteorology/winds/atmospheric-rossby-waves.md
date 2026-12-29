---
id: meteorology/winds/atmospheric-rossby-waves
title: "Rossby waves in the atmosphere"
summary: "Planetary waves in the westerlies, the beta effect, the Rossby wave dispersion relation and troughs and ridges."
prerequisites: [meteorology/winds/vorticity-and-divergence-in-weather]
tags: [rossby-waves, vorticity, beta-effect, dispersion-relation, westerlies]
aliases: ["onde di Rossby", "onde planetarie", "saccature e promontori"]
references:
  - title: "Rossby wave"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Rossby_wave
    license: CC-BY-SA-4.0
    note: "Checked: Rossby 1939, linear vorticity equation, dispersion relation, phase and group speed, Rossby parameter, 4-6 meanders, tropical forcing, resonance hypothesis."
  - title: "Jet stream"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Jet_stream
    license: CC-BY-SA-4.0
    note: "Checked: long waves as meanders of the jet, shortwave troughs of 1000-4000 km moving through them, and the caution about links with Arctic warming."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look down on the North Pole on a chart of the winds at $5\unit{km}$ height or more, and the westerlies do not run in neat circles. They swing north and south in a handful of huge meanders, each thousands of kilometres long. These are **Rossby waves**, also called planetary waves. Where the flow bulges towards the pole there is a **ridge**, usually with warm air below; where it dips towards the equator there is a **trough**, usually with cold air. The waves guide the storms, and when they stall the weather stalls with them. Carl-Gustaf Rossby identified them in 1939. Their restoring force is not gravity or elasticity but a fact of geometry: the vertical component of the Earth's rotation changes with latitude.

## The beta effect

From the page on [vorticity in weather](vorticity-and-divergence-in-weather.md) we need two quantities. The *relative vorticity* $\zeta = \partial v/\partial x - \partial u/\partial y$ measures the spin of the air relative to the ground, positive for counterclockwise rotation. Here $u$ and $v$ are the eastward and northward winds, and $x$ and $y$ point east and north. The *planetary vorticity* is the Coriolis parameter $f = 2\Omega\sin\varphi$, where $\varphi$ is latitude and $\Omega = 7.292\times10^{-5}\unit{s^{-1}}$.

In horizontal flow without friction or divergence each parcel keeps its **absolute vorticity**:

$$
\frac{\dd}{\dd t}(\zeta + f) = 0 .
$$

The northward increase of $f$ is the **Rossby parameter**

$$
\beta = \frac{\dd f}{\dd y} = \frac{2\Omega\cos\varphi}{a},
$$

with $a = 6371\unit{km}$ the Earth's radius. At $45^\circ$, $\beta = 1.62\times10^{-11}\unit{m^{-1}\,s^{-1}}$. It is largest at the equator and zero at the poles. A parcel that moves $1000\unit{km}$ polewards gains $1.6\times10^{-5}\unit{s^{-1}}$ of planetary vorticity, about a sixth of $f$ at $45^\circ$, and must lose as much relative vorticity.

## Why the wave moves westwards

Take a line of parcels along a circle of latitude in the northern hemisphere and push it into a wavy shape. Parcels displaced northwards have a larger $f$, so they acquire $\zeta < 0$ and rotate clockwise. Parcels displaced southwards acquire $\zeta > 0$ and rotate counterclockwise.

Now look at the point between a northern crest and the southern dip to its east. The clockwise eddy to the west and the counterclockwise eddy to the east both blow southwards there. The line at that point moves south, so the dip grows on its western side and the crest is eaten away on its eastern side. On the other flank of the crest both eddies blow northwards. The result is that the whole pattern shifts **west** relative to the air, while each parcel only oscillates north and south.

In the southern hemisphere $f$ is negative, but it still increases northwards ($\beta > 0$). Parcels displaced northwards again acquire $\zeta < 0$, so the argument holds unchanged and the drift is again westwards.

![Left: a line of parcels displaced in the northern hemisphere, seen from above. Displacement to the north gives clockwise spin and to the south counterclockwise spin; the winds between the eddies (straight arrows) shift the pattern to the west, to the dashed position. Right: phase speed and group velocity against wavelength for a mean westerly wind of 15 m/s at 45 degrees latitude and waves with no north-south variation. The dot marks the stationary wave](../../../figures/meteorology/winds/rossby-wave-mechanism-and-speeds.svg)

## The dispersion relation

Let a uniform westerly wind $U$ carry a small disturbance $u'$, $v'$. For non-divergent flow we can write $u' = -\partial\psi/\partial y$ and $v' = \partial\psi/\partial x$, with $\psi$ the stream function, so that $\zeta = \nabla^2\psi$. The rate of change following a parcel is $\partial/\partial t + U\,\partial/\partial x$ when products of small quantities are dropped, and $f$ changes by $\beta v'$. Conservation of absolute vorticity becomes

$$
\left(\frac{\partial}{\partial t} + U\frac{\partial}{\partial x}\right)\nabla^2\psi + \beta\frac{\partial\psi}{\partial x} = 0 .
$$

Try $\psi = \psi_0\cos(kx + ly - \omega t)$, where $k = 2\pi/\lambda$ is the zonal wavenumber for zonal wavelength $\lambda$, $l$ the meridional wavenumber and $\omega$ the angular frequency. Then $\nabla^2\psi = -(k^2 + l^2)\psi$, and the equation requires $(\omega - Uk)(k^2 + l^2) + \beta k = 0$, or

$$
\omega = Uk - \frac{\beta k}{k^2 + l^2} .
$$

The crests move eastwards at the **phase speed**

$$
c = \frac\omega k = U - \frac{\beta}{k^2 + l^2} .
$$

Relative to the air ($c - U$) the motion is always westward, and it is faster for longer waves. Relative to the ground, short waves are carried east by the wind, while very long ones can move west, or *retrogress*. A wave is **stationary** when $k^2 + l^2 = \beta/U$, which needs a westerly mean wind ($U > 0$).

Energy travels with the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md),

$$
c_g = \frac{\partial\omega}{\partial k} = U + \frac{\beta(k^2 - l^2)}{(k^2 + l^2)^2} .
$$

For $l = 0$ this is $U + \beta/k^2$: energy moves *east* faster than the wind while the crests lag behind it. A stationary wave with $l = 0$ has $c_g = 2U$. A new trough over the western Atlantic can thus be followed, some days later, by a ridge and a trough farther east. This is called *downstream development*.

## Numbers

Take $U = 15\unit{m/s}$ at $45^\circ$ and $l = 0$.

| Wavelength (km) | $\beta/k^2$ (m/s) | $c$ (m/s) | $c_g$ (m/s) |
|---|---|---|---|
| 3000 | 3.7 | 11.3 | 18.7 |
| 5000 | 10.3 | 4.7 | 25.3 |
| 6050 | 15.0 | 0 | 30.0 |
| 8000 | 26.2 | -11.2 | 41.2 |

The circle of latitude at $45^\circ$ is $28\,300\unit{km}$ long, so a stationary wave of $6050\unit{km}$ would fit 4.7 times. For $U = 10$ and $20\unit{m/s}$ the numbers are 5.7 and 4.1. The observed count of large meanders, usually four to six, is of this order. The crests of a $3000\unit{km}$ wave need about three days to travel one wavelength, which is close to the usual interval between passing lows.

**Checks.** $\beta/k^2$ has units $\mathrm{m^{-1}\,s^{-1}\times m^2 = m/s}$. If $\beta = 0$, then $c = U$: the pattern is merely carried along and there is no wave.

## Long waves, short waves and weather

Some long waves are nearly fixed because their sources are fixed: great mountain ranges, such as the Rockies and the Himalaya with Tibet, and the contrast of heating between land and sea. This standing pattern helps to explain why eastern North America has colder winters than western Europe at the same latitude. Strong convection over warm tropical seas, as in El Niño years, also sends out waves that travel polewards and eastwards and affect distant regions.

Shorter troughs, $1000$ to $4000\unit{km}$ long, run eastwards through the long waves. Ahead of a trough, on its eastern side, the upper flow normally diverges, air rises and surface lows deepen. Behind it air sinks and skies clear. In the mid-latitudes these waves draw their energy from the temperature contrast, through [baroclinic instability](../weather-systems/baroclinic-instability.md).

When a wave grows very large it can break, as sea waves do, and leave a cut-off low or a [blocking high](../weather-systems/anticyclones-and-blocking.md). It has been proposed that certain summer extremes arise when waves of zonal numbers 6 to 8 are trapped and amplified by a near-resonance. Whether this is common, and whether Arctic warming makes the jet wavier, is not settled.

## Observation, limits and common mistakes

Forecasters see the waves on maps of the height of the $500\unit{hPa}$ surface. Plotting that height against longitude and time shows crests as lines of one slope and wave groups as lines of another, a direct view of $c$ and $c_g$.

The model here is *barotropic*: one layer, uniform wind, no divergence. It overestimates the westward speed of the longest waves. For two waves around the $45^\circ$ circle it gives $\beta/k^2 = 82\unit{m/s}$, which is not observed. Real planetary waves also have a finite width ($l \ne 0$) and involve vertical stretching of air columns, and both slow them down.

- **"Rossby waves always move west."** They do relative to the air. Most of those on the weather map move east, because the wind is faster.
- **"The jet stream wave carries the air with it."** Air flows through the pattern, normally faster than the pattern moves.
- **"The Coriolis force causes them."** Rotation with constant $f$ gives no such wave; the variation of $f$ does.
- **Confusing them with [lee waves](mountain-and-valley-winds.md)**, whose restoring force is buoyancy and whose length is some tens of kilometres at most.

## Connections

The meanders are those of the [jet streams](../general-circulation/jet-streams.md). Waves that travel upwards disturb the winter polar vortex, as described under [stratospheric circulation](../general-circulation/stratospheric-circulation.md). The ocean has its own, much slower [Rossby waves](../../oceanography/circulation/equatorial-currents-and-waves.md), which take months to years to cross a basin.
