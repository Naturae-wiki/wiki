---
id: oceanography/waves-and-tides/ocean-tides
title: "Ocean tides and amphidromic systems"
summary: "The dynamic theory of tides, tidal constituents, amphidromic points, co-tidal charts and tidal prediction."
prerequisites: [mechanics/gravitation-and-central-forces/tides, oceanography/waves-and-tides/linear-wave-theory-and-dispersion]
tags: [oceanography, tides, kelvin-waves, amphidromic-points, harmonic-analysis, tidal-prediction]
aliases: [maree oceaniche, punti anfidromici, teoria dinamica delle maree]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tide"
    license: "CC-BY-SA-4.0"
    note: "Laplace's equations, constituents, M2 period, cotidal charts and sense of rotation, 16.3 m at Burntcoat Head, harmonic analysis, 18.6-year node, age of the tide."
  - title: "Amphidromic point"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Amphidromic_point"
    license: "CC-BY-SA-4.0"
    note: "Incident and reflected Kelvin waves, nodes a quarter and then every half wavelength, sense of rotation, displacement by friction."
---

Ask when high water comes at a port, and the position of the Moon in the sky is not enough. At one place the tide is highest as the Moon passes overhead, a few hundred kilometres away it comes hours later. In some spots in the open sea it hardly rises at all, while the high water travels around them like the hand of a clock. The Moon and the Sun set the rhythm, but the ocean decides the answer: its tides are waves, forced from the sky and shaped by depth, coasts and the rotation of the Earth.

## From the equilibrium tide to the dynamic theory

The page on [tides](../../mechanics/gravitation-and-central-forces/tides.md) derives the tide-generating force and the **equilibrium tide**, the shape that the water would take if it had time to settle: two bulges with a range of about $0.5\unit{m}$ for the Moon. It does not have the time. The bulge would have to follow the Moon at about $450\unit{m/s}$ at the equator, whereas a long wave in an ocean of mean depth $3700\unit{m}$ travels at $\sqrt{gH}=190\unit{m/s}$ and needs about 29 hours to go half way round the Earth, not 12.4. Besides, continents block its way.

Laplace replaced the static picture with equations of motion. Tidal waves are thousands of kilometres long, so the pressure is hydrostatic and the current is the same from top to bottom. Let $u$, $v$ be the currents towards $x$ (east) and $y$ (north), $\eta$ the elevation, $H$ the depth, $f$ the Coriolis parameter and $\eta_\text{eq}$ the equilibrium tide, which represents the forcing. For small amplitudes, and on a region small enough to be treated as flat,

$$
\frac{\partial u}{\partial t}-fv=-g\frac{\partial(\eta-\eta_\text{eq})}{\partial x},\qquad
\frac{\partial v}{\partial t}+fu=-g\frac{\partial(\eta-\eta_\text{eq})}{\partial y},
$$

$$
\frac{\partial\eta}{\partial t}+\frac{\partial(Hu)}{\partial x}+\frac{\partial(Hv)}{\partial y}=0 .
$$

The first two are Newton's second law per unit mass; the third is conservation of volume. No water crosses the coasts. Global models add friction, the yielding of the solid Earth and the gravity of the tide itself. The equations are linear, and this has a decisive consequence: **the ocean answers each forcing frequency with the same frequency**, with an amplitude and a delay that depend on the place.

## Tidal constituents

The forcing is not a single oscillation. The Earth turns relative to the mean Sun by $15^\circ$ per hour; the Moon advances along its orbit by $s=0.5490^\circ$ per hour and the Sun apparently by $h=0.0411^\circ$ per hour. The Moon's distance varies with the rate $s-p$, where $p=0.0046^\circ$ per hour is the slow turning of its perigee. Sums and differences of these rates give the **constituents**.

| Name | Origin | Speed (° per hour) | Period (h) |
|---|---|---|---|
| $M_2$ | Moon, twice daily | $2(15+h-s)=28.984$ | $12.42$ |
| $S_2$ | Sun, twice daily | $30.000$ | $12.00$ |
| $N_2$ | Moon's changing distance | $M_2-(s-p)=28.440$ | $12.66$ |
| $K_1$ | Moon and Sun off the equator | $15+h=15.041$ | $23.93$ |
| $O_1$ | Moon off the equator | $15+h-2s=13.943$ | $25.82$ |

In most places $M_2$ is the largest. Where $K_1$ and $O_1$ prevail, as in parts of the Gulf of Mexico and the South China Sea, there is one high water a day. In between, the tide is **mixed**, with two unequal high waters.

$M_2$ and $S_2$ drift in and out of step with the period $360^\circ/(30.000-28.984)^\circ\unit{h}=354\unit{h}=14.8$ days. That is the **spring-neap cycle**. If at a port their amplitudes are $1.5$ and $0.5\unit{m}$, the range is $2(1.5+0.5)=4\unit{m}$ at springs and $2(1.5-0.5)=2\unit{m}$ at neaps. Springs do not come exactly at new and full moon, because the ocean responds with a delay: about two days in the North Sea.

In shallow water the equations are no longer linear, and frequencies such as $M_4$, twice that of $M_2$, appear. They make the rise and the fall of the tide unequal.

## Kelvin waves and amphidromic points

Away from strong direct forcing the tide propagates as a free wave guided by the coast. Take a straight channel along $x$, of uniform depth, with $v=0$ everywhere, and drop $\eta_\text{eq}$. The remaining equations are

