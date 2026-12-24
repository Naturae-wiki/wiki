---
id: optics/lasers/mode-locking
title: Mode-locking
summary: Locking the phases of many longitudinal modes to produce a train of ultrashort pulses.
prerequisites: [optics/lasers/optical-resonators]
tags: [optics, lasers, mode-locking, ultrashort-pulses, longitudinal-modes, time-bandwidth-product]
aliases: [aggancio di fase dei modi, sincronizzazione dei modi, laser a modi agganciati]
references:
  - title: "refractiveindex.info database: fused silica (n)"
    author: M. N. Polyanskiy and contributors (data of I. H. Malitson)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/SiO2/nk/Malitson.yml
    license: CC0-1.0
    note: Dispersion formula, used to compute the group-delay dispersion of 36 fs2 per millimetre at 800 nm.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A laser often oscillates in many longitudinal modes at once, each a pure tone of slightly different frequency. Normally each has its own phase, unrelated to the others, and the sum is a restless light whose intensity fluctuates around its average. Imagine instead a crowd clapping. If each person claps at a different moment one hears a rustle. If all clap together there is silence, a loud report, and silence again. The energy spent is the same.

Making the modes of a laser "clap together" is called **mode-locking**. At one point of the cavity, at one instant, all the waves have their crests together, and there the field is enormous. Elsewhere they cancel. The result is a single short pulse that runs back and forth between the mirrors, and a fragment of it leaves the laser at each round trip. The more modes take part, the shorter the pulse. This is how pulses of a few femtoseconds are made, in which the light has time for only a few oscillations.

## Adding modes with equal phases

As shown for [optical resonators](optical-resonators.md), the modes of a cavity of length $L$ and index $n$ are spaced by

$$
\Delta\nu = \frac c{2nL}, \qquad T = \frac1{\Delta\nu} = \frac{2nL}c ,
$$

where $T$ is the time of a round trip. (With dispersion, $n$ stands here for the group index.) Consider $M$ neighbouring modes of equal amplitude $E_0$, with frequencies $\nu_m = \nu_0+m\Delta\nu$, $m = 0, \dots, M-1$. At a fixed point near one mirror the field is the real part of

$$
E(t) = E_0\sum_{m=0}^{M-1}e^{-2\pi i(\nu_0+m\Delta\nu)t+i\phi_m} .
$$

First let all the phases $\phi_m$ be equal, and take them as zero. The sum is a geometric series of ratio $e^{-2\pi i\Delta\nu t}$:

$$
E(t) = E_0e^{-2\pi i\nu_0t}\,\frac{1-e^{-2\pi iM\Delta\nu t}}{1-e^{-2\pi i\Delta\nu t}} .
$$

Since $|1-e^{-i\alpha}| = 2|\sin(\alpha/2)|$, the intensity, in units of the intensity $I_1$ of a single mode, is

$$
\frac{I(t)}{I_1} = \frac{\sin^2(\pi M\Delta\nu\,t)}{\sin^2(\pi\Delta\nu\,t)} .
$$

It is the same function that describes a diffraction grating with $M$ slits, with time in place of angle.

- **Repetition.** The function has the period $T = 1/\Delta\nu$: one pulse for each round trip.
- **Peak.** For $t \to 0$ the ratio tends to $M^2$.
- **Duration.** The first zero is at $t = T/M$. The full width at half maximum is $\tau_\text{p} = 0.886\,T/M$, for large $M$. Since $M\Delta\nu$ is about the total bandwidth $B$ of the oscillating modes, $\tau_\text{p} \approx 0.89/B$.
- **Average.** In $|E|^2$ the products of different modes oscillate a whole number of times in $T$ and average to zero. What remains is $MI_1$.

The peak is therefore $M$ times the average. Locking adds no power; it only collects it in a fraction of about $1/M$ of the time.

## Random phases

If the phases $\phi_m$ are constant but random, the average over a round trip is still $MI_1$, by the same argument. The intensity still repeats after $T$, because each term does so apart from a common factor. But the crests never all coincide. The light consists of irregular spikes, whose typical duration is again of order $1/B$ and whose height is a few times the average. In a real free-running laser the phases also drift, and the pattern changes from one trip to the next.

