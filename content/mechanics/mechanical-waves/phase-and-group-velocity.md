---
id: mechanics/mechanical-waves/phase-and-group-velocity
title: "Phase and group velocity"
summary: "Wave packets in dispersive media and the velocity at which they travel."
prerequisites: [mechanics/mechanical-waves/superposition-of-waves]
tags: [waves, dispersion, wave-packets]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Dispersive Waves\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 13, section \"Dispersive waves\"."
aliases: [velocità di fase e velocità di gruppo, velocità di fase, velocità di gruppo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Throw a stone into a pond and watch one ring of ripples closely. If the ripples are a few centimetres long or more, single crests appear at the back of the ring, run forward through it, and vanish at its front. The crests move faster than the ring they belong to. A wave can therefore have two speeds: the **phase velocity**, at which a single crest moves, and the **group velocity**, at which the whole bunch of waves moves. The two are equal for all waves only when every wavelength travels equally fast. This page defines both, derives the group velocity, and applies it to ocean swell.

## The dispersion relation

A [harmonic wave](harmonic-waves.md) $A\cos(kx - \omega t)$ has wavenumber $k = 2\pi/\lambda$, in $\mathrm{rad/m}$, and angular frequency $\omega$, in $\mathrm{rad/s}$. In a given medium the two are not independent. The function $\omega(k)$ that links them is the **dispersion relation**, and it follows from the equation of motion of the medium.

| Wave | $\omega(k)$ | $v_\text{p}$ | $v_\text{g}$ |
|---|---|---|---|
| ideal string, sound in air | $vk$ | $v$ | $v$ |
| ripples ruled by surface tension $\sigma$, deep liquid of density $\rho$ | $\sqrt{\sigma k^3/\rho}$ | $\sqrt{\sigma k/\rho}$ | $\frac32v_\text{p}$ |
| gravity waves on deep water | $\sqrt{gk}$ | $\sqrt{g/k}$ | $\frac12v_\text{p}$ |
| free quantum particle of mass $m$ | $\hbar k^2/2m$ | $\hbar k/2m$ | $2v_\text{p}$ |

The medium is **non-dispersive** if $\omega$ is proportional to $k$, and **dispersive** otherwise. The two velocities, both in $\mathrm{m/s}$, are

$$
v_\text{p} = \frac{\omega}{k}, \qquad v_\text{g} = \frac{\dd\omega}{\dd k} .
$$

On a graph of $\omega$ against $k$, the phase velocity is the slope of the line from the origin to a point of the curve, and the group velocity is the slope of the curve at that point. For a power law $\omega \propto k^s$ the derivative is $s\,\omega/k$, so $v_\text{g} = s\,v_\text{p}$, which reproduces the last column.

## Two waves make groups

The simplest group comes from the [superposition](superposition-of-waves.md) of two waves of equal amplitude with nearby wavenumbers $k_1, k_2$ and frequencies $\omega_1, \omega_2$. Write $\bar k$ and $\bar\omega$ for the mean values, and $\Delta k$ and $\Delta\omega$ for the differences. From $\cos\alpha + \cos\beta = 2\cos\frac{\alpha - \beta}{2}\cos\frac{\alpha + \beta}{2}$,

$$
\cos(k_1x - \omega_1t) + \cos(k_2x - \omega_2t) = 2\cos\left(\frac{\Delta k}{2}x - \frac{\Delta\omega}{2}t\right)\cos(\bar kx - \bar\omega t) .
$$

The second cosine is the rapid **carrier**, whose crests move at $\bar\omega/\bar k$. The first varies slowly and is the **envelope**. It keeps its value where $\Delta k\,x = \Delta\omega\,t$, so it moves at $\Delta\omega/\Delta k$, which tends to $\dd\omega/\dd k$ as the two waves approach each other.

## The general wave packet

Two waves give an endless train of groups. A single **wave packet** needs a continuous range of wavenumbers around a central value $k_0$:

$$
y(x, t) = \int A(k)\cos\left[kx - \omega(k)t\right]\dd k .
$$

If the range is narrow, $\omega$ can be replaced by its tangent at $k_0$, namely $\omega(k) \approx \omega_0 + v_\text{g}\,(k - k_0)$ with $v_\text{g} = \dd\omega/\dd k$ taken at $k_0$. The phase becomes

$$
kx - \omega t \approx (k_0x - \omega_0t) + (k - k_0)(x - v_\text{g}t) .
$$

The first bracket is the carrier, common to every component. The rest, which decides how the components reinforce or cancel, contains $x$ and $t$ only through $x - v_\text{g}t$. The envelope therefore travels without change of shape at speed $v_\text{g}$, while the crests inside it travel at $v_\text{p} = \omega_0/k_0$.

![A wave packet in a dispersive medium: the crests move at the phase velocity, the envelope at the group velocity.](../../../figures/mechanics/mechanical-waves/group-velocity.svg)

The arrows above show a medium in which the envelope is the faster. In deep water it is the other way round:

![A group of deep-water waves at seven instants, one period apart. The centre of the group (dashed line) moves at half the speed of a crest (dots). The marked crest starts small at the back, is tallest at the centre of the group, and dies away at the front.](../../../figures/mechanics/mechanical-waves/wave-group-snapshots.svg)

In media without absorption, the group velocity is also the speed at which the energy travels. This fits the picture: there is no energy where the envelope is zero, so energy cannot outrun it.

**A useful form.** Put $\omega = v_\text{p}k$ in the definition and use $k = 2\pi/\lambda$:

$$
v_\text{g} = v_\text{p} + k\,\frac{\dd v_\text{p}}{\dd k} = v_\text{p} - \lambda\,\frac{\dd v_\text{p}}{\dd\lambda} .
$$

If long waves are faster, the group lags behind the crests; if short waves are faster, it outruns them. **Check:** if $v_\text{p}$ does not depend on $\lambda$, the two velocities coincide.

## Worked example: swell from a distant storm

A storm $3000\unit{km}$ away raises waves of many periods. For deep water, $\omega = \sqrt{gk}$ gives $k = \omega^2/g$. With $\omega = 2\pi/P$, where $P$ is the period,

$$
\lambda = \frac{gP^2}{2\pi}, \qquad v_\text{p} = \frac{\lambda}{P} = \frac{gP}{2\pi}, \qquad v_\text{g} = \frac{gP}{4\pi} .
$$

| Period | $\lambda$ | $v_\text{p}$ | $v_\text{g}$ | travel time |
|---|---|---|---|---|
| $12\unit{s}$ | $225\unit{m}$ | $18.7\unit{m/s}$ | $9.4\unit{m/s}$ | $3.7$ days |
| $6\unit{s}$ | $56\unit{m}$ | $9.4\unit{m/s}$ | $4.7\unit{m/s}$ | $7.4$ days |

The long swell arrives first, as surfers know, and the period slowly shortens over the following days. Using $v_\text{p}$ by mistake would predict the arrival of the $12\unit{s}$ swell after less than two days, too early by a factor of two.

The deep-water formula needs a depth of more than about half a wavelength. In water much shallower than the wavelength the speed is $\sqrt{gH}$, with $H$ the depth, for all long waves, and dispersion disappears.

## Packets spread

The tangent approximation is not exact. Components of different $k$ have slightly different group velocities, so the packet lengthens. If its wavenumbers cover a range $\Delta k$, its group velocities cover a range $|\dd^2\omega/\dd k^2|\,\Delta k$, and after a time $t$ the packet has spread by about

$$
\Delta x \approx \left|\frac{\dd^2\omega}{\dd k^2}\right|\Delta k\;t .
$$

In the example, swell with periods between $11.5$ and $12.5\unit{s}$ has group velocities from $8.98$ to $9.76\unit{m/s}$. Even if it left the storm all at once, it would take over seven hours to pass a beach $3000\unit{km}$ away. A short pulse needs a wide $\Delta k$ and so spreads faster. The same effect limits how closely pulses can follow each other in an optical fibre, and makes the wave packet of a free electron spread.

## Limits and common mistakes

- **Phase velocity is not the speed of a signal.** An endless harmonic wave carries no message. In some systems, such as [Langmuir waves](../../plasma-physics/waves-and-instabilities/langmuir-waves.md) in a plasma, $v_\text{p}$ can exceed the speed of light $c$ without any conflict with relativity.
- **Group velocity is not always a signal speed either.** Near an absorption line $\dd\omega/\dd k$ can exceed $c$ or be negative. There the packet is strongly distorted and the narrow-range argument no longer describes the arrival of energy. The front of a signal never travels faster than $c$.
- **Dispersion is not absorption.** Dispersion rearranges the energy of a packet; absorption removes it.
- **Dividing instead of differentiating.** $\omega/k$ and $\dd\omega/\dd k$ agree at every $k$ only if $\omega$ is proportional to $k$.

## Connections

The page builds on [superposition](superposition-of-waves.md). Splitting a packet into harmonic waves is the task of the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md). In quantum mechanics the table's last row is essential: the momentum is $\hbar k$, so $v_\text{g} = \hbar k/m$ is the ordinary velocity of the particle, while $v_\text{p}$ is only half of it. The [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md) is the wave equation with that dispersion relation.
