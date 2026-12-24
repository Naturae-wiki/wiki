---
id: quantum-mechanics/origins/de-broglie-hypothesis
title: De Broglie hypothesis
summary: The proposal that matter has an associated wavelength inversely proportional to its momentum.
prerequisites:
  - quantum-mechanics/origins/bohr-model
tags: [quantum-mechanics, matter-waves, wave-particle-duality, history-of-physics]
aliases: [ipotesi di de Broglie, onde di materia]
references:
  - title: Matter wave
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Matter_wave
    license: CC-BY-SA-4.0
    note: Checked the 1924 thesis, the relations and their relativistic origin, the group and phase velocities, and the diffraction experiments with their dates.
  - title: Davisson–Germer experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Davisson%E2%80%93Germer_experiment
    license: CC-BY-SA-4.0
    note: Checked the 1927 publication of electron diffraction from nickel and the 1937 Nobel Prize shared with G. P. Thomson.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light travels as a wave but exchanges energy and momentum in particle-like quanta. In his doctoral thesis of 1924, Louis de Broglie proposed that the same double nature belongs to matter: an electron, a neutron or any other moving body is accompanied by a wave. The wavelength is the Planck constant divided by the momentum. For everyday objects it is far too short to notice. For electrons in atoms and crystals it is as large as the structures they move in, and there it decides what happens.

## The idea in words

The [Bohr model](bohr-model.md) explains the hydrogen spectrum by allowing only certain orbits, but gives no reason for the choice. De Broglie noticed that whole numbers appear in classical physics too, wherever waves are confined. A guitar string held at both ends vibrates only in patterns that fit a whole number of half wavelengths. If an electron has a wave, and the wave must fit around its orbit, whole numbers appear by themselves.

The picture to keep in mind is therefore a wave whose crests are closely packed when the particle has a large momentum and widely spaced when it is slow. What the wave *means* was understood only later: the square of its amplitude gives the probability of finding the particle at a place.

## Precise statement

A free particle of energy $E$ and momentum $p$ is associated with a wave of wavelength $\lambda$ and frequency $f$ given by
$$
\lambda = \frac hp,\qquad f = \frac Eh
$$
where $h = 6.626\times10^{-34}\unit{J\,s}$ is the Planck constant. With the wave number $k = 2\pi/\lambda$, the angular frequency $\omega = 2\pi f$ and $\hbar = h/2\pi$, the same relations read
$$
p = \hbar k,\qquad E = \hbar\omega
$$
In three dimensions $\vec p = \hbar\vec k$, so the wave travels along the motion of the particle. For light, $E = pc$ (with $c$ the speed of light) turns $f = E/h$ into $\lambda = h/p$, so the first relation is already contained in the second. The new content is that both hold for particles with mass.

![Left: a wave drawn around a circular orbit. With exactly 4 wavelengths it closes on itself (solid); with 4.4 wavelengths it does not match after one turn (dashed). Right: de Broglie wavelength against kinetic energy for an electron and a neutron on logarithmic axes; the shaded band from 0.1 to 0.5 nm marks typical distances between atoms, reached by electrons of about 100 eV and neutrons of about 0.03 eV](../../../figures/quantum-mechanics/origins/de-broglie-hypothesis.svg)

## Where it comes from

A hypothesis cannot be proved, but de Broglie's choice is strongly constrained by special relativity. Start from two assumptions: a particle of mass $m$ at rest has the rest energy $mc^2$, and the relation $E = \hbar\omega$ holds for matter as it does for light. In the frame where the particle is at rest, something then oscillates everywhere in step, with the phase
$$
\Phi = -\omega_0t',\qquad \omega_0 = \frac{mc^2}{\hbar}
$$
where $t'$ is the time in that frame.

Now look from the laboratory, where the particle moves along $x$ with speed $v$. The two times are related by the Lorentz transformation $t' = \gamma\,(t - vx/c^2)$, with $\gamma = 1/\sqrt{1-v^2/c^2}$. The phase at a given event is the same in both frames, so
$$
\Phi = -\frac{\gamma mc^2}{\hbar}\,t + \frac{\gamma mv}{\hbar}\,x
$$
A travelling wave has the phase $kx - \omega t$. Comparing the coefficients,
$$
\hbar\omega = \gamma mc^2 = E,\qquad \hbar k = \gamma mv = p
$$
because $\gamma mc^2$ and $\gamma mv$ are the relativistic energy and momentum. Oscillations in step for one observer are out of step from place to place for another, and this mismatch is the wave. The wavelength $\lambda = 2\pi/k = h/p$ follows without a further assumption.

**The wave keeps up with the particle.** A localized particle is described by a packet of waves, which moves at the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md) $v_\text{g} = \dd\omega/\dd k = \dd E/\dd p$. From $E^2 = p^2c^2 + m^2c^4$, differentiation gives $2E\,\dd E = 2pc^2\,\dd p$, so
$$
v_\text{g} = \frac{pc^2}{E} = \frac{\gamma mvc^2}{\gamma mc^2} = v
$$
The packet travels with the particle. The individual crests move at the phase velocity $v_\text{p} = \omega/k = E/p = c^2/v$, which is greater than $c$. No signal or energy travels at that speed, so relativity is respected.

**Bohr's condition.** On a circular orbit of radius $r$ the wave joins smoothly onto itself only if the circumference holds a whole number $n$ of wavelengths:
$$
2\pi r = n\lambda = \frac{nh}{p}\quad\Rightarrow\quad pr = n\hbar
$$
For a circular orbit $pr$ is the angular momentum, so this is Bohr's quantum condition.

