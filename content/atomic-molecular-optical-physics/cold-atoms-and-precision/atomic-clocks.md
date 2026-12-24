---
id: atomic-molecular-optical-physics/cold-atoms-and-precision/atomic-clocks
title: Atomic clocks
summary: Time standards that use a narrow atomic transition as the frequency reference.
prerequisites: [atomic-molecular-optical-physics/cold-atoms-and-precision/laser-cooling, atomic-molecular-optical-physics/one-electron-atoms/hyperfine-structure]
tags: [atomic-clock, caesium-fountain, optical-clock, ramsey-method, time-standard]
aliases: [orologi atomici, orologio atomico]
references:
  - title: Atomic clock
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atomic_clock
    license: CC-BY-SA-4.0
    note: Checked the 1949 ammonia and 1955 caesium clocks, the 1997 addition to the definition, fountain accuracy near 1e-16 and what limits stability.
  - title: "Roadmap towards the redefinition of the second"
    author: N. Dimarcq et al.
    url: https://arxiv.org/abs/2307.14141
    license: CC-BY-4.0
    note: Checked the caesium definition of the second (1967), the criteria for a new definition, uncertainties of about 2e-18 and agreement of independent clocks within 5e-18 (Sec. 8.1).
  - title: "A multi-ion optical clock with 5e-19 uncertainty"
    author: M. Filzinger et al.
    url: https://arxiv.org/abs/2603.23446
    license: CC-BY-4.0
    note: Source of the 5.3e-19 strontium-ion clock (2026) and of the statement that optical clocks surpass caesium standards by over two orders of magnitude.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Every clock counts something that repeats: the swing of a pendulum, the vibration of a quartz crystal. Two pendulums or two crystals are never exactly alike, and both change with temperature and age. Atoms of one isotope are identical, and the frequency at which they pass between two levels is a property of nature. An **atomic clock** uses such a transition to keep an ordinary oscillator at the right frequency. The best ones today would gain or lose less than a second over the age of the universe.

## The idea in words

An atomic clock has three parts. An *oscillator*, a microwave source or a laser, produces a regular wave but drifts slowly. A set of *atoms* tests that wave: they change level with high probability only if its frequency is close to that of the transition. A *counter* counts the cycles of the corrected wave and turns them into time.

The atoms do not produce the ticks. They act as a judge. The oscillator is tuned to one side of the atomic line and then to the other. If the atoms respond equally, it is centred. If not, the difference tells which way to correct it, and the cycle repeats.

A good judge needs a narrow line, and a narrow line needs a long look. This is why cold atoms matter.

## Precise statement

The [hyperfine structure](../one-electron-atoms/hyperfine-structure.md) page describes the two ground levels of caesium-133, $F=3$ and $F=4$. The second is defined by giving the frequency of the transition between them, for an undisturbed atom at rest, the exact value

$$
\nu_\text{Cs}=9\,192\,631\,770\unit{Hz}.
$$

Two different numbers describe the quality of a clock of frequency $\nu_0$. Both are fractions of $\nu_0$, so they have no units.

- The **instability** $\sigma_y(\tau)$ is the size of the random fluctuations of the frequency when it is averaged over a time $\tau$. It falls as $\tau$ grows.
- The **systematic uncertainty** measures how well one knows the shifts that separate the real atoms from ideal, undisturbed ones. Averaging does not reduce it.

If the levels are probed for a time $T$ with $N$ independent atoms, once every cycle of duration $T_\text{c}$, the randomness of quantum measurement alone gives

$$
\sigma_y(\tau)=\frac{1}{2\pi\nu_0T\sqrt N}\sqrt{\frac{T_\text{c}}{\tau}} .
$$

## Derivation: Ramsey's method and quantum noise

**Two pulses.** Norman Ramsey's method, used since about 1950, replaces one long pulse by two short ones. Take the equations of the page on [Rabi oscillations](../radiation-matter-interaction/rabi-oscillations.md), for a lower state $a$, an upper state $b$ and a detuning $\Delta=2\pi(\nu-\nu_0)$. Let the pulses be so short that $\Delta$ is negligible while they act. A pulse with $\Omega t=\pi/2$ does the following:

