---
id: optics/wave-optics/fabry-perot-interferometer
title: Fabry-Perot interferometer
summary: Multiple-beam interference between two parallel reflecting surfaces, giving sharp resonances.
prerequisites: [optics/wave-optics/thin-film-interference]
tags: [optics, interferometry, multiple-beam-interference, resonance, finesse, spectroscopy]
aliases: [interferometro di Fabry-Perot, etalon di Fabry-Perot]
references:
  - title: Fabry–Pérot interferometer
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fabry%E2%80%93P%C3%A9rot_interferometer
    license: CC-BY-SA-4.0
    note: Checked the date 1899 and names, finesse as free spectral range over full width at half maximum with an approximation for R above 0.5, and the uses in lasers, telecom, solar H-alpha and LIGO.
  - title: Free spectral range
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Free_spectral_range
    license: CC-BY-SA-4.0
    note: Checked that the free spectral range is the inverse of the round-trip time, that it involves the group index in a dispersive medium, and its relation to the finesse.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Take a mirror that lets through only one tenth of the light and reflects the rest, and shine on it light of a single wavelength. Behind it put a second, identical mirror. One would expect a hundredth of the light to get through both. Yet if the distance between them is adjusted to the right value, *all* of the light gets through. Move one mirror by about thirty nanometres, a small fraction of a wavelength, and the pair becomes almost opaque again. This is the Fabry-Perot interferometer, built by Charles Fabry and Alfred Perot in 1899: two parallel, partly reflecting surfaces, with light bouncing many times between them.

The mechanism is that of a [thin film](thin-film-interference.md), with one difference. A soap film reflects so little that only two waves matter. Between good mirrors, light makes tens or hundreds of round trips, and at each one a little leaks out. All these waves add up. If each is exactly in step with the one before, the sum is large. If each lags by even a small extra phase, the lag accumulates over the many trips, the waves point in all directions of the complex plane, and they cancel. The picture to keep in mind is a swing: pushes at exactly the right rhythm build up a large motion, and the less the swing is damped, the more exact the rhythm must be.

## Setup and result

Two identical plane mirrors face each other at a distance $d$, with a medium of refractive index $n$ between them. Each reflects a fraction $R$ of the power and transmits a fraction $T$. If nothing is absorbed, $R + T = 1$. Light of vacuum wavelength $\lambda_0$ travels between the mirrors at an angle $\theta$ to the normal. The phase gained in one round trip is

$$
\delta = \frac{2\pi}{\lambda_0}\,2nd\cos\theta ,
$$

with the path difference $2nd\cos\theta$ derived for the thin film. (Reflection at real mirrors adds a constant phase, which shifts all the resonances together and is left out here.) The transmitted fraction of the power is

$$
\frac{I_t}{I_0} = \frac{1}{1 + F\sin^2(\delta/2)}, \qquad F = \frac{4R}{(1-R)^2} .
$$

This is called the **Airy function**, and the pure number $F$ is the **coefficient of finesse**. Transmission is complete whenever $\delta = 2\pi m$, that is

$$
2nd\cos\theta = m\lambda_0, \qquad m = 1, 2, 3, \dots
$$

At normal incidence this says that a whole number of half wavelengths fits between the mirrors, the condition for a [standing wave](../../mechanics/mechanical-waves/standing-waves.md). The integer $m$ is the **order** of the resonance.

## Derivation: adding all the beams

![Left: light entering between two mirrors is reflected back and forth; at each arrival at the second mirror a part is transmitted, giving parallel rays 1, 2, 3 and so on, each weaker than the one before. Right: transmitted fraction of the power against the path difference of one round trip in wavelengths. With a reflectance of 0.04 (dotted) the curve is a gentle ripple, with 0.5 (dashed) it has broad peaks, with 0.9 (solid) narrow lines on a dark background.](../../../figures/optics/wave-optics/fabry-perot-beams-and-transmission.svg)

Let $E_0$ be the incident amplitude. Write $t$ and $t'$ for the factors by which the amplitude is multiplied on passing the first and the second mirror, and $r$ for reflection inside the cavity. In terms of power, $|r|^2 = R$ and $|tt'| = T$. Choosing the phase as above, $r^2 = R$ and $tt' = T$.

