---
id: stellar-astronomy/rotation-and-magnetism/stellar-rotation
title: Stellar rotation
summary: How the rotation of stars is measured from the Doppler broadening of their spectral lines and from the periodic dimming of starspots, what the projected velocity v sin i means, and how rotation depends on a star's mass and age.
prerequisites: [stellar-astronomy/spectra-and-classification/harvard-spectral-classification]
tags: [astrophysics, stellar-rotation, spectroscopy, photometry]
aliases: [rotazione stellare, velocità di rotazione delle stelle]
references:
  - title: "Using Spectra to Measure Stellar Radius, Composition, and Motion"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59896/index.cnxml
    license: CC-BY-4.0
    note: Checked rotational line broadening, Vega's 12.5 hour period and 23 per cent equatorial bulge, Altair under 7 hours, and young stars spinning faster than old ones.
  - title: "The Solar Cycle"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked the solar rotation period of about 25 days at the equator and slightly over 36 days near the poles, measured by tracking sunspots.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every star spins, because the gas cloud it formed from had some angular momentum and could not shed all of it while contracting. The Sun turns once in about a month, which at its equator is a speed of about two kilometres per second. Other stars spin much faster, some so fast that they bulge visibly at the equator. Since stars are points of light, rotation is never seen directly. It is read from the light in two ways: from how much the spectral lines are smeared by the Doppler effect, and from how often the brightness repeats as dark spots are carried across the visible disc. The two methods measure different quantities, and combining them reveals the orientation of the star in space. Rotation, in turn, matters for a star's structure, its magnetism and its evolution, and it changes with age in ways that make it a clock.

## What rotation does to a spectral line

Consider a star of radius $R$ rotating rigidly with angular velocity $\Omega$, so that its equatorial speed is $v_\text{eq} = \Omega R$. Let its rotation axis make an angle $i$ with our line of sight. Set up coordinates on the visible disc with $x$ along the projected equator. A point at position $x$ has a velocity component towards or away from us of

$$
v_r = \frac{x}{R}\,v_\text{eq}\sin i ,
$$

which does not depend on the other coordinate. Each strip of the disc at constant $x$ therefore has one Doppler shift, $\Delta\lambda = \lambda\,v_r/c$, and the line we receive is the sum of the line from each strip, shifted and weighted by the light that strip emits. The approaching limb gives the bluest shifts and the receding limb the reddest. The broadening reaches out to

$$
\Delta\lambda_\text{max} = \frac{\lambda}{c}\,v_\text{eq}\sin i
$$

on each side. Only the product $v\sin i$ appears, so spectroscopy measures the **projected rotational velocity**. A star seen pole-on, $i = 0$, shows no broadening however fast it spins.

For a uniformly bright disc the length of each strip is $2\sqrt{R^2 - x^2}$, so the broadening function is a half ellipse; limb darkening makes the edges fainter and rounds it towards a parabola. The observed line is the intrinsic line, set by temperature, pressure and the atoms involved, convolved with this rotation profile.

![A narrow absorption line at 500 nanometres broadened by rotation, computed for projected velocities of 2, 20 and 100 kilometres per second, with the same total absorption. At 2 km/s the line keeps its intrinsic shape; at 20 km/s it is wider and shallower; at 100 km/s it becomes a broad, shallow, rounded trough reaching about 0.17 nm either side of centre.](../../../figures/stellar-astronomy/rotation-and-magnetism/rotational-broadening.svg)

Rotation conserves the equivalent width of a line, the total absorption, because it only redistributes the light in wavelength. A fast rotator's lines become wide and shallow, and can merge with neighbouring lines.

## Measuring v sin i in practice

Several other processes also broaden lines: thermal motion of the atoms, turbulent motions in the photosphere, collisions, magnetic splitting and the resolution of the spectrograph. To isolate rotation, astronomers model all of them and fit the observed profile, or they use the Fourier transform of the line. The rotation profile has a characteristic pattern of zeros in Fourier space whose positions scale with $1/(v\sin i)$, which other mechanisms do not reproduce. The different shapes produced by pressure, which builds broad wings, and by rotation, which gives a rounded, steep-sided profile, are what let the effects be separated.

The method works well for fast rotators and poorly for slow ones. The thermal speed of iron atoms in a $5800\unit{K}$ photosphere, $\sqrt{2kT/m}$, is $1.3\unit{km/s}$, comparable to the Sun's equatorial speed. At such speeds rotation hides among the other broadening mechanisms, and $v\sin i$ becomes an upper limit.

