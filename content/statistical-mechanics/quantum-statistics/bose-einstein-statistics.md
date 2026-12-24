---
id: statistical-mechanics/quantum-statistics/bose-einstein-statistics
title: Bose-Einstein statistics
summary: The distribution of identical bosons over single-particle states, favouring multiple occupation.
prerequisites:
  - statistical-mechanics/canonical-and-grand-canonical-ensembles/grand-canonical-ensemble
  - quantum-mechanics/open-systems/density-matrix
tags: [statistical-mechanics, quantum-statistics, bosons, occupation-numbers]
aliases: [statistica di Bose-Einstein, distribuzione di Bose-Einstein]
references:
  - title: Bose–Einstein statistics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bose%E2%80%93Einstein_statistics
    license: CC-BY-SA-4.0
    note: Checked the condition on the chemical potential, the grand canonical derivation, the geometric distribution, the classical limit and the 1924-25 history.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Photons, helium-4 atoms and the vibrational quanta of a crystal are bosons: identical particles, any number of which can share one quantum state. When a gas of bosons is in thermal equilibrium, how many of them sit in each state? The answer is the Bose-Einstein distribution. At high energy it agrees with the classical Boltzmann factor, but for low-lying states it predicts far more particles, and that excess is behind thermal light, superfluid helium and Bose-Einstein condensation.

## The idea in words

Two features separate quantum particles of the same kind from classical ones. First, they carry no labels. A state of the whole gas is fixed by saying *how many* particles are in each single-particle state, not *which* ones. Second, particles come in two families. The state of several identical bosons is unchanged when two of them are exchanged, and this puts no limit on the number in one state. Identical fermions change sign under exchange and can never have two in the same state.

The effect of dropping the labels already shows with two particles and two states, A and B, taken as equally likely. Labelled particles have four arrangements, and in two of them the particles are together: probability $1/2$. Unlabelled bosons have only three states, namely both in A, both in B, or one in each. They are together with probability $2/3$. Nothing attracts the particles to each other; the preference for company comes from the counting.

It is best to stop following particles and to follow the states instead. Each single-particle state, or **mode**, becomes a small system of its own that exchanges particles and energy with everything else.

## Precise statement

Consider non-interacting identical bosons with single-particle states labelled by $i$, with energies $\varepsilon_i$ in joules. The gas is in equilibrium at absolute temperature $T$ and [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) $\mu$ (in joules), and $k_\text{B}$ is the Boltzmann constant. The mean number of particles in the state $i$ is

$$
\bar n_i = \frac{1}{e^{(\varepsilon_i-\mu)/k_\text{B}T}-1}
$$

This is the **Bose-Einstein distribution**. It is a pure number, and it can be larger than one. It requires $\mu<\varepsilon_i$ for every state, so the chemical potential lies below the lowest single-particle energy. If $g$ states share the same energy, that energy level holds $g\,\bar n$ particles.

The full probability of finding exactly $n$ particles in the mode is geometric:

$$
P(n) = (1-q)\,q^n,\qquad q = e^{-(\varepsilon_i-\mu)/k_\text{B}T},\qquad n = 0,1,2,\dots
$$

If the total number of particles $N$ is known, $\mu$ is fixed by the condition $\sum_i\bar n_i = N$.

## Derivation

**Step 1: states of the gas.** For non-interacting bosons a basis of states is $|n_1,n_2,\dots\rangle$, where each **occupation number** $n_i$ is $0,1,2,\dots$ without limit. There is exactly one such state for each list of numbers. Its energy and particle number are

$$
E = \sum_i n_i\varepsilon_i,\qquad N = \sum_i n_i
$$

**Step 2: the equilibrium state.** In the [grand canonical ensemble](../canonical-and-grand-canonical-ensembles/grand-canonical-ensemble.md) the [density matrix](../../quantum-mechanics/open-systems/density-matrix.md) is $\rho = e^{-\beta(H-\mu\hat N)}/\Xi$, where $\beta = 1/k_\text{B}T$, $H$ is the Hamiltonian, $\hat N$ is the operator that counts particles and $\Xi$ normalizes the trace to one. It is diagonal in the occupation-number basis, and its diagonal entries are the probabilities

$$
P(n_1,n_2,\dots) = \frac1\Xi\,\exp\Big[-\beta\sum_i n_i(\varepsilon_i-\mu)\Big] = \frac1\Xi\prod_i q_i^{\,n_i},\qquad q_i = e^{-\beta(\varepsilon_i-\mu)}
$$

**Step 3: factorization.** Since the $n_i$ vary independently, the sum over all lists is a product of single sums:

$$
\Xi = \sum_{n_1}\sum_{n_2}\cdots\prod_i q_i^{\,n_i} = \prod_i\Xi_i,\qquad \Xi_i = \sum_{n=0}^{\infty}q_i^{\,n} = \frac{1}{1-q_i}
$$

The geometric series converges only for $q_i<1$, which is the condition $\mu<\varepsilon_i$. The modes are statistically independent, and each has $P(n) = q^n/\Xi_i = (1-q)q^n$. This step is the reason for using the grand canonical ensemble: with $N$ held fixed the $n_i$ would be tied together by $\sum_i n_i = N$, and the sum would not factorize.

**Step 4: the mean.** Differentiate the geometric series with respect to $q$ and multiply by $q$: $\sum_n n\,q^n = q/(1-q)^2$. Hence

