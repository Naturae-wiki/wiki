---
id: medical-physics/medical-physics/ultrasound-imaging
title: Ultrasound imaging
summary: Imaging with high-frequency sound waves reflected by tissue interfaces, including Doppler measurements.
prerequisites: []
tags: [medical-physics, ultrasound, acoustics, doppler, imaging]
aliases: [ecografia, imaging a ultrasuoni, ecografia Doppler]
references:
  - title: "Medical ultrasound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Medical_ultrasound"
    license: "CC-BY-SA-4.0"
    note: "Imaging frequencies of about 1 to 18 MHz, assumed speed of sound 1540 m/s, air causing total reflection (coupling gel), mechanical and thermal indices."
  - title: "Acoustic impedance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acoustic_impedance"
    license: "CC-BY-SA-4.0"
    note: "Characteristic impedance as density times speed of sound, units Pa s/m (rayl), air at 20 C about 413 Pa s/m."
  - title: "Doppler ultrasonography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Doppler_ultrasonography"
    license: "CC-BY-SA-4.0"
    note: "Colour Doppler shows flow towards or away from the probe; pulsed Doppler gives depth but can alias; continuous-wave Doppler does not."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

An ultrasound scanner works like a sonar. A probe pressed on the skin sends a short pulse of sound, at a few megahertz, far above hearing, into the body, then listens. Wherever the pulse meets a boundary between tissues that carry sound differently, a little of it bounces back. The time each echo takes to return gives the depth of the boundary, and its strength gives how different the tissues are. Sweeping the beam across a plane and drawing each echo as a bright dot at its depth builds a cross-sectional image, many times a second. Sound reflected by moving blood comes back at a slightly shifted frequency, and that **Doppler shift** measures the speed of the flow. Ultrasound uses no ionizing radiation, is cheap and portable, and shows motion in real time; its limits are that it cannot see through air or easily through bone, and that its resolution worsens with depth.

## Echo ranging and reflection

Sound in soft tissue travels at roughly the same speed as in water, and scanners assume a single value, $c=1540\unit{m/s}$. A pulse that returns after a time $t$ has gone down and back, so the reflecting boundary is at depth

$$
d=\frac{c\,t}{2}.
$$

How much returns is set by the **acoustic impedance** of each medium, $Z=\rho c$, its density times its speed of sound, in $\mathrm{Pa\,s/m}$ (rayl); for a plane wave it is the ratio of acoustic pressure to particle velocity, as shown on the page on the [acoustic wave equation](../../acoustics/acoustics/acoustic-wave-equation.md). At normal incidence on a flat boundary from medium 1 into medium 2, pressure and particle velocity must both be continuous. Writing the incident, reflected and transmitted pressure amplitudes as $p_i$, $p_r$, $p_t$, the velocities are $p_i/Z_1$, $-p_r/Z_1$ and $p_t/Z_2$ (the reflected wave travels backwards), so

$$
p_i+p_r=p_t,\qquad \frac{p_i-p_r}{Z_1}=\frac{p_t}{Z_2}.
$$

Eliminating $p_t$ gives the pressure reflection coefficient $r=p_r/p_i=(Z_2-Z_1)/(Z_2+Z_1)$, and since intensity goes as $p^2/Z$, the fraction of the intensity reflected is

$$
R=\left(\frac{Z_2-Z_1}{Z_2+Z_1}\right)^2,
$$

the same result as for [waves on joined strings](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md). The rest, $1-R$, is transmitted and can produce echoes from deeper boundaries.

## Attenuation, frequency and resolution

The pulse also weakens as it travels, mainly because tissue absorbs sound and turns it into heat. A useful rule of thumb for soft tissue is an attenuation of about $0.5\unit{dB}$ per centimetre per megahertz, so the loss grows with both depth and frequency, and scanners amplify late echoes more than early ones to compensate. Resolution goes the other way. Along the beam, two boundaries can be told apart only if their echoes do not overlap, so the axial resolution is about half the spatial length of the pulse, a few wavelengths $\lambda=c/f$ long. The choice of frequency is therefore a trade: low frequencies (2 to 5 MHz) reach deep organs with coarse detail, high ones (10 MHz and above) give fine detail near the surface. Imaging frequencies run from about 1 to 18 MHz.

## Doppler measurement of flow

A reflector moving with speed $v$ at an angle $\theta$ to the beam first receives the sound as a moving observer, at frequency $f_0(1+v\cos\theta/c)$ when it approaches, and then re-emits it as a moving source, which shifts it again by the same factor to first order in $v/c$. By the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md) applied twice, the echo returns at $f_0(1+2v\cos\theta/c)$, and the **Doppler shift** is

$$
f_\text{D}=\frac{2f_0\,v\cos\theta}{c}.
$$