So the same spectrum, seen by an instrument that measures only power at each frequency, can belong to a train of clean pulses or to noise. The difference is in the phases.

![Left: phases of eleven modes at the initial instant, drawn as clock hands: all equal above, random below. Right: the intensity of their sum over two and a half round trips. With equal phases it is a train of pulses that reach 121 times the intensity of one mode, one for each round trip. With random phases it fluctuates irregularly, but repeats with the same period. The dotted lines mark the average, 11 in both cases.](../../../figures/optics/lasers/mode-phases-and-pulses.svg)

## Duration and bandwidth

Real modes do not have equal amplitudes, since the gain is greatest in the middle. The shape of the pulse is the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the envelope of their amplitudes. For a Gaussian pulse with equal phases, write the field envelope as $e^{-t^2/(2T_0^2)}$. Its transform is proportional to $e^{-(2\pi\nu)^2T_0^2/2}$, with $\nu$ measured from the central frequency. The two intensities are $e^{-t^2/T_0^2}$ and $e^{-4\pi^2\nu^2T_0^2}$, with full widths at half maximum

$$
\tau_\text{p} = 2\sqrt{\ln2}\;T_0, \qquad B = \frac{\sqrt{\ln2}}{\pi T_0} \quad\Rightarrow\quad \tau_\text{p}B = \frac{2\ln2}\pi = 0.441 .
$$

The value depends on the shape; for a pulse of the form $1/\cosh^2$ it is $0.315$. Any other relation between the phases, except one that is linear in frequency (which only displaces the pulse in time), makes a given spectrum give a *longer* pulse, if the duration is measured by the root-mean-square spread of the intensity in time. A pulse with the minimum duration for its spectrum is called **transform-limited**.

## What locks the phases

Left alone, modes do not lock. Something must act on them once per round trip.

**Active locking.** Put near a mirror a modulator that varies the losses at exactly the frequency $\Delta\nu$. A mode of frequency $\nu_m$ multiplied by $1-\delta[1-\cos(2\pi\Delta\nu\,t)]$ acquires two sidebands, at $\nu_m\pm\Delta\nu$. These are the frequencies of its neighbours, and they drive the neighbours with a definite phase. The coupling spreads across the whole gain band. In time the picture is simpler. The modulator is a gate that opens once per round trip. Only light that arrives when it is open survives, and it returns after exactly $T$, when the gate opens again.

**Passive locking.** An electronic gate is too slow for the shortest pulses. The pulse itself can be the gate. Insert an element that has smaller losses for intense light, a **saturable absorber**. Among the random spikes the highest loses least, so it grows more than the others at each trip. In the end it takes all the energy. The absorber opens and closes at the speed of its own response, or of the pulse.

The fastest version uses the *optical Kerr effect*. The refractive index of a crystal increases slightly with intensity, and a strong pulse, brighter at its centre, creates a lens for itself. The cavity is arranged so that this lens makes the beam pass better through an aperture, or overlap better with the pumped region. This is **Kerr-lens** mode-locking. The response is practically instantaneous.

## The role of dispersion

The derivation required modes at *exactly* equal distances. With dispersion the group index varies with frequency, and so does the spacing of the cavity resonances. In the language of time, different colours take different times to go round, and the pulse spreads. In a laser that stays locked the locking mechanism still forces the emitted lines to be equidistant, but over a narrower band or with unequal phases, and the pulse is longer.

Suppose that a transform-limited Gaussian pulse passes through an element that gives its component at $\omega$, measured from the centre, the phase $\tfrac12D\omega^2$. $D$ is the **group-delay dispersion**, in $\mathrm{s^2}$. The spectrum becomes $e^{-\omega^2(T_0^2-iD)/2}$. The inverse transform is again a Gaussian, with $T_0^2$ replaced by $T_0^2-iD$, and

$$
\left|e^{-t^2/[2(T_0^2-iD)]}\right|^2 = \exp\left(-\frac{t^2\,T_0^2}{T_0^4+D^2}\right) .
$$

