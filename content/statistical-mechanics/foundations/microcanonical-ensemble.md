---
id: statistical-mechanics/foundations/microcanonical-ensemble
title: Microcanonical ensemble
summary: The ensemble of an isolated system at fixed energy, with equal probability for all accessible microstates.
prerequisites:
- statistical-mechanics/foundations/ergodic-hypothesis
tags: [statistical-mechanics, microcanonical-ensemble, microstates, density-of-states, ideal-gas]
aliases: [insieme microcanonico, ensemble microcanonico]
references:
  - title: Microcanonical ensemble
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Microcanonical_ensemble
    license: CC-BY-SA-4.0
    note: Checked the definition through the phase volume and its derivative, the arbitrary energy width, the ideal gas phase volume and Gibbs's 1902 definition.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Statistical mechanics needs one starting assumption about probabilities, and the microcanonical ensemble is where it is made. For an isolated system whose energy, volume and number of particles are known, the assumption is that every microstate compatible with those values is equally probable. Everything else is counting. This page states the rule, explains how to count, carries out the count for an ideal gas, and shows how equal probabilities for the whole system produce very unequal probabilities for its parts.

## The idea in words

Suppose three identical but separate oscillators share three units of energy. The energy can be distributed in ten ways: all three units in the first oscillator, two in the first and one in the second, and so on. If the system is isolated and nothing else is known about it, we have no reason to favour one of the ten, so each gets probability $1/10$. That is the microcanonical ensemble.

Now look at the first oscillator only. It has no energy in four of the ten microstates, one unit in three, two units in two, and all three units in just one. Low energies are more likely, although no microstate was favoured. The reason is that when the first oscillator takes little energy, more is left for the others, and they can arrange it in more ways. The left part of the figure shows this count.

![Left: the ten equally likely ways to share three quanta among three oscillators, sorted by the quanta of the first; it has 0, 1, 2 or 3 quanta in 4, 3, 2 and 1 cases. Right: probability density of the kinetic energy of one atom in an isolated ideal gas of 2, 5 or infinitely many atoms](../../../figures/statistical-mechanics/foundations/microcanonical-energy-sharing.svg)

## Precise statement

Consider an isolated system with $N$ particles in a volume $V$, whose energy lies between $E$ and $E+\delta E$, with $\delta E\ll E$. A small width is needed because the energy is never known exactly, and because an exact value might contain no quantum state at all.

**Postulate of equal a priori probabilities.** In equilibrium, each of the $\Omega(E,V,N)$ accessible microstates $i$ has the same probability,

$$
P_i = \frac{1}{\Omega}\quad\text{if } E\le E_i\le E+\delta E,\qquad P_i = 0\quad\text{otherwise}
$$

In quantum mechanics the microstates are energy eigenstates and $\Omega$ is a pure number. For a classical system we use phase space. Let $\Phi(E)$ be the volume of the region where the Hamiltonian satisfies $H\le E$, in units of $(\mathrm{J\,s})^{3N}$. One quantum state occupies a volume $h^{3N}$, with $h$ the Planck constant, and permuting $N$ identical particles does not give a new state, so

