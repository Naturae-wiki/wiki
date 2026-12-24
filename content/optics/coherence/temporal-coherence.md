---
id: optics/coherence/temporal-coherence
title: Temporal coherence
summary: Correlation of a light field with itself at different times, characterized by coherence time and spectral bandwidth.
prerequisites: [optics/wave-optics/michelson-interferometer]
tags: [optics, coherence, coherence-time, coherence-length, spectral-bandwidth, interferometry]
aliases: [coerenza temporale, coerenza longitudinale, tempo di coerenza]
references:
  - title: Coherence (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Coherence_(physics)
    license: CC-BY-SA-4.0
    note: Checked temporal coherence as correlation of a wave with its delayed copy, its measure with a Michelson interferometer, the inverse relation to bandwidth, and 300 m for a stabilized He-Ne laser.
  - title: Coherence time
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Coherence_time
    license: CC-BY-SA-4.0
    note: Checked the definition of coherence time, its relation to coherence length and spectral width, and the example of a hydrogen maser with a linewidth of 1 Hz and a coherence time of about one second.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose you know the field of a light wave at one point now. Can you predict its phase at the same point a little later? If the wave is a perfect sinusoid, yes, for ever: count the periods and you have the answer. Real light is never like that. It is emitted by many atoms, each radiating for a limited time and starting at a random moment, or it contains many frequencies which slowly get out of step. For a short time the phase runs on regularly; after a longer time, the wave has forgotten it. The time over which the prediction works is the **coherence time** $\tau_c$, and the property is **temporal coherence**.

There is a direct way to test it: compare the wave with a delayed copy of itself. This is exactly what a [Michelson interferometer](../wave-optics/michelson-interferometer.md) does. If the delay is short, wave and copy are still related and there are fringes. If it is much longer than $\tau_c$, they are strangers and the fringes are gone. In the page on the interferometer, the fading was estimated as a path difference of about $\lambda^2/\Delta\lambda$. Here the estimate becomes an exact statement: the visibility of the fringes, as a function of the delay, is the Fourier transform of the spectrum.

## The degree of temporal coherence

Let $E(t)$ be the complex amplitude of the field at a point, varying as $e^{-2\pi i\nu t}$ for light of a single frequency $\nu$. The average $\langle\dots\rangle$ is taken over a time much longer than all the fluctuations. The light is assumed **stationary**: its average properties do not change in time, although the field does. With constant factors left out, the intensity is $\langle|E|^2\rangle$. The **degree of temporal coherence** for the delay $\tau$, in seconds, is

$$
\gamma(\tau) = \frac{\langle E^*(t)\,E(t+\tau)\rangle}{\langle|E(t)|^2\rangle} .
$$

It is a complex pure number, with $\gamma(0) = 1$ and, by the Cauchy-Schwarz inequality, $|\gamma(\tau)| \le 1$. Because the light is stationary, $\gamma$ depends on the delay but not on $t$.

**What the interferometer measures.** With ideal, equal beams, each arrives at the detector with half of the incident amplitude, and one is late by $\tau = \Delta/c = 2\ell/c$, where $\Delta$ is the path difference and $\ell$ the difference between the arms. The intensity is

$$
I = \tfrac14\langle|E(t) + E(t-\tau)|^2\rangle = \tfrac14\left[2I_0 + 2\,\mathrm{Re}\,\langle E^*(t-\tau)E(t)\rangle\right] = \frac{I_0}{2}\left[1 + \mathrm{Re}\,\gamma(\tau)\right] .
$$

The last step uses stationarity to shift the time by $\tau$. For light with frequencies near $\nu_0$, $\gamma(\tau)$ is the rapid factor $e^{-2\pi i\nu_0\tau}$ times a slowly varying function. Its real part therefore oscillates between $\pm|\gamma(\tau)|$ from one fringe to the next, and the visibility is

$$
V(\tau) = \frac{I_\text{max} - I_\text{min}}{I_\text{max} + I_\text{min}} = |\gamma(\tau)| .
$$

## Coherence and spectrum

Write the field as a sum of components with different frequencies, $E(t) = \sum_n a_n e^{-2\pi i\nu_nt}$. Then

$$
\langle E^*(t)E(t+\tau)\rangle = \sum_{m,n}a_m^*a_n\,\langle e^{2\pi i(\nu_m-\nu_n)t}\rangle\,e^{-2\pi i\nu_n\tau} .
$$

If $m \neq n$, the factor $e^{2\pi i(\nu_m-\nu_n)t}$ turns many times during the averaging time and its average is zero: different frequencies do not interfere on average. Only the terms with $m = n$ remain, $\sum_n|a_n|^2e^{-2\pi i\nu_n\tau}$, where $|a_n|^2$ is the intensity at the frequency $\nu_n$. For a continuous spectrum with spectral density $S(\nu)$, the intensity per unit frequency,

$$
\gamma(\tau) = \int_0^\infty g(\nu)\,e^{-2\pi i\nu\tau}\,\dd\nu, \qquad g(\nu) = \frac{S(\nu)}{\int_0^\infty S\,\dd\nu} .
$$

The degree of coherence is the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the normalized spectrum. This is the **Wiener-Khinchin theorem**. It has a simple meaning: each frequency produces its own fringes, and $\gamma$ adds them, each with its weight. The broader the spectrum, the sooner the fringes get out of step.

![Top: a wave whose phase jumps at random moments (dashed marks) and a copy of it, delayed by two periods. In the shaded intervals both belong to the same uninterrupted train and keep a fixed phase relation; elsewhere the relation is random. Bottom left: three spectra with the same full width at half maximum. Bottom right: the corresponding visibility of the fringes against the delay. For all three, the visibility stays below about 0.2 once the delay exceeds the inverse of the spectral width.](../../../figures/optics/coherence/spectral-width-and-fringe-visibility.svg)

**Three spectra.** Let $\Delta\nu$ be the full width at half maximum, in $\mathrm{Hz}$, centred on $\nu_0$.

*Rectangular.* With $g = 1/\Delta\nu$ inside the band, the integral of the exponential is

$$
\gamma(\tau) = e^{-2\pi i\nu_0\tau}\,\frac{1}{\Delta\nu}\int_{-\Delta\nu/2}^{\Delta\nu/2}e^{-2\pi iu\tau}\,\dd u = e^{-2\pi i\nu_0\tau}\,\frac{\sin(\pi\Delta\nu\,\tau)}{\pi\Delta\nu\,\tau} .
$$

The visibility first vanishes at $\tau = 1/\Delta\nu$.

*Gaussian.* With $u = \nu - \nu_0$, $g \propto e^{-4\ln2\,u^2/\Delta\nu^2}$ falls to one half at $u = \pm\Delta\nu/2$. The transform of $e^{-\alpha u^2}$ is proportional to $e^{-\pi^2\tau^2/\alpha}$, so

$$
|\gamma(\tau)| = \exp\left[-\frac{(\pi\Delta\nu\,\tau)^2}{4\ln2}\right] .
$$

*Lorentzian.* This is the case of the wave at the top of the figure. Suppose that the phase jumps to a random value at random moments, on average once in a time $\tau_0$. The probability that no jump occurs during $\tau$ is $e^{-\tau/\tau_0}$. If none occurs, $E(t+\tau) = E(t)e^{-2\pi i\nu_0\tau}$. If one does, the phase factor is random and averages to zero. Hence

$$
\gamma(\tau) = e^{-2\pi i\nu_0\tau}\,e^{-|\tau|/\tau_0} .
$$

The spectrum with this transform is $g(\nu) \propto 1/[1 + (2\pi u\tau_0)^2]$, a Lorentzian that falls to one half at $u = \pm1/(2\pi\tau_0)$. Its full width is $\Delta\nu = 1/(\pi\tau_0)$.

## Coherence time and coherence length

To turn a curve into one number, define

$$
\tau_c = \int_{-\infty}^{\infty}|\gamma(\tau)|^2\,\dd\tau, \qquad \ell_c = c\,\tau_c .
$$

By [Parseval's theorem](../../analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md) this equals $\int g^2\,\dd\nu$. For the rectangular band it is $\Delta\nu\cdot(1/\Delta\nu)^2 = 1/\Delta\nu$. The other two integrals are elementary:

| Spectrum | $\tau_c$ |
|---|---|
| rectangular | $1/\Delta\nu$ |
| Gaussian | $\sqrt{2\ln2/\pi}\;/\Delta\nu = 0.664/\Delta\nu$ |
| Lorentzian | $1/(\pi\Delta\nu) = 0.318/\Delta\nu$, equal to $\tau_0$ |

In all cases $\tau_c \sim 1/\Delta\nu$. The factor depends on the shape, and on the definition, so it is wise to say which one is used. In terms of wavelength, $\nu = c/\lambda$ gives $\Delta\nu = c\,\Delta\lambda/\lambda^2$ for a narrow band, and

$$
\ell_c \sim \frac{c}{\Delta\nu} = \frac{\lambda^2}{\Delta\lambda} ,
$$

the estimate used for the interferometer. The number of fringes visible on each side of equal arms is about $\ell_c/\lambda = \lambda/\Delta\lambda$.

## Worked examples

**White light.** For a rectangular band $100\unit{nm}$ wide around $550\unit{nm}$, $\ell_c = 550^2/100\unit{nm} = 3.0\unit{\mu m}$ and $\tau_c = 1.0\times10^{-14}\unit{s}$, between five and six periods.

**A filter.** The filter transmits a Gaussian band $10\unit{nm}$ wide at $600\unit{nm}$, so $\Delta\nu = 8.3\times10^{12}\unit{Hz}$ and $\ell_c = 0.664\,c/\Delta\nu = 24\unit{\mu m}$. If the mirror is moved $10\unit{\mu m}$ from equal arms, the delay is $\tau = 20\unit{\mu m}/c = 6.7\times10^{-14}\unit{s}$ and $\pi\Delta\nu\,\tau = 1.75$. The visibility is $\exp(-1.75^2/2.77) = 0.33$: fringes are still visible, but weak.

**A sodium lamp.** One line of sodium at $589\unit{nm}$ is broadened by the thermal motion of the atoms. In a vapour at $500\unit{K}$ the Doppler effect gives a Gaussian of width $\Delta\nu = \nu_0\sqrt{8\ln2\,kT/(mc^2)} = 1.7\times10^9\unit{Hz}$, where $k$ is Boltzmann's constant and $m$ the mass of the atom. Then $\tau_c = 0.39\unit{ns}$ and $\ell_c = 12\unit{cm}$. This leaves out the hyperfine structure of the line: it has two main components about $1.8\unit{GHz}$ apart, so the real spectrum is wider and the fringes fade sooner. If the pressure in the lamp is higher, collisions broaden the line and $\ell_c$ is shorter.

**A laser.** With a Lorentzian line of width $1.0\unit{MHz}$, $\tau_c = 0.32\unit{\mu s}$ and $\ell_c = 95\unit{m}$. Stabilized helium-neon lasers can reach $300\unit{m}$ and more. Such a laser gives fringes on a laboratory bench without any care in matching the arms. A laser that emits several frequencies at once has a much shorter coherence length.

## Checks and limiting cases

- **Dimensions.** $g$ is an inverse frequency, so $\int g^2\,\dd\nu$ is a time.
- **Monochromatic light.** As $\Delta\nu \to 0$, $|\gamma| \to 1$ for every delay and $\tau_c \to \infty$.
- **Zero delay.** $\gamma(0) = 1$ for every spectrum. With equal arms, white light gives perfect contrast at the centre.
- **Two lines.** For two equal narrow lines at $\nu_1$, $\nu_2$, $|\gamma| = |\cos[\pi(\nu_1-\nu_2)\tau]|$, the slow factor found for the sodium doublet on the interferometer page.

## Common mistakes and limits

- **Confusing coherence time with duration.** A lamp shines for hours with a coherence time of a fraction of a nanosecond. How long the light lasts and how long its phase is predictable are different questions.
- **Taking the average lifetime of an atomic state as $\tau_c$.** The finite lifetime alone would give a coherence time of that order. In a lamp, Doppler shifts and collisions usually broaden the spectrum much more, and shorten $\tau_c$.
- **Thinking that a filter adds something to the light.** It removes frequencies. The remaining light is more coherent, and there is less of it.
- **Expecting to recover the whole spectrum from $V(\tau)$ alone.** The visibility gives $|\gamma|$ but not its phase. The position of the fringes is also needed, unless the spectrum is known to be symmetric.
- **Confusing it with spatial coherence.** A delay compares the wave with itself at one point. Whether two points across the beam are in step is a separate property, which depends on the angular size of the source.
- **Pulses.** The averages assume stationary light. For a train of pulses, a definition with the total energy is used, and the frequencies can have fixed phase relations that $\gamma$ does not show.

## Connections

The page completes the [Michelson interferometer](../wave-optics/michelson-interferometer.md): recording $I$ against $\ell$ and inverting the transform is Fourier spectroscopy. *Spatial coherence* is the counterpart for different points. *Intensity interferometry* and *photon correlations* go on to correlations of intensities. In *lasers*, a long coherence time is the consequence of a very narrow line.