The new width is $\sqrt{T_0^2+D^2/T_0^2}$ instead of $T_0$. In terms of the full width at half maximum,

$$
\tau' = \tau_\text{p}\sqrt{1+\left(\frac{4\ln2\;D}{\tau_\text{p}^2}\right)^2} .
$$

The spreading is worse for short pulses. A femtosecond laser must therefore contain elements with opposite dispersion, such as pairs of prisms or special multilayer mirrors, so that the total $D$ of a round trip is close to zero, or slightly negative to balance the phase produced by the Kerr effect.

## Worked examples

**A titanium-sapphire laser.** The cavity has the optical length $nL = 1.87\unit{m}$, so $\Delta\nu = 80\unit{MHz}$ and $T = 12.5\unit{ns}$. The oscillating band is $100\unit{nm}$ wide around $800\unit{nm}$, that is $B \approx c\,\Delta\lambda/\lambda^2 = 47\unit{THz}$.

- Number of modes: $B/\Delta\nu = 5.9\times10^5$.
- Shortest Gaussian pulse: $0.441/B = 9.4\unit{fs}$. The period of the light is $2.7\unit{fs}$, so there are three or four oscillations. The pulse occupies $2.8\unit{\mu m}$ of a cavity almost two metres long.
- With an average output of $0.50\unit{W}$, each pulse has the energy $0.50\unit{W}/80\unit{MHz} = 6.3\unit{nJ}$. The peak power of a Gaussian pulse is $0.94$ times energy over duration, about $0.62\unit{MW}$: more than a million times the average.

**A helium-neon laser.** The gain is $1.5\unit{GHz}$ wide, so no pulse can be much shorter than $0.441/(1.5\unit{GHz}) = 0.29\unit{ns}$. In a cavity of $30\unit{cm}$ the round trip is $2.0\unit{ns}$ and only about three modes oscillate. The "pulses" are then only a deep modulation of the intensity. Short pulses need a medium with a broad gain, such as titanium-sapphire or dyes.

**Three millimetres of glass.** For fused silica at $800\unit{nm}$ the group-delay dispersion is about $36\unit{fs^2}$ per millimetre, so a plate of $3.0\unit{mm}$ has $D = 108\unit{fs^2}$. A pulse of $10\unit{fs}$ comes out with $\tau' = 10\sqrt{1+2.99^2}\unit{fs} = 32\unit{fs}$. One of $100\unit{fs}$ comes out with $100.04\unit{fs}$.

## Checks and limiting cases

- **One mode.** For $M = 1$ the formula gives $I = I_1$ constant.
- **Two modes.** $\sin^2(2\alpha)/\sin^2\alpha = 4\cos^2\alpha$: simple beats at the frequency $\Delta\nu$.
- **Energy.** The integral of the pulse, about $M^2I_1\times T/M = MI_1T$, is the average intensity times the period.
- **Dimensions.** $\tau_\text{p}B$ is a pure number and $D/\tau_\text{p}^2$ too.

## Common mistakes and limits

- **Thinking that the modes have the same frequency.** They stay distinct. What is locked is the relation $\nu_m = \nu_0+m\Delta\nu$ and that among the phases.
- **Taking a broad spectrum as proof of short pulses.** It is necessary, not sufficient. The duration must be measured, for example by making the pulse interact with a delayed copy of itself in a nonlinear crystal.
- **Confusing it with Q-switching.** There the store of energy is emptied in one pulse of nanoseconds, longer than the round trip. Here the laser runs steadily, and emits a small pulse at each trip.
- **Imagining identical pulses.** The envelope repeats, but the wave under it is displaced a little from one pulse to the next, unless $\nu_0$ is a multiple of $\Delta\nu$.
- **Forgetting the assumptions.** Equal amplitudes and perfect phases are ideal. Noise and residual dispersion lengthen real pulses.

## Connections

The page uses the longitudinal modes of [optical resonators](optical-resonators.md) as the terms of a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) in time. The regular lines of a locked laser form a *frequency comb*, a ruler for measuring optical frequencies. The *optical Kerr effect* supplies the fastest gate, *optical dispersion* the main obstacle, and *optical solitons* describe the pulses in which the two are in balance.
