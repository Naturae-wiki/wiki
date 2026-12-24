---
id: relativity/advanced-topics/hawking-radiation
title: Hawking radiation
summary: Thermal emission from black holes predicted by quantum field theory near the horizon.
prerequisites: [relativity/advanced-topics/black-hole-thermodynamics]
tags: [general-relativity, black-holes, hawking-temperature, black-hole-evaporation, quantum-fields, primordial-black-holes]
aliases: [radiazione di Hawking, evaporazione dei buchi neri, temperatura di Hawking]
references:
  - title: Hawking radiation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hawking_radiation
    license: CC-BY-SA-4.0
    note: "Hawking 1974, more than 1e67 years for one solar mass, about 4e11 kg for primordial holes ending now (Page), no bursts detected as of January 2024, status of analogue experiments."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

By definition nothing comes out of a black hole. In 1974 Stephen Hawking showed that black holes glow all the same. They emit like a hot body, lose mass, and should in the end disappear.

There is no contradiction, because the radiation does not come from inside. A quantum field fluctuates even in empty space. A star that collapses to a black hole leaves behind a horizon, near which outgoing waves are stretched without end on their way out. The stretching turns part of the vacuum fluctuations into real quanta that travel to infinity, and the energy is taken from the mass of the hole.

The effect is far too weak to be seen for any known black hole. It matters because it makes the [laws of black hole thermodynamics](black-hole-thermodynamics.md) literal: a hole has a temperature, and one quarter of its area is an entropy.

## The result

A black hole with surface gravity $\kappa$ (in $\mathrm{m/s^2}$) radiates with the temperature

$$
T_\text H = \frac{\hbar\kappa}{2\pi ck_\text B},
$$

as measured far away. $\hbar$ is the reduced Planck constant and $k_\text B$ Boltzmann's constant. For mass $M$ without rotation or charge, $\kappa = c^4/4GM$ and

$$
T_\text H = \frac{\hbar c^3}{8\pi GMk_\text B} = 6.17\times10^{-8}\unit K\;\frac{M_\odot}M .
$$

The assumptions are: a field that does not interact with others, on a fixed classical metric; a hole formed by collapse and since then left alone; and, near the horizon, a state of the field that looks like the ordinary vacuum to somebody falling in.

## Derivation

We follow the frequency of a wave, for a massless field and no rotation. The language is that of *quantum field theory in curved spacetime*, but we need only one of its ideas: a wave that contains positive frequencies only, $e^{-i\omega t}$ with $\omega>0$, carries no particles in the vacuum. If the same wave, described with another time, contains some negative frequencies too, an observer using that time finds particles.

**Two clocks.** Let $r_\text s = 2GM/c^2$. The page on [event horizons](../solutions/event-horizons.md) showed that light sent out from just above the horizon arrives far away at a time $t$ with

$$
r-r_\text s\propto e^{-ct/2r_\text s} = e^{-\kappa t/c},\qquad\text{as }\kappa = \frac{c^2}{2r_\text s} .
$$

Let the sender be in free fall, with own time $\tau$, set to zero when the horizon is crossed. The crossing takes place at a finite rate $\dd r/\dd\tau$, so near it $r-r_\text s\propto-\tau$. Therefore

$$
\tau = -D\,e^{-\kappa t/c},
$$

with $D$ a positive constant in seconds. The whole infinite future of the distant observer corresponds to the last instants before the crossing.

