---
id: solar-physics/solar-interior/helioseismology
title: Helioseismology
summary: How the Sun traps sound waves and rings in thousands of modes, how the tiny motions of its surface are measured, and what they say about the interior.
prerequisites: [solar-physics/solar-interior/standard-solar-model]
tags: [solar-physics, solar-interior, oscillations, acoustic-waves]
aliases: [eliosismologia, oscillazioni solari]
references:
  - title: Solar structure and evolution
    author: Jørgen Christensen-Dalsgaard
    url: https://doi.org/10.1007/s41116-020-00028-3
    license: CC-BY-4.0
    note: Read in its arXiv version. Checked the history, excitation by convection, the frequency spacing formula, networks and instruments, disputed gravity modes, and the depth of the convection zone.
  - title: "Astronomy 2e, The Solar Interior: Observations"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59888/index.cnxml
    license: CC-BY-4.0
    note: Checked the five-minute period, the surface velocities of a few hundred metres per second, and the travel time of a little over an hour from centre to surface.
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the range of temperature in the photosphere, 4500 K to 6800 K.
  - title: GONG p-Mode Parameters Through Two Solar Cycles
    author: R. Kiefer, R. Komm, F. Hill, A.-M. Broomhall, M. Roth
    url: https://doi.org/10.1007/s11207-018-1370-x
    license: CC-BY-4.0
    note: Checked the frequency of largest amplitude, line widths, the largest mode velocity of 37 cm/s, the effect of daily gaps, and changes over the solar cycle.
  - title: Global-Mode Analysis of Full-Disk Data from the Michelson Doppler Imager and the Helioseismic and Magnetic Imager
    author: Timothy P. Larson, Jesper Schou
    url: https://doi.org/10.1007/s11207-017-1201-5
    license: CC-BY-4.0
    note: Checked the image size, the 45-second cadence and the spectral line of HMI, and the number of about 2000 multiplets fitted in one time series.
  - title: Two Kepler red-giant eclipsing binaries as lower red-giant branch benchmarks for asteroseismic scaling relations
    author: A. Hedlund, P. Gaulme, J. Jackiewicz, T. Appourchaux, E. Guenther
    url: https://arxiv.org/abs/2609.17737
    license: CC-BY-4.0
    note: Checked the solar reference value of the large frequency separation, 135.1 microhertz.
  - title: Helioseismology
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Helioseismology
    license: CC-BY-SA-4.0
    note: Checked the three families of modes, the split into global and local methods, and the role in the neutrino problem.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light from the centre of the Sun is absorbed and re-emitted so often that it forgets where it came from. Sound does not. The Sun is full of sound waves, made by the churning of its outer layers, and they cross the whole star in about two hours. When they reach the surface they push it up and down, each single wave pattern by some tens of metres at most. **Helioseismology** measures this trembling and works backwards to the gas the waves have passed through, as a geophysicist does with earthquakes. The [standard solar model](standard-solar-model.md) says what the interior *should* be like. Helioseismology is the main way to look.

## A cavity made of gas

A guitar string rings at definite notes because its ends are fixed. The Sun has no walls, but sound is turned back at two places all the same.

**At the bottom, by refraction.** In an ideal gas the speed of sound is

$$
c = \sqrt{\frac{\gamma P}{\rho}} = \sqrt{\frac{\gamma k_\text BT}{\mu m_\text u}},
$$

with $\gamma\approx5/3$ the adiabatic exponent, $\mu$ the mean mass per particle in units of the atomic mass unit $m_\text u$, and $T$ the temperature. The deeper the gas, the hotter it is. The lower part of a slanting wavefront therefore runs ahead of the upper part, and the wave bends until it heads up again. A wave going straight down is not turned: it passes through the centre and comes out on the other side.

**At the top, by the thinning of the gas.** Consider a vertical displacement $\xi(z,t)$ in an atmosphere at uniform temperature, with $z$ measured upwards. Pressure and density both fall as $e^{-z/H}$, where $H = P/\rho g = c^2/\gamma g$ is the scale height. A displaced parcel keeps its entropy, so the change of pressure at a fixed place is $p' = -\rho c^2\,\partial\xi/\partial z+\rho g\xi$. Conservation of mass gives the change of density there, $\rho' = -\partial(\rho\xi)/\partial z$. Newton's law for the parcel reads