Ray 1 in the figure crosses both mirrors and has amplitude $E_0T$, apart from a phase common to all the rays. Ray 2 has been reflected twice more and has made one more round trip, so its amplitude is $E_0T\,Re^{i\delta}$. Every further ray acquires the same factor $Re^{i\delta}$. The total is a geometric series:

$$
E_t = E_0T\left[1 + Re^{i\delta} + \left(Re^{i\delta}\right)^2 + \dots\right] = \frac{E_0T}{1 - Re^{i\delta}} ,
$$

which converges because $R < 1$. The intensity is proportional to the squared modulus. For the denominator,

$$
|1 - Re^{i\delta}|^2 = 1 + R^2 - 2R\cos\delta .
$$

Substituting $\cos\delta = 1 - 2\sin^2(\delta/2)$ gives $1 + R^2 - 2R + 4R\sin^2(\delta/2) = (1-R)^2 + 4R\sin^2(\delta/2)$. Therefore

$$
\frac{I_t}{I_0} = \frac{T^2}{(1-R)^2}\;\frac{1}{1 + F\sin^2(\delta/2)} .
$$

Without absorption $T = 1 - R$, the first factor is 1, and the Airy function follows. The light that is not transmitted is reflected, a fraction $F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$.

**Why does the first mirror stop reflecting?** At resonance, light leaking back out of the cavity through the first mirror has the same amplitude as the light directly reflected there, and the opposite phase. The two cancel, and the energy can only go forward. Inside the cavity the intensity is much larger than outside: since a fraction $1-R$ of the forward wave must supply the whole transmitted intensity $I_0$, the forward wave has intensity $I_0/(1-R)$.

## Width of the peaks: finesse

Two numbers describe the pattern: the distance between peaks and their width.

**Free spectral range.** At normal incidence, neighbouring resonances have frequencies $\nu_m = mc/(2nd)$. Their separation, for constant $n$, is

$$
\Delta\nu_\text{FSR} = \frac{c}{2nd} ,
$$

in hertz: the inverse of the round-trip time $2nd/c$. In terms of wavelength, $|\Delta\lambda| = (\lambda_0^2/c)\Delta\nu = \lambda_0^2/(2nd)$. If two spectral lines are farther apart than this, a peak of one can be mistaken for a peak of the next order of the other.

**Full width at half maximum.** The transmission falls to one half when $F\sin^2(\delta/2) = 1$. Near a peak write $\delta = 2\pi m + \epsilon$. For large $F$ the angle is small, $\sin(\epsilon/2) \approx \epsilon/2$, and $\epsilon = 2/\sqrt F$ on each side. The full width is $4/\sqrt F$ in phase, while the peaks are $2\pi$ apart. Their ratio is the **finesse**,

$$
\mathcal F = \frac{2\pi}{4/\sqrt F} = \frac{\pi\sqrt F}{2} = \frac{\pi\sqrt R}{1 - R} .
$$

The width in frequency is then $\delta\nu = \Delta\nu_\text{FSR}/\mathcal F$. The finesse depends only on the mirrors, while the free spectral range depends only on their optical distance.

**Resolving power.** Two lines are just distinguishable when they are about one width apart. With $\nu = m\,\Delta\nu_\text{FSR}$,

$$
\frac{\lambda_0}{\delta\lambda} = \frac{\nu}{\delta\nu} = m\mathcal F .
$$

Each beam lags $m$ wavelengths behind the one before, and $\mathcal F$ acts as the effective number of interfering beams.

**Storage time.** The same width can be read in time. In one round trip, the energy inside is multiplied by $R^2$, a loss of $1 - R^2 \approx 2(1-R)$ for $R$ close to 1. The energy then decays with time constant

$$
\tau = \frac{2nd/c}{2(1-R)} = \frac{nd}{c(1-R)} ,
$$

and $2\pi\,\delta\nu\,\tau = 1/\sqrt R \approx 1$. A narrow resonance and a long storage time are the same fact.

## Worked examples

