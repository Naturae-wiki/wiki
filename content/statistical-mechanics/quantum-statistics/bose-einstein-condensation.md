---
id: statistical-mechanics/quantum-statistics/bose-einstein-condensation
title: Bose-Einstein condensation
summary: Macroscopic occupation of the ground state of a Bose gas below a critical temperature.
prerequisites:
  - statistical-mechanics/quantum-statistics/bose-einstein-statistics
tags: [statistical-mechanics, quantum-statistics, bosons, phase-transition, cold-atoms]
aliases: [condensazione di Bose-Einstein, condensato di Bose-Einstein]
references:
  - title: Bose–Einstein condensate
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bose%E2%80%93Einstein_condensate
    license: CC-BY-SA-4.0
    note: Checked the assumptions behind the critical temperature, the 1924-25, 1938 and 1995 history, the 170 nK figure, and the helium-4 lambda point and condensed fraction.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cool a gas of bosons at fixed density, and at a definite temperature something abrupt happens: a finite fraction of all the particles, which may be millions of atoms, starts to collect in one single quantum state, the lowest one. This is Bose-Einstein condensation. It is unusual among phase transitions because it needs no forces between the particles. It follows from counting alone.

## The idea in words

Think of the excited states of the gas as a hotel, and of the ground state as the lobby. At a given temperature the hotel has a limited capacity: even when the [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) is as high as it can go, the excited states together hold only a certain number of bosons. Cooling lowers this capacity. When it falls below the number of particles present, the excess has nowhere to go but the lobby, and the ground state has no limit.

In terms of waves, each particle has a thermal wavelength that grows as the gas cools. The transition comes when this wavelength reaches about the distance between neighbours, so that the wave packets overlap and the identity of the particles matters.

It is not simply a matter of particles being too cold to be excited. At the transition the thermal energy $k_\text{B}T$ is much larger than the spacing between the lowest levels, thousands of times larger in the box of the example below, so a classical gas would spread over an enormous number of states.

## Precise statement

Take $N$ non-interacting bosons of mass $m$ and spin zero in a volume $V$, at density $n = N/V$ in $\mathrm{m^{-3}}$ and absolute temperature $T$. Let $\lambda = h/\sqrt{2\pi mk_\text{B}T}$ be the thermal wavelength, with $h = 2\pi\hbar$ the Planck constant and $k_\text{B}$ the Boltzmann constant. In the limit of large $N$ at fixed $n$ the ground state holds a finite fraction of the particles when

$$
n\lambda^3>\zeta(3/2) = 2.612
$$

where $\zeta(s) = \sum_{k=1}^\infty k^{-s}$ is the Riemann zeta function. At fixed density this happens below the **critical temperature**

$$
T_\text{c} = \frac{2\pi\hbar^2}{mk_\text{B}}\left(\frac{n}{\zeta(3/2)}\right)^{2/3}\approx3.31\,\frac{\hbar^2n^{2/3}}{mk_\text{B}}
$$

and the number $N_0$ of particles in the ground state, the **condensate**, is

$$
\frac{N_0}{N} = 1-\left(\frac{T}{T_\text{c}}\right)^{3/2}\quad(T\le T_\text{c}),\qquad \frac{N_0}{N}\to0\quad(T>T_\text{c})
$$

## Derivation

**Step 1: density of states.** Measure energy from the ground state, so $\varepsilon_0 = 0$ and $\mu<0$. For a free particle $\varepsilon = \hbar^2k^2/2m$. There are $Vk^3/6\pi^2$ wave vectors with magnitude below $k$, one for each volume $8\pi^3/V$ of $k$-space. Writing $k$ in terms of $\varepsilon$ and differentiating,

$$
D(\varepsilon) = 2\pi V\left(\frac{2m}{h^2}\right)^{3/2}\sqrt\varepsilon
$$

**Step 2: separate the ground state.** The [Bose-Einstein distribution](bose-einstein-statistics.md) gives the mean occupation of each state. In a large volume the sum over states can be replaced by an integral, with one exception: $D(0) = 0$, so the integral gives no weight at all to the ground state, whose occupation may be huge. Count it apart:

$$
N = N_0+\int_0^\infty\frac{D(\varepsilon)\,\dd\varepsilon}{e^{(\varepsilon-\mu)/k_\text{B}T}-1},\qquad N_0 = \frac{1}{e^{-\mu/k_\text{B}T}-1}
$$

**Step 3: the capacity of the excited states.** The integrand increases with $\mu$, and $\mu$ cannot exceed $0$. The excited states therefore hold at most

$$
N_\text{ex}^\text{max} = 2\pi V\left(\frac{2mk_\text{B}T}{h^2}\right)^{3/2}\int_0^\infty\frac{\sqrt x\,\dd x}{e^x-1}
$$

with $x = \varepsilon/k_\text{B}T$. Expand $1/(e^x-1) = \sum_{k\ge1}e^{-kx}$ and use $\int_0^\infty\sqrt x\,e^{-kx}\,\dd x = \frac{\sqrt\pi}{2}k^{-3/2}$. The integral is $\frac{\sqrt\pi}{2}\zeta(3/2)$, a finite number, and collecting factors

$$
N_\text{ex}^\text{max} = \frac{V}{\lambda^3}\,\zeta(3/2)
$$

**Step 4: the transition.** If $N<N_\text{ex}^\text{max}$ there is a value $\mu<0$ that accommodates all the particles in excited states, and $N_0$ is negligible. If $N>N_\text{ex}^\text{max}$ no such value exists. Then $\mu$ sticks to zero, up to corrections that vanish as $N$ grows, and the excess sits in the ground state. Setting $N = N_\text{ex}^\text{max}$ at $T = T_\text{c}$ gives the critical temperature. Since $N_\text{ex}^\text{max}\propto T^{3/2}$, below $T_\text{c}$ we have $N_\text{ex}/N = (T/T_\text{c})^{3/2}$ and the condensate is the rest.

**Step 5: energy and heat capacity.** Condensed particles have zero energy. Below $T_\text{c}$ the integral of $\varepsilon D(\varepsilon)/(e^{\varepsilon/k_\text{B}T}-1)$ gives, by the same expansion with $\int_0^\infty x^{3/2}e^{-kx}\,\dd x = \frac{3\sqrt\pi}{4}k^{-5/2}$,

$$
U = \frac32k_\text{B}T\,\frac{V}{\lambda^3}\,\zeta(5/2),\qquad C_V = \frac{15}{4}\,\frac{\zeta(5/2)}{\zeta(3/2)}\,Nk_\text{B}\left(\frac{T}{T_\text{c}}\right)^{3/2}
$$

with $\zeta(5/2) = 1.341$. At $T_\text{c}$ this is $1.926\,Nk_\text{B}$, more than the classical $\frac32Nk_\text{B}$. The heat capacity is continuous there, but its slope jumps, and this cusp marks a true phase transition.

![Left: condensate fraction against temperature, following 1 − (T/Tc)^(3/2) in a uniform box (solid) and 1 − (T/Tc)³ in a harmonic trap (dashed); at half the critical temperature the box holds 0.646 of the particles in the ground state. Right: heat capacity per particle, rising as T^(3/2) to a cusp of 1.926 at Tc and then falling towards the classical 3/2](../../../figures/statistical-mechanics/quantum-statistics/bec-condensate-and-heat-capacity.svg)

## Worked example: rubidium atoms

Rubidium-87 has mass $m = 1.443\times10^{-25}\unit{kg}$. At a density $n = 10^{19}\unit{m^{-3}}$, over a million times thinner than air,

$$
T_\text{c} = 3.31\times\frac{(1.055\times10^{-34})^2\times(10^{19})^{2/3}}{1.443\times10^{-25}\times1.381\times10^{-23}}\unit{K} = 8.6\times10^{-8}\unit{K} = 86\unit{nK}
$$

At this temperature $\lambda = 0.64\unit{\mu m}$, while the mean distance $n^{-1/3}$ is $0.46\unit{\mu m}$: the wave packets do overlap.

