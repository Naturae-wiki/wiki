---
id: relativity/special-relativity/relativistic-doppler-effect
title: Relativistic Doppler effect
summary: The frequency shift of light due to relative motion, including the transverse effect and aberration.
prerequisites: [relativity/special-relativity/four-vectors]
tags: [relativity, special-relativity, doppler-effect, aberration, redshift, time-dilation]
aliases: [effetto Doppler relativistico, aberrazione della luce]
references:
  - title: Ives–Stilwell experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ives%E2%80%93Stilwell_experiment
    license: CC-BY-SA-4.0
    note: Checked the 1938 experiment (hydrogen canal rays near 0.005 c, 486.1 nm line, second-order shift of about 0.005 nm) and the 2014 storage-ring test with lithium ions at 0.338 c.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A siren rises in pitch as it comes near and falls as it goes away. Light does the same: it is bluer from an approaching source and redder from a receding one. But the formula for sound cannot be taken over. For sound it matters whether the source or the listener moves through the air, and light has no air. In relativity only the relative velocity can count. Moreover, the source is a moving clock, and moving clocks run slow. So a shift remains even when the source moves straight across the line of sight, where sound from a siren shows none.

## The idea in words

A source of light is a clock that emits a crest at every tick. Two things decide how often the crests arrive. Between one crest and the next the source has moved, so the second crest has a shorter or longer way to go. That is the ordinary [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md). In addition, the time between two crests is longer in the observer's frame than on the clock of the source, by the factor $\gamma$. The relativistic Doppler effect is the product of the two.

## Statement

A source has velocity $v = \beta c$ in the inertial frame of the observer, and emits light of frequency $f_s$, in hertz, as measured in its own rest frame. Let $\theta$ be the angle, *in the observer's frame*, between the velocity of the source and the direction in which the received light travels. The observer measures

$$
f_o = \frac{f_s}{\gamma\,(1 - \beta\cos\theta)},\qquad \gamma = \frac{1}{\sqrt{1-\beta^2}} .
$$

The velocity and the angle are those at the moment of *emission*. The light travels in vacuum and gravity is neglected. Three cases stand out:

| Motion | $\theta$ | $f_o/f_s$ |
|---|---|---|
| source approaching head-on | $0^\circ$ | $\sqrt{(1+\beta)/(1-\beta)}$ |
| light received at right angles to the motion | $90^\circ$ | $1/\gamma$ |
| source receding directly | $180^\circ$ | $\sqrt{(1-\beta)/(1+\beta)}$ |

The first follows from $1/[\gamma(1-\beta)] = \sqrt{(1-\beta)(1+\beta)}/(1-\beta)$, the third in the same way.

## Derivation by counting crests

Let the source emit two successive crests, separated by the time $T_s = 1/f_s$ on its own clock. In the observer's frame the emissions are $\gamma T_s$ apart. Meanwhile the source has moved by $v\gamma T_s$, of which the part along the direction of the light is $v\gamma T_s\cos\theta$. If the observer is far away compared with this step, the second crest has a path shorter by that amount, and it arrives after the first by

$$
T_o = \gamma T_s - \frac{v\gamma T_s\cos\theta}{c} = \gamma T_s\,(1 - \beta\cos\theta).
$$

Since $f_o = 1/T_o$, this is the formula above. The bracket is the classical effect of a moving source, and $\gamma$ is time dilation.

## Derivation with the wave four-vector

The [four-vector](four-vectors.md) $K = (\omega/c, \vec k)$, with $\omega = 2\pi f$ and $|\vec k| = \omega/c$ for light in vacuum, gives the frequency and the direction together. Choose the $x$ axis along $\vec v$ and let the light travel in the $xy$ plane. In the observer's frame

$$
K = \frac{\omega_o}{c}\,(1, \cos\theta, \sin\theta, 0).
$$

A boost to the rest frame of the source, which moves at $+v$, gives the components there:

$$
\omega_s = \gamma\omega_o\,(1 - \beta\cos\theta),\qquad
\omega_s\cos\theta_s = \gamma\omega_o\,(\cos\theta - \beta),\qquad
\omega_s\sin\theta_s = \omega_o\sin\theta .
$$

The first equation is the Doppler formula once more. Dividing the second by the first gives the change of direction,

$$
\cos\theta_s = \frac{\cos\theta - \beta}{1 - \beta\cos\theta},\qquad
\cos\theta = \frac{\cos\theta_s + \beta}{1 + \beta\cos\theta_s},
$$

where $\theta_s$ is the angle in the rest frame of the source. This is **aberration**. Inserting the second relation in the Doppler formula expresses the same shift with the source's angle:

$$
f_o = \gamma\,(1 + \beta\cos\theta_s)\,f_s .
$$

## The transverse effect

At $\theta = 90^\circ$ the classical shift vanishes, and $f_o = f_s/\gamma$ is time dilation, seen directly. This *transverse Doppler effect* is always a redshift for light that travels at right angles *in the observer's frame*.

If the light instead leaves at right angles in the frame of the source, $\theta_s = 90^\circ$, then $f_o = \gamma f_s$: a blueshift. The two statements do not conflict, because aberration makes them refer to different light rays. The words "at right angles" need a frame.

For an approaching source the shift changes from blue to red *before* $90^\circ$. Setting $f_o = f_s$ gives $\cos\theta = (1 - 1/\gamma)/\beta$, which for $\beta = 0.6$ is $\theta = 70.5^\circ$.