$$
\bar n = (1-q)\,\frac{q}{(1-q)^2} = \frac{q}{1-q} = \frac{1}{q^{-1}-1} = \frac{1}{e^{\beta(\varepsilon-\mu)}-1}
$$

**Step 5: the fluctuations.** Applying the same operation $q\,\frac{\dd}{\dd q}$ once more gives $\sum_n n^2q^n = q(1+q)/(1-q)^3$, so $\overline{n^2} = q(1+q)/(1-q)^2$ and the variance is

$$
\overline{n^2}-\bar n^2 = \frac{q(1+q)-q^2}{(1-q)^2} = \frac{q}{(1-q)^2} = \bar n\,(1+\bar n)
$$

Independent classical particles would follow a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), with variance $\bar n$. The extra $\bar n^2$ is the signature of bosons: a strongly occupied mode fluctuates by about as much as its own mean.

![Left: mean occupation of a boson mode against x = (ε − μ)/kT, which diverges as x goes to 0 and joins the dashed classical exponential for large x; it equals one at x = ln 2. Right: probability of finding n particles in a mode of mean 3; for bosons (bars) the most likely number is zero and the tail is long, while classical particles (dots) cluster around the mean](../../../figures/statistical-mechanics/quantum-statistics/bose-einstein-occupation.svg)

## Worked example

**One mode.** Take a state only $0.1\,k_\text{B}T$ above the chemical potential. Then $\bar n = 1/(e^{0.1}-1) = 9.51$, whereas the classical factor $e^{-0.1}$ is $0.905$: the boson mode holds ten times more. The variance is $9.51\times10.51 = 99.9$, so the standard deviation is $10.0$, slightly more than the mean. The probability that the mode is empty is $1-e^{-0.1} = 0.095$, and no other single value of $n$ is more likely. For a state $5\,k_\text{B}T$ above $\mu$ the two formulas give $0.00678$ and $0.00674$, a difference of less than one per cent.

**Two gases of helium-4.** Quantum counting matters when many particles compete for few states. A measure of this is $n_V\lambda^3$, where $n_V$ is the number of atoms per unit volume and $\lambda = h/\sqrt{2\pi mk_\text{B}T}$ is the thermal wavelength of an atom of mass $m$, with $h$ the Planck constant. At $300\unit{K}$ and atmospheric pressure, $n_V = 2.45\times10^{25}\unit{m^{-3}}$ and $\lambda = 0.0504\unit{nm}$, so $n_V\lambda^3 = 3.1\times10^{-6}$. Practically every state is empty and helium gas is classical. Liquid helium at $2.17\unit{K}$ has a density of about $145\unit{kg/m^3}$, hence $n_V = 2.18\times10^{28}\unit{m^{-3}}$, $\lambda = 0.592\unit{nm}$ and $n_V\lambda^3 = 4.5$. Bose statistics is then essential, although the atoms of the liquid interact strongly and the ideal-gas formula is only a rough guide.

## Checks and limits

**Dimensions.** The exponent is an energy divided by an energy. The wavelength $h/\sqrt{mk_\text{B}T}$ has units $\mathrm{J\,s}/(\mathrm{kg\,m/s}) = \mathrm{m}$, so $n_V\lambda^3$ is a pure number.

**Classical limit.** If $\varepsilon-\mu\gg k_\text{B}T$, the exponential is much larger than one and $\bar n\approx e^{-(\varepsilon-\mu)/k_\text{B}T}\ll1$. The variance becomes $\bar n$, as for Poisson. When every state is nearly empty, two particles rarely meet in one state and the counting rules make no difference.

**Highly occupied limit.** If $\varepsilon-\mu\ll k_\text{B}T$, expanding the exponential gives $\bar n\approx k_\text{B}T/(\varepsilon-\mu)$. The mean energy of the mode measured from $\mu$ is $k_\text{B}T$, the value of [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) for a classical oscillator. Many quanta in one mode behave like a classical wave.

## Common mistakes

- **Taking $\bar n_i$ as a probability.** It is a mean number and may exceed one. The probabilities are the $P(n)$.
- **Imagining an attractive force.** The bosons here do not interact. The enhanced occupation follows from the counting of states.
- **Using the formula for a level without its degeneracy.** The distribution refers to one state. A level with $g$ states, including spin states, holds $g$ times as many particles.
- **Treating $\mu$ as a free constant.** For atoms, $\mu$ depends on temperature and density through $\sum_i\bar n_i = N$, and it rises towards the lowest energy as the gas is cooled. For quanta that can be created and destroyed freely, such as photons in a cavity, there is no fixed $N$ and $\mu = 0$.
- **Applying it to interacting particles without care.** The factorization needs $E = \sum_i n_i\varepsilon_i$. With interactions it fails, unless the system can be described by weakly interacting quasiparticles.

## Connections

Satyendra Nath Bose introduced this way of counting for photons in 1924, and Einstein extended it to atoms in 1924 and 1925. The page builds on the [grand canonical ensemble](../canonical-and-grand-canonical-ensembles/grand-canonical-ensemble.md) and on the [density matrix](../../quantum-mechanics/open-systems/density-matrix.md); the exchange symmetry it uses is the subject of the *symmetrization postulate*. Setting $\mu = 0$ for photons gives *blackbody radiation*, and doing the same for lattice vibrations gives the *phonon gas*. Letting $\mu$ approach the lowest energy leads to *Bose-Einstein condensation*. The counterpart with at most one particle per state is *Fermi-Dirac statistics*.