$$
\frac{\partial u}{\partial t}=-g\frac{\partial\eta}{\partial x},\qquad fu=-g\frac{\partial\eta}{\partial y},\qquad \frac{\partial\eta}{\partial t}=-H\frac{\partial u}{\partial x}.
$$

The first and third give waves with $c=\sqrt{gH}$, and for one moving towards positive $x$, $u=g\eta/c$. The second then requires $\partial\eta/\partial y=-(f/c)\eta$:

$$
\eta=a\,e^{-y/R}\cos(kx-\omega t),\qquad R=\frac cf .
$$

This is a **Kelvin wave**. It is highest at the coast on its right (in the northern hemisphere, $f>0$) and decays away from it over the Rossby radius $R$.

At the end of a gulf the wave is reflected and comes back along the opposite side. With equal amplitudes, and $y=0$ on the axis,

$$
\eta=a\left[e^{-y/R}\cos(kx-\omega t)+e^{y/R}\cos(kx+\omega t)\right].
$$

Expanding the cosines,

$$
\eta=2a\left[\cosh\frac yR\cos kx\cos\omega t-\sinh\frac yR\sin kx\sin\omega t\right].
$$

The tide vanishes at all times where both coefficients are zero: $\cos kx=0$ and $y=0$. These are the **amphidromic points**, spaced by half a wavelength along the axis. Close to one of them, at $kx=\pi/2+\delta$ with small $\delta$ and $y$,

$$
\eta\approx-2a\left[\delta\cos\omega t+\frac yR\sin\omega t\right].
$$

Along any ray the elevation is largest when the direction of $(-\cos\omega t,-\sin\omega t)$ points along it, in the scaled coordinates $(\delta,y/R)$. That direction turns anticlockwise once per period. In the southern hemisphere, where $f<0$, it turns clockwise. Without rotation $R\to\infty$, and the points stretch into nodal lines across the channel.

![Left: co-tidal chart of two equal Kelvin waves in a channel 50 m deep and 300 km wide at 55° north. Red lines join places with high water at the same time, in twelfths of a tidal period; dashed lines join places of equal amplitude, 0.25 to 1.25 times the largest amplitude on the axis. Right: successive high and low waters, joined by lines, for $M_2$ of 1.5 m and $S_2$ of 0.5 m](../../../figures/oceanography/waves-and-tides/amphidrome-and-spring-neap-cycle.svg)

**Worked example.** In a shelf sea with $H=50\unit{m}$ at $55^\circ$, $c=22\unit{m/s}$ and $R=c/f=185\unit{km}$. For $M_2$ the amphidromes are $cT/2=22.1\times44700/2\unit{m}=495\unit{km}$ apart. In an ocean $4000\unit{m}$ deep $c=198\unit{m/s}$ and the spacing becomes $4400\unit{km}$. This is why a shelf sea a few hundred kilometres long can hold one or more amphidromes, and a whole ocean basin only a few.

A map of these lines is a **co-tidal chart**: *co-tidal lines* join places with simultaneous high water and meet at the amphidromes; *co-range lines* join equal ranges and encircle them. Each constituent has its own chart. Real reflected waves are weaker, because friction has taken energy from them. The amphidrome then shifts away from the axis, to the left of the incoming wave in the northern hemisphere, and may even end up inland. Around some islands, such as New Zealand, the tide rotates although no amphidrome lies in the water.

## Resonant bays

In a bay of length $L$ and depth $H$, open to a sea that oscillates with frequency $\omega$ at its mouth, the reflected wave produces a standing oscillation $\eta\propto\cos kx$, with $x$ measured from the head. The amplitude at the head is $1/\cos(kL)$ times that at the mouth, and it grows without limit, in this frictionless model, when $L$ is a quarter wavelength. For $H=70\unit{m}$ and $M_2$ this length is $\sqrt{gH}\,T/4=293\unit{km}$. A bay with $80\%$ of the resonant length amplifies the tide $1/\cos72^\circ=3.2$ times. Shape and near-resonance together explain why the Bay of Fundy, in Canada, reaches a range of $16.3\unit{m}$, measured in 1998 at Burntcoat Head.

## Prediction

Since the frequencies are known from astronomy, prediction needs no solution of the equations. Following William Thomson (Lord Kelvin), in the 1860s, one writes the level at a port as

$$
\eta(t)=Z_0+\sum_iA_i\cos(\omega_it-\varphi_i)
$$

and finds the mean level $Z_0$, the amplitudes $A_i$ and the phases $\varphi_i$ by least squares from a tide-gauge record. Two constituents can be separated reliably if the record covers at least one beat between them: $14.8$ days for $M_2$ and $S_2$. A year or more is normally used, and small corrections follow the 18.6-year cycle of the Moon's orbital plane. Tide tables are computed in this way, often with dozens of constituents.

The prediction contains only the astronomical part. Wind and pressure add the [storm surge](storm-surges.md).

## Common mistakes

- **Imagining two bulges sweeping round the globe.** They describe the forcing, not the ocean.
- **Expecting no currents at an amphidrome.** The level is still there, but the tidal currents are not zero.
- **Treating range and amplitude as synonyms.** The range, from low to high water, is twice the amplitude for a single constituent.

Friction makes the real tide lose energy, with effects on the length of the day and the orbit of the Moon: see [tidal dissipation](tidal-dissipation.md). Tides also launch [internal waves](internal-waves-in-the-ocean.md) in the stratified interior.
