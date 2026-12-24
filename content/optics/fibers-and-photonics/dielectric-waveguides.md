---
id: optics/fibers-and-photonics/dielectric-waveguides
title: Dielectric waveguides and optical fibers
summary: Guiding of light by total internal reflection in slabs and fibers, with modes, attenuation and dispersion.
prerequisites: [optics/geometrical-optics/reflection-and-refraction]
tags: [optics, waveguides, optical-fibers, guided-modes, total-internal-reflection, attenuation]
aliases: [guide d'onda dielettriche e fibre ottiche, guide d'onda dielettriche, fibre ottiche]
references:
  - title: Optical fiber
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Optical_fiber
    license: CC-BY-SA-4.0
    note: Source of the indices 1.4475 and 1.444, core of 8-10 micrometres, 0.148 dB/km at 1550 nm, Rayleigh scattering as main loss, Kao and Hockham 1965 (20 dB/km), Corning 1970 (17 dB/km).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light spreads. Even a laser beam widens as it travels, and it does not turn corners. To carry it across a city it has to be held together all the way. A pipe with metal walls works for microwaves, but metal absorbs a little visible light at every reflection, and thousands of reflections per metre would extinguish the beam. [Total internal reflection](../geometrical-optics/reflection-and-refraction.md) loses nothing. So the guide is made of glass alone: a **core** of slightly higher refractive index, surrounded by a **cladding** of slightly lower index. Rays that strike the boundary obliquely enough can never leave.

The ray picture explains why light is guided, but not all of it. If the core is only a few wavelengths thick, the zigzagging wave overlaps with itself, and only for certain angles is the overlap constructive. The allowed patterns are the **modes** of the guide, as a string has its harmonics. The number of modes decides how much a fiber can transmit.

## Which rays are guided

Let the core have index $n_1$ and the cladding $n_2 < n_1$. A ray in the core meets the boundary at an angle $\theta$ from the normal. It is totally reflected if $\sin\theta > n_2/n_1$. In terms of the angle to the axis, $90^\circ - \theta$, the ray must be flat enough.

Now let light enter from air through a flat end, at an angle $\theta_0$ from the axis. It passes near the axis of a fiber (a *meridional* ray), or lies in the plane of the drawing for a slab. By Snell's law $\sin\theta_0 = n_1\sin(90^\circ-\theta) = n_1\cos\theta$. At the critical angle $\cos\theta = \sqrt{1-n_2^2/n_1^2}$, so the largest accepted angle is given by

$$
\sin\theta_0^\text{max} = \sqrt{n_1^2-n_2^2} \equiv \mathrm{NA} .
$$

This pure number is the **numerical aperture**. The formula with the sine holds if $\mathrm{NA} \le 1$; otherwise all angles are accepted.

## Modes of a slab

Take a flat core of thickness $d = 2a$, from $x = -a$ to $x = a$, with cladding on both sides, thick enough to be considered infinite. Light of vacuum wavelength $\lambda$, with $k_0 = 2\pi/\lambda$, travels along $z$. Let the electric field be parallel to the layers, along $y$ (the *TE* polarization):

$$
E_y = \phi(x)\,e^{i(\beta z-\omega t)} .
$$

$\beta$, in $\mathrm{m^{-1}}$, is the **propagation constant**. Here $\phi$ is a field profile, not a potential. In each uniform layer of index $n$ the wave equation $\nabla^2E_y + n^2k_0^2E_y = 0$ becomes

$$
\frac{\dd^2\phi}{\dd x^2} + (n^2k_0^2-\beta^2)\,\phi = 0 .
$$

For a guided wave $\phi$ must oscillate in the core and die away outside. This requires $n_2k_0 < \beta < n_1k_0$. Define the positive quantities

$$
\kappa^2 = n_1^2k_0^2-\beta^2, \qquad \gamma^2 = \beta^2-n_2^2k_0^2 .
$$

The guide is symmetric, so its solutions are even or odd. The even ones are $\cos\kappa x$ in the core and $Ce^{-\gamma|x|}$ outside. At $x = a$ both $E_y$ and the magnetic component $B_z$ must be continuous. By Faraday's law $B_z$ is proportional to $\dd\phi/\dd x$, so $\phi$ and its derivative are continuous:

$$
\cos\kappa a = Ce^{-\gamma a}, \qquad \kappa\sin\kappa a = \gamma Ce^{-\gamma a} .
$$