Put the gas in a periodic box of side $L = 0.1\unit{mm}$, so that $N = 10^7$, and cool it to $T_\text{c}/2 = 43\unit{nK}$. The condensate holds $N_0 = (1-0.5^{3/2})N = 6.5\times10^6$ atoms. From $N_0\approx-k_\text{B}T/\mu$ the chemical potential is $-9\times10^{-38}\unit{J}$, zero for all practical purposes. The next level lies at $\varepsilon_1 = (2\pi\hbar/L)^2/2m = 1.5\times10^{-34}\unit{J}$, nearly four thousand times less than $k_\text{B}T$. Each of its states holds about $k_\text{B}T/\varepsilon_1 = 3900$ atoms, which is many, but more than a thousand times fewer than the ground state. For larger boxes at the same density this number grows only as $L^2\propto N^{2/3}$, whereas $N_0\propto N$. Only the ground state is occupied macroscopically.

Real experiments hold the atoms in a nearly harmonic trap. The density of states is then proportional to $\varepsilon^2$, and the same argument gives $k_\text{B}T_\text{c} = \hbar\omega\,[N/\zeta(3)]^{1/3}$ and $N_0/N = 1-(T/T_\text{c})^3$, with $\omega$ the angular frequency of the trap, taken equal in all directions, and $\zeta(3) = 1.202$. For $2\times10^4$ atoms at $\omega/2\pi = 100\unit{Hz}$ this is $123\unit{nK}$.

## Checks and limits

**Dimensions.** $\hbar^2n^{2/3}/m$ is $\mathrm{J^2\,s^2\,m^{-2}\,kg^{-1}} = \mathrm{J}$, and dividing by $k_\text{B}$ gives kelvins.

**Two dimensions.** For a uniform gas in a plane $D(\varepsilon)$ is constant, and $\int_0\dd x/(e^x-1)$ diverges at small $x$ as $\int\dd x/x$. The excited states have unlimited capacity and there is no condensation at any $T>0$. The result therefore depends on the dimension and on the shape of the container.

**Helium-4.** Liquid helium has $n = 2.18\times10^{28}\unit{m^{-3}}$, which gives $T_\text{c} = 3.13\unit{K}$. The liquid becomes superfluid at $2.17\unit{K}$. The closeness suggested to Fritz London in 1938 that the two phenomena are related. But the atoms interact strongly, and only about $8\%$ of them are in the zero-momentum state even near absolute zero, instead of all of them.

**An artefact of the ideal gas.** Below $T_\text{c}$ the pressure $P = 2U/3V = \zeta(5/2)k_\text{B}T/\lambda^3$ does not depend on the volume, so the gas would offer no resistance to compression. Weak repulsion between real atoms removes this pathology.

## Common mistakes

- **Picturing drops in space.** The particles gather in one state of motion. In a uniform box the condensate fills the whole box; in a trap it does form a narrow peak, because the lowest state is localized there.
- **Asking for $k_\text{B}T$ below the first level spacing.** Condensation sets in at a much higher temperature.
- **Applying the result to thermal radiation in a cavity.** The number of photons is not conserved and $\mu = 0$ always, so cooling removes photons instead of condensing them.
- **Setting $\mu = 0$ exactly.** For finite $N$ it is slightly negative; its tiny value encodes $N_0$.
- **Equating condensation with superfluidity.** An ideal condensate is not a superfluid: superfluid flow needs interactions.

## Connections

Building on Bose's 1924 paper on photons, Einstein predicted the effect in 1924-25. In June 1995 Eric Cornell and Carl Wieman saw it in about two thousand rubidium-87 atoms below $170\unit{nK}$, and Wolfgang Ketterle's group followed within months with sodium. The page builds on [Bose-Einstein statistics](bose-einstein-statistics.md); *blackbody radiation* is the case with no conserved number. The experiments belong to *Bose-Einstein condensates* in atomic physics, and the role of interactions to *Superfluid helium-4*. For fermions the same cooling leads to the *degenerate Fermi gas*.