**An air-spaced etalon.** Mirrors with $R = 0.95$ stand $d = 5.00\unit{mm}$ apart in air ($n \approx 1$), and the light has $\lambda_0 = 500\unit{nm}$.

- Order: $m = 2d/\lambda_0 = 20\,000$.
- Free spectral range: $c/(2d) = 30.0\unit{GHz}$, or $\lambda_0^2/(2d) = 0.025\unit{nm}$.
- Finesse: $\pi\sqrt{0.95}/0.05 = 61.2$, with $F = 1520$.
- Line width: $\delta\nu = 30.0/61.2 = 0.49\unit{GHz}$, or $0.41\unit{pm}$ in wavelength.
- Resolving power: $20\,000\times61.2 = 1.2\times10^6$.
- Transmission halfway between peaks: $1/(1+F) = 0.07\,\%$.
- Storage time: $\tau = 0.33\unit{ns}$.

The instrument separates two lines that differ by one part in a million, but only within a window $0.025\unit{nm}$ wide. A spectrum usually passes first through a coarser instrument that selects such a window.

**The rings.** With an extended source, light crosses at many angles, and a lens collects each direction $\theta$ on a circle of radius $f\tan\theta$. In the same etalon, let the centre be bright. The $p$-th ring outwards satisfies $2d\cos\theta_p = (m-p)\lambda_0$. With $\cos\theta \approx 1 - \theta^2/2$ this becomes $d\,\theta_p^2 = p\lambda_0$, so $\theta_p = \sqrt{p\lambda_0/d}$. The first ring is at $0.010\unit{rad} = 0.57^\circ$. With $f = 200\unit{mm}$ the radii are $2.0$, $2.8$ and $3.5\unit{mm}$. The radii grow only as $\sqrt p$, so the rings crowd together outwards.

**The effect of losses.** Suppose mirrors with $R = 0.95$ absorb $1\,\%$, so that $T = 0.04$. The peak transmission becomes $(0.04/0.05)^2 = 64\,\%$. The width is unchanged, because it depends on $R$. In a good cavity, a small absorption costs a lot of light, since the light meets the mirrors many times.

## Checks and limiting cases

- **Weak mirrors.** For $R \to 0$, $F \approx 4R$ and the reflected fraction is $4R\sin^2(\delta/2)$, the two-wave formula of the soap film. A bare glass plate, $R \approx 0.04$, has $F = 0.17$, and its transmission varies only between $85$ and $100\,\%$.
- **Perfect mirrors.** For $R \to 1$ the peaks become infinitely narrow, and the light takes infinitely long to build up inside.
- **Dimensions.** $\delta$, $F$, $R$ and $\mathcal F$ are pure numbers. $c/(2nd)$ is a speed divided by a length, a frequency.
- **Energy.** Transmitted and reflected fractions add up to 1 for every $\delta$ when $R + T = 1$.

## Common mistakes and limits

- **Confusing $F$ with $\mathcal F$.** For $R = 0.95$ they are $1520$ and $61$. One is proportional to the square of the other.
- **Multiplying the transmittances.** The value $T^2$ is what a *single* pass gives. It would be right only for the first ray.
- **Thinking that a longer cavity has higher finesse.** It has narrower lines, but also closer ones. The ratio stays the same.
- **Treating the peak as instantaneous.** The Airy function describes the steady state, reached after a few times $\tau$. The light must also stay in phase with itself over many round trips, so its own line width must be below $\delta\nu$.
- **Assuming perfect mirrors in practice.** Irregular surfaces, slight tilts and the finite width of the beam blur the resonance, and often limit the finesse more than $R$ does.
- **Dispersion.** If $n$ varies with wavelength, the free spectral range contains the group index instead of $n$.

## Connections

The page extends [thin-film interference](thin-film-interference.md) from two beams to infinitely many. An *optical resonator*, the cavity of a laser, is a Fabry-Perot with an amplifying medium inside, and its longitudinal modes are the resonances found here, $c/(2nd)$ apart. A thin etalon placed in the cavity can select a single one. In the *Michelson interferometers* of LIGO, cavities a few kilometres long in the arms store the light and increase the effect of a passing gravitational wave. *Diffraction gratings* use the same principle, many beams with equal phase steps, in a different geometry.