Dividing the second by the first gives the condition for even modes; the same steps with $\sin\kappa x$ give that for odd ones:

$$
\kappa a\tan\kappa a = \gamma a \quad\text{(even)}, \qquad -\kappa a\cot\kappa a = \gamma a \quad\text{(odd)} .
$$

A second relation comes from adding the definitions:

$$
(\kappa a)^2 + (\gamma a)^2 = V^2, \qquad V = k_0a\sqrt{n_1^2-n_2^2} = \frac{\pi d}\lambda\,\mathrm{NA} .
$$

The pure number $V$ is the **normalized frequency**. It contains everything about the guide.

**Counting.** In the plane $(\kappa a, \gamma a)$ the second relation is a quarter circle of radius $V$. The curves of the first start from the horizontal axis at $\kappa a = 0, \pi/2, \pi, \dots$, alternately even and odd, and each is cut once if its starting point is inside the circle. So mode $m = 0, 1, 2, \dots$ exists if

$$
V > m\,\frac\pi2 .
$$

The number of TE modes is $2V/\pi$ rounded up. The mode $m = 0$ always exists in a symmetric slab. The guide has a single TE mode if $V < \pi/2$, that is, $d < \lambda/(2\,\mathrm{NA})$.

**Back to the rays.** In the core $\cos\kappa x$ is the sum of $e^{i\kappa x}$ and $e^{-i\kappa x}$: two plane waves, going up and down. Their angle satisfies $n_1k_0\sin\theta = \beta$. The ratio $n_\text{eff} = \beta/k_0$ is the **effective index**, between $n_2$ and $n_1$. The condition $\gamma > 0$ is precisely $\theta > \theta_c$, and $e^{-\gamma|x|}$ is the evanescent wave of total reflection.

![Left, top: a guided ray and one which meets the boundary too steeply and leaks out (angles exaggerated). Left, bottom: field of the three TE modes of a slab three wavelengths thick, with indices 1.50 and 1.45. Mode m has m zeros, and higher modes extend farther into the cladding. Right: normalized index b, equal to 0 when the effective index is that of the cladding and to 1 when it is that of the core, for the modes 0 to 3. Each mode appears when V reaches a multiple of π/2.](../../../figures/optics/fibers-and-photonics/slab-waveguide-modes.svg)

## Optical fibers

A fiber is a cylinder with a core of radius $a$, typically silica glass with a small addition that raises the index. The method is the same, with [Bessel functions](../../differential-equations/special-functions/bessel-functions.md) in place of sines and exponentials, and

$$
V = \frac{2\pi a}\lambda\,\mathrm{NA} .
$$

We quote the results for $n_1 - n_2 \ll n_1$ and a sharp boundary. The second mode appears at $V = 2.405$, the first zero of $J_0$. Below this value the fiber is **single-mode**: it carries one spatial pattern, in two polarizations. For $V \gg 1$ the number of modes, polarizations included, is about $V^2/2$.

## Attenuation

The power falls exponentially with the length $L$. Engineers express the loss in decibels per kilometre, with the attenuation $\alpha$ defined by

$$
P(L) = P(0)\,10^{-\alpha L/10} \qquad (\alpha\text{ in }\mathrm{dB/km},\ L\text{ in }\mathrm{km}) .
$$

At $20\unit{dB/km}$ one part in 100 is left after a kilometre. Charles Kao and George Hockham argued in the mid-1960s that glass could do better than this if it were purified, and that fibers would then be practical. A group at Corning reached $17\unit{dB/km}$ in 1970. Today's best commercial fibers have about $0.15\unit{dB/km}$ near $1550\unit{nm}$.

What remains is mostly **Rayleigh scattering** by the disorder frozen into the glass, which decreases as $\lambda^{-4}$. It is 11 times weaker at $1550\unit{nm}$ than at $850\unit{nm}$. Beyond about $1600\unit{nm}$ the vibrations of the glass begin to absorb. The minimum lies in between, and this is why telecommunications use infrared light.

## Dispersion

A short pulse becomes longer as it travels, and pulses that overlap cannot be told apart.

**Between modes.** With many modes and a uniform core, think of rays. The straightest travels the length $L$ at speed $c/n_1$. The steepest guided ray travels $L/\sin\theta_c = Ln_1/n_2$. The difference in arrival time is

$$
\Delta t = \frac{n_1L}{c}\left(\frac{n_1}{n_2}-1\right) = \frac{n_1L}c\,\frac{n_1-n_2}{n_2} .
$$