Red blood cells scatter weakly but in great numbers, and their echoes carry this shift. Continuous-wave Doppler uses one crystal to transmit and another to receive all the time, and measures any speed but cannot tell at what depth. Pulsed Doppler listens only in a chosen time window after each pulse, which selects a depth, but samples the shift once per pulse, so shifts above half the pulse repetition frequency appear at the wrong value, an artefact called aliasing. Colour Doppler maps the mean shift over the image, coded for flow towards or away from the probe.

![(a) Fraction of the incident intensity reflected at a boundary between soft tissue and muscle, fat, bone or air, on a logarithmic axis, from typical impedances. (b) Doppler shift for blood at 0.5 m/s with a 4 MHz beam, against the angle between beam and flow](../../../figures/medical-physics/medical-physics/ultrasound-reflection-and-doppler.svg)

## Worked examples

**Depth.** An echo returns $65\unit{\mu s}$ after the pulse: $d=1540\times65\times10^{-6}/2\approx0.050\unit{m}=5.0\unit{cm}$.

**Reflection.** Take typical impedances of $1.63\times10^6\unit{Pa\,s/m}$ for soft tissue ($1060\unit{kg/m^3}\times1540\unit{m/s}$), $1.38\times10^6$ for fat, $7.8\times10^6$ for bone and $413$ for air. At a tissue-fat boundary $R=(0.25/3.01)^2\approx0.0069$: less than one per cent is reflected, enough to see the boundary while letting most of the sound continue. At tissue-bone, $R=(6.17/9.43)^2\approx0.43$, and little sound is left to image beyond. At tissue-air, $R\approx0.999$: a thin air gap between probe and skin would block almost everything, which is why a water-based coupling gel is used (panel a).

**Frequency.** At $5\unit{MHz}$ the wavelength is $1540/(5\times10^6)\approx0.31\unit{mm}$. Imaging a boundary $8\unit{cm}$ deep means a round trip of $16\unit{cm}$, so the attenuation is about $0.5\times5\times16=40\unit{dB}$, a factor of $10^4$ in intensity. At $10\unit{MHz}$ the wavelength halves, but the loss doubles to $80\unit{dB}$, which is why high frequencies are kept for shallow structures.

**Doppler.** With $f_0=4\unit{MHz}$, blood at $v=0.5\unit{m/s}$ and $\theta=60^\circ$, $f_\text{D}=2\times4\times10^6\times0.5\times0.5/1540\approx1.3\unit{kHz}$, an audible tone, which is why Doppler units can play the flow as sound (panel b). With a pulse repetition frequency of $5\unit{kHz}$, the largest unaliased shift is $2.5\unit{kHz}$, corresponding to $v_\text{max}=c\times2500/(2f_0\cos\theta)\approx0.96\unit{m/s}$ at this angle.

## Checks

- **Dimensions.** $ct$ is a length; $Z$ in $\mathrm{kg\,m^{-3}\times m\,s^{-1}}=\mathrm{kg\,m^{-2}\,s^{-1}}=\mathrm{Pa\,s/m}$; in $f_\text{D}$, $v/c$ is a pure number, so $f_\text{D}$ has the units of $f_0$.
- **Limits of $R$.** Equal impedances give $R=0$ (no echo, however different the densities are separately); $Z_2\to0$ or $Z_2\to\infty$ gives $R\to1$.
- **Angle.** At $\theta=90^\circ$ the shift vanishes, so flow across the beam is invisible; and because the speed is computed with an assumed angle, an error matters more at large angles: if the true angle is $65^\circ$ but $60^\circ$ is assumed, $0.5\unit{m/s}$ is reported as $0.5\cos65^\circ/\cos60^\circ\approx0.42\unit{m/s}$.
- **Pulse rate.** Each line must wait for echoes from the deepest point: for $15\unit{cm}$, $2\times0.15/1540\approx195\unit{\mu s}$, at most about $5100$ lines per second, or 40 images per second at 128 lines each.

## Common mistakes

- **Thinking echoes come from dense tissue.** They come from changes in impedance; a uniform organ, however dense, is dark inside.
- **Assuming the depth scale is exact.** It assumes $1540\unit{m/s}$ everywhere; fat (slower) and other tissues shift and distort the image slightly.
- **Forgetting the factor 2.** It appears twice: the round trip in $d=ct/2$, and the double shift in $f_\text{D}=2f_0v\cos\theta/c$.
- **Ignoring the angle.** A Doppler measurement gives only the component of velocity along the beam.
- **Calling ultrasound risk-free at any power.** It is non-ionizing, but it heats tissue and can cause cavitation at high pressures; scanners display a thermal index and a mechanical index to keep exposure low.

## Connections

Ultrasound imaging applies the [acoustic wave equation](../../acoustics/acoustics/acoustic-wave-equation.md), the [reflection and transmission of waves](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md) at impedance steps, and the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md). Within medical physics it complements imaging with X-rays, which needs a [radiation dose](radiation-dosimetry.md), and with magnetic resonance: ultrasound is the fastest and cheapest of the three, and the only one that routinely measures flow at the bedside.