**One wave, two descriptions.** For the falling observer spacetime is locally flat. Short waves there have the form $e^{-i\omega'\tau}$, with $\omega'>0$, and the field is in its vacuum. The distant observer receives

$$
\exp\left(i\,\omega'D\,e^{-\kappa t/c}\right),
$$

a wave whose frequency falls exponentially. Its component along $e^{-i\omega t}$ is, with $z = e^{-\kappa t/c}$, $b = \omega'D$ and $\nu = c\,\omega/\kappa$,

$$
F(\omega) = \int_{-\infty}^\infty e^{i\omega t}\,e^{ibz(t)}\,\dd t = \frac c\kappa\int_0^\infty z^{-i\nu-1}e^{ibz}\,\dd z = \frac c\kappa\,\Gamma(-i\nu)\,b^{i\nu}\,e^{\pi\nu/2} .
$$

The last step is the Gamma function integral $\int_0^\infty z^{s-1}e^{-pz}\dd z = \Gamma(s)p^{-s}$ with $s = -i\nu$ and $p = -ib = b\,e^{-i\pi/2}$, defined by a small damping. (Only late times, $z\to0$, are reliable, but at late times they decide the answer.)

**The ratio.** Negative frequencies are obtained by $\omega\to-\omega$, that is $\nu\to-\nu$. As $|\Gamma(i\nu)| = |\Gamma(-i\nu)|$,

$$
\frac{|F(-\omega)|^2}{|F(\omega)|^2} = \frac{e^{-\pi\nu}}{e^{\pi\nu}} = e^{-2\pi c\omega/\kappa} .
$$

It does not depend on $\omega'$ or $D$: the details of the collapse have dropped out.

**Counting.** Let $A$ and $B$ be the positive- and negative-frequency parts of a normalized outgoing wave packet, summed over $\omega'$. The number of quanta found is $N = |B|^2$. The operators that create and remove quanta must obey the standard commutator in both descriptions, which for bosons fixes $|A|^2-|B|^2 = 1$. With $|A|^2 = e^{2\pi c\omega/\kappa}|B|^2$,

$$
N(\omega) = \frac1{e^{2\pi c\,\omega/\kappa}-1} .
$$

This is Planck's law $1/(e^{\hbar\omega/k_\text BT}-1)$ with $T = T_\text H$. $\square$

**What reaches us.** The curved space around the hole reflects part of each wave back in. If a fraction $\Gamma_\omega$ gets through, the number received is $\Gamma_\omega N(\omega)$. The spectrum is that of a body with an emissivity that depends on frequency. It is not exactly black.

![Left: a wave leaving the neighbourhood of the horizon, as received far away. Its crests are equally spaced for a falling observer, but arrive at ever longer intervals. Right: Hawking temperature against mass, on logarithmic scales. Holes to the right of the crossing with the dashed line, at 4.5 times ten to the 22 kg, are colder than the cosmic background radiation and gain more energy than they lose](../../../figures/relativity/advanced-topics/hawking-wave-stretching-and-temperature.svg)

## Evaporation

For an estimate treat the hole as a black body of area $A = 16\pi G^2M^2/c^4$ radiating light. With Stefan's constant $\sigma = \pi^2k_\text B^4/(60\hbar^3c^2)$ the power is

$$
P = \sigma AT_\text H^4 = \frac{\pi^2k_\text B^4}{60\hbar^3c^2}\cdot\frac{16\pi G^2M^2}{c^4}\cdot\frac{\hbar^4c^{12}}{(8\pi)^4G^4M^4k_\text B^4} = \frac{\hbar c^6}{15360\,\pi G^2M^2} .
$$

The energy comes from the mass, $c^2\,\dd M/\dd t = -P$, so $M^2\,\dd M = -\hbar c^4\,\dd t/(15360\,\pi G^2)$. Integrating from $M$ to zero,

$$
t_\text{ev} = \frac{5120\,\pi G^2M^3}{\hbar c^4} = 2.1\times10^{67}\unit{years}\left(\frac M{M_\odot}\right)^3 .
$$

The true prefactor is different. It depends on the transmission $\Gamma_\omega$ and on how many kinds of particle are light enough to be emitted, those with $mc^2$ not much above $k_\text BT_\text H$. As long as this number is constant, the powers of $M$ stay the same. The smaller the hole, the hotter and the faster: evaporation ends in a burst.

## Worked examples

**One solar mass.** $T_\text H = 6.2\times10^{-8}\unit K$ and $P = 9.0\times10^{-29}\unit W$. The cosmic background, at $2.7\unit K$, sends energy in at the rate $4\sigma T^4\times27\pi G^2M^2/c^4 = 2.3\unit{kW}$ (the last factor is the area $\pi b^2$ within which rays are captured). Today such a hole grows. It can begin to evaporate only when the universe has cooled below $T_\text H$.

**Balance.** $T_\text H = 2.725\unit K$ at $M = 4.5\times10^{22}\unit{kg}$, about $0.6$ times the mass of the Moon, in a hole of radius $0.07\unit{mm}$.

**Holes ending now.** If small black holes formed in the early universe, which ones would be ending now? Setting $t_\text{ev} = 13.8$ billion years in the estimate gives $1.7\times10^{11}\unit{kg}$. Detailed calculations, which count several kinds of particle, give about $4\times10^{11}\unit{kg}$. Such a hole has $k_\text BT_\text H = 26\unit{MeV}$ and is smaller than a proton. Its last burst would include gamma rays. Searches had found none as of January 2024.

**The last second.** In the estimate $t_\text{ev} = 1\unit s$ for $M = 2.3\times10^5\unit{kg}$, an energy of $2\times10^{22}\unit J$.

## Checks

- **Dimensions.** $\hbar c^3/(GMk_\text B)$ is $\mathrm{(J\,s)(m^3/s^3)/[(m^3/s^2)(J/K)]} = \mathrm K$.
- **Classical limit.** For $\hbar\to0$, $T_\text H\to0$ and $t_\text{ev}\to\infty$: the hole is black again.
- **Wavelength.** The Planck spectrum at $T_\text H$ peaks at a wavelength of $16\,r_\text s$. The quanta are larger than the hole, so one cannot say from which point they came.
- **Entropy.** A black body that radiates energy $\dd E$ into empty space gives it the entropy $\frac43\dd E/T$. The hole loses $\dd E/T_\text H$. The sum increases, as the generalized second law asks, although the area shrinks.

## Common mistakes and open problems

- **"A pair forms, one half falls in, the other escapes."** This image is popular and only partly right. It locates at the horizon a process spread over a region of size comparable to the hole, and it does not yield the spectrum.
- **"Near the horizon it is very hot."** For a body held at rest there, yes: it must accelerate strongly. Somebody in free fall through a large horizon notices nothing.
- **"Rotation and charge raise the temperature."** At given $M$ they lower it, as they lower $\kappa$. At the largest spin $T_\text H = 0$.
- **"It has been observed."** Not for black holes. Analogous radiation from horizons for sound has been reported in ultracold gases. It tests the wave argument, not gravity.
- **Very short waves.** Traced back, the quanta received late come from wavelengths far below the Planck length, where the theory is not to be trusted. Models with modified short waves mostly give the same result.
- **The end.** When $M$ approaches the Planck mass, $2\times10^{-8}\unit{kg}$, the fixed metric is no longer a valid approximation.
- **Information.** If the radiation is exactly thermal, two holes of equal mass made from different matter end in the same state. Quantum mechanics forbids this. How the *information paradox* is resolved is still under study.

## Connections

The page completes [black hole thermodynamics](black-hole-thermodynamics.md): with $T_\text H$ the first law gives $S = k_\text Bc^3A/4G\hbar$. It uses the exponential law of [event horizons](../solutions/event-horizons.md). The same mathematics, with $\kappa$ replaced by the acceleration of an observer, gives the *Unruh effect* in flat spacetime.