A core whose index decreases gradually from the centre reduces it, because the longer paths then lie in faster glass. A single-mode fiber eliminates it.

**Within a mode.** The speed of a pulse depends on wavelength, because $n_1$ and $n_2$ do and because the shape of the mode does. A pulse containing a band $\Delta\lambda$ spreads by $\Delta t = |D|\,L\,\Delta\lambda$, where $D$ is the *dispersion parameter*, usually given in $\mathrm{ps/(nm\,km)}$. For standard fibers $D$ is about $17$ at $1550\unit{nm}$ and vanishes near $1310\unit{nm}$.

## Worked examples

**A slab.** $n_1 = 1.50$, $n_2 = 1.45$, $d = 3.0\unit{\mu m}$, $\lambda = 1.0\unit{\mu m}$. Then $\mathrm{NA} = 0.384$ and $V = 3.62$, so $2V/\pi = 2.30$: three TE modes. Solving the conditions numerically:

| $m$ | $\kappa a$ | $n_\text{eff}$ | $\theta$ | $1/\gamma$ | power in the core |
|---|---|---|---|---|---|
| 0 | $1.225$ | $1.494$ | $85.0^\circ$ | $0.44\unit{\mu m}$ | $97\%$ |
| 1 | $2.412$ | $1.478$ | $80.2^\circ$ | $0.56\unit{\mu m}$ | $88\%$ |
| 2 | $3.449$ | $1.455$ | $75.9^\circ$ | $1.37\unit{\mu m}$ | $57\%$ |

All the angles exceed $\theta_c = 75.2^\circ$. For a single mode the slab should be thinner than $1.3\unit{\mu m}$.

**A telecommunication fiber.** $n_1 = 1.4475$, $n_2 = 1.444$, $a = 4.5\unit{\mu m}$. The aperture is $\mathrm{NA} = 0.10$, an acceptance angle of only $5.8^\circ$. At $1550\unit{nm}$, $V = 1.84 < 2.405$: single-mode. Neglecting the change of the indices, it would become multimode below $1.18\unit{\mu m}$. After $100\unit{km}$ at $0.20\unit{dB/km}$ the loss is $20\unit{dB}$ and $1\%$ of the light arrives. With $D = 17\unit{ps/(nm\,km)}$, a pulse $0.1\unit{nm}$ wide spreads by $170\unit{ps}$.

**A multimode fiber.** $n_1 = 1.480$, $\mathrm{NA} = 0.20$ ($n_2 = 1.466$), $a = 25\unit{\mu m}$, $\lambda = 850\unit{nm}$: $V = 37$, about 680 modes. Between modes the delay is $46\unit{ns}$ per kilometre. Over one kilometre, pulses must be separated by at least about that time, which limits the rate to some 20 million per second.

## Checks and limiting cases

- **Thick guide.** For $V \to \infty$, $\gamma a \to \infty$, so $\kappa a \to (m+1)\pi/2$: the field vanishes at the walls, like a string with fixed ends.
- **Thin guide.** For $V \to 0$ the mode $m = 0$ survives, but $\gamma a \approx V^2 \to 0$ and nearly all the light is in the cladding.
- **Dimensions.** $\kappa a$, $\gamma a$ and $V$ are pure numbers; $n_1L/c$ is a time.

## Common mistakes and limits

- **Thinking that the light is confined to the core.** The evanescent tail is part of the mode. A cladding that is too thin lets the light escape, and two cores close together exchange it.
- **Taking every angle above $\theta_c$ as allowed.** Only the discrete angles of the modes are.
- **Reading decibels as percentages.** $20\unit{dB}$ is a factor 100, $3\unit{dB}$ about a factor 2.
- **Assuming that single-mode means free of dispersion.** The dispersion within the mode remains.
- **Ignoring bends.** In a sharp bend the outer tail of the mode cannot keep up, and radiates.
- **The other polarization.** If the magnetic field is parallel to the layers (*TM*), the condition at the boundary contains $n_1^2/n_2^2$, and the effective indices are slightly lower. The number of modes is the same.

## Connections

The page adds the wave to the ray picture of [total internal reflection](../geometrical-optics/reflection-and-refraction.md). The same equations describe a particle in a *finite potential well*, with modes in place of bound states. *Photonic crystals* guide light by a periodic structure instead of a higher index, *optical dispersion* explains the wavelength dependence of glass, and in *optical solitons* a non-linear effect cancels the spreading of pulses.
