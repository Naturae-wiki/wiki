---
id: electromagnetism/electromagnetic-waves/dispersion
title: Dispersion
summary: Frequency dependence of the refractive index and its consequences for phase and group velocity.
prerequisites: [electromagnetism/electromagnetic-waves/plane-waves, electromagnetism/fields-in-matter/polarization]
tags: [electromagnetism, electromagnetic-waves, dispersion, group-velocity, plasma-frequency, refractive-index]
aliases: [dispersione, velocità di fase e di gruppo, relazione di dispersione]
references:
  - title: Dispersion (optics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dispersion_(optics)
    license: CC-BY-SA-4.0
    note: Checked normal and anomalous dispersion, the definition of group velocity, the spreading of pulses, that high radio frequencies of a pulsar arrive first, and the size of 1 pc/cm3 in SI units.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A pulsar is a spinning star that sends out a sharp radio pulse at each turn. On Earth the pulse arrives smeared into a falling whistle: high frequencies first, low ones as much as seconds later. All of them left together. On the way they crossed a very thin gas of free electrons, in which waves of different frequency travel at different speeds.

This is dispersion. In vacuum every electromagnetic wave has the same speed. In matter the wave sets charges in motion, and charges, having inertia, respond differently to fast and slow oscillations. The refractive index becomes a function of frequency. Two things follow: a signal no longer moves at the speed of its crests, and it does not keep its shape.

## Response that takes time

In a linear, isotropic medium at rest the [polarization](../fields-in-matter/polarization.md) at a given instant depends on the field at that instant and at *earlier* ones:

$$
\vec P(t) = \varepsilon_0\int_0^\infty G(\tau)\,\vec E(t - \tau)\,\dd\tau
$$

The function $G$, in $\mathrm{s^{-1}}$, says how strongly the medium still remembers the field of a time $\tau$ ago. (We assume that $\vec P$ depends only on the field at the same point.) For $\vec E = \text{Re}\,[\vec{\mathcal E}e^{-i\omega t}]$ the factor $e^{-i\omega t}$ comes out of the integral, and

$$
\vec{\mathcal P} = \varepsilon_0\,\chi(\omega)\,\vec{\mathcal E},\qquad \chi(\omega) = \int_0^\infty G(\tau)\,e^{i\omega\tau}\,\dd\tau
$$

So the susceptibility depends on frequency *because* the response is not instantaneous. Only a response with no memory at all would give a constant $\chi$.

The [plane-wave equations](plane-waves.md) hold for each frequency with $\varepsilon_r(\omega) = 1 + \chi(\omega)$. For a non-magnetic medium,

$$
k = \frac{n(\omega)\,\omega}{c},\qquad n(\omega) = \sqrt{\varepsilon_r(\omega)}
$$

This link between $\omega$ and $k$ is the **dispersion relation** of the medium. In general $\chi$ is complex and its imaginary part describes absorption. In what follows we stay at frequencies where absorption is negligible and $n$ is real.

**Normal** dispersion means that $n$ grows with frequency, as in glass for visible light; **anomalous** means that it falls, as happens within absorption lines.

## The simplest medium: free electrons

Consider a gas of $N$ free electrons per unit volume, of mass $m$ and charge $-e$, with a background of heavy positive ions that hardly move. Neglect collisions, the thermal motion and the small magnetic force. For each electron $m\ddot{\vec r} = -e\vec E$. With time dependence $e^{-i\omega t}$, $\ddot{\vec r} = -\omega^2\vec r$, so $\vec r = e\vec E/(m\omega^2)$. The dipole moment of an electron displaced by $\vec r$ is $-e\vec r$, and

$$
\vec P = -Ne\,\vec r = -\frac{Ne^2}{m\omega^2}\vec E
$$

$$
\varepsilon_r = 1 - \frac{\omega_p^2}{\omega^2},\qquad \omega_p = \sqrt{\frac{Ne^2}{\varepsilon_0m}}
$$

The displacement is at every instant opposite to the force, as for any free body shaken harmonically; hence the minus sign. The constant $\omega_p$, in $\mathrm{rad/s}$, is the **plasma frequency**. Inserting $\varepsilon_r$ in $c^2k^2 = \varepsilon_r\omega^2$,

$$
\omega^2 = \omega_p^2 + c^2k^2
$$

Below $\omega_p$ there is no real $k$. The wave does not propagate: its field decays as $e^{-\kappa z}$ with $\kappa = \sqrt{\omega_p^2 - \omega^2}/c$, and a wave arriving from outside is reflected. Above $\omega_p$ the gas is transparent, with $n < 1$.

## Two velocities

The crests of a wave of a single frequency move at the **phase velocity** $v_p = \omega/k = c/n$. But an endless sine wave carries no message. A signal is a packet containing a band of frequencies:

$$
E(z, t) = \int a(\omega)\,e^{i[k(\omega)z - \omega t]}\,\dd\omega
$$

(real part understood), with $a(\omega)$ concentrated around some $\omega_0$. Let $\Omega = \omega - \omega_0$ and expand

$$
k(\omega) \approx k_0 + k'\,\Omega + \tfrac12k''\,\Omega^2
$$

with the derivatives taken at $\omega_0$. Keep the first two terms:

$$
E(z, t) = e^{i(k_0z - \omega_0t)}\int a(\omega_0 + \Omega)\,e^{-i\Omega(t - k'z)}\,\dd\Omega
$$

The first factor is the carrier, whose crests move at $\omega_0/k_0$. The integral is the envelope. It depends only on $t - k'z$, so it moves without change of shape at the **group velocity**

$$
v_g = \frac{1}{k'} = \frac{\dd\omega}{\dd k} = \frac{c}{n + \omega\,\dfrac{\dd n}{\dd\omega}}
$$

The last form comes from differentiating $k = n\omega/c$. In normal dispersion $\dd n/\dd\omega > 0$, so the packet is slower than its crests. They enter at the back of the packet, run through it and vanish at the front.

For free electrons, differentiating $\omega^2 = \omega_p^2 + c^2k^2$ gives $2\omega\,\dd\omega = 2c^2k\,\dd k$, so

$$
v_g = \frac{c^2k}{\omega} = c\,\sqrt{1 - \frac{\omega_p^2}{\omega^2}},\qquad v_pv_g = c^2
$$

The crests move *faster* than light in vacuum, the packet slower.

## Spreading

The term in $k''$ makes the group velocity different for different parts of the band. For a pulse whose field at $z = 0$ has the envelope $e^{-t^2/2\tau_0^2}$, the spectrum is proportional to $e^{-\Omega^2\tau_0^2/2}$. Adding the quadratic term, the exponent in $\Omega$ is $-\tfrac12\Omega^2(\tau_0^2 - ik''z)$: the same Gaussian integral, with $\tau_0^2$ replaced by $\tau_0^2 - ik''z$. With $T = t - k'z$ the envelope is therefore proportional to

$$
\exp\left[-\frac{T^2}{2(\tau_0^2 - ik''z)}\right]
$$

The real part of $1/(\tau_0^2 - ik''z)$ is $\tau_0^2/(\tau_0^4 + k''^2z^2)$, so the magnitude is again Gaussian, of duration

$$
\tau(z) = \tau_0\sqrt{1 + \left(\frac{k''z}{\tau_0^2}\right)^2}
$$

A shorter pulse has a broader spectrum and spreads *more*.

![Left: dispersion relation of a gas of free electrons (thick), with the frequency in units of the plasma frequency. At the marked point the line from the origin has the slope of the phase velocity, larger than c; the tangent has the slope of the group velocity, smaller than c. Right: a packet of waves centred on that point, at three times. The bar marks its centre, moving at the group velocity. The dot follows one crest, which runs ahead through the packet and dies out at its front. The packet grows slowly wider](../../../figures/electromagnetism/electromagnetic-waves/dispersion-curve-and-packet.svg)

## Worked examples

**Radio and the ionosphere.** Take $N = 1.0\times10^{12}\unit{m^{-3}}$, a typical order of magnitude for the densest daytime layer. Then $f_p = \omega_p/2\pi = 9.0\unit{MHz}$. Arriving vertically,

- a $5\unit{MHz}$ wave is reflected, after entering to a depth of order $1/\kappa = 6.4\unit{m}$ if the edge were sharp;
- a $20\unit{MHz}$ wave passes, with $n = 0.894$, $v_p = 1.12\,c$ and $v_g = 0.894\,c$;
- a satellite signal at $1.575\unit{GHz}$ has $n = 0.999984$. The difference matters all the same. Through a column of $10^{18}$ electrons per square metre the pulse is late by $54\unit{ns}$, equivalent to $16\unit{m}$ of path. Navigation receivers must correct for it.

**A pulsar.** For $\omega \gg \omega_p$, $1/v_g \approx \frac1c\left(1 + \frac{\omega_p^2}{2\omega^2}\right)$. Over the path the extra delay is

$$
t(f) = \frac{1}{2c\,\omega^2}\int\omega_p^2\,\dd z = \frac{e^2}{8\pi^2\varepsilon_0mc}\,\frac{1}{f^2}\int N\,\dd z
$$

The integral, the number of electrons per unit area along the line of sight, is the **dispersion measure**. Astronomers quote it in $\mathrm{pc/cm^3}$, with $1\unit{pc/cm^3} = 3.086\times10^{22}\unit{m^{-2}}$. For a value of 50 the delay is $1.30\unit{s}$ at $400\unit{MHz}$ and $0.11\unit{s}$ at $1.4\unit{GHz}$. The low frequency arrives $1.19\unit{s}$ after the high one. Measuring this lag counts the electrons and, given an estimate of their density, gives a distance.

**A pulse in glass.** For fused silica at $1.55\unit{\mu m}$, $|k''| = 28\unit{ps^2/km}$. (In a fibre the shape of the core changes this value.) After $1\unit{km}$ a pulse with $\tau_0 = 10\unit{ps}$ grows only to $10.4\unit{ps}$. One with $\tau_0 = 1\unit{ps}$ grows to $28\unit{ps}$.

## Checks

- **Vacuum.** With $n = 1$ at all frequencies, $v_p = v_g = c$ and $k'' = 0$: no spreading.
- **High frequency.** For $\omega \gg \omega_p$ the relation tends to $\omega = ck$. The electrons cannot keep up.
- **Dimensions.** $Ne^2/(\varepsilon_0m)$: $\mathrm{m^{-3}\,C^2/[(C^2/(N\,m^2))\,kg]} = \mathrm{N/(kg\,m)} = \mathrm{s^{-2}}$. $k''z$ is in $\mathrm{s^2}$, like $\tau_0^2$.

## Common mistakes and limits

- **Seeing a conflict with relativity in $v_p > c$.** A crest of an endless wave is not a signal. The packet carries the energy, at $v_g < c$ here.
- **Trusting $v_g$ everywhere.** The derivation assumes a narrow band and weak absorption. Inside an absorption line $\dd\omega/\dd k$ can exceed $c$ or be negative, but there the pulse is distorted and $v_g$ loses its meaning as signal speed. The front of a signal never outruns $c$.
- **Using a static $\varepsilon_r$ for light.** The value must belong to the frequency of the wave.
- **Taking dispersion and absorption as unrelated.** Both come from the same function $G$, and causality ties them through the [Kramers-Kronig relations](../../analysis/complex-analysis/kramers-kronig-relations.md): a passive medium with a varying $n$ must absorb at some frequency.
- **Applying the free-electron formula to glass.** Bound electrons have natural frequencies of their own, and below them $n > 1$. Magnetic fields and collisions also change the plasma result.

## Connections

The page refines the constant $n$ of [plane waves](plane-waves.md) and gives an electromagnetic setting to [phase and group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md). *Optical dispersion* applies it to glasses, prisms and fibres, and the *Lorentz oscillator model* adds a spring to the free electron of this page. With conduction the wavenumber becomes complex, as for *waves in conductors*. *Waveguides* have a dispersion relation of the same form as the plasma, with the cut-off set by the size of the pipe instead of the electrons.
