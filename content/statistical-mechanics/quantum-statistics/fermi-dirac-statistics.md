---
id: statistical-mechanics/quantum-statistics/fermi-dirac-statistics
title: Fermi-Dirac statistics
summary: The distribution of identical fermions, limited to one particle per state by the Pauli principle.
prerequisites:
  - statistical-mechanics/canonical-and-grand-canonical-ensembles/grand-canonical-ensemble
  - quantum-mechanics/open-systems/density-matrix
tags: [statistical-mechanics, quantum-statistics, fermions, pauli-principle]
aliases: [statistica di Fermi-Dirac, distribuzione di Fermi-Dirac]
references:
  - title: Fermi–Dirac statistics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fermi%E2%80%93Dirac_statistics
    license: CC-BY-SA-4.0
    note: Checked the two-state grand canonical derivation, the Bernoulli occupation, the classical regime and the history (Fermi and Dirac 1926, Fowler, Sommerfeld).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Electrons, protons, neutrons and helium-3 atoms are fermions: no two identical ones can occupy the same quantum state. A cold gas of fermions therefore cannot gather in the lowest state. It has to stack its particles in states of higher and higher energy, and at any temperature the average filling of each state is given by the Fermi-Dirac distribution. That one function underlies the behaviour of electrons in metals and semiconductors and the pressure that holds up white dwarf stars.

## The idea in words

Picture the single-particle states as seats in a theatre, ordered by energy, with one seat per state. At zero temperature the particles take the lowest seats: every seat is full up to a certain energy and empty above it. Heat can move a particle only into an *empty* seat. A particle deep in the filled region finds every seat within its reach taken, so it stays where it is. Only those near the edge can move, and the sharp edge becomes a smooth slope a few $k_\text{B}T$ wide, where $k_\text{B}$ is the Boltzmann constant and $T$ the absolute temperature.

The restriction to one particle per state is the **Pauli exclusion principle**. It follows from the fact that the state of several identical fermions changes sign when two of them are exchanged. If two were in the same state, the exchange would change nothing, so the state would equal its own negative and would have to vanish. This is not a force between the particles; it is a limit on which states exist.

A "state" here includes the spin. An electron orbital offers two states, one for each spin direction.

## Precise statement

Consider non-interacting identical fermions in equilibrium at temperature $T$ and [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) $\mu$ (in joules). The mean number of particles in a single-particle state of energy $\varepsilon$ is

$$
f(\varepsilon) = \frac{1}{e^{(\varepsilon-\mu)/k_\text{B}T}+1}
$$

This is the **Fermi-Dirac distribution**. It is a pure number between $0$ and $1$. Because the state holds either no particle or one, $f$ is also the probability that the state is occupied, and $1-f$ is the probability that it is empty. The chemical potential can have either sign. If the total number of particles $N$ is known, $\mu$ follows from $\sum_i f(\varepsilon_i) = N$, where the sum runs over all states.

At $\varepsilon = \mu$ the occupation is exactly $1/2$ at every temperature above zero. As $T\to0$ the distribution becomes a step, equal to $1$ below $\mu$ and $0$ above. The zero-temperature value of $\mu$ for a gas with a continuous spectrum of states is the **Fermi energy**.

## Derivation

**Step 1: states of the gas.** For non-interacting fermions a basis of states is $|n_1,n_2,\dots\rangle$, where the occupation number $n_i$ of the state $i$ is $0$ or $1$. The energy is $E = \sum_i n_i\varepsilon_i$ and the number of particles is $N = \sum_i n_i$.

**Step 2: the equilibrium state.** In the [grand canonical ensemble](../canonical-and-grand-canonical-ensembles/grand-canonical-ensemble.md) the [density matrix](../../quantum-mechanics/open-systems/density-matrix.md) is $\rho = e^{-\beta(H-\mu\hat N)}/\Xi$, with $\beta = 1/k_\text{B}T$, $H$ the Hamiltonian, $\hat N$ the operator that counts particles and $\Xi$ the grand partition function, which makes the trace equal to one. In the basis above it is diagonal, and the probability of a list of occupation numbers is

$$
P(n_1,n_2,\dots) = \frac1\Xi\prod_i e^{-\beta(\varepsilon_i-\mu)n_i}
$$

**Step 3: factorization.** The numbers $n_i$ vary independently, so the sum over all lists is a product over states:

$$
\Xi = \prod_i\sum_{n_i=0}^{1}e^{-\beta(\varepsilon_i-\mu)n_i} = \prod_i\big(1+e^{-\beta(\varepsilon_i-\mu)}\big)
$$

Each sum has only two terms and never diverges, which is why $\mu$ is unrestricted. For bosons the sum would be an infinite series that converges only for $\mu<\varepsilon_i$.

**Step 4: the mean.** For one state,

$$
f = \frac{0\cdot1+1\cdot e^{-\beta(\varepsilon-\mu)}}{1+e^{-\beta(\varepsilon-\mu)}} = \frac{1}{e^{\beta(\varepsilon-\mu)}+1}
$$

after multiplying numerator and denominator by $e^{\beta(\varepsilon-\mu)}$.

**Step 5: the fluctuations.** Since $n$ is $0$ or $1$, $n^2 = n$, so $\overline{n^2} = f$ and the variance is

$$
\overline{n^2}-\bar n^2 = f-f^2 = f(1-f)
$$