$$
\rho\,\frac{\partial^2\xi}{\partial t^2} = -\frac{\partial p'}{\partial z}-\rho'g
= \frac{\partial}{\partial z}\left(\rho c^2\frac{\partial\xi}{\partial z}\right),
$$

because the two terms in $\rho g\xi$ cancel. With $\partial\rho/\partial z = -\rho/H$ this becomes

$$
\frac{\partial^2\xi}{\partial t^2} = c^2\frac{\partial^2\xi}{\partial z^2}-\frac{c^2}{H}\frac{\partial\xi}{\partial z}.
$$

Try $\xi = e^{z/2H}\cos(kz-\omega t)$, a wave that grows upwards as the gas gets thinner. It is a solution if

$$
\omega^2 = c^2k^2+\omega_\text c^2,\qquad \omega_\text c = \frac{c}{2H} = \frac{\gamma g}{2c}.
$$

Below the **acoustic cut-off frequency** $\omega_\text c$ the wave number $k$ is imaginary: the wave cannot travel and is reflected. Physically, the wave is longer than the atmosphere is thick, and the whole layer simply rides up and down.

For the cool upper photosphere take $T = 4500\unit K$, $\mu = 1.3$ (neutral hydrogen and helium) and $g = 274\unit{m/s^2}$. Then $c = 6.9\unit{km/s}$ and $\nu_\text c = \omega_\text c/2\pi = 5.2\unit{mHz}$, a period of about 190 seconds. Slower oscillations are trapped inside the Sun. In the other limit, $g\to0$, the cut-off vanishes and ordinary sound returns.

![Paths of three sound waves of frequency 3 mHz in a cross-section of the Sun, computed from a simplified solar model. The degree is the number of wavelengths around the circumference. Waves with few wavelengths dive almost to the centre, waves with many stay in the convection zone. All are bent upwards by the rising speed of sound and reflected just below the surface.](../../../figures/solar-physics/solar-interior/helioseismology-ray-paths.svg)

## Modes, and what drives them

A wave that closes on itself after going round and in and out reinforces itself, and only certain frequencies do so. These standing waves are the **normal modes**. They come in three families, named after the force that restores equilibrium.

- **p-modes**, restored by pressure, are the trapped sound waves above. Their frequencies lie roughly between 1 and 5 mHz.
- **g-modes**, restored by buoyancy, live in the stable radiative interior, where a parcel pushed down is lighter than its surroundings and comes back up. They have much lower frequencies and die away through the convection zone, so hardly anything reaches the surface. Several detections have been announced and disputed, and none is generally accepted.
- **f-modes** are surface waves like those on deep water. They obey $\omega^2 = gk_\text h$, with $k_\text h$ the horizontal wave number.

Theory finds that nearly all p-modes are damped. They keep ringing because the turbulent convection just under the surface keeps hitting them at random, like sand falling on a bell. The damping shows in the spectrum: a mode that loses energy as $e^{-2\pi\Gamma t}$ gives a peak of width $\Gamma$ instead of a sharp line. Around 2.4 to 3.0 mHz the widths are 1 to 2 µHz, so for $\Gamma = 1.5\unit{\mu Hz}$ the energy falls by a factor $e$ in $1/2\pi\Gamma = 1.1\times10^5\unit s$, a little over a day. In that time the mode swings about 300 times.

## How the oscillations are measured

Waves lift gas towards us and away from us, and the Doppler effect shifts its spectral lines. Small patches of the surface oscillate at up to a few hundred metres per second with periods near five minutes. That is the sum of very many modes. The strongest single ones, near 3.2 mHz, reach only about $0.37\unit{m/s}$. At that speed the surface moves by about $v/2\pi\nu = 18\unit m$, less than one part in ten million of the solar radius. A spectral line at 617 nm, such as the iron line used by the space instrument HMI, shifts by $\lambda v/c_\text{light} = 8\times10^{-7}\unit{nm}$.

Such signals appear only in long records. Watching for a time $t$ separates frequencies $1/t$ apart: one day gives $12\unit{\mu Hz}$, 108 days give $0.11\unit{\mu Hz}$. The record must also be free of gaps. A single observatory loses the Sun every night, and this daily rhythm puts false peaks at $\pm11.6\unit{\mu Hz}$ from each true one. Two remedies are in use: networks such as BiSON and the six stations of GONG, spread around the globe, and spacecraft. HMI, on the *Solar Dynamics Observatory*, takes a velocity map with $4096\times4096$ pixels every 45 seconds. Each map is split into [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md), and the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of each component's time series shows the modes as peaks.

## Worked example: the Sun's temperature from a spacing

Watch the Sun as a single point of light, so that only modes with few wavelengths around it survive the averaging. Their spectrum is a comb of nearly equidistant peaks. The spacing between modes of the same shape on the surface is $\Delta\nu = 135.1\unit{\mu Hz}$. What does it tell us?

For purely radial waves the Sun is like an organ pipe of length $R$. Each further mode adds half a wavelength between centre and surface, which means half a period more in the travel time $\tau = \int_0^R\dd r/c$. So $\nu\tau$ grows by $\tfrac12$ and

$$
\Delta\nu = \left(2\int_0^R\frac{\dd r}{c}\right)^{-1}.
$$

1. The travel time from centre to surface is $\tau = 1/(2\times135.1\times10^{-6}) = 3700\unit s$, or 62 minutes.
2. The mean speed is $R/\tau = 6.96\times10^8/3700 = 188\unit{km/s}$.
3. With $\mu = 0.61$ for ionised hydrogen and helium, a gas with this speed of sound has
$$
T = \frac{\mu m_\text uc^2}{\gamma k_\text B} = \frac{0.61\times1.66\times10^{-27}\times(1.88\times10^5)^2}{1.667\times1.38\times10^{-23}} = 1.6\times10^6\unit K .
$$

A comb of frequencies, seen from 150 million kilometres away, shows that the inside of the Sun must be at millions of kelvins, against 5800 K at the surface. Being an average over travel *time*, the estimate favours the cool outer layers, where the wave is slow. The centre is ten times hotter still.

**A check by scaling.** Balance of gravity and pressure requires $c^2\sim GM/R$, so $\Delta\nu\sim c/R\sim\sqrt{GM/R^3}$: the spacing measures the square root of the mean density. For the Sun $\sqrt{GM/R^3} = 6.3\times10^{-4}\unit{s^{-1}}$, and the measured spacing is $0.22$ times this, the right order of magnitude. The same relation gives the densities of distant stars in *asteroseismology*.

## What has been learned

Each mode averages the Sun over the region it fills. Because the regions differ, thousands of modes together resolve the interior layer by layer. The base of the convection zone lies at a depth of $0.287\pm0.003\,R$. The rotation at the equator is faster than at the poles right through the [convection zone](solar-convection-zone.md), and nearly uniform [below it](differential-rotation-and-the-tachocline.md). The speed of sound agreed so well with standard models that the missing solar neutrinos could not be blamed on a wrong core temperature: the fault had to lie with the [neutrinos](solar-neutrinos.md). Later the precision turned against the models, when revised [abundances](../solar-atmosphere/solar-chemical-abundances.md) spoiled the agreement.

The oscillations also follow the magnetic cycle. When activity is high, mode frequencies rise slightly and amplitudes fall.

## Common misconceptions

- **"The Sun pulsates with a period of five minutes."** It has a great many modes at once, with periods from about 3 to 17 minutes, strongest near 3.1 mHz. In a single 63-day record, about 2000 combinations of shape and overtone were fitted.
- **"The waves come from the core."** They are excited close to the surface, travel inwards and return.
- **"We could hear it with better microphones."** Space carries no such sound, and 3 mHz is far below the lowest audible note, about 20 Hz.
- **"Modes show all depths equally well."** Sound spends most of its time in the slow outer layers, so p-modes say little about the innermost core.

## Connections

This page treats the Sun as a resonator, extending [standing waves](../../mechanics/mechanical-waves/standing-waves.md) to a sphere of gas. The next one, on *p-modes and helioseismic inversion*, labels the modes, finds how deep each one goes and turns frequencies into profiles. That is *global* helioseismology. *Local helioseismology* follows waves from point to point to map flows and hidden active regions.