![Left: observed frequency over emitted frequency for a source at 0.6 c, against the angle between its velocity and the light. The solid curve includes time dilation and lies below the dashed one by the factor γ = 1.25, so at 90 degrees the light is redshifted to 0.8. Right: sixteen rays evenly spaced in the rest frame of the source crowd forward when it moves at 0.6 c. Solid rays left in the forward half in the rest frame, dashed rays in the backward half](../../../figures/relativity/special-relativity/doppler-angle-and-aberration.svg)

## Beaming

The rays that leave a source sideways, $\theta_s = 90^\circ$, have $\cos\theta = \beta$ in the observer's frame, hence $\sin\theta = 1/\gamma$. If the source emits equally in all directions in its own frame, half of its photons are found within this forward cone. For $\beta = 0.6$ its half-angle is $53^\circ$; for $\gamma \gg 1$ it is about $1/\gamma$ radians. The forward photons are also the blueshifted ones, so a fast source is bright ahead and faint behind. This *relativistic beaming* shapes the light of electrons in storage rings and of jets from black holes that point towards us.

## Worked examples

**A hydrogen line at a tenth of the speed of light.** The red line of hydrogen has wavelength $\lambda_s = 656.28\unit{nm}$. As $\lambda = c/f$, wavelengths change by the inverse factor. For $\beta = 0.1$, $\gamma = 1.00504$:

- approaching: $656.28\unit{nm}\times\sqrt{0.9/1.1} = 593.63\unit{nm}$;
- receding: $656.28\unit{nm}\times\sqrt{1.1/0.9} = 725.54\unit{nm}$;
- received at $90^\circ$: $656.28\unit{nm}\times1.00504 = 659.59\unit{nm}$.

The mean of the first two is $659.59\unit{nm}$, the same as the third. This is no accident: with $\theta = 0$ and $180^\circ$, $\lambda = \gamma\lambda_s(1 \mp \beta)$, and the mean is $\gamma\lambda_s$ exactly. Without time dilation the mean would be $\lambda_s$.

This gives a way to measure time dilation without having to observe at exactly $90^\circ$, where a small error in the angle would bring in a much larger first-order shift. Ives and Stilwell used it in 1938 with beams of hydrogen at about half a per cent of the speed of light. The mean of the forward and backward lines, near $486.1\unit{nm}$, was displaced by only about $0.005\unit{nm}$, as time dilation requires. The same idea, with lithium ions at $0.338\,c$ in a storage ring, was used in a test published in 2014: any departure from the predicted time dilation, measured by a parameter which is zero if relativity is exact, is at most about $2\times10^{-8}$.

**Reading a redshift.** Astronomers define $z = (\lambda_o - \lambda_s)/\lambda_s$. If a source recedes directly in flat spacetime, $1 + z = \sqrt{(1+\beta)/(1-\beta)}$, which solved for $\beta$ gives

$$
\beta = \frac{(1+z)^2 - 1}{(1+z)^2 + 1}.
$$

For $z = 1$ this is $3/5$, not $1$. For distant galaxies the formula does not apply, because their redshift comes from the expansion of space.

**Speed control by radar.** A radar of frequency $24.15\unit{GHz}$ points at a car approaching at $30\unit{m/s}$. The car receives the frequency raised by $\sqrt{(1+\beta)/(1-\beta)}$, and as a moving source it returns it raised by the same factor. The echo comes back with $f(1+\beta)/(1-\beta) \approx f(1 + 2\beta)$, a difference of $2\times30/c\times24.15\unit{GHz} = 4.83\unit{kHz}$.

**Starlight and the moving Earth.** The Earth moves at $29.8\unit{km/s}$ around the Sun, so $\beta = 9.94\times10^{-5}$. For a star at right angles to this motion, aberration tilts the light by about $\beta$ radians, or $20.5$ seconds of arc, whatever the distance of the star. A telescope must be pointed slightly forward, as an umbrella is tilted by someone running in the rain.

## Checks and limiting cases

- **Dimensions.** $\beta$, $\gamma$ and the cosines are pure numbers.
- **Slow source.** To first order in $\beta$, $f_o \approx f_s\,(1 + \beta\cos\theta)$, the classical result with wave speed $c$. The transverse shift is only of second order, $-\beta^2/2$.
- **Only relative motion counts.** The classical factors for light are $1/(1-\beta)$ for a moving source and $1 + \beta$ for a moving observer. The relativistic one, $\sqrt{(1+\beta)/(1-\beta)}$, is their geometric mean: dividing the first by $\gamma$ or multiplying the second by $\gamma$ gives the same.
- **There and back.** An approach factor times the recession factor for the same $\beta$ is $1$.
- **Radio signals between ships.** At $0.6\,c$ the factor is $\sqrt{1.6/0.4} = 2$, as found with a *Minkowski diagram*.

## Common mistakes

- **Mixing up the angles.** $\theta$ here is measured from the source's velocity to the direction in which the light travels. Some books measure it from the line of sight towards the source, and the sign of the cosine changes. Test with a head-on approach, which must give a blueshift.
- **Taking the angle at reception.** What matters is where the source was when the light left. When a passing source is *seen* at closest approach, it has already moved on.
- **Calling time dilation "the" Doppler shift.** An approaching clock runs slow and yet looks fast.
- **Using $\gamma$ twice.** It enters once, from the source's clock. The observer's clock is at rest in the frame used.

## Connections

The effect joins the classical [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md) and *time dilation* in one formula, by treating frequency and wave vector as one [four-vector](four-vectors.md). Multiplied by the reduced Planck constant $\hbar = h/2\pi$, $K$ becomes the four-momentum of a photon, so the same transformation gives photon energies in *relativistic collisions*. The gravitational and cosmological redshifts look similar but have other causes; they are treated under *gravitational redshift* and *cosmological redshift*. Beaming returns in *astrophysical synchrotron emission*.