## Useful formulas

For a particle of mass $m$ and kinetic energy $K$ much smaller than $mc^2$, $p = \sqrt{2mK}$ and
$$
\lambda = \frac{h}{\sqrt{2mK}}
$$
At any energy, $pc = \sqrt{K^2 + 2Kmc^2}$, which follows from $E = K + mc^2$. For an electron accelerated from rest through a voltage $V$, $K = eV$ with $e$ the elementary charge, and the non-relativistic formula becomes
$$
\lambda \approx \frac{1.226\unit{nm}}{\sqrt{V/(1\unit{V})}}
$$

## Worked example: from electrons to a ball

**Electron at $100\unit{eV}$.** The momentum is
$$
p = \sqrt{2(9.109\times10^{-31})(1.602\times10^{-17})} = 5.40\times10^{-24}\unit{kg\,m/s}
$$
so $\lambda = 6.626\times10^{-34}/5.40\times10^{-24} = 1.23\times10^{-10}\unit{m} = 0.123\unit{nm}$. This is about the distance between atoms in a solid, so a crystal should act on the electron as a grating acts on light. The speed is $5.93\times10^6\unit{m/s}$, or $0.020\,c$; the relativistic formula changes $\lambda$ by only five parts in $10^5$.

**Other cases.** The same calculation gives:

| Particle | Momentum ($\mathrm{kg\,m/s}$) | $\lambda$ |
|---|---|---|
| Electron, $100\unit{eV}$ | $5.40\times10^{-24}$ | $0.123\unit{nm}$ |
| Electron, $200\unit{keV}$ (electron microscope) | $2.64\times10^{-22}$ | $2.51\unit{pm}$ |
| Neutron at $2200\unit{m/s}$ (thermal) | $3.68\times10^{-24}$ | $0.180\unit{nm}$ |
| $\mathrm{C_{60}}$ molecule at $220\unit{m/s}$ | $2.63\times10^{-22}$ | $2.5\unit{pm}$ |
| Ball, $0.145\unit{kg}$ at $40\unit{m/s}$ | $5.8$ | $1.1\times10^{-34}\unit{m}$ |

At $200\unit{keV}$ the non-relativistic formula would give $2.74\unit{pm}$, an error of $9\%$, because $K$ is no longer small compared with the electron's rest energy of $511\unit{keV}$.

**The hydrogen orbit.** In the Bohr ground state the speed is $2.188\times10^6\unit{m/s}$, so $\lambda = 0.3325\unit{nm}$. The circumference $2\pi\times0.05292\unit{nm}$ is also $0.3325\unit{nm}$: exactly one wavelength, as $n=1$ requires.

## Checks

**Dimensions.** $h/p$ has units $\mathrm{J\,s/(kg\,m\,s^{-1})} = \mathrm{(kg\,m^2\,s^{-1})/(kg\,m\,s^{-1})} = \mathrm m$.

**Classical limit.** Diffraction by an opening of width $d$ spreads a beam by an angle of order $\lambda/d$. For the ball passing through a gap one metre wide, that is $10^{-34}$ radians, which no measurement could detect. As $h\to0$, or as the momentum grows, $\lambda\to0$ and the particle follows a sharp trajectory. This is the same way in which rays of light emerge from waves.

**Particle at rest.** As $p\to0$ the wavelength becomes infinite. This agrees with the starting picture, in which the rest-frame oscillation has the same phase everywhere.

## Experimental evidence

In 1927 Davisson and Germer published the diffraction of slow electrons by a nickel crystal, and G. P. Thomson and Reid observed diffraction of electrons passing through thin films. Atoms followed in 1930, when Estermann and Stern diffracted a beam from a salt crystal, and neutrons in 1936. In 1999 a group in Vienna saw interference of $\mathrm{C_{60}}$ molecules with a wavelength of about $2.5\unit{pm}$, several hundred times smaller than the molecule. The relation $\lambda = h/p$ thus uses the *total* momentum of a composite body, whatever its size.

## Common mistakes and limits

- **Using $\lambda = hc/E$ for matter.** That formula holds only for particles without mass. For a $100\unit{eV}$ electron it would give $12.4\unit{nm}$, a hundred times too long.
- **Picturing the particle moving up and down along the wave.** The wave is not a trajectory. It determines probabilities.
- **Thinking that the wave needs many particles.** Interference patterns also build up when particles cross the apparatus one at a time.
- **Taking $v = \lambda f$ as the particle's speed.** That product is the phase velocity. The speed is the group velocity.
- **Assigning one exact wavelength to a localized particle.** A single wavelength means a wave without beginning or end. A packet confined to a region contains a range of wavelengths, which leads to the *uncertainty principle*.
- **Taking the closed wave on an orbit literally.** It recovers Bohr's condition and shares its faults. The true states of hydrogen are three-dimensional waves, and the ground state has zero orbital angular momentum.

The hypothesis describes free particles. It does not say how the wave changes when forces act; that is the task of the *Schrödinger equation*.

## Connections

The hypothesis builds on the [Bohr model](bohr-model.md) and on the ideas of [harmonic waves](../../mechanics/mechanical-waves/harmonic-waves.md) and [standing waves](../../mechanics/mechanical-waves/standing-waves.md). Its first direct test is the *Davisson-Germer experiment*. Combined with the superposition of waves through the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md), the relation $p = \hbar k$ becomes the link between the position and momentum descriptions of a quantum state. It is also the basis of electron microscopy and of the study of crystals with neutrons.