## Rotation periods from starspots

Cool stars with convective envelopes and magnetic activity have dark spots, like sunspots, and as the star turns the spots move into and out of view. The total light then varies with the rotation period, usually by a small fraction of the total. A periodogram of a long, precise light curve picks out the period. Space photometry missions that monitored stars continuously for months to years have produced such periods for very large samples. The method measures $P = 2\pi/\Omega$ directly, with no $\sin i$ and no need for a radius.

Spots also reveal **differential rotation**. On the Sun, sunspot tracking shows a period of about 25 days at the equator and slightly over 36 days near the poles. Spots at different latitudes on another star give slightly different periods, and the spread of periods in a light curve measures the latitudinal shear. Hot stars without spots usually lack this method, and for them line broadening is the main tool.

## Worked example: finding the inclination

First the Sun. With $R = 6.96\times10^{8}\unit{m}$ and an equatorial period of 25 days, $2.16\times10^6\unit{s}$,

$$
v_\text{eq} = \frac{2\pi R}{P} = \frac{2\pi\times6.96\times10^{8}}{2.16\times10^{6}} = 2.02\unit{km/s},
$$

and at $500\unit{nm}$ the maximum shift is $\Delta\lambda = 500\times2.02/2.998\times10^5 = 0.0034\unit{nm}$, too small to separate from other broadening at ordinary resolution.

Now an illustrative star, known from its luminosity and effective temperature to have $R = 1.00\,R_\odot$, with a spot period of $10.0$ days and a measured $v\sin i = 4.0\unit{km/s}$. Its equatorial speed is $2\pi\times6.96\times10^8/(8.64\times10^5) = 5.06\unit{km/s}$, so

$$
\sin i = \frac{4.0}{5.06} = 0.79, \qquad i = 52^\circ .
$$

This combination is used to find the orientation of stars that host planets or have discs, and to test whether spin and orbit are aligned.

## How rotation depends on mass and age

Line-broadening surveys show a clear pattern along the main sequence. Many hot, massive stars of types O, B and A rotate far faster than the Sun, some with periods under a day; Vega turns in $12.5$ hours, flattened so that its equatorial diameter is 23 per cent larger than its polar one, and Altair in under 7 hours. Cool stars of types G, K and M on the main sequence are mostly slow rotators like the Sun, once they are no longer young. The change comes at intermediate types, where main-sequence stars begin to have outer convective envelopes. Convection combined with rotation drives a magnetic dynamo, and a magnetised wind carries angular momentum away over the star's life. Stars without such envelopes lack this brake and keep most of their birth spin.

Age is the other variable. Young stars rotate fast, with periods of days or less, and old cool stars can have periods of several months, because braking has acted for longer. Since the spin-down follows a regular law for Sun-like stars, a measured period and colour give an estimate of age. Stars that leave the main sequence slow down further as they expand, because their angular momentum is spread over a larger radius.

## Checks and misconceptions

A check: if $v\sin i$ ever exceeded $2\pi R/P$ for a correctly measured radius and period, $\sin i$ would exceed 1, which signals an error in one of them or a period belonging to something else, such as a companion. A limit: a star cannot spin faster than the speed at which gravity at the equator just supplies the centripetal force, $v^2/R = GM/R^2$; the strong flattening of Vega shows that it is not far from that limit.

A common mistake is to read $v\sin i$ as the rotation speed; for a random orientation it underestimates it, on average by a factor of $\pi/4$ for $\sin i$ averaged over directions. Another is to think that broad lines always mean fast rotation; high pressure in dwarfs and turbulence in supergiants also widen lines, which is why the profile shape matters. Finally, a spot period is a surface period at the latitude of the spots, not necessarily the rotation of the interior.

## Connections

This page builds on the spectral types of the [Harvard spectral classification](../spectra-and-classification/harvard-spectral-classification.md), since rotation changes so strongly along the sequence, and on the line-width ideas of [luminosity classes and the MK system](../spectra-and-classification/luminosity-classes-and-the-mk-system.md). The spin-down of Sun-like stars and its use as a clock are developed in *magnetic braking and gyrochronology*; spots, activity cycles and the rotation-activity relation appear in *starspots and stellar activity cycles* and *stellar chromospheres and coronae*.