Differentiating $f$ gives the same combination: $-k_\text{B}T\,\frac{\dd f}{\dd\varepsilon} = e^{x}/(e^{x}+1)^2 = f(1-f)$, with $x = (\varepsilon-\mu)/k_\text{B}T$. It is largest at $\varepsilon = \mu$, where it equals $1/4$, and dies out exponentially on both sides. Full states and empty states do not fluctuate.

![Left: mean occupation of a fermion state against (ε − μ)/kT; the zero-temperature step (dotted) is smoothed over a shaded width of 4.4 kT between occupations 0.9 and 0.1, and the classical exponential (dashed) is approached only for high energies. Right: the variance f(1 − f), a peak of height 1/4 at the chemical potential, with filled states to the left and empty ones to the right](../../../figures/statistical-mechanics/quantum-statistics/fermi-dirac-occupation.svg)

## Worked example

**The thermal width at room temperature.** At $300\unit{K}$, $k_\text{B}T = 0.02585\unit{eV}$. The occupation is $0.9$ where $e^{x} = 1/9$ and $0.1$ where $e^{x} = 9$, so the step is $2\ln9\;k_\text{B}T = 4.39\,k_\text{B}T = 0.114\unit{eV}$ wide. In copper the [free-electron model](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md) gives a Fermi energy of about $7.0\unit{eV}$. The blurred region is under two per cent of that, so the electrons of a metal at room temperature are close to their zero-temperature arrangement.

A state $0.1\unit{eV}$ above $\mu$ has $x = 3.87$ and $f = 1/(e^{3.87}+1) = 0.0205$. A state $0.1\unit{eV}$ below $\mu$ has $f = 0.9795$. The two add to one.

**Finding the chemical potential.** Take four states with energies $0$, $0.1$, $0.2$ and $0.3\unit{eV}$, holding two fermions on average, at $1000\unit{K}$, where $k_\text{B}T = 0.0862\unit{eV}$. The energies are symmetric about $0.15\unit{eV}$, so try $\mu = 0.15\unit{eV}$. The occupations are

| energy (eV) | $x$ | $f$ |
|---|---|---|
| 0 | $-1.741$ | 0.851 |
| 0.1 | $-0.580$ | 0.641 |
| 0.2 | $0.580$ | 0.359 |
| 0.3 | $1.741$ | 0.149 |

and they sum to $2.000$, which confirms the guess. The mean energy is $0.181\unit{eV}$, up from $0.1\unit{eV}$ at zero temperature, when the two lowest states are full. With so few states the answer depends on the ensemble: the total number here fluctuates with variance $\sum f(1-f) = 0.71$. For exactly two particles, a direct sum over the six possible pairs gives $0.911$, $0.728$, $0.272$ and $0.089$ instead. For a macroscopic gas the difference is negligible.

## Checks and limits

**Particle-hole symmetry.** Since $\frac{1}{e^{x}+1}+\frac{1}{e^{-x}+1} = 1$, we have $f(\mu+\delta) = 1-f(\mu-\delta)$ for any energy $\delta$. The probability of a particle at a given height above $\mu$ equals the probability of an empty state, a **hole**, at the same depth below it.

**Classical limit.** If $\varepsilon-\mu\gg k_\text{B}T$, then $f\approx e^{-(\varepsilon-\mu)/k_\text{B}T}\ll1$, the Boltzmann factor. The whole gas is classical when this holds even for the lowest state, that is when the mean distance between particles is much larger than their thermal wavelength $\lambda = h/\sqrt{2\pi mk_\text{B}T}$, with $h$ the Planck constant and $m$ the mass. For an electron at $300\unit{K}$, $\lambda = 4.3\unit{nm}$. Copper has $8.5\times10^{28}$ conduction electrons per cubic metre, about $6800$ in a volume $\lambda^3$, so they are very far from classical.

**Dimensions.** The exponent is a ratio of energies and $f$ is a pure number. The slope $-\dd f/\dd\varepsilon$ is an inverse energy, with maximum $1/(4k_\text{B}T)$.

## Common mistakes

- **Counting two electrons per state.** The limit is one per state. An orbital holds two electrons because it contains two spin states, and sums over orbitals need the factor $2$ explicitly.
- **Taking $f(\varepsilon)$ as the number of particles at energy $\varepsilon$.** That number is $f(\varepsilon)$ times the density of states at that energy.
- **Assuming $\mu$ equals the Fermi energy at all temperatures.** In general $\mu$ moves with temperature to keep $N$ fixed. In a metal the shift is tiny, but in a hot dilute gas $\mu$ becomes negative with respect to the lowest state.
- **Applying the formula to interacting levels.** The derivation needs independent states. A localized impurity level in a semiconductor can hold a spin-up or a spin-down electron, but repulsion often forbids both, and its occupation then differs from $f$.
- **Thinking that all particles have energy about $k_\text{B}T$.** In a cold dense gas most of them have far more, because the low states are taken.

## Connections

Enrico Fermi and Paul Dirac found this distribution independently in 1926. In the same year Ralph Fowler applied it to white dwarfs, and in 1927 Arnold Sommerfeld applied it to electrons in metals. The page rests on the [grand canonical ensemble](../canonical-and-grand-canonical-ensembles/grand-canonical-ensemble.md) and the [density matrix](../../quantum-mechanics/open-systems/density-matrix.md); the sign change under exchange is treated in *Pauli exclusion principle*. The low-temperature regime is developed in *Degenerate Fermi gas*, and then applied in *Electron gas in metals* and *Compact stars*. The companion case without a limit on the occupation is *Bose-Einstein statistics*.