$$
\Omega(E,V,N) = \frac{\Phi(E+\delta E)-\Phi(E)}{N!\,h^{3N}} \simeq \frac{\Phi'(E)\,\delta E}{N!\,h^{3N}}
$$

The combination $g(E)=\Phi'(E)/(N!\,h^{3N})$ is the **density of states**, the number of states per unit energy, in $\mathrm{J^{-1}}$. The factor $N!$ is explained on the page about the *Gibbs paradox*. It does not affect the averages computed below.

The average of an observable that takes the value $A_i$ in microstate $i$ is $\langle A\rangle=\frac1\Omega\sum_iA_i$, a plain arithmetic mean over the accessible states.

## Why equal weights

The postulate cannot be derived from thermodynamics; it is judged by its consequences. Two arguments make it natural.

- **It is stationary.** By [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md), a density that depends only on the energy does not change in time, as equilibrium requires.
- **It is what a long observation gives, if the motion is ergodic.** According to the [ergodic hypothesis](ergodic-hypothesis.md), the time spent in each part of the energy shell is proportional to its phase-space volume.

Neither argument is a proof. A uniform shell is stationary, but so are other densities, and ergodicity on the whole shell requires energy to be the only relevant conserved quantity. If there are others, such as the total angular momentum of an isolated rotating cloud, the word "accessible" must be read as "with the same values of all of them".

## Derivation: counting the states of an ideal gas

Take $N$ atoms of mass $m$ without interactions. The energy is $H=\sum_{i=1}^{3N}p_i^2/2m$. The integral over positions gives $V$ for each atom. The condition $H\le E$ says that the $n=3N$ momentum components lie in a ball of radius $R=\sqrt{2mE}$ in $n$ dimensions. So $\Phi(E)=V^N\,C_n\,(2mE)^{n/2}$, where $C_n$ is the volume of the unit ball.

**Volume of the unit ball.** Compute $I=\int e^{-x_1^2-\dots-x_n^2}\,\dd^nx$ in two ways. As a product of $n$ Gaussian integrals it equals $\pi^{n/2}$. In spherical shells, the volume between radii $r$ and $r+\dd r$ is $nC_nr^{n-1}\dd r$, so with $u=r^2$

$$
I = nC_n\int_0^\infty r^{n-1}e^{-r^2}\,\dd r = \frac{nC_n}{2}\int_0^\infty u^{n/2-1}e^{-u}\,\dd u = \frac n2\,\Gamma\!\left(\frac n2\right)C_n
$$

where the last integral is the [gamma function](../../differential-equations/special-functions/gamma-and-beta-functions.md). Using $\frac n2\Gamma(\frac n2)=\Gamma(\frac n2+1)$ we obtain $C_n=\pi^{n/2}/\Gamma(\frac n2+1)$. For $n=2$ and $n=3$ this gives $\pi$ and $\frac43\pi$, as it should.

**Number of states.** Therefore

$$
\Phi(E) = V^N\,\frac{(2\pi mE)^{3N/2}}{\Gamma(\tfrac{3N}{2}+1)},\qquad
\Omega = \frac{V^N}{N!\,h^{3N}}\,\frac{(2\pi mE)^{3N/2}}{\Gamma(\tfrac{3N}{2})}\,\frac{\delta E}{E}
$$

The second formula follows from $\Phi'(E)=\frac{3N}{2}\Phi(E)/E$. The essential features are $\Omega\propto V^N$ and $\Omega\propto E^{3N/2-1}$ at fixed $\delta E$: with $N$ of order $10^{23}$, the number of states grows enormously fast with volume and energy.

**One atom among many.** Let $\varepsilon$ be the kinetic energy of one chosen atom. Its three momentum components contribute a factor $\varepsilon^{1/2}\,\dd\varepsilon$ (the volume of a thin spherical shell of radius $\sqrt{2m\varepsilon}$), and the other $N-1$ atoms must have the energy $E-\varepsilon$, which they can do in a number of ways proportional to $(E-\varepsilon)^{3(N-1)/2-1}$. Hence

$$
P(\varepsilon)\propto\varepsilon^{1/2}\left(1-\frac{\varepsilon}{E}\right)^{\frac{3(N-1)}{2}-1},\qquad 0\le\varepsilon\le E
$$

Now let $N\to\infty$ with the mean energy per atom $e=E/N$ fixed. Since $(1-x/M)^M\to e^{-x}$, the bracket tends to $\exp(-3\varepsilon/2e)$. For a monatomic gas the [kinetic theory](../../thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md) gives $e=\frac32k_\text{B}T$, with $T$ the temperature and $k_\text{B}$ the Boltzmann constant, and so

$$
P(\varepsilon)\propto\varepsilon^{1/2}\,e^{-\varepsilon/k_\text{B}T}
$$

which is the energy form of the [Maxwell distribution of speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md). The exponential was not assumed. It came from counting the states of the rest of the gas.

## Worked example: five atoms

Five atoms in an isolated box have on average $e=\frac32k_\text{B}T$ with $T=300\unit K$, that is $6.21\times10^{-21}\unit J$ each and $E=3.11\times10^{-20}\unit J$ in total. How likely is it that a given atom has more than three times the mean energy?

With $x=\varepsilon/E$ the density is proportional to $x^{1/2}(1-x)^5$ and the question is about $x>\frac35$. The integral over the whole range is $\Gamma(\frac32)\Gamma(6)/\Gamma(\frac{15}2)$, and numerical integration above $\frac35$ gives

$$
P(\varepsilon>3e) = 0.0097
$$

For an infinite gas the exponential law gives $0.0293$, three times as much. The small system has a thinner tail because one atom cannot take energy that the other four do not have; for $\varepsilon>5e$ the probability is exactly zero. With $100$ atoms the result is $0.0285$, already close to the limit.

## Checks

**Dimensions.** $V^N(mE)^{3N/2}$ has units $\mathrm{m^{3N}}(\mathrm{kg\,m/s})^{3N}=(\mathrm{J\,s})^{3N}$, which cancel those of $h^{3N}$, and $\delta E/E$ is a pure number. So $\Omega$ is dimensionless.

**The mean.** Each atom must have mean energy $E/N$ by symmetry. The density $x^{1/2}(1-x)^{3(N-1)/2-1}$ is a beta distribution with parameters $a=\frac32$ and $b=\frac32(N-1)$, whose mean is $a/(a+b)=1/N$, as required.

**The width does not matter.** For $N=100$ argon atoms at $300\unit K$ and $10^5\unit{Pa}$, the formula gives $\Omega\approx10^{807}$ with $\delta E=0.01E$. Making $\delta E$ a hundred times smaller gives $10^{805}$. The logarithm changes by a quarter of a percent even for so few atoms, and the change becomes negligible for a macroscopic gas.

**Nearly all states are at the surface.** The fraction of $\Phi(E)$ lying within the last $1\%$ of energy is $1-0.99^{3N/2}$: only $1.5\%$ for one atom, but $78\%$ for $100$ atoms. For large $N$ it hardly matters whether one counts the states in the shell or all states up to $E$.

## Common mistakes and limits

- **Assigning equal probabilities to energies of a part.** Only the microstates of the *whole isolated system* are equally likely. A subsystem follows the unequal distribution derived above.
- **Confusing microstates with macrostates.** "One quantum in each oscillator" is one microstate; "the first oscillator has no quanta" is a macrostate containing four of them.
- **Using it for a system in contact with a heat bath.** There the energy fluctuates, and states of different energy have different probabilities. That is the *canonical ensemble*, obtained by treating system and bath together as one isolated system.
- **Forgetting $\delta E$.** Without a width, the classical shell has zero volume, and $\Omega$ is zero rather than a count.
- **Taking the ideal-gas count too far.** It treats momenta as continuous and atoms as non-interacting. It fails for dense gases and at low temperature, where quantum statistics matters.

## Connections

The ensemble was defined in this form by Gibbs in his 1902 book. It rests on [phase space and statistical states](phase-space-statistics.md) and is motivated by the [ergodic hypothesis](ergodic-hypothesis.md). The next step is to take the logarithm of $\Omega$: this is the *Boltzmann entropy*, whose derivatives give temperature and pressure. The *partition function* page repeats the argument for one atom with an arbitrary system in contact with a large reservoir.