$$
c_a\to\frac{c_a-ic_b}{\sqrt2},\qquad c_b\to\frac{c_b-ic_a}{\sqrt2}.
$$

Starting from $c_a=1$, the first pulse gives $c_a=1/\sqrt2$, $c_b=-i/\sqrt2$, an equal superposition. During the free time $T$ there is no field, $i\dot c_b=-\Delta c_b$, and $c_b$ gains the phase $e^{i\Delta T}$. The second pulse then gives

$$
c_b=\frac{-i}{2}\left(1+e^{i\Delta T}\right)\quad\Rightarrow\quad P_b=\cos^2\!\Big(\frac{\Delta T}{2}\Big)=\frac{1+\cos(\Delta T)}{2}.
$$

The atom compares its own phase with that of the oscillator, and the result is a set of fringes. The central one is at half height for $\Delta T=\pm\pi/2$, so its full width is

$$
\Delta\nu=\frac{1}{2T}.
$$

![Left: transition probability against detuning for two 10 ms pulses separated by 0.5 s; the shaded band, about 110 Hz wide at half height, contains fringes too dense to draw. Right: the central fringes, 0.98 Hz wide at half height; the clock compares the signals at the two marked points](../../../figures/atomic-molecular-optical-physics/cold-atoms-and-precision/ramsey-fringes.svg)

The figure uses the full formula with pulses of finite length, which make the fringe slightly narrower than $1\unit{Hz}$.

**Noise.** At half height each atom is found in $b$ with probability $\tfrac12$. The measured fraction for $N$ atoms has the binomial spread $\sqrt{\tfrac12\cdot\tfrac12/N}=1/(2\sqrt N)$, called **quantum projection noise**. The slope there is $|\dd P_b/\dd\nu|=\pi T$. One measurement therefore has a frequency error $1/(2\pi T\sqrt N)$. Averaging $\tau/T_\text{c}$ measurements divides it by $\sqrt{\tau/T_\text{c}}$, and division by $\nu_0$ gives the stated $\sigma_y$.

The formula shows three ways to improve: a longer $T$, more atoms, and a higher $\nu_0$.

## Worked example: fountain and optical clock

**Why cold.** Caesium atoms at $300\unit{K}$ have a typical velocity of $137\unit{m/s}$ along any axis and cross an apparatus of $1\unit{m}$ in about $7\unit{ms}$. At $1\unit{\mu K}$, reached by [laser cooling](laser-cooling.md), it is $7.9\unit{mm/s}$. In a **caesium fountain** the cold cloud is thrown upwards through a microwave cavity and falls back through it, which provides the two pulses. For $T=0.5\unit{s}$ it must rise $h=g(T/2)^2/2=0.31\unit{m}$ above the cavity, with $g=9.81\unit{m/s^2}$. Meanwhile it spreads by only about $4\unit{mm}$.

**Instability.** With $N=10^6$ detected atoms and $T_\text{c}=1.5\unit{s}$,

$$
\sigma_y(1\unit{s})=\frac{\sqrt{1.5}}{2\pi\times9.19\times10^9\times0.5\times10^3}=4.2\times10^{-14}.
$$

Reaching $10^{-16}$ takes a factor $424$ in $\sqrt\tau$, about two days.

**Optical frequency.** Strontium-87 has a very weakly allowed transition at $\nu_0=4.29\times10^{14}\unit{Hz}$ ($698\unit{nm}$). With the same $T$ and $T_\text{c}$ and only $10^4$ atoms the formula gives $9.1\times10^{-18}$ at $1\unit{s}$, more than four thousand times better. Real clocks are often limited instead by the noise of the laser, which is sampled during only part of each cycle.

## The shifts that must be known

- **Magnetic field.** The states with $m_F=0$ have no linear shift. A field $B$ couples the two of them with the energy $\mu_\text{B}B$, with $\mu_\text{B}$ the Bohr magneton, so their distance becomes $\sqrt{(h\nu_0)^2+(2\mu_\text{B}B)^2}$. The shift is about $2\mu_\text{B}^2B^2/(h^2\nu_0)$, or $43\unit{GHz/T^2}$ for caesium. A field of $0.1\unit{\mu T}$ gives $4.6\times10^{-14}$, hundreds of times the uncertainty of a good fountain. It is corrected by measuring the field with other $m_F$ states.
- **Motion.** The relativistic Doppler shift of second order is $-v^2/2c^2$. Even $0.42\unit{m/s}$ gives $10^{-18}$.
- **Thermal radiation** from the surroundings shifts the levels. Some clocks are therefore cooled.
- **Gravity.** A clock raised by $h$ runs faster by $gh/c^2$, which is $1.1\times10^{-16}$ per metre. One centimetre is $1.1\times10^{-18}$.

In an **optical lattice clock** many neutral atoms are held by light whose wavelength is chosen to shift both levels equally. In an **ion clock** one or a few ions are held by electric fields. In both, confinement to less than a wavelength removes the first-order Doppler shift.

| Clock | Systematic uncertainty | Date and source |
|---|---|---|
| Caesium fountains | about $1$ to $5\times10^{-16}$ | e.g. $2.3\times10^{-16}$, NIM6, 2024 (arXiv:2411.11349) |
| Strontium-87 lattice | $8.1\times10^{-19}$ | JILA, 2024 (arXiv:2403.10664) |
| Aluminium ion | $5.5\times10^{-19}$ | NIST, 2025 (arXiv:2504.13071) |
| Strontium ions, up to ten | $5.3\times10^{-19}$ | PTB, 2026 (arXiv:2603.23446) |
| Calcium ion | $4.4\times10^{-19}$ | Wuhan, 2025 (arXiv:2506.17423) |

The last value is the lowest found in a search of arXiv in December 2026. Over $13.8$ billion years it corresponds to $0.2\unit{s}$.

## Checks

**Dimensions.** $\nu_0T$ is a number of cycles, and $T_\text{c}/\tau$ a ratio of times, so $\sigma_y$ is a pure number.

**Limits.** For $T\to0$ the fringe becomes infinitely wide and the clock is useless. For $\Delta=0$ the two pulses add up to a π pulse, and $P_b=1$ as it should.

**Balance in the fountain.** Averaged over the flight, the atoms are $2h/3$ above the cavity, a shift of $+2.2\times10^{-17}$, and the mean of $v^2$ gives $-1.1\times10^{-17}$. The sum is well below the uncertainty of fountains, but far above that of optical clocks.

## Common mistakes

- **Confusing instability with uncertainty.** A clock can be very steady and steadily wrong.
- **Associating atomic clocks with radioactivity.** The transitions used here change the state of the electrons, or the orientation of the nuclear spin relative to them. The nucleus does not decay.
- **Expecting optical clocks to measure the second better.** The unit is defined by caesium. An optical frequency in hertz inherits the caesium uncertainty, near $10^{-16}$. Ratios of two optical frequencies are free from this limit.
- **Mixing the two widths.** The band in the figure depends on the pulse length, the fringes on the time between pulses.

## Limits and connections

The noise formula assumes independent atoms and a perfect oscillator. Atoms with correlated states can do better than $1/\sqrt N$.

**History.** An ammonia device of 1949 was a prototype. Louis Essen and Jack Parry built the first practical caesium clock in 1955, and the second has been based on caesium since 1967. A new definition based on optical transitions is being prepared. The conditions set for it include several clocks with uncertainties near $2\times10^{-18}$ and independent comparisons that agree within $5\times10^{-18}$.

Clocks now also serve as sensors. In 2021 a strontium experiment resolved the gravitational shift within a sample one millimetre high, a test of the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md) at a very small scale. The lattices are described in *optical lattices*, the counting of optical cycles in *precision spectroscopy*, and the same two-pulse idea, applied to the motion of atoms, in *atom interferometry*.
